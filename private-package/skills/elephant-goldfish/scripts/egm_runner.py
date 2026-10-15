"""Bounded, explicitly invoked unittest observation; this is not a sandbox."""
from __future__ import annotations

import argparse
import datetime
import hashlib
import os
from pathlib import Path
import re
import signal
import stat
import subprocess
import sys
import tempfile
import threading
import time
import types
import unittest
import uuid

_CHILD = "runs/local/child-result.json"
_RECEIPT = "runs/local/receipt.json"
_RESULT = "runs/local/result.json"
_STDOUT = "runs/local/stdout.log"
_STDERR = "runs/local/stderr.log"
_LOCK = "runs/.lock"
_JSON_LIMIT = 1048576
_ID = re.compile(r"[A-Za-z0-9_]+(?:\.[A-Za-z0-9_]+)*\Z", re.ASCII)


class _SourceError(Exception):
    def __init__(self, code, message):
        self.code, self.message = code, message
        super().__init__(message)


def _source(path):
    """Read a fixed trusted component without using any bytecode loader."""
    try:
        a = path.lstat()
        if not stat.S_ISREG(a.st_mode) or a.st_nlink != 1 or not a.st_ino:
            raise _SourceError("component", str(path) + ": unsafe source")
        with open(path, "rb") as stream:
            b = os.fstat(stream.fileno())
            data = stream.read(4 * 1048576 + 1)
            c = os.fstat(stream.fileno())
        d = path.lstat()
        key = lambda x: (x.st_dev, x.st_ino, x.st_size, x.st_mtime_ns)
        if len(data) > 4 * 1048576 or not (key(a) == key(b) == key(c) == key(d)):
            raise _SourceError("component", str(path) + ": changed source")
        return data
    except OSError as exc:
        raise _SourceError("component", str(path) + ": cannot read source") from exc


def _gate():
    path = Path(__file__).absolute().parent / "egm_gate.py"
    existing = sys.modules.get("egm_gate")
    try:
        source = _source(path)
    except _SourceError as exc:
        if existing is not None and hasattr(existing, "GateError"):
            raise existing.GateError("component", str(path) + ": cannot load trusted source") from exc
        raise
    if existing is not None and getattr(existing, "__egm_source_sha256__", None) == hashlib.sha256(source).hexdigest():
        return existing
    module = types.ModuleType("egm_gate")
    module.__file__ = str(path)
    module.__package__ = ""
    module.__egm_source_sha256__ = hashlib.sha256(source).hexdigest()
    sys.modules["egm_gate"] = module
    try:
        exec(compile(source, str(path), "exec"), module.__dict__)
    except Exception as exc:
        sys.modules.pop("egm_gate", None)
        if existing is not None and hasattr(existing, "GateError"):
            sys.modules["egm_gate"] = existing
            raise existing.GateError("component", str(path) + ": cannot compile trusted source") from exc
        raise _SourceError("component", str(path) + ": cannot compile trusted source") from exc
    return module


def _directory(g, root, relative):
    g.validate_relative_path(relative)
    current = root
    for part in relative.split("/"):
        current = current / part
        try:
            current.mkdir()
        except FileExistsError:
            pass
        info = current.lstat()
        if not stat.S_ISDIR(info.st_mode) or stat.S_ISLNK(info.st_mode):
            raise g.GateError("path", relative + ": unsafe directory")


def _remove(g, root, relative):
    path = root / relative
    try:
        before = path.lstat()
    except FileNotFoundError:
        return
    g.safe_read(root, relative)
    after = path.lstat()
    if (before.st_dev, before.st_ino, before.st_size, before.st_mtime_ns) != (after.st_dev, after.st_ino, after.st_size, after.st_mtime_ns):
        raise g.GateError("path_changed", relative + ": changed before removal")
    path.unlink()


def _lock_check(g, root, token, identity):
    try:
        data = g.safe_read(root, _LOCK)
        info = (root / _LOCK).lstat()
        if data != token.encode("ascii") or (info.st_dev, info.st_ino) != identity:
            raise ValueError()
    except Exception as exc:
        raise g.GateError("lock_changed", _LOCK + ": lock ownership changed") from exc


