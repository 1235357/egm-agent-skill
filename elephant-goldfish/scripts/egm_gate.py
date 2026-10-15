"""Bounded local EGM evidence validation. Mutable records are not authorization,
signatures, semantic proof, or a sandbox. Gates never execute task code."""
from __future__ import annotations
import argparse
import contextlib
import contextvars
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import sys
import tempfile
import types

VERSION = "1.0.0"
MAX_JSON_BYTES = 1048576
MAX_FILE_BYTES = 4194304
MAX_TOTAL_BYTES = 16777216
MAX_MANIFEST_FILES = 128
MAX_STRING_BYTES = 4096
MAX_DEPTH = 24
MAX_TESTS = 4096
CATALOG_SHA256 = "7764a9d18aa9d3be808d0516397b2883320855da34ab6f4ad10c935ad5d9a674"
SOURCE_CATALOG_SHA256 = CATALOG_SHA256
BASE_INPUTS = ("task.json", "adoption.json", "concepts.md", "design.md")
RESERVED = frozenset(BASE_INPUTS + ("design-manifest.json", "implementation-manifest.json",
 "design-ledger.json", "code-ledger.json", "reviews/comprehension.json", "reviews/criticism.json",
 "reviews/readiness.json", "reviews/code.json", "runs/.lock", "runs/local/receipt.json",
 "runs/local/child-result.json", "runs/local/result.json", "runs/local/stdout.log", "runs/local/stderr.log"))
LIMITATIONS = [
 "Adoption, reviews, authority and semantic test mappings are operator_attested, not authenticated.",
 "tool_observed assumes trusted components/interpreter and honest capture; mutable local records can be forged.",
 "Explicit manifests cannot prove dependency completeness or semantic test sufficiency. This is not a sandbox or host enforcement.",
 "Portable race checks are best effort; the environment fingerprint does not cover every system dependency."]
ID_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}\Z")
HASH_RE = re.compile(r"[0-9a-f]{64}\Z")
TEST_RE = re.compile(r"[A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)+\Z")
COMPONENT_RE = re.compile(r"[A-Za-z0-9_.-]+\Z")
DEVICE_RE = re.compile(r"(?:CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])\Z", re.I)

class GateError(Exception):
    def __init__(self, code, message):
        self.code, self.message = str(code)[:128], str(message)[:2000]
        super().__init__(self.message)

def require(value, message, code="invalid_evidence"):
    if not value:
        raise GateError(code, message)

def sha256(data):
    return hashlib.sha256(data).hexdigest()

def canonical(obj):
    try:
        return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")
    except (ValueError, TypeError, UnicodeError):
        raise GateError("invalid_json", "Cannot encode canonical JSON") from None

def _pairs(items):
    obj = {}
    for k, v in items:
        require(k not in obj, "Duplicate JSON key", "invalid_json")
        obj[k] = v
    return obj

def _bounds(value, depth=0, path=()):
    require(depth <= 24, "JSON nesting exceeds 24", "json_limit")
    if isinstance(value, str):
        try:
            size = len(value.encode("utf-8"))
        except UnicodeError:
            raise GateError("invalid_json", "Invalid Unicode") from None
        require(size <= 4096, "JSON string exceeds 4096 UTF-8 bytes", "json_limit")
    elif isinstance(value, dict):
        require(len(value) <= 64, "JSON object exceeds 64 keys", "json_limit")
        for k, v in value.items():
            _bounds(k, depth + 1, path)
            _bounds(v, depth + 1, path + (k,))
    elif isinstance(value, list):
        limit = 4096 if path == ("tests",) else 1024 if path == ("checks",) else 256
        require(len(value) <= limit, "JSON array exceeds bound", "json_limit")
        for v in value:
            _bounds(v, depth + 1, path + ("[]",))
    elif value is not None and type(value) not in (int, bool):
        raise GateError("invalid_json", "Protocol numbers must be finite integers")

def load_json_bytes(data):
    require(isinstance(data, bytes) and len(data) <= MAX_JSON_BYTES, "JSON exceeds 1 MiB", "json_limit")
    try:
        obj = json.loads(data.decode("utf-8"), object_pairs_hook=_pairs,
            parse_constant=lambda _: (_ for _ in ()).throw(GateError("invalid_json", "Nonfinite number")))
    except GateError:
        raise
    except (ValueError, UnicodeError, RecursionError):
        raise GateError("invalid_json", "Malformed protocol JSON") from None
    require(type(obj) is dict, "Protocol JSON must be an object", "invalid_json")
    _bounds(obj)
    return obj

def closed(obj, fields, label):
    require(type(obj) is dict and set(obj) == set(fields.split()), label + ": missing or unknown fields")

def version(obj, label):
    require(type(obj.get("schema_version")) is int and obj["schema_version"] == 1, label + ": unsupported schema_version")

def string(v, label, empty=False):
    require(type(v) is str and (empty or bool(v.strip())), label + ": expected nonempty string")
    require(len(v.encode("utf-8")) <= 4096, label + ": string too long")
    return v

def identifier(v, label):
    require(type(v) is str and ID_RE.fullmatch(v) is not None, label + ": invalid ID")
    return v

