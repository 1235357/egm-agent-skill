#!/usr/bin/env python3
"""Bounded offline distribution builder. Outputs require an exclusively controlled parent.

Hashes bind bytes, not publisher identity. The caller independently authenticates the
explicit commit. No publication, credential handling, or package installation occurs.
"""
from __future__ import annotations

import argparse
import base64
import gzip
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import struct
import subprocess
import sys
import tarfile
import tempfile
import threading
import zipfile

MAX_FILES = 256
MAX_ENTRIES = 1024
MAX_DEPTH = 24
MAX_FILE = 4 * 1024 * 1024
MAX_TOTAL = 16 * 1024 * 1024
MAX_JSON = 1024 * 1024
MAX_ARCHIVE = 20 * 1024 * 1024
REPOSITORY = "1235357/egm-agent-skill"
HISTORICAL_COMMIT = "c186b5c941b9ed40d97d9b98f9b751ea31014526"
PINS = {
    "elephant-goldfish/scripts/egm_gate.py": "80a76da218ef09a27a436fbf93e775d2b43895f357ef46eaa78fc7f0d894be62",
    "elephant-goldfish/scripts/egm_runner.py": "a39388bdf55730cce5d4649281929099362adaad85302a54db71f7cf5aead0e4",
    "elephant-goldfish/references/source-catalog.json": "42f0a6c44dd8f1b83edacc20d778293cd602e13f367db71f80ecdfa148f35509",
}
SOURCE_FILES = ('.gitattributes', '.github/workflows/distribution.yml', '.gitignore', 'AGENTS.md', 'README.md', 'distribution/build.py', 'distribution/cli.mjs', 'distribution/config.json', 'distribution/layout.json', 'distribution/lib.mjs', 'distribution/materialize.mjs', 'distribution/tests/__init__.py', 'distribution/tests/test_distribution.py', 'docs/DISTRIBUTION.md', 'docs/INSTALLATION.md', 'elephant-goldfish/SKILL.md', 'elephant-goldfish/agents/openai.yaml', 'elephant-goldfish/references/agent-protocol.md', 'elephant-goldfish/references/evidence-contract.md', 'elephant-goldfish/references/optional-hook.md', 'elephant-goldfish/references/self-application.md', 'elephant-goldfish/references/source-catalog.json', 'elephant-goldfish/references/source-guide.md', 'elephant-goldfish/scripts/check_public_export.py', 'elephant-goldfish/scripts/egm_gate.py', 'elephant-goldfish/scripts/egm_runner.py', 'elephant-goldfish/templates/adoption.json', 'elephant-goldfish/templates/ledger.json', 'elephant-goldfish/templates/review.json', 'elephant-goldfish/templates/task.json', 'elephant-goldfish/tests/__init__.py', 'elephant-goldfish/tests/test_export.py', 'elephant-goldfish/tests/test_gate.py', 'elephant-goldfish/tests/test_public_package.py', 'elephant-goldfish/tests/test_runner.py', 'examples/minimal/README.md', 'examples/self-application/README.md', 'package.json', 'plugin.json', 'public-files.json', 'schemas/README.md')
SKILL_SOURCE_FILES = ('elephant-goldfish/SKILL.md', 'elephant-goldfish/agents/openai.yaml', 'elephant-goldfish/references/agent-protocol.md', 'elephant-goldfish/references/evidence-contract.md', 'elephant-goldfish/references/optional-hook.md', 'elephant-goldfish/references/self-application.md', 'elephant-goldfish/references/source-catalog.json', 'elephant-goldfish/references/source-guide.md', 'elephant-goldfish/scripts/check_public_export.py', 'elephant-goldfish/scripts/egm_gate.py', 'elephant-goldfish/scripts/egm_runner.py', 'elephant-goldfish/templates/adoption.json', 'elephant-goldfish/templates/ledger.json', 'elephant-goldfish/templates/review.json', 'elephant-goldfish/templates/task.json', 'elephant-goldfish/tests/__init__.py', 'elephant-goldfish/tests/test_export.py', 'elephant-goldfish/tests/test_gate.py', 'elephant-goldfish/tests/test_runner.py')
NPM_SOURCE_FILES = ('README.md', 'distribution/build.py', 'distribution/cli.mjs', 'distribution/config.json', 'distribution/layout.json', 'distribution/lib.mjs', 'distribution/materialize.mjs', 'docs/DISTRIBUTION.md', 'docs/INSTALLATION.md', 'elephant-goldfish/SKILL.md', 'elephant-goldfish/agents/openai.yaml', 'elephant-goldfish/references/agent-protocol.md', 'elephant-goldfish/references/evidence-contract.md', 'elephant-goldfish/references/optional-hook.md', 'elephant-goldfish/references/self-application.md', 'elephant-goldfish/references/source-catalog.json', 'elephant-goldfish/references/source-guide.md', 'elephant-goldfish/scripts/check_public_export.py', 'elephant-goldfish/scripts/egm_gate.py', 'elephant-goldfish/scripts/egm_runner.py', 'elephant-goldfish/templates/adoption.json', 'elephant-goldfish/templates/ledger.json', 'elephant-goldfish/templates/review.json', 'elephant-goldfish/templates/task.json', 'elephant-goldfish/tests/__init__.py', 'elephant-goldfish/tests/test_export.py', 'elephant-goldfish/tests/test_gate.py', 'elephant-goldfish/tests/test_public_package.py', 'elephant-goldfish/tests/test_runner.py', 'examples/self-application/README.md', 'package.json', 'plugin.json', 'public-files.json')