def _timestamp():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _observe(argv, root, timeout, limit):
    env = os.environ.copy()
    env.update(PYTHONDONTWRITEBYTECODE="1", PYTHONHASHSEED="0")
    proc = subprocess.Popen(argv, cwd=str(root), env=env, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, start_new_session=(os.name == "posix"))
    buffers = [bytearray(), bytearray()]
    overflow = threading.Event()
    done = [threading.Event(), threading.Event()]

    def drain(index, pipe):
        try:
            while True:
                chunk = os.read(pipe.fileno(), 65536)
                if not chunk:
                    break
                remaining = limit - len(buffers[index])
                buffers[index].extend(chunk[:remaining])
                if len(chunk) > remaining:
                    overflow.set()
        finally:
            done[index].set()
            pipe.close()

    threads = [threading.Thread(target=drain, args=(i, pipe), daemon=True)
               for i, pipe in enumerate((proc.stdout, proc.stderr))]
    for thread in threads:
        thread.start()
    deadline = time.monotonic() + timeout
    timed_out = False
    killed = False
    malformed = False

    def kill():
        try:
            if os.name == "posix":
                os.killpg(proc.pid, signal.SIGKILL)
            elif proc.poll() is None:
                proc.kill()
        except ProcessLookupError:
            pass

    try:
        while proc.poll() is None or not all(event.is_set() for event in done):
            try:
                info = (root / _CHILD).lstat()
                malformed = not stat.S_ISREG(info.st_mode) or info.st_size > _JSON_LIMIT
            except FileNotFoundError:
                pass
            timed_out = time.monotonic() >= deadline
            if timed_out or overflow.is_set() or malformed:
                kill()
                killed = True
                break
            time.sleep(0.01)
        proc.wait(timeout=2)
        for thread in threads:
            thread.join(timeout=2)
        if not all(event.is_set() for event in done):
            kill()
            timed_out = True
        return proc.returncode, bytes(buffers[0]), bytes(buffers[1]), timed_out, overflow.is_set(), malformed
    finally:
        if proc.poll() is None or (not killed and not all(event.is_set() for event in done)):
            kill()
        try:
            proc.wait(timeout=2)
        except subprocess.TimeoutExpired:
            pass


def run_tests(root: Path, start_dir: str, timeout: int = 30,
              output_limit: int = 1048576) -> dict:
    g = _gate()
    try:
        return _run_tests(g, root, start_dir, timeout, output_limit)
    except g.GateError:
        raise
    except Exception as exc:
        raise g.GateError("runner", "run-tests: operation failed (" + type(exc).__name__ + ")") from exc