def digest(v, label, nullable=False):
    if v is None and nullable:
        return v
    require(type(v) is str and HASH_RE.fullmatch(v) is not None, label + ": invalid SHA-256")
    return v

def integer(v, label, minimum=None, maximum=None, nullable=False):
    if v is None and nullable:
        return v
    require(type(v) is int, label + ": expected integer")
    require((minimum is None or v >= minimum) and (maximum is None or v <= maximum), label + ": out of range")
    return v

def enum(v, choices, label):
    require(type(v) is str and v in choices, label + ": unsupported value")
    return v

def array(v, label, nonempty=False, limit=256):
    require(type(v) is list and len(v) <= limit and (not nonempty or len(v) > 0), label + ": invalid array")
    return v

def unique(v, label):
    require(len(v) == len(set(v)), label + ": duplicate value")

def strings(v, label, nonempty=False, ids=False):
    array(v, label, nonempty)
    for item in v:
        (identifier if ids else string)(item, label)
    unique(v, label)

def test_id(v):
    require(type(v) is str and len(v) <= 256 and TEST_RE.fullmatch(v) is not None, "Invalid dotted unittest ID")
    return v

def validate_relative_path(v):
    require(type(v) is str and 0 < len(v) <= 1024 and v.isascii(), "Artifact path must be bounded ASCII", "unsafe_path")
    for part in v.split("/"):
        require(part not in ("", ".", "..") and COMPONENT_RE.fullmatch(part) is not None
            and not part.endswith(".") and not DEVICE_RE.fullmatch(part.split(".")[0]), "Unsafe path: " + v, "unsafe_path")
    return v

def paths(v, label):
    array(v, label)
    for p in v:
        validate_relative_path(p)
    unique(v, label)
    require(len({p.casefold() for p in v}) == len(v), label + ": casefold collision", "unsafe_path")

def validate_root(root):
    supplied = Path(root)
    if not supplied.is_absolute():
        supplied = Path.cwd() / supplied
    cursor = Path(supplied.anchor)
    for part in supplied.parts[1:]:
        cursor = cursor / part
        try:
            st = cursor.lstat()
        except OSError:
            raise GateError("unsafe_root", "Unavailable root ancestor: " + str(cursor)) from None
        require(not stat.S_ISLNK(st.st_mode) and stat.S_ISDIR(st.st_mode),
            "Root and ancestors must be real directories: " + str(cursor), "unsafe_root")
    return supplied.resolve()

def _identity(st, label):
    require(getattr(st, "st_ino", 0) != 0 and getattr(st, "st_nlink", 0) >= 1,
        label + ": filesystem identity unavailable", "unsupported_filesystem")
    require(st.st_nlink == 1, label + ": hard links unsupported", "unsafe_path")
    return st.st_dev, st.st_ino

def _signature(st):
    return st.st_dev, st.st_ino, st.st_size, st.st_mtime_ns

def _walk(root, relative, missing_leaf=False, directories=False, create=False):
    validate_relative_path(relative)
    cursor = root
    parts = relative.split("/")
    for i, part in enumerate(parts):
        cursor = cursor / part
        leaf = i == len(parts) - 1
        try:
            st = cursor.lstat()
        except FileNotFoundError:
            if create and (not leaf or directories):
                try:
                    cursor.mkdir()
                    st = cursor.lstat()
                except OSError:
                    raise GateError("unsafe_path", "Cannot create directory: " + relative) from None
            elif missing_leaf and leaf:
                return cursor
            else:
                raise GateError("missing_file", "Missing path: " + relative) from None
        except OSError:
            raise GateError("unsafe_path", "Cannot inspect: " + relative) from None
        require(not stat.S_ISLNK(st.st_mode), "Symlink path: " + relative, "unsafe_path")
        if not leaf or directories:
            require(stat.S_ISDIR(st.st_mode), "Expected directory: " + relative, "unsafe_path")
        else:
            require(stat.S_ISREG(st.st_mode), "Expected regular file: " + relative, "unsafe_path")
            _identity(st, relative)
    return cursor

_CAPTURE = contextvars.ContextVar("egm_capture", default=None)
_OUTPUTS = contextvars.ContextVar("egm_outputs", default=frozenset())

class Capture:
    def __init__(self, root):
        self.root, self.files, self.identities, self.names = root, {}, {}, {}
    def record(self, name, path, data, sig):
        key = sig[:2]
        require(key not in self.identities or self.identities[key] == name
            or self.files[self.identities[key]][0] == path, "Physical alias: " + name, "unsafe_path")
        require(name.casefold() not in self.names or self.names[name.casefold()] == name, "Casefold alias: " + name, "unsafe_path")
        if name in self.files:
            require(self.files[name][1:] == (data, sig), "File changed: " + name, "changed_input")
        self.files[name] = (path, data, sig)
        self.identities[key], self.names[name.casefold()] = name, name
    def finish(self):
        for name, (path, data, sig) in list(self.files.items()):
            current, now = _read_absolute(path, MAX_FILE_BYTES)
            require(current == data and now == sig, "File changed during observation: " + name, "changed_input")
    def evidence_digest(self):
        return sha256(canonical([{"path": n, "sha256": sha256(v[1]), "bytes": len(v[1])} for n, v in sorted(self.files.items())]))