_HASH = re.compile(r"[0-9a-f]{64}\Z", re.ASCII)
_COMMIT = re.compile(r"[0-9a-f]{40}\Z", re.ASCII)
_SEMVER = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?\Z", re.ASCII)
_DEVICES = {"con", "prn", "aux", "nul"} | {f"{p}{n}" for p in ("com", "lpt") for n in range(1, 10)}


class BuildError(Exception):
    """Content-free bounded build refusal."""
    def __init__(self, detail, code="E_LAYOUT"):
        super().__init__(detail)
        self.code = code


def require(condition, detail, code="E_LAYOUT"):
    if not condition:
        raise BuildError(detail, code)


def require_linux():
    require(sys.platform == "linux", "Distribution operations support Linux only.", "E_PLATFORM")


def canonical(value, newline=True):
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                       allow_nan=False) + ("\n" if newline else "")).encode("utf-8")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def _pairs(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "Duplicate JSON key.")
        result[key] = value
    return result


def parse_json(data, limit=MAX_JSON, canonical_required=False):
    require(len(data) <= limit, "JSON exceeds bound.")
    def bad(_):
        raise BuildError("Noninteger JSON number.")
    try:
        value = json.loads(data.decode("utf-8"), object_pairs_hook=_pairs,
                           parse_float=bad, parse_constant=bad)
    except (ValueError, UnicodeError, RecursionError) as exc:
        raise BuildError("Invalid JSON.") from exc
    def walk(item, depth=0):
        require(depth <= MAX_DEPTH, "JSON depth exceeds bound.")
        if isinstance(item, dict):
            require(len(item) <= 256, "JSON object exceeds bound.")
            for key, child in item.items():
                require(len(key.encode("utf-8")) <= 4096, "JSON key exceeds bound.")
                walk(child, depth + 1)
        elif isinstance(item, list):
            require(len(item) <= MAX_FILES, "JSON array exceeds bound.")
            for child in item:
                walk(child, depth + 1)
        elif isinstance(item, str):
            # Materializer base64 is separately bounded by its decoded size.
            require(len(item.encode("utf-8")) <= limit, "JSON string exceeds bound.")
        else:
            require(item is None or type(item) in (bool, int), "Invalid JSON value.")
    walk(value)
    if canonical_required:
        require(data == canonical(value), "Noncanonical distribution JSON.")
    return value


def closed(value, keys):
    require(isinstance(value, dict) and set(value) == set(keys), "Unexpected object fields.")


def version(value):
    require(isinstance(value, str) and len(value) <= 128 and value.isascii(), "Invalid version.", "E_VERSION")
    match = _SEMVER.fullmatch(value)
    require(match is not None, "Invalid version.", "E_VERSION")
    if match.group(4):
        require(all(not (x.isdigit() and len(x) > 1 and x.startswith("0"))
                    for x in match.group(4).split(".")), "Invalid prerelease version.", "E_VERSION")
    return value


def validate_path(value):
    require(isinstance(value, str) and 0 < len(value) <= 1024 and value.isascii(), "Unsafe artifact path.", "E_PATH")
    parts = value.split("/")
    require(len(parts) <= MAX_DEPTH, "Artifact path exceeds depth.", "E_PATH")
    for part in parts:
        require(re.fullmatch(r"[A-Za-z0-9_.-]+", part, re.ASCII) is not None
                and part not in (".", "..") and not part.endswith(".")
                and part.split(".")[0].lower() not in _DEVICES,
                "Unsafe artifact component.", "E_PATH")
    return value


def path_list(paths):
    require(isinstance(paths, (list, tuple)) and 0 < len(paths) <= MAX_FILES, "Invalid path inventory.")
    for path in paths:
        validate_path(path)
    require(list(paths) == sorted(set(paths)), "Inventory must be unique and sorted.")
    require(len({x.casefold() for x in paths}) == len(paths), "Casefold collision.")
    files = set(paths)
    components = {}
    for path in paths:
        parts = path.split("/")
        for length in range(1, len(parts) + 1):
            prefix = "/".join(parts[:length])
            require(components.get(prefix.casefold(), prefix) == prefix, "Casefold directory collision.")
            components[prefix.casefold()] = prefix
            if length < len(parts):
                require(prefix not in files, "File/directory inventory collision.")
    return list(paths)


def reject_reparse(info):
    """Reject all reparse kinds, including directory-typed Windows junctions."""
    attributes = getattr(info, "st_file_attributes", None)
    tag = getattr(info, "st_reparse_tag", None)
    if os.name == "nt":
        require(type(attributes) is int, "Windows file attributes unavailable.", "E_PATH")
    require((attributes is None or not attributes & 0x400)
            and (tag is None or tag == 0), "Reparse-point filesystem entry forbidden.", "E_PATH")


def reject_sparse(info):
    """Reject observed underallocation, not every possible filesystem hole.

    The historical helper name is retained for callers. Preallocation can mask holes;
    stable logical-byte limits and exact hashes apply independently of this predicate.
    """
    reject_reparse(info)
    blocks = getattr(info, "st_blocks", None)
    require(type(blocks) is int and blocks >= 0,
            "Usable file allocation metadata unavailable.", "E_PATH")
    require(blocks * 512 >= info.st_size,
            "Observed file allocation is below logical size.", "E_PATH")


def snapshot(info):
    return (info.st_dev, info.st_ino, info.st_mode, info.st_nlink,
            info.st_size, info.st_mtime_ns, info.st_ctime_ns,
            getattr(info, "st_blocks", None), getattr(info, "st_file_attributes", None),
            getattr(info, "st_reparse_tag", None))


def identity(info):
    reject_reparse(info)
    require(info.st_ino != 0, "Filesystem identity unavailable.", "E_PATH")
    return info.st_dev, info.st_ino, stat.S_IFMT(info.st_mode)