def _run_tests(g, root, start_dir, timeout, output_limit):
    if type(timeout) is not int or not 1 <= timeout <= 120:
        raise g.GateError("timeout", "timeout must be an integer from 1 to 120")
    if type(output_limit) is not int or not 1024 <= output_limit <= 1048576:
        raise g.GateError("output_limit", "output limit must be an integer from 1024 to 1048576")
    root = g.validate_root(root)
    start_dir = g.validate_relative_path(start_dir)
    component_paths = [Path(__file__).absolute(), Path(__file__).absolute().with_name("egm_gate.py"),
                       Path(__file__).absolute().parent.parent / "references/source-catalog.json"]
    sources = [_source(path) for path in component_paths]
    report = g.validate_gate(root, "readiness")
    if not report["passed"]:
        raise g.GateError("readiness", "readiness gate rejected run-tests")
    g.validate_current_manifest(root, "implementation")
    task = g.load_json_bytes(g.safe_read(root, "task.json"))
    if task["mode"] != "implementation":
        raise g.GateError("mode", "run-tests requires implementation mode")
    g.validate_test_tree(root, start_dir, task)
    _directory(g, root, "runs")
    _directory(g, root, "runs/local")
    token = uuid.uuid4().hex
    try:
        fd = os.open(root / _LOCK, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as exc:
        raise g.GateError("locked", _LOCK + ": already exists") from exc
    with os.fdopen(fd, "wb") as stream:
        stream.write(token.encode("ascii"))
        stream.flush()
        info = os.fstat(stream.fileno())
        identity = info.st_dev, info.st_ino
    try:
        _lock_check(g, root, token, identity)
        if not g.validate_gate(root, "readiness", lock_token=token)["passed"]:
            raise g.GateError("readiness", "readiness changed before run-tests")
        manifest = g.validate_current_manifest(root, "implementation", lock_token=token)
        task = g.load_json_bytes(g.safe_read(root, "task.json"))
        g.validate_test_tree(root, start_dir, task)
        for path, source in zip(component_paths, sources):
            if _source(path) != source:
                raise g.GateError("component_changed", str(path) + ": changed before run-tests")
        _remove(g, root, _RECEIPT)
        _remove(g, root, _CHILD)
        argv = [str(Path(sys.executable).resolve()), "-B", "-I", str(component_paths[0].resolve()),
                "--child", "--root", str(root), "--start-dir", start_dir,
                "--result-path", _CHILD]
        started = _timestamp()
        code, stdout, stderr, timed_out, limited, malformed = _observe(argv, root, timeout, output_limit)
        ended = _timestamp()
        _lock_check(g, root, token, identity)
        after = None
        try:
            current = g.validate_current_manifest(root, "implementation", lock_token=token)
            if all(_source(path) == source for path, source in zip(component_paths, sources)):
                after = current["digest"]
        except (g.GateError, _SourceError):
            pass
        result = None
        if not malformed:
            try:
                result = g.load_json_bytes(g.safe_read(root, _CHILD))
                g.validate_result(result, task)
            except (g.GateError, OSError, ValueError):
                result = None
        result_bytes = g.canonical(result) if result is not None else None
        passed = (code == 0 and not timed_out and not limited and result is not None
                  and after == manifest["digest"] and g.result_passes(result, task))
        receipt = {"schema_version": 1, "run_id": uuid.uuid4().hex,
                   "task_id": task["task_id"], "origin": "local_runner", "assurance": "tool_observed",
                   "implementation_digest": manifest["digest"],
                   "runner_sha256": g.sha256(sources[0]), "validator_sha256": g.sha256(sources[1]),
                   "source_catalog_sha256": manifest["source_catalog_sha256"],
                   "environment": g.environment_fingerprint(), "argv": argv, "cwd": str(root),
                   "started_at": started, "ended_at": ended, "timeout_seconds": timeout,
                   "output_limit_bytes": output_limit, "timed_out": timed_out, "output_limited": limited,
                   "exit_code": code if code is None or code >= 0 else None,
                   "signal": -code if code is not None and code < 0 else None,
                   "before_digest": manifest["digest"], "after_digest": after,
                   "result_sha256": g.sha256(result_bytes) if result_bytes is not None else None,
                   "stdout_sha256": g.sha256(stdout), "stderr_sha256": g.sha256(stderr),
                   "classification": "passed" if passed else "failed"}
        with g.authorized_outputs([_RESULT, _STDOUT, _STDERR, _RECEIPT]):
            if result_bytes is not None:
                g.atomic_write(root, _RESULT, result_bytes)
            else:
                _remove(g, root, _RESULT)
            g.atomic_write(root, _STDOUT, stdout)
            g.atomic_write(root, _STDERR, stderr)
            _lock_check(g, root, token, identity)
            try:
                final_manifest = g.validate_current_manifest(root, "implementation", lock_token=token)
                unchanged = (final_manifest["digest"] == manifest["digest"] and
                             all(_source(path) == source for path, source in zip(component_paths, sources)))
            except (g.GateError, _SourceError):
                unchanged = False
            if not unchanged:
                receipt["after_digest"] = None
                receipt["classification"] = "failed"
            g.atomic_write(root, _RECEIPT, g.canonical(receipt))
        return receipt
    finally:
        try:
            _lock_check(g, root, token, identity)
        except g.GateError:
            # A receipt must not certify a run whose ownership was lost.
            try:
                _remove(g, root, _RECEIPT)
            except (g.GateError, OSError):
                pass
            raise
        (root / _LOCK).unlink()


def _detail(value):
    raw = str(value).encode("utf-8", "replace")
    if len(raw) > 4096:
        return raw[:4070].decode("utf-8", "ignore") + "\n[truncated]"
    return raw.decode("utf-8")


class RecordingResult(unittest.TextTestResult):
    """One ordinary record per test, preserving every subtest failure."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.records = {}
        self.discovery_errors = []
        self.started_ids = set()

    def startTest(self, test):
        super().startTest(test)
        identity = test.id()
        if identity in self.started_ids:
            self.discovery_errors.append(_detail("Duplicate test ID: " + identity))
        self.started_ids.add(identity)

    def _record(self, test, status, detail=""):
        identity = test.id()
        if not _ID.fullmatch(identity) or len(identity) > 256:
            self.discovery_errors.append(_detail(identity + ": " + status + " " + detail))
            return
        if identity not in self.records and len(self.records) >= 4096:
            self.stop()
            if len(self.discovery_errors) < 256:
                self.discovery_errors.append("Test result count exceeds 4096")
            return
        old = self.records.get(identity)
        if old is not None and old["status"] in ("failed", "error") and status == "passed":
            return
        if old is not None and old["status"] == "error" and status == "failed":
            return
        self.records[identity] = {"id": identity, "status": status, "detail": _detail(detail)}

    def addSuccess(self, test):
        super().addSuccess(test)
        self._record(test, "passed")

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self._record(test, "failed", self._exc_info_to_string(err, test))

    def addError(self, test, err):
        super().addError(test, err)
        self._record(test, "error", self._exc_info_to_string(err, test))

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self._record(test, "skipped", reason)

    def addExpectedFailure(self, test, err):
        super().addExpectedFailure(test, err)
        self._record(test, "expected_failure", self._exc_info_to_string(err, test))

    def addUnexpectedSuccess(self, test):
        super().addUnexpectedSuccess(test)
        self._record(test, "unexpected_success")

    def addSubTest(self, test, subtest, err):
        super().addSubTest(test, subtest, err)
        if err is not None:
            status = "failed" if issubclass(err[0], test.failureException) else "error"
            self._record(test, status, self._exc_info_to_string(err, test))


def _child(root, start_dir, result_path):
    g = _gate()
    root = g.validate_root(Path(root))
    g.validate_relative_path(start_dir)
    if result_path != _CHILD:
        raise g.GateError("result_path", "child result path must be " + _CHILD)
    task = g.load_json_bytes(g.safe_read(root, "task.json"))
    g.validate_test_tree(root, start_dir, task)
    _directory(g, root, "runs/local")
    # -B disables writes only. A private empty cache prefix also avoids stale reads.
    with tempfile.TemporaryDirectory(prefix="egm-source-cache-") as cache:
        cache_path = Path(cache).resolve()
        try:
            cache_path.relative_to(root)
        except ValueError:
            pass
        else:
            raise g.GateError("cache_path", "Private source cache must be outside the task root")
        sys.pycache_prefix = str(cache_path)
        sys.dont_write_bytecode = True
        sys.path.insert(0, str(root))
        loader = unittest.TestLoader()
        try:
            suite = loader.discover(str(root / start_dir), pattern="test*.py", top_level_dir=str(root))
            observed = unittest.TextTestRunner(verbosity=2, resultclass=RecordingResult).run(suite)
            result = {"schema_version": 1, "tests_run": len(observed.records),
                      "tests": list(observed.records.values()),
                      "discovery_errors": observed.discovery_errors + [_detail(e) for e in loader.errors]}
        except Exception as exc:
            result = {"schema_version": 1, "tests_run": 0, "tests": [],
                      "discovery_errors": [_detail("Discovery/run error: " + type(exc).__name__)]}
        g.validate_result(result, task)
        with g.authorized_outputs([_CHILD]):
            g.atomic_write(root, _CHILD, g.canonical(result))
        return 0 if g.result_passes(result, task) else 1


def main(argv=None):
    parser = argparse.ArgumentParser(description="Internal unittest child only")
    parser.add_argument("--child", action="store_true", required=True)
    parser.add_argument("--root", required=True)
    parser.add_argument("--start-dir", required=True)
    parser.add_argument("--result-path", required=True)
    args = parser.parse_args(argv)
    try:
        return _child(args.root, args.start_dir, args.result_path)
    except Exception as exc:
        print("egm child: " + type(exc).__name__ + ": unable to produce valid result", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