def _read_absolute(path, limit):
    path = Path(path)
    parent = validate_root(path.parent)
    target = _walk(parent, path.name)
    try:
        before = target.lstat()
        fd = os.open(target, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0))
        with os.fdopen(fd, "rb") as f:
            opened = os.fstat(f.fileno())
            require(stat.S_ISREG(opened.st_mode), "Not regular: " + str(path), "unsafe_path")
            _identity(opened, str(path))
            require(_signature(before) == _signature(opened), "File replaced before read: " + str(path), "changed_input")
            require(opened.st_size <= limit, "File exceeds bound: " + str(path), "file_limit")
            data = f.read(limit + 1)
            end = os.fstat(f.fileno())
        after = target.lstat()
        require(not stat.S_ISLNK(after.st_mode) and _signature(opened) == _signature(end) == _signature(after),
            "File changed while reading: " + str(path), "changed_input")
        require(len(data) <= limit and len(data) == opened.st_size, "File changed size or exceeds bound: " + str(path), "file_limit")
        return data, _signature(opened)
    except GateError:
        raise
    except OSError:
        raise GateError("read_error", "Cannot safely read: " + str(path)) from None

def safe_read(root, relative):
    root = validate_root(root)
    path = _walk(root, relative)
    cap = _CAPTURE.get()
    if cap is not None and relative in cap.files:
        old_path, data, sig = cap.files[relative]
        require(path == old_path and _signature(path.lstat()) == sig,
            "File replaced after capture: " + relative, "changed_input")
        return data
    data, sig = _read_absolute(path, MAX_FILE_BYTES)
    if cap is not None:
        cap.record(relative, path, data, sig)
    return data

def read_json(root, relative):
    try:
        return load_json_bytes(safe_read(root, relative))
    except GateError as exc:
        raise GateError(exc.code, relative + ": " + exc.message) from None

def component_paths():
    gate = Path(os.path.abspath(__file__))
    return {"egm_gate.py": gate, "egm_runner.py": gate.parent / "egm_runner.py",
        "source-catalog.json": gate.parent.parent / "references" / "source-catalog.json"}

def validate_catalog(obj):
    closed(obj, "schema_version catalog_id sources", "catalog")
    version(obj, "catalog")
    string(obj["catalog_id"], "catalog ID")
    array(obj["sources"], "catalog sources", True)
    for source in obj["sources"]:
        closed(source, "id sha256 segments", "catalog source")
        identifier(source["id"], "source ID")
        digest(source["sha256"], "source hash")
        strings(source["segments"], "source segments", True, True)
    require(sha256(canonical(obj)) == CATALOG_SHA256, "Pinned source catalog changed", "catalog_mismatch")
    return obj

def component_hashes():
    hashes = {}
    for name, path in component_paths().items():
        data, sig = _read_absolute(path, MAX_FILE_BYTES)
        if _CAPTURE.get() is not None:
            _CAPTURE.get().record("@tool/" + name, path, data, sig)
        hashes[name] = sha256(data)
        if name == "source-catalog.json":
            validate_catalog(load_json_bytes(data))
    return hashes

def _catalog():
    path = component_paths()["source-catalog.json"]
    data, sig = _read_absolute(path, MAX_JSON_BYTES)
    if _CAPTURE.get() is not None:
        _CAPTURE.get().record("@tool/source-catalog.json", path, data, sig)
    return validate_catalog(load_json_bytes(data))

def _check_lock(root, token=None):
    try:
        st = (root / "runs").lstat()
    except FileNotFoundError:
        require(token is None, "Owned lock missing", "lock_changed")
        return None
    require(not stat.S_ISLNK(st.st_mode) and stat.S_ISDIR(st.st_mode), "Unsafe runs directory", "unsafe_path")
    p = root / "runs/.lock"
    try:
        p.lstat()
    except FileNotFoundError:
        require(token is None, "Owned lock missing", "lock_changed")
        return None
    require(token is not None, "runs/.lock exists; run is occupied", "run_locked")
    require(type(token) is str and re.fullmatch(r"[0-9a-f]{32}", token) is not None, "Invalid owned lock token", "lock_changed")
    data, sig = _read_absolute(p, 32)
    require(data == token.encode("ascii"), "Owned lock changed", "lock_changed")
    return sig

@contextlib.contextmanager
def observation(root, lock_token=None):
    root = validate_root(root)
    lock = _check_lock(root, lock_token)
    parent_capture = _CAPTURE.get()
    cap = Capture(root)
    handle = _CAPTURE.set(cap)
    try:
        component_hashes()
        yield root, cap
        cap.finish()
        require(_check_lock(root, lock_token) == lock, "Lock changed during operation", "lock_changed")
        if parent_capture is not None:
            for name, (path, data, sig) in cap.files.items():
                parent_capture.record(name, path, data, sig)
    finally:
        _CAPTURE.reset(handle)