def checked_directory(path):
    require_linux()
    path = Path(path)
    require(path.is_absolute(), "An absolute directory is required.", "E_PATH")
    require(".." not in path.parts, "Parent traversal is forbidden.", "E_PATH")
    for parent in reversed([path, *path.parents]):
        info = parent.lstat()
        require(stat.S_ISDIR(info.st_mode) and not stat.S_ISLNK(info.st_mode),
                "Directory ancestor is unsafe.", "E_PATH")
        identity(info)
    return path


def ancestor_identities(path):
    require_linux()
    checked_directory(path)
    return [(str(p), identity(p.lstat())) for p in [Path(path), *Path(path).parents]]


def read_file(path, limit=MAX_FILE):
    require_linux()
    path = Path(path)
    before = path.lstat()
    reject_sparse(before)
    require(stat.S_ISREG(before.st_mode) and before.st_nlink == 1 and before.st_ino != 0,
            "Only singly linked regular files are allowed.", "E_PATH")
    require(before.st_size <= limit, "File exceeds bound.")
    with path.open("rb") as handle:
        require(snapshot(os.fstat(handle.fileno())) == snapshot(before), "File identity changed.")
        data = handle.read(limit + 1)
        after_open = os.fstat(handle.fileno())
    require(len(data) <= limit and snapshot(after_open) == snapshot(before)
            and snapshot(path.lstat()) == snapshot(before), "File changed or exceeds bound.")
    return data, snapshot(before)


def inventory(files):
    path_list(sorted(files))
    require(len(files) <= MAX_FILES and sum(map(len, files.values())) <= MAX_TOTAL,
            "File inventory exceeds bound.")
    require(all(len(x) <= MAX_FILE for x in files.values()), "File exceeds bound.")
    return [{"path": p, "bytes": len(files[p]), "sha256": sha(files[p])} for p in sorted(files)]


def expected_source_directories(files):
    """Artifact membership is POSIX even when the host filesystem is Windows."""
    path_list(list(files))
    return {""} | {str(parent) for name in files for parent in PurePosixPath(name).parents
                   if str(parent) != "."}


def capture_source(root):
    require_linux()
    root = checked_directory(root)
    files, dirs, physical, folded = {}, {}, set(), set()
    entries = 0
    def walk(directory, relative="", depth=0):
        nonlocal entries
        require(depth <= MAX_DEPTH, "Source depth exceeds bound.")
        info = directory.lstat()
        ident = identity(info)
        require(ident not in physical, "Duplicate filesystem identity.")
        physical.add(ident)
        dirs[relative] = snapshot(info)
        children = []
        with os.scandir(directory) as iterator:
            for entry in iterator:
                entries += 1
                require(entries <= MAX_ENTRIES, "Source traversal exceeds bound.")
                children.append(entry)
        for entry in sorted(children, key=lambda e: e.name):
            rel = f"{relative}/{entry.name}" if relative else entry.name
            validate_path(rel)
            require(rel.casefold() not in folded, "Casefold source collision.")
            folded.add(rel.casefold())
            child = Path(entry.path)
            st = child.lstat()
            if not relative and entry.name == ".git":
                require(stat.S_ISDIR(st.st_mode), "Root Git metadata must be a real directory.")
                identity(st)
                continue
            require(entry.name != ".git", "Nested Git metadata forbidden.")
            if stat.S_ISDIR(st.st_mode):
                walk(child, rel, depth + 1)
            else:
                require(rel in SOURCE_FILES, "Unexpected source file.")
                ident = identity(st)
                require(ident not in physical, "Duplicate physical file.")
                physical.add(ident)
                files[rel] = read_file(child)
    walk(root)
    require(sorted(files) == list(SOURCE_FILES), "Source inventory is incomplete or unexpected.")
    expected_dirs = expected_source_directories(SOURCE_FILES)
    require(set(dirs) == expected_dirs, "Unexpected source directory.")
    data = {p: pair[0] for p, pair in files.items()}
    inventory(data)
    return data, ({p: pair[1] for p, pair in files.items()}, dirs)


def metadata(files):
    config = parse_json(files["distribution/config.json"], canonical_required=True)
    closed(config, ("schema_version", "repository", "version", "skill_name", "package_name",
                    "plugin_name", "runtime_pins", "historical_snapshot_commit"))
    require(type(config["schema_version"]) is int and config["schema_version"] == 1
            and config["repository"] == REPOSITORY and config["skill_name"] == "elephant-goldfish"
            and config["package_name"] == config["plugin_name"] == "egm-agent-skill"
            and config["runtime_pins"] == PINS and config["historical_snapshot_commit"] == HISTORICAL_COMMIT,
            "Invalid distribution configuration.")
    ver = version(config["version"])
    layout = parse_json(files["distribution/layout.json"], canonical_required=True)
    closed(layout, ("source_files", "npm_source_files", "skill_source_files"))
    for key, expected in (("source_files", SOURCE_FILES), ("npm_source_files", NPM_SOURCE_FILES),
                          ("skill_source_files", SKILL_SOURCE_FILES)):
        require(path_list(layout[key]) == list(expected), "Reviewed layout differs.")
    public = parse_json(files["public-files.json"])
    closed(public, ("schema_version", "files"))
    require(type(public["schema_version"]) is int and public["schema_version"] == 1
            and path_list(public["files"]) == list(SOURCE_FILES), "Public inventory differs.")
    plugin = parse_json(files["plugin.json"], canonical_required=True)
    closed(plugin, ("$schema", "name", "version", "description", "repository"))
    require(plugin["$schema"] == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
            and plugin["name"] == "egm-agent-skill" and plugin["version"] == ver
            and plugin["repository"] == f"https://github.com/{REPOSITORY}"
            and isinstance(plugin["description"], str) and 0 < len(plugin["description"].strip()) <= 4096,
            "Invalid closed plugin metadata.")
    package = parse_json(files["package.json"], canonical_required=True)
    closed(package, ("name", "version", "description", "type", "license", "private", "repository", "engines", "bin", "files"))
    require(package["name"] == "egm-agent-skill" and package["version"] == ver
            and package["description"] == plugin["description"] and package["type"] == "module"
            and package["license"] == "UNLICENSED" and package["private"] is False
            and package["repository"] == {"type": "git", "url": f"https://github.com/{REPOSITORY}.git"}
            and package["engines"] == {"node": ">=24"}
            and package["bin"] == {"egm-skill": "distribution/cli.mjs"}
            and package["files"] == sorted([p for p in NPM_SOURCE_FILES if p != "package.json"] + ["distribution/provenance.json"]),
            "Invalid dependency-free npm metadata.")
    for path, digest in PINS.items():
        require(sha(files[path]) == digest, "Runtime/catalog pin mismatch.", "E_PROVENANCE")
    return config, layout


