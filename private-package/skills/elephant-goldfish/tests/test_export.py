"""Original temporary fixtures for the standalone public export checker."""
import builtins
import contextlib
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import socket
import stat
import types
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'check_public_export.py'
SPEC = importlib.util.spec_from_file_location('public_export_checker_under_test', SCRIPT)
checker = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = checker
SPEC.loader.exec_module(checker)


class ExportTests(unittest.TestCase):
    @contextlib.contextmanager
    def fixture(self, files=None, staged=True):
        with tempfile.TemporaryDirectory(prefix='original-export-') as temporary:
            base = Path(temporary)
            root = base / 'export'
            root.mkdir()
            files = {'README.md': b'Original invented public documentation.\n'} if files is None else files
            for name, content in files.items():
                target = root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(content)
            allow = base / 'allow.json'
            allow.write_text(json.dumps({'schema_version': 1, 'files': list(files)}), encoding='utf-8')
            index = base / 'staged.json' if staged else None
            if index:
                index.write_text(json.dumps(list(files)), encoding='utf-8')
            yield root, allow, index

    def check(self, fixture, passed):
        result = checker.check_export(*fixture)
        self.assertIs(result.get('passed'), passed, result)
        self.assertEqual(result.get('schema_version'), 1)
        self.assertIsInstance(result.get('files'), list)
        self.assertIsInstance(result.get('checks'), list)
        self.assertIsInstance(result.get('limitations'), list)
        self.assertTrue(result['checks'])
        for entry in result['checks']:
            self.assertIsInstance(entry.get('code'), str)
            self.assertIsInstance(entry.get('passed'), bool)
            self.assertIsInstance(entry.get('detail'), str)
        json.dumps(result, allow_nan=False)
        return result

    def test_valid_exact_export(self):
        files = {'z.txt': b'last\n', 'a/code.py': b'print("original")\n',
                 'README.md': 'Original text: transcript, café, 学习.\n'.encode(),
                 'references/source-guide.md': b'Original guidance\n',
                 'source-catalog.json': b'{}', 'empty.txt': b''}
        with self.fixture(files) as fixture:
            (fixture[0] / 'empty-directory').mkdir()
            git = fixture[0] / '.git'
            git.mkdir()
            (git / 'private.zip').write_bytes(b'ignored git metadata')
            first = self.check(fixture, True)
            self.assertEqual(first, self.check(fixture, True))
            self.assertEqual(first['files'], [
                {'path': name, 'bytes': len(files[name]), 'sha256': hashlib.sha256(files[name]).hexdigest()}
                for name in sorted(files)])
            self.assertTrue(all(row['passed'] for row in first['checks']))
            self.check((fixture[0], fixture[1], None), True)

    def test_missing_extra_and_staged(self):
        for mutation in ('missing', 'extra', 'staged_missing', 'staged_extra', 'duplicate', 'case_duplicate'):
            with self.subTest(mutation=mutation), self.fixture() as fixture:
                root, allow, index = fixture
                if mutation == 'missing':
                    (root / 'README.md').unlink()
                elif mutation == 'extra':
                    (root / '.hidden').write_bytes(b'original')
                else:
                    values = {'staged_missing': [], 'staged_extra': ['README.md', 'extra.txt'],
                              'duplicate': ['README.md', 'README.md'],
                              'case_duplicate': ['README.md', 'readme.md']}[mutation]
                    index.write_text(json.dumps(values), encoding='utf-8')
                self.check(fixture, False)
        for values in ([], ['README.md', 'README.md'], ['README.md', 'readme.md']):
            with self.subTest(allow=values), self.fixture() as fixture:
                fixture[1].write_text(json.dumps({'schema_version': 1, 'files': values}), encoding='utf-8')
                self.check(fixture, False)

    def test_private_paths(self):
        forbidden = ['.egm-private/x.md', 'originals/x.md', 'transcript-segments/x.md',
                     'article-segments/x.md', 'captions.json', 'coverage-map.json',
                     'transcript.cleaned.md', 'article.original.md', 'transcript.original.md',
                     'lecture-slides.original.pdf', 'references/source/x.md', '.git/config']
        forbidden += ['nested/file' + suffix for suffix in ('.pdf', '.zip', '.tar', '.gz', '.7z', '.png', '.jpg', '.jpeg')]
        for name in forbidden:
            for variant in (name, name.upper()):
                with self.subTest(path=variant), self.fixture({variant: b'Original invented bytes'}) as fixture:
                    self.check(fixture, False)
        for name in ('.egm-private', 'originals', 'transcript-segments', 'article-segments', 'references/source'):
            with self.subTest(empty_directory=name), self.fixture() as fixture:
                (fixture[0] / name).mkdir(parents=True)
                self.check(fixture, False)
        with self.fixture({'references/source-guide.md': b'Original guidance', 'source-catalog.json': b'{}',
                           'transcript-guide.md': b'An original guide'}) as fixture:
            self.check(fixture, True)

    def test_strict_json_and_paths(self):
        malformed = [b'', b'{', b'null', b'[]', b'\xff',
                     b'{"schema_version":true,"files":["README.md"]}',
                     b'{"schema_version":1.0,"files":["README.md"]}',
                     b'{"schema_version":2,"files":["README.md"]}',
                     b'{"schema_version":1,"files":null}',
                     b'{"schema_version":1,"files":[null]}',
                     b'{"schema_version":1,"files":["README.md"],"extra":0}',
                     b'{"schema_version":1,"schema_version":1,"files":["README.md"]}',
                     b'{"schema_version":1,"files":["README.md"],"files":["README.md"]}',
                     b'{"schema_version":NaN,"files":["README.md"]}',
                     b'{"schema_version":Infinity,"files":["README.md"]}']
        for content in malformed:
            with self.subTest(metadata=content), self.fixture() as fixture:
                fixture[1].write_bytes(content)
                self.check(fixture, False)
        for content in (b'{}', b'null', b'[null]', b'[true]', b'[NaN]', b'\xff', b'["README.md",]'):
            with self.subTest(staged=content), self.fixture() as fixture:
                fixture[2].write_bytes(content)
                self.check(fixture, False)
        paths = ['', '.', '..', '../outside-secret.txt', '/outside-secret.txt', '//server/file',
                 'C:/file', 'C:file', 'a\\b', 'a//b', 'a/./b', 'a/../b', 'a/',
                 'trailing.', 'a./b', 'white space', 'é.txt', 'line\nfeed', 'nul\x00byte',
                 'CON', 'con.txt', 'PrN.md', 'AUX', 'NUL', 'COM1.txt', 'COM9', 'LPT1', 'lpt9.md',
                 'a/' + 'x' * 1023]
        for path in paths:
            for metadata in ('allow', 'staged'):
                with self.subTest(path=path, metadata=metadata), self.fixture() as fixture:
                    secret = fixture[0].parent / 'outside-secret.txt'
                    secret.write_bytes(b'NEVER_RETURN_OR_READ_EXTERNAL_SECRET')
                    value = {'schema_version': 1, 'files': [path]} if metadata == 'allow' else [path]
                    fixture[1 if metadata == 'allow' else 2].write_text(json.dumps(value), encoding='utf-8')
                    real_open = os.open
                    real_builtin = builtins.open
                    def guarded_open(file, *args, **kwargs):
                        self.assertNotEqual(os.fspath(file), os.fspath(secret))
                        return real_open(file, *args, **kwargs)
                    def guarded_builtin(file, *args, **kwargs):
                        if not isinstance(file, int):
                            self.assertNotEqual(os.fspath(file), os.fspath(secret))
                        return real_builtin(file, *args, **kwargs)
                    with mock.patch('os.open', guarded_open), mock.patch('builtins.open', guarded_builtin), \
                         mock.patch('io.open', guarded_builtin):
                        result = self.check(fixture, False)
                    self.assertNotIn('NEVER_RETURN_OR_READ_EXTERNAL_SECRET', json.dumps(result))
        for position in (1, 2):
            with self.fixture() as fixture:
                original = fixture[position].read_bytes()
                fixture[position].write_bytes(original + b' ' * ((1 << 20) - len(original)))
                self.check(fixture, True)
                with fixture[position].open('ab') as stream:
                    stream.write(b' ')
                self.check(fixture, False)

    def test_links_and_special_files(self):
        for kind in ('file_link', 'directory_link', 'root_link', 'ancestor_link', 'metadata_link',
                     'staged_link', 'git_link', 'hardlink', 'metadata_hardlink', 'case_file', 'case_directory', 'fifo'):
            with self.subTest(kind=kind), self.fixture() as fixture:
                root, allow, index = fixture
                base = root.parent
                secret = base / 'external.txt'
                secret.write_bytes(b'EXTERNAL_SECRET_MUST_NOT_APPEAR')
                if kind == 'file_link':
                    (root / 'README.md').unlink()
                    (root / 'README.md').symlink_to(secret)
                elif kind == 'directory_link':
                    (root / 'linked').symlink_to(base, target_is_directory=True)
                elif kind == 'root_link':
                    link = base / 'root-link'
                    link.symlink_to(root, target_is_directory=True)
                    fixture = (link, allow, index)
                elif kind == 'ancestor_link':
                    link = base / 'ancestor'
                    link.symlink_to(base, target_is_directory=True)
                    fixture = (link / 'export', allow, index)
                elif kind in ('metadata_link', 'staged_link'):
                    target = allow if kind == 'metadata_link' else index
                    saved = base / 'saved.json'
                    target.rename(saved)
                    target.symlink_to(saved)
                elif kind == 'git_link':
                    (root / '.git').symlink_to(base, target_is_directory=True)
                elif kind == 'hardlink':
                    os.link(root / 'README.md', base / 'hard-copy')
                elif kind == 'metadata_hardlink':
                    os.link(allow, base / 'hard-copy')
                elif kind == 'case_file':
                    (root / 'readme.md').write_bytes(b'collision')
                elif kind == 'case_directory':
                    (root / 'Folder').mkdir()
                    (root / 'folder').mkdir()
                elif kind == 'fifo':
                    os.mkfifo(root / 'pipe')
                result = self.check(fixture, False)
                self.assertNotIn('EXTERNAL_SECRET_MUST_NOT_APPEAR', json.dumps(result))
        with self.fixture() as fixture:
            os.mkfifo(fixture[0] / '.git')
            self.check(fixture, False)
        with self.fixture() as fixture:
            fixture[1].unlink()
            fixture[1].mkdir()
            self.check(fixture, False)

    def test_unavailable_and_duplicate_physical_identity(self):
        for kind in ('unavailable', 'duplicate'):
            with self.subTest(identity=kind), self.fixture({'a.txt': b'a', 'b.txt': b'b'}) as fixture:
                original_lstat = Path.lstat
                first_inode = (fixture[0] / 'a.txt').lstat().st_ino
                def altered_lstat(path, *args, **kwargs):
                    info = original_lstat(path, *args, **kwargs)
                    if Path(path) == fixture[0] / 'b.txt':
                        fields = {name: getattr(info, name) for name in
                                  ('st_dev', 'st_ino', 'st_mode', 'st_nlink', 'st_size', 'st_mtime_ns', 'st_ctime_ns')}
                        fields['st_ino'] = 0 if kind == 'unavailable' else first_inode
                        return types.SimpleNamespace(**fields)
                    return info
                with mock.patch.object(Path, 'lstat', altered_lstat):
                    self.check(fixture, False)

    def test_bounds_and_mutation(self):
        with self.fixture({f'f{i:03}.txt': b'x' for i in range(256)}) as fixture:
            self.check(fixture, True)
            value = {'schema_version': 1, 'files': [f'f{i:03}.txt' for i in range(257)]}
            fixture[1].write_text(json.dumps(value), encoding='utf-8')
            self.check(fixture, False)
        with self.fixture() as fixture:
            fixture[2].write_text(json.dumps([f'f{i:03}.txt' for i in range(257)]), encoding='utf-8')
            self.check(fixture, False)
        with self.fixture() as fixture:
            path = fixture[0]
            for _ in range(24):
                path = path / 'd'
                path.mkdir()
            self.check(fixture, True)
            (path / 'd').mkdir()
            self.check(fixture, False)
        with self.fixture() as fixture:
            for i in range(1023):
                (fixture[0] / f'd{i:04}').mkdir()
            with mock.patch('os.listdir', side_effect=AssertionError('must stream scandir')), \
                 mock.patch.object(Path, 'iterdir', side_effect=AssertionError('must stream scandir')):
                self.check(fixture, True)
                (fixture[0] / 'overflow').mkdir()
                self.check(fixture, False)
        maximum_path = '/'.join(['a' * 200] * 5 + ['f' * 19])
        self.assertEqual(len(maximum_path), 1024)
        with self.fixture({maximum_path: b'original boundary'}) as fixture:
            self.check(fixture, True)
        with self.fixture({maximum_path + 'x': b'original boundary'}) as fixture:
            self.check(fixture, False)
        with self.fixture() as fixture:
            for i in range(1025):
                (fixture[0] / f'd{i:04}').mkdir()
            original_scandir = os.scandir
            yielded = []
            class CountedScandir:
                def __init__(self, path):
                    self.inner = original_scandir(path)
                def __enter__(self):
                    return self
                def __exit__(self, *args):
                    self.inner.close()
                def __iter__(self):
                    return self
                def __next__(self):
                    value = next(self.inner)
                    yielded.append(1)
                    if len(yielded) > 1025:
                        raise AssertionError('retained or consumed entry beyond first overflow')
                    return value
                def close(self):
                    self.inner.close()
            with mock.patch('os.scandir', CountedScandir):
                self.check(fixture, False)
            self.assertEqual(len(yielded), 1025)
        with self.fixture({'large.txt': b'x' * (4 << 20)}) as fixture:
            self.check(fixture, True)
            with (fixture[0] / 'large.txt').open('ab') as stream:
                stream.write(b'x')
            self.check(fixture, False)
        files = {f'large{i}.txt': b'x' * (4 << 20) for i in range(4)}
        with self.fixture(files) as fixture:
            self.check(fixture, True)
        files['overflow.txt'] = b'x'
        with self.fixture(files) as fixture:
            self.check(fixture, False)
        mutations = ('extra_file', 'forbidden_path', 'removed_file', 'renamed_directory',
                     'replaced_directory', 'changed_file', 'changed_allowlist', 'changed_staged')
        for mutation in mutations:
            with self.subTest(mutation=mutation), self.fixture() as fixture:
                root, allow, index = fixture
                (root / 'empty').mkdir()
                original_scan = checker._scan_tree
                calls = []
                def changed_scan(*args, **kwargs):
                    result = original_scan(*args, **kwargs)
                    calls.append(1)
                    if len(calls) == 1:
                        if mutation == 'extra_file':
                            (root / 'new.txt').write_bytes(b'new original')
                        elif mutation == 'forbidden_path':
                            (root / 'originals').mkdir()
                        elif mutation == 'removed_file':
                            (root / 'README.md').unlink()
                        elif mutation == 'renamed_directory':
                            (root / 'empty').rename(root / 'renamed')
                        elif mutation == 'replaced_directory':
                            (root / 'empty').rename(root.parent / 'old-empty')
                            (root / 'empty').mkdir()
                        elif mutation == 'changed_file':
                            (root / 'README.md').write_bytes(b'changed original')
                        elif mutation == 'changed_allowlist':
                            allow.write_bytes(allow.read_bytes() + b' ')
                        else:
                            index.write_bytes(index.read_bytes() + b' ')
                    return result
                with mock.patch.object(checker, '_scan_tree', changed_scan):
                    self.check(fixture, False)
                self.assertGreaterEqual(len(calls), 1)

    def test_capture_changes_after_file_read(self):
        for kind in ('content', 'identity', 'metadata'):
            with self.subTest(kind=kind), self.fixture() as fixture:
                root, allow, index = fixture
                target = allow if kind == 'metadata' else root / 'README.md'
                original_read = checker._read_snapshot
                touched = []
                def changed_read(path, *args, **kwargs):
                    result = original_read(path, *args, **kwargs)
                    if Path(path) == target and not touched:
                        touched.append(1)
                        if kind == 'identity':
                            target.rename(root.parent / 'old-file')
                            target.write_bytes(result[0])
                        else:
                            with target.open('ab') as stream:
                                stream.write(b' ')
                    return result
                with mock.patch.object(checker, '_read_snapshot', changed_read):
                    self.check(fixture, False)
                self.assertEqual(len(touched), 1)

    def test_read_only_cli_and_output(self):
        with self.fixture({'README.md': 'Original UTF-8 café 学习\n'.encode()}) as fixture:
            root, allow, index = fixture
            def snapshot():
                return {str(path.relative_to(root.parent)): (path.lstat().st_mode, path.lstat().st_size,
                        path.lstat().st_mtime_ns, path.read_bytes() if path.is_file() else None)
                        for path in root.parent.rglob('*')}
            before = snapshot()
            argv = ['--root', str(root), '--allowlist', str(allow), '--staged-list', str(index)]
            result = subprocess.run([sys.executable, str(SCRIPT), *argv], capture_output=True, timeout=20)
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(result.stdout.decode('utf-8'))
            self.assertTrue(report['passed'])
            self.assertEqual(result.stderr, b'')
            self.assertEqual(before, snapshot())
            help_run = subprocess.run([sys.executable, str(SCRIPT), '--help'], capture_output=True, timeout=20)
            self.assertEqual(help_run.returncode, 0)
            syntax = subprocess.run([sys.executable, str(SCRIPT), '--unknown'], capture_output=True, timeout=20)
            self.assertEqual(syntax.returncode, 2)
            read_fd, write_fd = os.pipe()
            os.close(read_fd)
            try:
                pipe_failure = subprocess.run([sys.executable, str(SCRIPT), *argv],
                                              stdout=write_fd, stderr=subprocess.PIPE, timeout=20)
            finally:
                os.close(write_fd)
            self.assertEqual(pipe_failure.returncode, 1, pipe_failure.stderr)
            launcher = ('import os, runpy, sys; os.close(1); '
                        'sys.argv=sys.argv[1:]; runpy.run_path(sys.argv[0], run_name="__main__")')
            closed_fd = subprocess.run([sys.executable, '-c', launcher, str(SCRIPT), *argv],
                                       capture_output=True, timeout=20)
            self.assertEqual(closed_fd.returncode, 1, closed_fd.stderr)
            real_open = os.open
            real_builtin = builtins.open
            real_io_open = io.open
            def readonly_os_open(path, flags, *args, **kwargs):
                self.assertEqual(flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND), 0)
                return real_open(path, flags, *args, **kwargs)
            def readonly_open(opener):
                def wrapper(file, mode='r', *args, **kwargs):
                    self.assertFalse(any(letter in mode for letter in 'wax+'), mode)
                    return opener(file, mode, *args, **kwargs)
                return wrapper
            with contextlib.ExitStack() as stack:
                stack.enter_context(mock.patch('os.open', readonly_os_open))
                stack.enter_context(mock.patch('builtins.open', readonly_open(real_builtin)))
                stack.enter_context(mock.patch('io.open', readonly_open(real_io_open)))
                for target in ('os.mkdir', 'os.rename', 'os.replace', 'os.unlink', 'os.remove',
                               'os.rmdir', 'os.chmod', 'os.utime', 'os.system', 'subprocess.Popen',
                               'socket.socket', 'socket.create_connection'):
                    stack.enter_context(mock.patch(target, side_effect=AssertionError('read-only contract: ' + target)))
                self.check(fixture, True)
            self.assertEqual(before, snapshot())
            class BrokenOutput:
                def __init__(self, failure):
                    self.buffer = self
                    self.failure = failure
                def write(self, data):
                    if self.failure == 'short':
                        return max(0, len(data) - 1)
                    if self.failure == 'closed':
                        raise ValueError('closed output')
                    if self.failure == 'blocking':
                        raise BlockingIOError('would block')
                    return len(data)
                def flush(self):
                    if self.failure == 'flush':
                        raise OSError('flush failed')
            for failure in ('short', 'closed', 'blocking', 'flush'):
                with self.subTest(stdout=failure), mock.patch('sys.stdout', BrokenOutput(failure)), \
                     mock.patch('sys.stderr', io.StringIO()):
                    self.assertEqual(checker.main(argv), 1)
            (root / 'extra.txt').write_bytes(b'extra original')
            rejected = subprocess.run([sys.executable, str(SCRIPT), *argv], capture_output=True, timeout=20)
            self.assertEqual(rejected.returncode, 1)
            self.assertFalse(json.loads(rejected.stdout.decode('utf-8'))['passed'])
            self.assertTrue(rejected.stderr)
            self.assertLess(len(rejected.stderr), 16384)


if __name__ == '__main__':
    unittest.main()