def validate_task(obj):
    closed(obj, "schema_version task_id main_session_id mode protocol_id scope authority design_inputs implementation_files test_files config_files acceptance stop_conditions", "task.json")
    version(obj, "task")
    for name in ("task_id", "main_session_id"):
        identifier(obj[name], name)
    enum(obj["mode"], ("implementation", "design_only"), "task mode")
    for name in ("protocol_id", "scope"):
        string(obj[name], name)
    authority = obj["authority"]
    closed(authority, "level reference allowed_actions prohibited_actions", "authority")
    enum(authority["level"], ("operator_attested",), "authority level")
    string(authority["reference"], "authority reference")
    strings(authority["allowed_actions"], "allowed actions", True)
    strings(authority["prohibited_actions"], "prohibited actions")
    all_names = list(BASE_INPUTS)
    for name in ("design_inputs", "implementation_files", "test_files", "config_files"):
        paths(obj[name], name)
        for p in obj[name]:
            require(p in BASE_INPUTS or p.casefold() not in {r.casefold() for r in RESERVED},
                "Declared input reserved: " + p, "unsafe_path")
        all_names += obj[name]
    require(len({p.casefold() for p in set(all_names)}) == len(set(all_names)), "Input casefold aliases", "unsafe_path")
    if obj["mode"] == "design_only":
        require(not obj["implementation_files"] and not obj["test_files"] and not obj["config_files"], "Design-only has implementation inputs")
    else:
        require(obj["implementation_files"] and obj["test_files"], "Implementation mode requires implementation and test inputs")
    array(obj["acceptance"], "acceptance", True)
    ids = []
    for c in obj["acceptance"]:
        closed(c, "id pass_condition fail_condition test_ids", "criterion")
        ids.append(identifier(c["id"], "criterion ID"))
        string(c["pass_condition"], "pass condition")
        string(c["fail_condition"], "fail condition")
        array(c["test_ids"], "test IDs", obj["mode"] == "implementation")
        for t in c["test_ids"]:
            test_id(t)
        unique(c["test_ids"], "criterion test IDs")
    unique(ids, "criterion IDs")
    strings(obj["stop_conditions"], "stop conditions", True)
    return obj

def validate_adoption(obj, task, complete=False):
    closed(obj, "schema_version level status main_session_id catalog_sha256 sources limits", "adoption")
    version(obj, "adoption")
    enum(obj["level"], ("operator_attested",), "adoption level")
    enum(obj["status"], ("complete", "incomplete"), "adoption status")
    identifier(obj["main_session_id"], "adoption session")
    digest(obj["catalog_sha256"], "catalog hash")
    string(obj["limits"], "adoption limits")
    array(obj["sources"], "adoption sources")
    ids = []
    for source in obj["sources"]:
        closed(source, "id sha256 segments read_segments gaps", "adoption source")
        ids.append(identifier(source["id"], "source ID"))
        digest(source["sha256"], "source hash")
        strings(source["segments"], "segments", ids=True)
        strings(source["read_segments"], "read segments", ids=True)
        strings(source["gaps"], "source gaps")
    unique(ids, "source IDs")
    if complete:
        catalog = _catalog()
        require(obj["status"] == "complete" and obj["main_session_id"] == task["main_session_id"] and obj["catalog_sha256"] == CATALOG_SHA256, "adoption.json: incomplete or mismatched adoption")
        require(set(ids) == {s["id"] for s in catalog["sources"]}, "adoption.json: source inventory mismatch")
        actual = {s["id"]: s for s in obj["sources"]}
        for expected in catalog["sources"]:
            s = actual[expected["id"]]
            require(s["sha256"] == expected["sha256"] and set(s["segments"]) == set(expected["segments"]) == set(s["read_segments"]) and not s["gaps"], "adoption.json: source coverage/hash mismatch")
    return obj

def input_names(task, kind):
    enum(kind, ("design", "implementation"), "manifest kind")
    names = list(BASE_INPUTS) + task["design_inputs"]
    if kind == "implementation":
        names += task["implementation_files"] + task["test_files"] + task["config_files"]
    names = sorted(set(names))
    require(len(names) <= 128, "Manifest exceeds 128 files", "manifest_limit")
    return names

def _build(root, kind):
    task = validate_task(read_json(root, "task.json"))
    validate_adoption(read_json(root, "adoption.json"), task)
    design_digest = None
    if kind == "implementation":
        require(task["mode"] == "implementation", "Implementation manifest requires implementation mode")
        design_digest = _current(root, "design")["digest"]
    entries, total = [], 0
    for p in input_names(task, kind):
        data = safe_read(root, p)
        if p in ("design.md", "concepts.md"):
            try:
                require(bool(data.decode("utf-8").strip()), p + ": empty text")
            except UnicodeError:
                raise GateError("invalid_text", p + ": expected UTF-8") from None
        total += len(data)
        require(total <= MAX_TOTAL_BYTES, "Manifest exceeds 16 MiB", "manifest_limit")
        entries.append({"path": p, "sha256": sha256(data), "bytes": len(data)})
    obj = {"schema_version": 1, "task_id": task["task_id"], "kind": kind, "design_digest": design_digest, "source_catalog_sha256": CATALOG_SHA256, "files": entries}
    obj["digest"] = sha256(canonical(obj))
    return obj