def clean_env():
    keep = ("PATH", "SystemRoot", "SYSTEMROOT", "WINDIR", "COMSPEC", "PATHEXT", "TMP", "TEMP")
    result = {key: os.environ[key] for key in keep if key in os.environ}
    result.update({"PYTHONDONTWRITEBYTECODE": "1", "NO_COLOR": "1", "LC_ALL": "C.UTF-8"})
    return result


def bounded_run(argv, cwd, env=None, stdout_limit=MAX_JSON, stderr_limit=MAX_JSON):
    """Drain bounded pipes concurrently, terminating on cap or 30 second timeout."""
    require_linux()
    process = subprocess.Popen([str(x) for x in argv], cwd=str(cwd), env=env or clean_env(),
                               stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                               stderr=subprocess.PIPE, shell=False)
    results = [bytearray(), bytearray()]
    overflow = threading.Event()
    def drain(pipe, target, limit):
        try:
            while True:
                block = pipe.read(65536)
                if not block:
                    break
                if len(target) + len(block) > limit:
                    overflow.set()
                    process.kill()
                    break
                target.extend(block)
        finally:
            pipe.close()
    threads = [threading.Thread(target=drain, args=(pipe, target, limit), daemon=True)
               for pipe, target, limit in zip((process.stdout, process.stderr), results,
                                               (stdout_limit, stderr_limit))]
    for thread in threads:
        thread.start()
    try:
        process.wait(timeout=30)
    except subprocess.TimeoutExpired as exc:
        process.kill()
        process.wait(timeout=5)
        raise BuildError("Build subprocess timed out.", "E_IO") from exc
    finally:
        for thread in threads:
            thread.join(timeout=5)
    require(not overflow.is_set(), "Build subprocess exceeded output bound.", "E_IO")
    require(process.returncode == 0, "Build subprocess failed.", "E_IO")
    return bytes(results[0])


def toolchain():
    require_linux()
    node_found = shutil.which("node")
    require(node_found is not None, "Node is required.", "E_IO")
    node = Path(node_found).resolve(strict=True)
    require(stat.S_ISREG(node.stat().st_mode), "Invalid Node executable.", "E_IO")
    npm_found = shutil.which("npm")
    require(npm_found is not None, "npm is required.", "E_IO")
    npm = Path(npm_found).resolve(strict=True)
    expected = node.parent.parent / "lib/node_modules/npm/bin/npm-cli.js"
    require(npm == expected, "Unknown npm toolchain layout.", "E_IO")
    require(npm.name == "npm-cli.js" and npm.parent.name == "bin" and npm.parent.parent.name == "npm",
            "Unknown npm CLI path.", "E_IO")
    cli, _ = read_file(npm)
    require(cli.startswith(b"#!/usr/bin/env node") and b"../lib/cli.js" in cli,
            "Unexpected npm JavaScript entrypoint.", "E_IO")
    node_version = bounded_run([node, "--version"], node.parent).decode("ascii").strip()
    require(re.fullmatch(r"v[0-9]+\.[0-9]+\.[0-9]+", node_version) is not None
            and int(node_version[1:].split(".")[0]) >= 24, "Node 24 or newer required.", "E_IO")
    return node, npm


def _check_expected(files, expected):
    records = inventory(files)
    if expected is not None:
        require(records == inventory(expected), "Archive inventory or hashes differ.")
    return records


