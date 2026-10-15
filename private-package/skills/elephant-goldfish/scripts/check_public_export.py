#!/usr/bin/env python3
"""Bounded, read-only checks of an explicitly selected public export tree.

This checks packaging paths and a best-effort filesystem snapshot, not copyright,
Git history, the authenticity of a supplied staged list, or future tree contents.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys

MAX_JSON_BYTES = 1024 * 1024
MAX_FILES = 256
MAX_PATH_BYTES = 1024
MAX_DEPTH = 24
MAX_ENTRIES = 1024
MAX_FILE_BYTES = 4 * 1024 * 1024
MAX_TOTAL_BYTES = 16 * 1024 * 1024

_COMPONENT = re.compile(r"[A-Za-z0-9_.-]+\Z", re.ASCII)
_DEVICES = {"con", "prn", "aux", "nul"} | {
    f"{prefix}{number}" for prefix in ("com", "lpt") for number in range(1, 10)
}
_PRIVATE_COMPONENTS = {".egm-private", "originals", "transcript-segments", "article-segments"}
_PRIVATE_BASENAMES = {
    "captions.json", "coverage-map.json", "transcript.cleaned.md",
    "article.original.md", "transcript.original.md", "lecture-slides.original.pdf",
}
_PRIVATE_SUFFIXES = (".pdf", ".zip", ".tar", ".gz", ".7z", ".png", ".jpg", ".jpeg")
_LIMITATIONS = [
    "Path checks do not identify copied prose; human content and history review is required.",
    "The optional staged list is supplied by the caller; Git index authenticity and committed content are not verified.",
    "Filesystem observations are best effort, not atomic or adversarially secure; changes between or after observations may escape detection.",
    "A passing report does not establish that a later publication or repository remains safe.",
]


class ExportError(Exception):
    """A bounded, content-free validation failure."""

    def __init__(self, code: str, detail: str):
        super().__init__(detail)
        self.code = code
        self.detail = detail


def _reject(code: str, detail: str) -> None:
    raise ExportError(code, detail)


def _snapshot(info: os.stat_result) -> tuple:
    return (info.st_dev, info.st_ino, info.st_mode, info.st_nlink,
            info.st_size, info.st_mtime_ns, info.st_ctime_ns)


def _identity(info: os.stat_result) -> tuple:
    if not info.st_ino:
        _reject("identity", "A filesystem entry has no usable physical identity.")
    return info.st_dev, info.st_ino


def _regular(info: os.stat_result) -> None:
    if not stat.S_ISREG(info.st_mode):
        _reject("file_type", "An input file is not an ordinary regular file.")
    if info.st_nlink != 1:
        _reject("hardlink", "Regular files must have exactly one hard link.")
    _identity(info)


def _checked_path(path: Path) -> Path:
    """Check the supplied lexical components before resolving any '..'."""
    path = Path(path)
    if not path.is_absolute():
        path = Path.cwd() / path
    current = Path(path.anchor)
    parts = path.parts[1:]
    for index, component in enumerate(parts):
        current = current / component
        info = current.lstat()
        if stat.S_ISLNK(info.st_mode):
            _reject("symlink", "Input paths and their ancestors must not be symlinks.")
        if index < len(parts) - 1 and not stat.S_ISDIR(info.st_mode):
            _reject("ancestor", "An input path ancestor is not a directory.")
    # Every lexical component was checked above; resolution canonicalizes only
    # after those checks and never silently accepts a symlink/../ spelling.
    return path.resolve(strict=True)


def _validate_path(value: object) -> str:
    if not isinstance(value, str) or not value or len(value) > MAX_PATH_BYTES:
        _reject("path", "Paths must be nonempty bounded POSIX ASCII strings.")
    if not value.isascii():
        _reject("path", "Paths must use ASCII characters only.")
    components = value.split("/")
    for component in components:
        if (not _COMPONENT.fullmatch(component) or component in (".", "..")
                or component.endswith(".") or component.split(".", 1)[0].casefold() in _DEVICES):
            _reject("path", "A path contains an unsafe or reserved component.")
    return value


def _validate_policy(path: str) -> None:
    parts = path.casefold().split("/")
    if ".git" in parts:
        _reject("forbidden", "Git metadata cannot be an exported or staged path.")
    if any(part in _PRIVATE_COMPONENTS for part in parts):
        _reject("forbidden", "A private source directory is forbidden in public exports.")
    if parts[-1] in _PRIVATE_BASENAMES or parts[-1].endswith(_PRIVATE_SUFFIXES):
        _reject("forbidden", "A source or binary asset path is forbidden in public exports.")
    if any(parts[i:i + 2] == ["references", "source"] for i in range(len(parts) - 1)):
        _reject("forbidden", "The references/source subtree is forbidden in public exports.")


def _path_list(value: object, *, nonempty: bool) -> list[str]:
    if not isinstance(value, list) or len(value) > MAX_FILES or (nonempty and not value):
        _reject("metadata", "A path list has the wrong type or exceeds its permitted count.")
    paths = []
    folded = set()
    for item in value:
        path = _validate_path(item)
        _validate_policy(path)
        key = path.casefold()
        if key in folded:
            _reject("duplicate", "A path list contains duplicate or case-equivalent paths.")
        folded.add(key)
        paths.append(path)
    return sorted(paths)


def _read_snapshot(path: Path, limit: int, expected: tuple | None = None) -> tuple[bytes, tuple]:
    """Read a bounded ordinary file, checking its path and descriptor identity."""
    canonical = _checked_path(path)
    before = canonical.lstat()
    _regular(before)
    snap = _snapshot(before)
    if expected is not None and snap != expected:
        _reject("changed", "An input file changed since its earlier observation.")
    if before.st_size > limit:
        _reject("bytes", "An input file exceeds its byte limit.")
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
    descriptor = os.open(canonical, flags)
    try:
        opened = os.fstat(descriptor)
        _regular(opened)
        if _snapshot(opened) != snap:
            _reject("changed", "An input file changed while being opened.")
        chunks = []
        total = 0
        while True:
            chunk = os.read(descriptor, min(65536, limit + 1 - total))
            if not chunk:
                break
            total += len(chunk)
            if total > limit:
                _reject("bytes", "An input file exceeds its byte limit.")
            chunks.append(chunk)
        if total != before.st_size or _snapshot(os.fstat(descriptor)) != snap:
            _reject("changed", "An input file changed while being read.")
    finally:
        os.close(descriptor)
    if _checked_path(path) != canonical or _snapshot(canonical.lstat()) != snap:
        _reject("changed", "An input file or its path changed while being read.")
    return b"".join(chunks), snap


def _object_pairs(pairs: list) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            _reject("json", "Metadata contains duplicate JSON object keys.")
        result[key] = value
    return result


def _bad_constant(value: str) -> None:
    _reject("json", "Metadata contains a nonstandard JSON constant.")


def _load_json(data: bytes) -> object:
    try:
        return json.loads(data.decode("utf-8"), object_pairs_hook=_object_pairs,
                          parse_constant=_bad_constant)
    except (UnicodeError, ValueError, RecursionError):
        _reject("json", "Metadata is not valid bounded UTF-8 JSON.")


def _scan_tree(root: Path) -> tuple[dict[str, tuple], dict[str, tuple]]:
    """Capture all files and visited directories using bounded streaming scans.

    Root is depth zero; only directory edges increase the depth. The ignored
    root .git directory is type/identity checked but its contents are not read.
    """
    files: dict[str, tuple] = {}
    directories: dict[str, tuple] = {}
    identities = set()
    folded_paths = set()
    entry_count = 0
    total_bytes = 0

    def remember(info: os.stat_result) -> None:
        identity = _identity(info)
        if identity in identities:
            _reject("identity", "Duplicate physical identities occur in the export tree.")
        identities.add(identity)

    def walk(directory: Path, relative: str, depth: int) -> None:
        nonlocal entry_count, total_bytes
        if depth > MAX_DEPTH:
            _reject("depth", "The export tree exceeds its directory depth limit.")
        before = directory.lstat()
        if not stat.S_ISDIR(before.st_mode):
            _reject("directory", "An export directory changed type or is a symlink.")
        remember(before)
        snapshot = _snapshot(before)
        directories[relative] = snapshot
        retained = []
        with os.scandir(directory) as entries:
            for entry in entries:
                entry_count += 1
                if entry_count > MAX_ENTRIES:
                    _reject("entries", "The export tree exceeds its total directory-entry limit.")
                retained.append(entry.name)
        for name in sorted(retained):
            path = f"{relative}/{name}" if relative else name
            _validate_path(path)
            folded = path.casefold()
            if folded in folded_paths:
                _reject("case", "Case-equivalent paths occur in the export tree.")
            folded_paths.add(folded)
            child = directory / name
            info = child.lstat()
            if stat.S_ISLNK(info.st_mode):
                _reject("symlink", "Symlinks are forbidden in the export tree.")
            if not relative and name == ".git":
                if not stat.S_ISDIR(info.st_mode):
                    _reject("git_type", "Root .git must be an ordinary directory when present.")
                remember(info)
                directories[path] = _snapshot(info)
                continue
            _validate_policy(path)
            if stat.S_ISDIR(info.st_mode):
                walk(child, path, depth + 1)
            else:
                _regular(info)
                remember(info)
                if info.st_size > MAX_FILE_BYTES:
                    _reject("bytes", "An exported file exceeds its byte limit.")
                total_bytes += info.st_size
                if total_bytes > MAX_TOTAL_BYTES:
                    _reject("bytes", "The export tree exceeds its total file-byte limit.")
                files[path] = _snapshot(info)
                if len(files) > MAX_FILES:
                    _reject("files", "The export tree exceeds its regular-file count limit.")
        if _snapshot(directory.lstat()) != snapshot:
            _reject("changed", "An export directory changed during traversal.")

    walk(root, "", 0)
    return files, directories


def check_export(root: Path, allowlist_path: Path, staged_path: Path | None = None) -> dict:
    """Return a deterministic JSON-compatible report without changing any files."""
    report = {"schema_version": 1, "passed": False, "files": [], "checks": [],
              "limitations": list(_LIMITATIONS)}
    try:
        selected_root = Path(root)
        root = _checked_path(selected_root)
        if not stat.S_ISDIR(root.lstat().st_mode):
            _reject("root", "The export root must be an existing ordinary directory.")
        allowlist_path = Path(allowlist_path)
        allow_bytes, allow_snapshot = _read_snapshot(allowlist_path, MAX_JSON_BYTES)
        allow = _load_json(allow_bytes)
        if (not isinstance(allow, dict) or set(allow) != {"schema_version", "files"}
                or type(allow["schema_version"]) is not int or allow["schema_version"] != 1):
            _reject("metadata", "Allowlist must use exactly schema_version 1 and files.")
        allowed = _path_list(allow["files"], nonempty=True)
        staged_bytes = staged_snapshot = None
        if staged_path is not None:
            staged_path = Path(staged_path)
            staged_bytes, staged_snapshot = _read_snapshot(staged_path, MAX_JSON_BYTES)
            staged = _path_list(_load_json(staged_bytes), nonempty=False)
            if staged != allowed:
                _reject("staged", "Supplied staged paths do not exactly equal the allowlist.")
        initial_files, initial_directories = _scan_tree(root)
        if sorted(initial_files) != allowed:
            missing = len(set(allowed) - set(initial_files))
            extra = len(set(initial_files) - set(allowed))
            _reject("membership", f"Export paths differ from the allowlist: {missing} missing, {extra} extra.")
        records = []
        for path in allowed:
            data, _ = _read_snapshot(root / path, MAX_FILE_BYTES, initial_files[path])
            records.append({"path": path, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
        # Re-read every hashed file and metadata file before the final complete
        # membership capture, detecting both ordinary stat and observed byte changes.
        for record in records:
            path = record["path"]
            data, _ = _read_snapshot(root / path, MAX_FILE_BYTES, initial_files[path])
            if hashlib.sha256(data).hexdigest() != record["sha256"]:
                _reject("changed", "An exported file's bytes changed between observations.")
        current_allow, _ = _read_snapshot(allowlist_path, MAX_JSON_BYTES, allow_snapshot)
        if current_allow != allow_bytes:
            _reject("changed", "Allowlist bytes changed between observations.")
        if staged_path is not None:
            current_staged, _ = _read_snapshot(staged_path, MAX_JSON_BYTES, staged_snapshot)
            if current_staged != staged_bytes:
                _reject("changed", "Staged-list bytes changed between observations.")
        if _checked_path(selected_root) != root:
            _reject("changed", "The selected export root changed location.")
        final_files, final_directories = _scan_tree(root)
        if final_files != initial_files or final_directories != initial_directories:
            _reject("changed", "Export file membership or file/directory snapshots changed.")
        report["files"] = records
        report["passed"] = True
        report["checks"] = [{"code": "export", "passed": True,
                             "detail": "Exact allowlist, safe paths, bounded hashes and final tree recapture passed."}]
    except ExportError as error:
        report["checks"] = [{"code": error.code, "passed": False, "detail": error.detail}]
    except (OSError, ValueError, TypeError, RecursionError):
        report["checks"] = [{"code": "input", "passed": False,
                             "detail": "An input could not be read safely or has an invalid type."}]
    return report


def _diagnostic(text: str) -> None:
    if sys.stderr is None:
        return
    try:
        sys.stderr.write(text + "\n")
        sys.stderr.flush()
    except (OSError, ValueError):
        pass


def _write_text(text: str, destination) -> None:
    if destination is None:
        raise OSError("output stream unavailable")
    data = text.encode("utf-8")
    stream = getattr(destination, "buffer", None)
    if stream is not None:
        written = stream.write(data)
        if written != len(data):
            raise OSError("incomplete output")
        stream.flush()
    else:
        written = destination.write(text)
        if written != len(text):
            raise OSError("incomplete output")
        destination.flush()


def _write_report(report: dict) -> bool:
    text = json.dumps(report, ensure_ascii=True, sort_keys=True, separators=(",", ":")) + "\n"
    try:
        _write_text(text, sys.stdout)
        return True
    except (OSError, ValueError):
        _diagnostic("Could not write and flush the complete UTF-8 report.")
        return False


class _CheckedParser(argparse.ArgumentParser):
    def _print_message(self, message, file=None):
        if message:
            _write_text(message[:4096], file if file is not None else sys.stderr)


def main(argv=None) -> int:
    parser = _CheckedParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--allowlist", required=True, type=Path)
    parser.add_argument("--staged-list", type=Path)
    try:
        args = parser.parse_args(argv)
    except SystemExit as error:
        return int(error.code)
    except (OSError, ValueError):
        _diagnostic("Could not write command-line output.")
        return 1
    report = check_export(args.root, args.allowlist, args.staged_list)
    if not _write_report(report):
        return 1
    if not report["passed"]:
        _diagnostic(report["checks"][0]["detail"])
        return 1
    return 0


if __name__ == "__main__":
    status = main()
    if status == 1:
        # Do not retry a failed buffered write during interpreter shutdown:
        # CPython would otherwise replace the required exit 1 with exit 120.
        sys.stdout = None
        sys.stderr = None
    raise SystemExit(status)