def _manifest_schema(obj):
    closed(obj, "schema_version task_id kind design_digest source_catalog_sha256 files digest", "manifest")
    version(obj, "manifest")
    identifier(obj["task_id"], "manifest task")
    enum(obj["kind"], ("design", "implementation"), "manifest kind")
    digest(obj["design_digest"], "design digest", True)
    digest(obj["source_catalog_sha256"], "catalog digest")
    digest(obj["digest"], "manifest digest")
    array(obj["files"], "manifest files", True, 128)
    names = []
    for f in obj["files"]:
        closed(f, "path sha256 bytes", "manifest entry")
        names.append(validate_relative_path(f["path"]))
        digest(f["sha256"], "file hash")
        integer(f["bytes"], "file bytes", 0, MAX_FILE_BYTES)
    unique(names, "manifest paths")
    require(names == sorted(names), "Manifest must be path sorted")
    return obj

def _current(root, kind):
    actual = _manifest_schema(read_json(root, kind + "-manifest.json"))
    require(actual == _build(root, kind), kind + "-manifest.json: stale/mismatched snapshot", "stale_manifest")
    return actual

def build_manifest(root, kind):
    with observation(root) as (root, cap):
        result = _build(root, kind)
    return result

def validate_current_manifest(root, kind, *, lock_token=None):
    with observation(root, lock_token) as (root, cap):
        result = _current(root, kind)
    return result

def _review(root, role, task, manifest):
    path = "reviews/" + role + ".json"
    obj = read_json(root, path)
    closed(obj, "schema_version report_id task_id role target_digest session_id main_session_id context provenance provided_inputs read_inputs access_gaps interpretation limits verdict findings", path)
    version(obj, path)
    for n in ("report_id", "task_id", "session_id", "main_session_id"):
        identifier(obj[n], path + ": " + n)
    digest(obj["target_digest"], path + ": target")
    enum(obj["role"], (role,), path + ": role")
    enum(obj["context"], ("cold",), path + ": context")
    enum(obj["provenance"], ("operator_attested",), path + ": provenance")
    enum(obj["verdict"], ("no_blockers", "concerns", "blocked"), path + ": verdict")
    expected = {f["path"] for f in manifest["files"]} - {"concepts.md"}
    for n in ("provided_inputs", "read_inputs"):
        paths(obj[n], path + ": " + n)
        require(set(obj[n]) == expected, path + ": reviewer packet mismatch")
    strings(obj["access_gaps"], path + ": gaps")
    require(not obj["access_gaps"], path + ": access gaps remain")
    string(obj["interpretation"], path + ": interpretation")
    string(obj["limits"], path + ": limits")
    require(obj["task_id"] == task["task_id"] and obj["main_session_id"] == task["main_session_id"] and obj["session_id"] != task["main_session_id"] and obj["target_digest"] == manifest["digest"], path + ": stale target or invalid session")
    array(obj["findings"], path + ": findings")
    ids = []
    for f in obj["findings"]:
        closed(f, "id severity blocking location evidence consequence required_action uncertainty", path + ": finding")
        ids.append(identifier(f["id"], "finding ID"))
        enum(f["severity"], ("low", "medium", "high", "critical"), "severity")
        require(type(f["blocking"]) is bool, "blocking must be boolean")
        require(f["severity"] not in ("high", "critical") or f["blocking"], "High/critical finding must block")
        for n in ("location", "evidence", "consequence", "required_action", "uncertainty"):
            string(f[n], path + ": " + n)
    unique(ids, path + ": finding IDs")
    require(obj["verdict"] != "blocked" and not any(f["blocking"] for f in obj["findings"]), path + ": current blocking review", "blocking_review")
    return obj

def _review_distinct(reviews):
    unique([r["report_id"] for r in reviews], "Review IDs")
    unique([r["session_id"] for r in reviews], "Review sessions")
    require(sum(len(r["findings"]) for r in reviews) <= 256, "More than 256 total findings")

def _ledger(root, scope, task, manifest, reviews):
    path = scope + "-ledger.json"
    obj = read_json(root, path)
    closed(obj, "schema_version task_id scope target_digest decisions conflicts", path)
    version(obj, path)
    identifier(obj["task_id"], path + ": task")
    enum(obj["scope"], (scope,), path + ": scope")
    digest(obj["target_digest"], path + ": target")
    require(obj["task_id"] == task["task_id"] and obj["target_digest"] == manifest["digest"], path + ": stale ledger")
    universe = {r["report_id"] + ":" + f["id"] for r in reviews for f in r["findings"]}
    frozen = {f["path"] for f in manifest["files"]}
    def evidence(v):
        paths(v, path + ": evidence paths")
        require(v and set(v) <= frozen, path + ": evidence must reference frozen inputs")
    array(obj["decisions"], path + ": decisions")
    ids = []
    for d in obj["decisions"]:
        closed(d, "finding_id disposition rationale evidence_paths owner authority_reference", path + ": decision")
        ids.append(string(d["finding_id"], "finding reference"))
        enum(d["disposition"], ("accepted_for_fix", "investigate", "human_decision_needed", "resolved_verified", "rejected_with_evidence", "risk_accepted"), "disposition")
        for n in ("rationale", "owner", "authority_reference"):
            string(d[n], path + ": " + n)
        evidence(d["evidence_paths"])
        require(d["disposition"] in ("resolved_verified", "rejected_with_evidence", "risk_accepted"), path + ": unresolved decision")
    unique(ids, path + ": decisions")
    require(set(ids) == universe, path + ": decisions differ from scoped findings")
    array(obj["conflicts"], path + ": conflicts")
    for c in obj["conflicts"]:
        closed(c, "finding_ids status rationale evidence_paths", path + ": conflict")
        strings(c["finding_ids"], "conflict IDs", True)
        require(len(c["finding_ids"]) >= 2 and set(c["finding_ids"]) <= universe, path + ": invalid or cross-scope conflict")
        enum(c["status"], ("open", "resolved"), "conflict status")
        string(c["rationale"], "conflict rationale")
        evidence(c["evidence_paths"])
        require(c["status"] == "resolved", path + ": open conflict")
    return obj