def validate_zip(path, expected=None):
    require_linux()
    data, _ = read_file(path, MAX_ARCHIVE)
    # Bound central-directory parsing before ZipFile allocates its member objects.
    require(len(data) >= 22 and data[-22:-18] == b"PK\x05\x06", "Invalid ZIP ending.")
    disk, central_disk, disk_count, count, size, offset, comment = struct.unpack("<4H2IH", data[-18:])
    require(disk == central_disk == comment == 0 and disk_count == count
            and 0 < count <= MAX_FILES and offset + size == len(data) - 22,
            "ZIP central-directory bounds differ.")
    cursor = offset
    central_names = []
    for _ in range(count):
        require(cursor + 46 <= len(data) - 22 and data[cursor:cursor + 4] == b"PK\x01\x02",
                "Invalid ZIP central directory.")
        name_size, extra_size, comment_size = struct.unpack("<3H", data[cursor + 28:cursor + 34])
        end = cursor + 46 + name_size + extra_size + comment_size
        require(end <= len(data) - 22 and name_size <= 1024 and extra_size == comment_size == 0,
                "ZIP member metadata exceeds bounds.")
        try:
            central_names.append(validate_path(data[cursor + 46:cursor + 46 + name_size].decode("ascii")))
        except UnicodeError as exc:
            raise BuildError("Non-ASCII ZIP member path.") from exc
        cursor = end
    require(cursor == offset + size, "ZIP central entry count differs.")
    path_list(central_names)
    cursor = 0
    local_names = []
    for _ in range(count):
        require(cursor + 30 <= offset and data[cursor:cursor + 4] == b"PK\x03\x04",
                "Invalid or unindexed ZIP local data.")
        flags, compression = struct.unpack("<2H", data[cursor + 6:cursor + 10])
        compressed_size, plain_size = struct.unpack("<2I", data[cursor + 18:cursor + 26])
        name_size, extra_size = struct.unpack("<2H", data[cursor + 26:cursor + 30])
        require(flags == compression == extra_size == 0 and compressed_size == plain_size
                and plain_size <= MAX_FILE and name_size <= 1024
                and cursor + 30 + name_size + plain_size <= offset,
                "Unsafe ZIP local metadata.")
        try:
            local_names.append(validate_path(data[cursor + 30:cursor + 30 + name_size].decode("ascii")))
        except UnicodeError as exc:
            raise BuildError("Non-ASCII ZIP local path.") from exc
        cursor += 30 + name_size + plain_size
    require(cursor == offset and local_names == central_names, "ZIP local/central layout differs.")
    files, folded = {}, set()
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        require(len(archive.infolist()) <= MAX_FILES and archive.comment == b"", "Invalid ZIP bounds/comment.")
        for member in archive.infolist():
            name = validate_path(member.filename)
            require(name not in files and name.casefold() not in folded, "Duplicate ZIP member.")
            folded.add(name.casefold())
            require(name == "plugin.json" or name.startswith("elephant-goldfish/")
                    or name.startswith("skills/elephant-goldfish/"), "Unexpected ZIP prefix.")
            require(not member.is_dir() and stat.S_ISREG(member.external_attr >> 16)
                    and (member.external_attr >> 16) & 0o777 == 0o644
                    and member.create_system == 3
                    and member.compress_type == zipfile.ZIP_STORED and not member.flag_bits & 1
                    and member.extra == b"" and member.comment == b""
                    and member.date_time == (1980, 1, 1, 0, 0, 0)
                    and member.file_size <= MAX_FILE,
                    "Unsafe ZIP member type or metadata.")
            require(sum(map(len, files.values())) + member.file_size <= MAX_TOTAL, "ZIP payload exceeds bound.")
            with archive.open(member) as handle:
                content = handle.read(MAX_FILE + 1)
            require(len(content) == member.file_size, "ZIP member size mismatch.")
            files[name] = content
    prefixes = {"plugin" if p == "plugin.json" or p.startswith("skills/") else "skill" for p in files}
    require(len(prefixes) == 1 and files, "Mixed or empty ZIP layout.")
    if "plugin" in prefixes:
        require("plugin.json" in files, "Missing plugin manifest.")
    return _check_expected(files, expected)