def environment_fingerprint():
    return {"python_version": sys.version, "executable": str(Path(sys.executable).resolve()), "platform": sys.platform, "os_name": os.name}

def validate_test_tree(root, start_dir, task):
    root = validate_root(root)
    start_dir = validate_relative_path(start_dir)
    base = _walk(root, start_dir, directories=True)
    declared = set(task["test_files"])
    for p in declared:
        if p.endswith(".py"):
            require(p.startswith(start_dir + "/"), "Python test outside start directory: " + p)
    count, found, stack = 0, set(), [(base, 0)]
    names = {}
    while stack:
        directory, depth = stack.pop()
        require(depth <= 24, "Test tree exceeds depth 24")
        _walk(root, directory.relative_to(root).as_posix(), directories=True)
        try:
            # Path.iterdir uses eager os.listdir on supported Python versions.
            # scandir consumes entries incrementally and closes on every exit.
            with os.scandir(directory) as entries:
                for entry in entries:
                    count += 1
                    require(count <= 1024, "Test tree exceeds 1024 entries")
                    p = directory / entry.name
                    rel = p.relative_to(root).as_posix()
                    validate_relative_path(rel)
                    require(rel.casefold() not in names, "Casefold collision in test tree", "unsafe_path")
                    names[rel.casefold()] = rel
                    st = p.lstat()
                    require(not stat.S_ISLNK(st.st_mode), "Symlink in test tree: " + rel, "unsafe_path")
                    if stat.S_ISDIR(st.st_mode):
                        stack.append((p, depth + 1))
                    else:
                        require(stat.S_ISREG(st.st_mode), "Special file in test tree: " + rel, "unsafe_path")
                        _identity(st, rel)
                        if rel.endswith(".py"):
                            require(rel in declared, "Undeclared Python test/helper: " + rel)
                            found.add(rel)
        except OSError:
            raise GateError("test_tree", "Cannot scan test directory") from None
    require(found == {p for p in declared if p.endswith(".py")}, "Missing declared Python tests")
    return start_dir

def validate_result(obj, task=None):
    closed(obj, "schema_version tests_run tests discovery_errors", "result")
    version(obj, "result")
    integer(obj["tests_run"], "tests_run", 0, 4096)
    array(obj["tests"], "tests", limit=4096)
    ids = []
    for t in obj["tests"]:
        closed(t, "id status detail", "test result")
        ids.append(test_id(t["id"]))
        enum(t["status"], ("passed", "failed", "error", "skipped", "expected_failure", "unexpected_success"), "test status")
        string(t["detail"], "test detail", empty=True)
    unique(ids, "executed test IDs")
    require(obj["tests_run"] == len(ids), "tests_run differs from unique count")
    strings(obj["discovery_errors"], "discovery errors")
    return obj

def result_passes(result, task):
    validate_result(result)
    present = {t["id"] for t in result["tests"] if t["status"] == "passed"}
    mapped = {t for c in task["acceptance"] for t in c["test_ids"]}
    return bool(result["tests_run"] and not result["discovery_errors"] and all(t["status"] == "passed" for t in result["tests"]) and all(c["test_ids"] for c in task["acceptance"]) and mapped <= present)