def validate_tar(path, expected=None):
    require_linux()
    compressed, _ = read_file(path, MAX_ARCHIVE)
    with gzip.GzipFile(fileobj=io.BytesIO(compressed)) as handle:
        raw = handle.read(MAX_TOTAL + MAX_FILES * 1024 + 10240 + 1)
    require(len(raw) <= MAX_TOTAL + MAX_FILES * 1024 + 10240, "Tar expansion exceeds bound.")
    # Inspect raw headers before tarfile can hide PAX/GNU extensions.
    offset, count, total = 0, 0, 0
    while offset + 512 <= len(raw) and raw[offset:offset + 512] != bytes(512):
        header = raw[offset:offset + 512]
        require(header[156:157] in (b"0", b"\0"), "Tar extension/link/special entry forbidden.")
        require(header[257:263] in (b"ustar\0", b"ustar "), "Unknown tar format.")
        size_field = header[124:136].rstrip(b"\0 ").lstrip(b" ")
        require(re.fullmatch(b"[0-7]+", size_field) is not None, "Invalid tar size.")
        size = int(size_field, 8)
        count += 1
        total += size
        require(count <= MAX_FILES and size <= MAX_FILE and total <= MAX_TOTAL, "Tar bounds exceeded.")
        offset += 512 + ((size + 511) // 512) * 512
        require(offset <= len(raw), "Truncated tar body.")
    require(len(raw) - offset >= 1024 and not any(raw[offset:]), "Invalid tar ending.")
    files, folded = {}, set()
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r:") as archive:
        for member in archive:
            name = validate_path(member.name)
            require(name.startswith("package/") and len(name) > 8, "Unexpected npm archive prefix.")
            require(member.isfile() and not member.issparse() and not member.pax_headers
                    and member.linkname == "" and member.size <= MAX_FILE,
                    "Unsafe npm tar entry.")
            require(name not in files and name.casefold() not in folded, "Duplicate npm tar member.")
            folded.add(name.casefold())
            handle = archive.extractfile(member)
            require(handle is not None, "Unreadable npm tar entry.")
            content = handle.read(MAX_FILE + 1)
            require(len(content) == member.size, "Tar size mismatch.")
            files[name] = content
    require(len(files) == count, "Tar parser/header disagreement.")
    return _check_expected(files, expected)


def write_zip(path, files):
    require_linux()
    inventory(files)
    with zipfile.ZipFile(path, "x", compression=zipfile.ZIP_STORED) as archive:
        for name in sorted(files):
            entry = zipfile.ZipInfo(validate_path(name), date_time=(1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = (stat.S_IFREG | 0o644) << 16
            entry.compress_type = zipfile.ZIP_STORED
            archive.writestr(entry, files[name])
    return validate_zip(path, files)


def write_tree(root, files):
    require_linux()
    for name in sorted(files):
        path = root / validate_path(name)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as handle:
            handle.write(files[name])
        path.chmod(0o644)


def materialize(root, provenance, stage, node, layout):
    require_linux()
    provenance_path = stage / "provenance.json"
    provenance_path.write_bytes(canonical(provenance))
    raw = bounded_run([node, root / "distribution/materialize.mjs", "--root", root,
                       "--provenance", provenance_path], root, stdout_limit=24 * 1024 * 1024,
                      stderr_limit=64 * 1024)
    envelope = parse_json(raw, limit=24 * 1024 * 1024, canonical_required=True)
    closed(envelope, ("schema_version", "files"))
    require(type(envelope["schema_version"]) is int and envelope["schema_version"] == 1
            and isinstance(envelope["files"], list), "Invalid materializer result.")
    files = {}
    for item in envelope["files"]:
        closed(item, ("path", "bytes", "sha256", "data_base64"))
        name = validate_path(item["path"])
        require(name not in files and isinstance(item["data_base64"], str), "Duplicate materializer path.")
        try:
            content = base64.b64decode(item["data_base64"], validate=True)
        except (ValueError, TypeError) as exc:
            raise BuildError("Invalid materializer base64.") from exc
        require(base64.b64encode(content).decode("ascii") == item["data_base64"]
                and type(item["bytes"]) is int and item["bytes"] == len(content)
                and item["sha256"] == sha(content), "Materializer hash/size differs.")
        files[name] = content
    expected = sorted([p.removeprefix("elephant-goldfish/") for p in layout["skill_source_files"]]
                      + ["references/verification-record.md", "distribution.json"])
    require(list(files) == expected, "Materializer output inventory differs.")
    inventory(files)
    manifest = parse_json(files["distribution.json"], canonical_required=True)
    closed(manifest, ("schema_version", "repository", "version", "source_commit", "provenance_kind", "source_digest", "files"))
    require(type(manifest["schema_version"]) is int and manifest["schema_version"] == 1
            and all(manifest[k] == provenance[k] for k in ("repository", "version", "source_commit", "source_digest"))
            and manifest["provenance_kind"] == "release"
            and manifest["files"] == inventory({p: d for p, d in files.items() if p != "distribution.json"}),
            "Generated skill manifest differs.")
    for name, digest in PINS.items():
        require(sha(files[name.removeprefix("elephant-goldfish/")]) == digest, "Materialized pin differs.")
    return files


def validate_records(records):
    require(isinstance(records, list), "Invalid manifest records.")
    path_list([x.get("path") if isinstance(x, dict) else None for x in records])
    total = 0
    for record in records:
        closed(record, ("path", "bytes", "sha256"))
        require(type(record["bytes"]) is int and 0 <= record["bytes"] <= MAX_FILE
                and isinstance(record["sha256"], str) and _HASH.fullmatch(record["sha256"]) is not None,
                "Invalid manifest file record.")
        total += record["bytes"]
    require(total <= MAX_TOTAL, "Manifest inventory exceeds bound.")


def validate_release(directory):
    require_linux()
    directory = checked_directory(directory)
    raw, _ = read_file(directory / "release-manifest.json", MAX_JSON)
    manifest = parse_json(raw, canonical_required=True)
    closed(manifest, ("schema_version", "repository", "version", "tag", "source_commit", "source_digest",
                      "source_files", "runtime_pins", "skill_manifest_sha256", "artifacts"))
    ver = version(manifest["version"])
    require(type(manifest["schema_version"]) is int and manifest["schema_version"] == 1
            and manifest["repository"] == REPOSITORY and manifest["tag"] == "v" + ver
            and isinstance(manifest["source_commit"], str) and _COMMIT.fullmatch(manifest["source_commit"])
            and manifest["runtime_pins"] == PINS, "Invalid release identity.")
    validate_records(manifest["source_files"])
    require([x["path"] for x in manifest["source_files"]] == list(SOURCE_FILES)
            and manifest["source_digest"] == sha(canonical(manifest["source_files"], newline=False))
            and isinstance(manifest["skill_manifest_sha256"], str)
            and _HASH.fullmatch(manifest["skill_manifest_sha256"]), "Invalid release source digest.")
    kinds = {f"elephant-goldfish-{ver}.skill.zip": "skill-zip",
             f"egm-agent-skill-{ver}.plugin.zip": "plugin-zip",
             f"egm-agent-skill-{ver}.tgz": "npm-tgz"}
    require(isinstance(manifest["artifacts"], list)
            and [x.get("name") for x in manifest["artifacts"] if isinstance(x, dict)] == sorted(kinds),
            "Incomplete release artifacts.")
    sums = {}
    payloads = {}
    for artifact in manifest["artifacts"]:
        closed(artifact, ("name", "format", "bytes", "sha256", "files"))
        name = artifact["name"]
        data, _ = read_file(directory / name, MAX_ARCHIVE)
        require(artifact["format"] == kinds[name] and type(artifact["bytes"]) is int
                and artifact["bytes"] == len(data) and artifact["sha256"] == sha(data), "Artifact hash/format differs.")
        actual = validate_tar(directory / name) if kinds[name] == "npm-tgz" else validate_zip(directory / name)
        validate_records(artifact["files"])
        require(actual == artifact["files"], "Extracted artifact manifest differs.")
        sums[name] = sha(data)
        payloads[kinds[name]] = actual
    skill = payloads["skill-zip"]
    plugin = payloads["plugin-zip"]
    npm = payloads["npm-tgz"]
    expected_skill = sorted(["elephant-goldfish/" + p.removeprefix("elephant-goldfish/") for p in SKILL_SOURCE_FILES]
                            + ["elephant-goldfish/distribution.json", "elephant-goldfish/references/verification-record.md"])
    require([x["path"] for x in skill] == expected_skill, "Release skill inventory differs.")
    require([x["path"] for x in plugin] == sorted(["plugin.json"] + ["skills/" + p for p in expected_skill])
            and [x["path"] for x in npm] == sorted(["package/" + p for p in NPM_SOURCE_FILES]
                                                       + ["package/distribution/provenance.json"]), "Release layout differs.")
    plugin_map = {x["path"]: x for x in plugin}
    for item in skill:
        partner = plugin_map["skills/" + item["path"]]
        require((item["bytes"], item["sha256"]) == (partner["bytes"], partner["sha256"]), "Plugin/skill bytes differ.")
    skill_map = {x["path"]: x for x in skill}
    require(skill_map["elephant-goldfish/distribution.json"]["sha256"] == manifest["skill_manifest_sha256"],
            "Skill manifest hash differs.")
    source_map = {x["path"]: x for x in manifest["source_files"]}
    for path, digest in PINS.items():
        require(source_map[path]["sha256"] == digest and skill_map[path]["sha256"] == digest,
                "Release runtime pin differs.")
    for item in npm:
        path = item["path"].removeprefix("package/")
        if path != "distribution/provenance.json":
            require((item["bytes"], item["sha256"]) == (source_map[path]["bytes"], source_map[path]["sha256"]),
                    "npm canonical source bytes differ.")
    require((plugin_map["plugin.json"]["bytes"], plugin_map["plugin.json"]["sha256"])
            == (source_map["plugin.json"]["bytes"], source_map["plugin.json"]["sha256"]),
            "Plugin canonical metadata bytes differ.")
    # Re-read already type/bounds-validated members without extracting onto disk.
    with zipfile.ZipFile(directory / f"elephant-goldfish-{ver}.skill.zip") as archive:
        skill_manifest = parse_json(archive.read("elephant-goldfish/distribution.json"), canonical_required=True)
    closed(skill_manifest, ("schema_version", "repository", "version", "source_commit", "provenance_kind", "source_digest", "files"))
    require(type(skill_manifest["schema_version"]) is int and skill_manifest["schema_version"] == 1
            and all(skill_manifest[k] == manifest[k] for k in ("repository", "version", "source_commit", "source_digest"))
            and skill_manifest["provenance_kind"] == "release", "Invalid embedded skill provenance.")
    expected_payload = [{**x, "path": x["path"].removeprefix("elephant-goldfish/")}
                        for x in skill if x["path"] != "elephant-goldfish/distribution.json"]
    require(skill_manifest["files"] == expected_payload, "Embedded skill file manifest differs.")
    with tarfile.open(directory / f"egm-agent-skill-{ver}.tgz", "r:gz") as archive:
        handle = archive.extractfile("package/distribution/provenance.json")
        require(handle is not None, "Missing npm provenance.")
        npm_provenance = parse_json(handle.read(MAX_JSON + 1), canonical_required=True)
    closed(npm_provenance, ("schema_version", "repository", "version", "source_commit", "npm_source_files", "source_files", "source_digest"))
    require(type(npm_provenance["schema_version"]) is int and npm_provenance["schema_version"] == 1
            and all(npm_provenance[k] == manifest[k] for k in ("repository", "version", "source_commit", "source_digest", "source_files"))
            and npm_provenance["npm_source_files"] == [source_map[p] for p in NPM_SOURCE_FILES],
            "Invalid embedded npm provenance.")
    sums["release-manifest.json"] = sha(raw)
    sum_bytes, _ = read_file(directory / "SHA256SUMS", MAX_JSON)
    require(sum_bytes == "".join(f"{sums[p]}  {p}\n" for p in sorted(sums)).encode("ascii"), "Checksum list differs.")
    output_names = []
    with os.scandir(directory) as iterator:
        for entry in iterator:
            output_names.append(entry.name)
            require(len(output_names) <= 5, "Unexpected release output.")
    require(sorted(output_names) == sorted([*kinds, "release-manifest.json", "SHA256SUMS"]),
            "Unexpected release output.")
    return manifest


def build(root, out, source_commit):
    require_linux()
    require(isinstance(source_commit, str) and _COMMIT.fullmatch(source_commit), "Expected explicit HEX40 commit.", "E_PROVENANCE")
    root = checked_directory(Path(root))
    out = Path(out)
    require(out.is_absolute() and ".." not in out.parts, "Absolute new output directory required.", "E_PATH")
    require(root != out and root not in out.parents and out not in root.parents,
            "Output cannot overlap input.", "E_PATH")
    checked_directory(out.parent)
    parent_identity = ancestor_identities(out.parent)
    require(not os.path.lexists(out), "Output must not exist.", "E_PATH")
    files, source_snapshot = capture_source(root)
    config, layout = metadata(files)
    source_records = inventory(files)
    provenance = {"schema_version": 1, "repository": REPOSITORY, "version": config["version"],
                  "source_commit": source_commit, "source_files": source_records,
                  "npm_source_files": inventory({p: files[p] for p in NPM_SOURCE_FILES}),
                  "source_digest": sha(canonical(source_records, newline=False))}
    node, npm = toolchain()
    stage = Path(tempfile.mkdtemp(prefix=".egm-build-", dir=out.parent))
    try:
        stage.chmod(0o700)
        result = stage / "result"
        result.mkdir()
        result_identity = identity(result.lstat())
        skill = materialize(root, provenance, stage, node, layout)
        ver = config["version"]
        skill_name = f"elephant-goldfish-{ver}.skill.zip"
        plugin_name = f"egm-agent-skill-{ver}.plugin.zip"
        tgz_name = f"egm-agent-skill-{ver}.tgz"
        skill_files = {"elephant-goldfish/" + p: d for p, d in skill.items()}
        plugin_files = {"skills/elephant-goldfish/" + p: d for p, d in skill.items()}
        plugin_files["plugin.json"] = files["plugin.json"]
        records = {skill_name: ("skill-zip", write_zip(result / skill_name, skill_files)),
                   plugin_name: ("plugin-zip", write_zip(result / plugin_name, plugin_files))}
        package_root = stage / "package"
        package_root.mkdir()
        npm_files = {p: files[p] for p in NPM_SOURCE_FILES}
        npm_files["distribution/provenance.json"] = canonical(provenance)
        write_tree(package_root, npm_files)
        npm_env = clean_env()
        for name in ("home", "cache"):
            (stage / name).mkdir()
        for name in ("user.npmrc", "global.npmrc"):
            (stage / name).write_bytes(b"")
        npm_env.update({"HOME": str(stage / "home"), "USERPROFILE": str(stage / "home"),
                        "npm_config_userconfig": str(stage / "user.npmrc"),
                        "npm_config_globalconfig": str(stage / "global.npmrc"),
                        "npm_config_cache": str(stage / "cache"), "npm_config_offline": "true",
                        "npm_config_audit": "false", "npm_config_fund": "false",
                        "npm_config_update_notifier": "false", "npm_config_ignore_scripts": "true"})
        dry = parse_json(bounded_run([node, npm, "pack", "--dry-run", "--json", "--ignore-scripts"], package_root, npm_env))
        require(isinstance(dry, list) and len(dry) == 1 and isinstance(dry[0], dict)
                and isinstance(dry[0].get("files"), list), "Invalid npm dry-run result.")
        dry_files = dry[0]["files"]
        require(sorted(x.get("path") for x in dry_files) == sorted(npm_files)
                and len(dry_files) == len(npm_files), "npm dry-run inventory differs.")
        for item in dry_files:
            require(type(item.get("size")) is int and item["size"] == len(npm_files[item["path"]]), "npm dry-run size differs.")
        packed = parse_json(bounded_run([node, npm, "pack", "--json", "--ignore-scripts", "--pack-destination", result], package_root, npm_env))
        require(isinstance(packed, list) and len(packed) == 1 and packed[0].get("filename") == tgz_name,
                "Unexpected npm pack result.")
        records[tgz_name] = ("npm-tgz", validate_tar(result / tgz_name, {"package/" + p: d for p, d in npm_files.items()}))
        artifacts = []
        for name in sorted(records):
            data, _ = read_file(result / name, MAX_ARCHIVE)
            artifacts.append({"name": name, "format": records[name][0], "bytes": len(data),
                              "sha256": sha(data), "files": records[name][1]})
        manifest = {"schema_version": 1, "repository": REPOSITORY, "version": ver, "tag": "v" + ver,
                    "source_commit": source_commit, "source_digest": provenance["source_digest"],
                    "source_files": source_records, "runtime_pins": PINS,
                    "skill_manifest_sha256": sha(skill["distribution.json"]), "artifacts": artifacts}
        manifest_bytes = canonical(manifest)
        (result / "release-manifest.json").write_bytes(manifest_bytes)
        sums = {x["name"]: x["sha256"] for x in artifacts}
        sums["release-manifest.json"] = sha(manifest_bytes)
        (result / "SHA256SUMS").write_text("".join(f"{sums[p]}  {p}\n" for p in sorted(sums)), encoding="ascii", newline="")
        validate_release(result)
        final_files, final_snapshot = capture_source(root)
        require(files == final_files and source_snapshot == final_snapshot, "Source changed during build.")
        require(parent_identity == ancestor_identities(out.parent), "Output parent identity changed.", "E_PATH")
        # Cooperative no-overwrite: caller excludes nonparticipating writers. Ordinary
        # rename remains replace-capable between this observation and the system call.
        require(identity(result.lstat()) == result_identity and not os.path.lexists(out),
                "Unexpected output destination appeared.", "E_PATH")
        os.rename(result, out)
        return {"ok": True, "version": ver, "source_commit": source_commit,
                "output": str(out), "artifacts": sorted(records)}
    finally:
        shutil.rmtree(stage)


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise BuildError("Use --root ABS_SOURCE --out ABS_NEW_DIR --source-commit HEX40 exactly once.", "E_USAGE")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    try:
        parser = Parser(description=__doc__, allow_abbrev=False)
        parser.add_argument("--root", required=True)
        parser.add_argument("--out", required=True)
        parser.add_argument("--source-commit", required=True)
        require(all(argv.count(flag) == 1 for flag in ("--root", "--out", "--source-commit"))
                and len(argv) == 6, "Expected exactly three explicit builder flags.", "E_USAGE")
        args = parser.parse_args(argv)
        result = build(args.root, args.out, args.source_commit)
        sys.stdout.buffer.write(canonical(result))
        sys.stdout.buffer.flush()
        return 0
    except (BuildError, OSError, ValueError, TypeError, zipfile.BadZipFile, tarfile.TarError, EOFError) as exc:
        code = exc.code if isinstance(exc, BuildError) else "E_IO"
        detail = str(exc) if isinstance(exc, BuildError) else "A bounded build operation failed."
        try:
            sys.stderr.buffer.write(canonical({"ok": False, "code": code, "detail": detail[:2048]}))
            sys.stderr.buffer.flush()
        except OSError:
            pass
        return 2 if code == "E_USAGE" else 1


if __name__ == "__main__":
    raise SystemExit(main())