def _timestamp(v, label):
    require(type(v) is str and re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", v) is not None, label + ": invalid UTC timestamp")
    try:
        return datetime.datetime.strptime(v, "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        raise GateError("invalid_evidence", label + ": invalid timestamp") from None

def validate_run_receipt(root, task, manifest):
    obj = read_json(root, "runs/local/receipt.json")
    closed(obj, "schema_version run_id task_id origin assurance implementation_digest runner_sha256 validator_sha256 source_catalog_sha256 environment argv cwd started_at ended_at timeout_seconds output_limit_bytes timed_out output_limited exit_code signal before_digest after_digest result_sha256 stdout_sha256 stderr_sha256 classification", "receipt")
    version(obj, "receipt")
    identifier(obj["run_id"], "run ID")
    identifier(obj["task_id"], "receipt task")
    enum(obj["origin"], ("local_runner",), "receipt origin")
    enum(obj["assurance"], ("tool_observed",), "receipt assurance")
    enum(obj["classification"], ("passed", "failed"), "classification")
    for n in ("implementation_digest", "runner_sha256", "validator_sha256", "source_catalog_sha256", "before_digest", "stdout_sha256", "stderr_sha256"):
        digest(obj[n], n)
    for n in ("after_digest", "result_sha256"):
        digest(obj[n], n, True)
    closed(obj["environment"], "python_version executable platform os_name", "environment")
    for v in obj["environment"].values():
        string(v, "environment field")
    require(obj["environment"] == environment_fingerprint(), "Receipt environment changed")
    integer(obj["timeout_seconds"], "timeout", 1, 120)
    integer(obj["output_limit_bytes"], "output limit", 1024, 1048576)
    for n in ("timed_out", "output_limited"):
        require(type(obj[n]) is bool, n + ": expected boolean")
    integer(obj["exit_code"], "exit code", nullable=True)
    integer(obj["signal"], "signal", 1, nullable=True)
    require(_timestamp(obj["ended_at"], "ended_at") >= _timestamp(obj["started_at"], "started_at"), "Receipt timestamps reversed")
    string(obj["cwd"], "cwd")
    array(obj["argv"], "argv")
    for v in obj["argv"]:
        string(v, "argv value")
    require(len(obj["argv"]) == 11, "Receipt argv requires exactly 11 arguments")
    start = validate_test_tree(root, obj["argv"][8], task)
    expected = [environment_fingerprint()["executable"], "-B", "-I", str(component_paths()["egm_runner.py"].resolve()), "--child", "--root", str(root), "--start-dir", start, "--result-path", "runs/local/child-result.json"]
    require(obj["argv"] == expected and obj["cwd"] == str(root), "Receipt command/cwd mismatch")
    components = component_hashes()
    require(obj["runner_sha256"] == components["egm_runner.py"] and obj["validator_sha256"] == components["egm_gate.py"] and obj["source_catalog_sha256"] == CATALOG_SHA256, "Receipt trusted components changed")
    require(obj["task_id"] == task["task_id"] and obj["implementation_digest"] == obj["before_digest"] == obj["after_digest"] == manifest["digest"], "Receipt implementation stale")
    for n in ("stdout", "stderr"):
        data = safe_read(root, "runs/local/" + n + ".log")
        require(len(data) <= obj["output_limit_bytes"] and sha256(data) == obj[n + "_sha256"], "Receipt log mismatch: " + n)
    data = safe_read(root, "runs/local/result.json")
    require(sha256(data) == obj["result_sha256"], "Receipt result hash mismatch")
    result = validate_result(load_json_bytes(data))
    passed = obj["exit_code"] == 0 and obj["signal"] is None and not obj["timed_out"] and not obj["output_limited"] and result_passes(result, task)
    require(passed and obj["classification"] == "passed", "Observed run/mapped tests did not pass", "tests_failed")
    return [{"code": "observed_tests", "passed": True, "detail": "Current local unittest execution and mapped IDs passed"}]

def validate_gate(root, stage, *, lock_token=None):
    report = {"schema_version": 1, "task_id": None, "gate": stage, "passed": False, "evidence_digest": None,
        "validator": {"version": VERSION, "sha256": "0" * 64}, "checks": [], "limitations": list(LIMITATIONS)}
    try:
        enum(stage, ("readiness", "completion"), "gate stage")
        with observation(root, lock_token) as (root, cap):
            report["validator"]["sha256"] = sha256(cap.files["@tool/egm_gate.py"][1])
            task = validate_task(read_json(root, "task.json"))
            report["task_id"] = task["task_id"]
            design = _current(root, "design")
            validate_adoption(read_json(root, "adoption.json"), task, True)
            reviews = [_review(root, role, task, design) for role in ("comprehension", "criticism", "readiness")]
            _review_distinct(reviews)
            _ledger(root, "design", task, design, reviews)
            report["checks"].append({"code": "readiness", "passed": True, "detail": "Current design, adoption, cold reviews and design ledger validated"})
            if stage == "completion":
                require(task["mode"] == "implementation", "Design-only cannot pass completion")
                implementation = _current(root, "implementation")
                report["checks"] += validate_run_receipt(root, task, implementation)
                code = _review(root, "code", task, implementation)
                _review_distinct(reviews + [code])
                _ledger(root, "code", task, implementation, [code])
                report["checks"].append({"code": "code_review", "passed": True, "detail": "Current cold code review and code ledger validated"})
        report["evidence_digest"] = cap.evidence_digest()
        report["passed"] = True
    except GateError as exc:
        report["checks"].append({"code": exc.code, "passed": False, "detail": exc.message})
    except (OSError, ValueError, TypeError, KeyError, UnicodeError, RecursionError):
        report["checks"].append({"code": "environment_error", "passed": False, "detail": "Invalid input or unavailable filesystem"})
    return report

@contextlib.contextmanager
def authorized_outputs(names):
    names = frozenset(names)
    for name in names:
        validate_relative_path(name)
        require(name.casefold() != "runs/.lock", "Lock requires runner ownership", "unsafe_output")
    handle = _OUTPUTS.set(names)
    try:
        yield
    finally:
        _OUTPUTS.reset(handle)

def _output_check(root, relative):
    validate_relative_path(relative)
    folded = relative.casefold()
    require(folded != "runs/.lock", "Lock cannot be output", "unsafe_output")
    if folded in {p.casefold() for p in RESERVED}:
        require(relative in _OUTPUTS.get(), "Reserved output: " + relative, "unsafe_output")
    protected = set()
    for path in component_paths().values():
        _, sig = _read_absolute(path, MAX_FILE_BYTES)
        protected.add(sig[:2])
        try:
            name = path.relative_to(root).as_posix()
        except ValueError:
            continue
        require(folded != name.casefold(), "Cannot overwrite trusted component: " + relative, "unsafe_output")
    # Lexical protection covers all inputs without statting unrelated stage data.
    p = root / "task.json"
    if p.exists() or p.is_symlink():
        task = validate_task(read_json(root, "task.json"))
        names = set(input_names(task, "implementation"))
        require(folded not in {p.casefold() for p in names}, "Cannot overwrite input: " + relative, "unsafe_output")
    cap = _CAPTURE.get()
    if cap is not None:
        protected.update(cap.identities)
    parts = relative.split("/")
    if len(parts) > 1:
        _walk(root, "/".join(parts[:-1]), directories=True, create=True)
    target = _walk(root, relative, missing_leaf=True)
    if target.exists():
        require(_identity(target.lstat(), relative) not in protected, "Output aliases consumed/component file: " + relative, "unsafe_output")
    return target

def atomic_write(root, relative, data):
    root = validate_root(root)
    require(isinstance(data, bytes) and len(data) <= MAX_FILE_BYTES, "Output exceeds byte bound", "unsafe_output")
    target = _output_check(root, relative)
    temporary = None
    try:
        fd, temporary = tempfile.mkstemp(prefix=".egm-", dir=str(target.parent))
        with os.fdopen(fd, "wb") as f:
            f.write(data)
            f.flush()
        _output_check(root, relative)
        os.replace(temporary, target)
        temporary = None
    except GateError:
        raise
    except OSError:
        raise GateError("write_error", "Cannot safely write: " + relative) from None
    finally:
        if temporary is not None:
            try:
                os.unlink(temporary)
            except OSError:
                pass

def load_runner():
    path = component_paths()["egm_runner.py"]
    source, sig = _read_absolute(path, MAX_FILE_BYTES)
    module = types.ModuleType("egm_runner")
    module.__file__, module.__package__ = str(path), ""
    module.__egm_source_sha256__ = sha256(source)
    sys.modules["egm_runner"] = module
    try:
        exec(compile(source, str(path), "exec"), module.__dict__)
    except Exception:
        raise GateError("component_load", "Cannot load trusted runner source") from None
    current, now = _read_absolute(path, MAX_FILE_BYTES)
    require(current == source and now == sig, "Runner source changed during load", "changed_input")
    return module

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("freeze-design", "freeze-implementation", "gate", "run-tests"):
        command = commands.add_parser(name)
        command.add_argument("--root", required=True)
        if name == "gate":
            command.add_argument("--stage", required=True, choices=("readiness", "completion"))
            command.add_argument("--output")
        elif name == "run-tests":
            command.add_argument("--start-dir", required=True)
            command.add_argument("--timeout", type=int, default=30)
            command.add_argument("--output-limit", type=int, default=1048576)
    args = parser.parse_args(argv)
    try:
        root = validate_root(Path(args.root))
        if args.command == "gate":
            result = validate_gate(root, args.stage)
            if args.output is not None:
                atomic_write(root, args.output, canonical(result))
            status = 0 if result["passed"] else 1
        elif args.command.startswith("freeze-"):
            kind = args.command.removeprefix("freeze-")
            with observation(root) as (root, cap):
                if kind == "implementation":
                    ready = validate_gate(root, "readiness")
                    require(ready["passed"], "Readiness required before implementation freeze")
                result = _build(root, kind)
                cap.finish()
                with authorized_outputs([kind + "-manifest.json"]):
                    atomic_write(root, kind + "-manifest.json", canonical(result))
            status = 0
        else:
            result = load_runner().run_tests(root, args.start_dir, args.timeout, args.output_limit)
            status = 0 if result.get("classification") == "passed" else 1
        print(canonical(result).decode("utf-8"))
        if status:
            print("EGM operation rejected; inspect JSON diagnostics.", file=sys.stderr)
        return status
    except GateError as exc:
        print(canonical({"schema_version": 1, "passed": False, "error": {"code": exc.code, "detail": exc.message}}).decode("utf-8"))
        print(exc.code + ": " + exc.message, file=sys.stderr)
        return 1
    except Exception:
        print(canonical({"schema_version": 1, "passed": False, "error": {"code": "environment_error", "detail": "Invalid input or unavailable environment"}}).decode("utf-8"))
        print("EGM operation failed; no success claimed.", file=sys.stderr)
        return 1

# Hash the current source without loading bytecode. The runner uses this marker
# only to reuse the same exception class when the loaded source still matches.
try:
    __egm_source_sha256__ = sha256(_read_absolute(Path(os.path.abspath(__file__)), MAX_FILE_BYTES)[0])
except GateError:
    __egm_source_sha256__ = None

if __name__ == "__main__":
    sys.modules["egm_gate"] = sys.modules[__name__]
    raise SystemExit(main())
