"""Actual subprocess observations of original synthetic software fixtures."""
import copy
import json
import os
from pathlib import Path
import py_compile
import sys
import shutil
import subprocess
import time
import threading
import unittest
from unittest import mock
from test_gate import G, PACKAGE, Workspace, source_module

R = source_module('egm_runner', PACKAGE/'scripts/egm_runner.py')

class RunnerTests(Workspace):
    def run_case(self, code=None, timeout=5, output_limit=65536):
        if code is not None: self.write('tests/test_subject.py', code)
        self.freeze_implementation()
        receipt = R.run_tests(self.root, 'tests', timeout=timeout, output_limit=output_limit)
        self.assertEqual(receipt, self.read('runs/local/receipt.json'))
        self.assertFalse((self.root/'runs/.lock').exists())
        self.assertLessEqual((self.root/'runs/local/stdout.log').stat().st_size, output_limit)
        self.assertLessEqual((self.root/'runs/local/stderr.log').stat().st_size, output_limit)
        return receipt

    def test_actual_positive_completion_and_receipt_freshness(self):
        receipt = self.run_case()
        self.assertEqual(receipt['classification'], 'passed', receipt)
        report = G.validate_gate(self.root, 'completion'); self.assertTrue(report['passed'], report)
        self.assertEqual(receipt['argv'][1:3], ['-B','-I'])
        self.assertEqual(len(receipt['argv']), 11)
        for key, value in [('validator_sha256', '0'*64), ('runner_sha256', '0'*64),
                           ('origin','imported'), ('assurance','host_verified'), ('exit_code',1)]:
            with self.subTest(key=key):
                altered=copy.deepcopy(receipt); altered[key]=value
                self.write('runs/local/receipt.json', altered); self.rejected('completion')
        altered=copy.deepcopy(receipt); altered['environment']['platform']='fictional-platform'
        self.write('runs/local/receipt.json', altered); self.rejected('completion')
        self.write('runs/local/receipt.json', receipt)
        for path in ('subject.py','tests/test_subject.py'):
            old=(self.root/path).read_bytes(); self.write(path,old+b'\n'); self.rejected('completion'); self.write(path,old)
        self.write('runs/local/stdout.log','edited'); self.rejected('completion')

    def test_opaque_config_freshness(self):
        self.task['config_files']=['config.json']
        self.write('config.json','[null,1.5,{"x":1,"x":2}]')
        self.write('task.json',self.task); self.ready()
        receipt=self.run_case(); self.assertEqual(receipt['classification'],'passed')
        self.write('config.json','[null,1.6,{"x":1,"x":2}]'); self.rejected('completion')

    def test_nonpassing_outcomes(self):
        bodies = {
            'assertion': 'self.fail("synthetic failure")',
            'skip': 'self.skipTest("synthetic skip")',
            'subtest': 'with self.subTest(value=1):\n            self.assertEqual(1, 2)',
            'error': 'raise RuntimeError("synthetic error")',
        }
        for name, body in bodies.items():
            with self.subTest(name=name):
                receipt=self.run_case('import unittest\nclass Subject(unittest.TestCase):\n    def test_value(self):\n        '+body+'\n')
                self.assertEqual(receipt['classification'],'failed',receipt); self.rejected('completion')
        for body in ('self.fail("expected")','self.assertTrue(True)'):
            with self.subTest(expected_failure=body):
                receipt=self.run_case('import unittest\nclass Subject(unittest.TestCase):\n    @unittest.expectedFailure\n    def test_value(self):\n        '+body+'\n')
                self.assertEqual(receipt['classification'],'failed'); self.rejected('completion')

    def test_zero_import_and_fixture_errors(self):
        cases=[ '# Synthetic empty suite\n', 'raise ImportError("synthetic import failure")\n',
            'import unittest\ndef setUpModule():\n    raise RuntimeError("synthetic module setup")\nclass Subject(unittest.TestCase):\n    def test_value(self): pass\n',
            'import unittest\ndef tearDownModule():\n    raise RuntimeError("synthetic module teardown")\nclass Subject(unittest.TestCase):\n    def test_value(self): pass\n',
            'import unittest\nclass Subject(unittest.TestCase):\n    @classmethod\n    def tearDownClass(cls): raise RuntimeError("synthetic class teardown")\n    def test_value(self): pass\n']
        for code in cases:
            with self.subTest(code=code[:60]):
                receipt=self.run_case(code); self.assertEqual(receipt['classification'],'failed'); self.rejected('completion')

    def test_timeout_and_bounded_flood(self):
        receipt=self.run_case('import unittest,time\nclass Subject(unittest.TestCase):\n    def test_value(self): time.sleep(5)\n', timeout=1)
        self.assertTrue(receipt['timed_out']); self.assertEqual(receipt['classification'],'failed')
        receipt=self.run_case('import unittest,sys\nclass Subject(unittest.TestCase):\n    def test_value(self):\n        sys.stdout.write("x" * 8192)\n        sys.stdout.flush()\n', output_limit=1024)
        self.assertTrue(receipt['output_limited']); self.assertEqual(receipt['classification'],'failed')

    def test_cache_temporary_directory_must_be_outside_workspace(self):
        code='import unittest,pathlib\nclass Subject(unittest.TestCase):\n    def test_value(self): pathlib.Path("task-imported.txt").write_text("Synthetic marker")\n'
        with mock.patch.dict(os.environ,{'TMPDIR':str(self.root),'TEMP':str(self.root),'TMP':str(self.root)}):
            receipt=self.run_case(code)
        self.assertEqual(receipt['classification'],'failed')
        self.assertFalse((self.root/'task-imported.txt').exists())

    def test_acceptance_mapping_requires_executed_id(self):
        self.task['acceptance'][0]['test_ids'].append('tests.test_subject.Subject.test_missing')
        self.write('task.json', self.task); self.ready()
        receipt=self.run_case(); self.assertEqual(receipt['classification'],'failed'); self.rejected('completion')

    def test_recursive_test_file_inventory(self):
        self.write('tests/helper.py', 'SYNTHETIC = True\n'); self.freeze_implementation()
        with self.assertRaises(G.GateError): R.run_tests(self.root,'tests',timeout=1)
        self.task['implementation_files'].append('tests/helper.py')
        self.write('task.json', self.task); self.ready(); self.freeze_implementation()
        with self.assertRaises(G.GateError): R.run_tests(self.root,'tests',timeout=1)

    def test_test_tree_entry_and_depth_bounds(self):
        self.freeze_implementation()
        nested=self.root/'tests'
        for _ in range(25): nested=nested/'nested'
        nested.mkdir(parents=True)
        with self.assertRaises(G.GateError): R.run_tests(self.root,'tests',timeout=1)
        shutil.rmtree(self.root/'tests/nested')
        for i in range(1025): self.write('tests/fixture%04d.txt'%i,'')
        with self.assertRaises(G.GateError): R.run_tests(self.root,'tests',timeout=1)

    @unittest.skipUnless(hasattr(os,'symlink'),'symlink unavailable')
    def test_test_tree_symlinks(self):
        self.freeze_implementation()
        (self.root/'tests/alias.py').symlink_to('../subject.py')
        with self.assertRaises(G.GateError): R.run_tests(self.root,'tests',timeout=1)
        (self.root/'tests/alias.py').unlink()
        (self.root/'alias-tests').symlink_to('tests',target_is_directory=True)
        with self.assertRaises(G.GateError): R.run_tests(self.root,'alias-tests',timeout=1)

    def test_duplicate_executed_ids_and_abrupt_exit(self):
        code='import unittest\nclass Subject(unittest.TestCase):\n    def test_value(self): pass\ndef load_tests(loader,tests,pattern):\n    return unittest.TestSuite([Subject("test_value"),Subject("test_value")])\n'
        receipt=self.run_case(code); self.assertEqual(receipt['classification'],'failed')
        receipt=self.run_case('import unittest,os\nclass Subject(unittest.TestCase):\n    def test_value(self): os._exit(0)\n')
        self.assertEqual(receipt['classification'],'failed'); self.rejected('completion')

    def test_test_python_cannot_be_outside_start(self):
        self.task['test_files'].append('outside.py'); self.write('outside.py','# synthetic\n')
        self.write('task.json',self.task); self.ready(); self.freeze_implementation()
        with self.assertRaises(G.GateError): R.run_tests(self.root,'tests',timeout=1)

    def test_stale_timestamp_cache_subject_and_test(self):
        for relative, old, new in [
            ('subject.py', 'VALUE = 1\n', 'VALUE = 2\n'),
            ('tests/test_subject.py', 'import unittest\nclass Subject(unittest.TestCase):\n    def test_value(self): self.assertEqual(1, 1)\n',
             'import unittest\nclass Subject(unittest.TestCase):\n    def test_value(self): self.assertEqual(1, 2)\n')]:
            with self.subTest(relative=relative):
                self.write('subject.py','VALUE = 1\n')
                self.write('tests/test_subject.py','import unittest\nimport subject\nclass Subject(unittest.TestCase):\n    def test_value(self): self.assertEqual(subject.VALUE, 1)\n')
                self.write(relative,old); path=self.root/relative; original_stat=path.stat()
                cache=Path(py_compile.compile(str(path),doraise=True,invalidation_mode=py_compile.PycInvalidationMode.TIMESTAMP))
                cached=cache.read_bytes(); self.assertEqual(len(old),len(new))
                self.write(relative,new); os.utime(path, ns=(original_stat.st_atime_ns,original_stat.st_mtime_ns))
                receipt=self.run_case(); self.assertEqual(receipt['classification'],'failed',receipt)
                self.assertEqual(cache.read_bytes(),cached)

    def test_trusted_sibling_source_bypasses_timestamp_cache(self):
        # Copy only trusted public components into this synthetic workspace.
        installed=self.root/'installed'
        (installed/'scripts').mkdir(parents=True)
        (installed/'references').mkdir()
        for name in ('egm_gate.py','egm_runner.py'):
            shutil.copyfile(PACKAGE/'scripts'/name,installed/'scripts'/name)
        shutil.copyfile(PACKAGE/'references/source-catalog.json',installed/'references/source-catalog.json')
        for name in ('egm_gate.py','egm_runner.py'):
            path=installed/'scripts'/name
            original=path.read_bytes()
            stale=original+b'\nraise RuntimeError("synthetic stale cache executed")\n'
            current=original+b'\n#'+b' '*(len(stale)-len(original)-3)+b'\n'
            self.assertEqual(len(stale),len(current))
            path.write_bytes(stale); st=path.stat()
            cache=Path(py_compile.compile(str(path),doraise=True,invalidation_mode=py_compile.PycInvalidationMode.TIMESTAMP))
            cached=cache.read_bytes(); path.write_bytes(current); os.utime(path,ns=(st.st_atime_ns,st.st_mtime_ns))
            # All three commands must load current source; run-tests also exercises both sibling loaders.
            command=[sys.executable,'-B',str(installed/'scripts/egm_gate.py')]
            for args in (['freeze-implementation'], ['run-tests','--start-dir','tests','--timeout','5']):
                completed=subprocess.run(command+args+['--root',str(self.root)],capture_output=True,timeout=12)
                self.assertEqual(completed.returncode,0,(completed.stdout,completed.stderr))
            self.assertEqual(cache.read_bytes(),cached)

    def test_component_output_paths_are_protected(self):
        installed=self.root/'installed'
        (installed/'scripts').mkdir(parents=True)
        (installed/'references').mkdir()
        for name in ('egm_gate.py','egm_runner.py'):
            shutil.copyfile(PACKAGE/'scripts'/name,installed/'scripts'/name)
        shutil.copyfile(PACKAGE/'references/source-catalog.json',installed/'references/source-catalog.json')
        command=[sys.executable,'-B',str(installed/'scripts/egm_gate.py'),'gate','--root',str(self.root),'--stage','readiness','--output']
        for relative in ('installed/scripts/egm_gate.py','installed/scripts/egm_runner.py','installed/references/source-catalog.json'):
            original=(self.root/relative).read_bytes()
            for output in (relative,relative.upper()):
                completed=subprocess.run(command+[output],capture_output=True,timeout=10)
                self.assertNotEqual(completed.returncode,0,(completed.stdout,completed.stderr))
                self.assertEqual((self.root/relative).read_bytes(),original)

    def test_occupied_lock_preserves_existing_receipt(self):
        self.run_case(); old=(self.root/'runs/local/receipt.json').read_bytes()
        self.write('runs/.lock','c'*32)
        with self.assertRaises(G.GateError): R.run_tests(self.root,'tests',timeout=1)
        self.assertEqual((self.root/'runs/local/receipt.json').read_bytes(),old)
        self.assertEqual((self.root/'runs/.lock').read_text(),'c'*32)

    def test_two_live_runners_do_not_share_lock(self):
        self.write('tests/test_subject.py','import unittest,time\nclass Subject(unittest.TestCase):\n    def test_value(self): time.sleep(0.5)\n')
        self.freeze_implementation()
        outcomes=[]
        def first():
            try: outcomes.append(R.run_tests(self.root,'tests',timeout=3))
            except Exception as exc: outcomes.append(exc)
        thread=threading.Thread(target=first)
        thread.start()
        deadline=time.monotonic()+2
        token=''
        while thread.is_alive() and time.monotonic()<deadline:
            try: token=(self.root/'runs/.lock').read_text()
            except FileNotFoundError: pass
            if len(token)==32: break
            time.sleep(0.005)
        try:
            self.assertEqual(len(token),32)
            with self.assertRaises(G.GateError): R.run_tests(self.root,'tests',timeout=1)
            self.assertEqual((self.root/'runs/.lock').read_text(),token)
        finally:
            thread.join(timeout=5)
        self.assertFalse(thread.is_alive())
        self.assertEqual(len(outcomes),1)
        self.assertIsInstance(outcomes[0],dict,outcomes)
        self.assertEqual(outcomes[0]['classification'],'passed')
        self.assertFalse((self.root/'runs/.lock').exists())

    def test_owned_token_validation_precedes_spawn(self):
        self.freeze_implementation()
        events=[]
        original_gate=G.validate_gate; original_manifest=G.validate_current_manifest
        original_popen=subprocess.Popen
        def gate(*args,**kwargs):
            events.append(('gate',kwargs.get('lock_token')))
            return original_gate(*args,**kwargs)
        def manifest(*args,**kwargs):
            events.append(('manifest',kwargs.get('lock_token')))
            return original_manifest(*args,**kwargs)
        def popen(*args,**kwargs):
            events.append(('spawn',(self.root/'runs/.lock').read_text()))
            return original_popen(*args,**kwargs)
        with mock.patch.object(G,'validate_gate',side_effect=gate), mock.patch.object(G,'validate_current_manifest',side_effect=manifest), mock.patch.object(subprocess,'Popen',side_effect=popen):
            receipt=R.run_tests(self.root,'tests',timeout=5)
        self.assertEqual(receipt['classification'],'passed')
        spawn_index=next(i for i,item in enumerate(events) if item[0]=='spawn')
        token=events[spawn_index][1]
        self.assertRegex(token,r'^[0-9a-f]{32}$')
        for name in ('gate','manifest'):
            before=events[:spawn_index]
            self.assertIn((name,None),before)
            self.assertIn((name,token),before)
            self.assertLess(before.index((name,None)),before.index((name,token)))

    def test_persistence_failure_never_commits_receipt(self):
        self.run_case()
        original=G.atomic_write
        def fail_result(root,relative,data):
            if relative=='runs/local/result.json': raise G.GateError('synthetic_write_failure','Synthetic disk failure')
            return original(root,relative,data)
        with mock.patch.object(G,'atomic_write',side_effect=fail_result):
            with self.assertRaises(G.GateError): R.run_tests(self.root,'tests',timeout=5)
        self.assertFalse((self.root/'runs/local/receipt.json').exists())
        self.rejected('completion')

    def test_mutation_during_run_and_changed_lock(self):
        receipt=self.run_case('import unittest,pathlib\nclass Subject(unittest.TestCase):\n    def test_value(self): pathlib.Path("subject.py").write_text("VALUE = 9\\n")\n')
        self.assertEqual(receipt['classification'],'failed'); self.rejected('completion')
        self.write('tests/test_subject.py','import unittest,pathlib\nclass Subject(unittest.TestCase):\n    def test_value(self): pathlib.Path("runs/.lock").write_text("d"*32)\n')
        self.freeze_implementation()
        with self.assertRaises(G.GateError): R.run_tests(self.root,'tests',timeout=1)
        self.assertEqual((self.root/'runs/.lock').read_text(),'d'*32)

    @unittest.skipUnless(os.name=='posix','POSIX process group behavior')
    def test_descendant_pipe_timeout_is_bounded(self):
        # Synthetic descendant stays in the runner process group and holds inherited pipes.
        code='import unittest,subprocess,sys\nclass Subject(unittest.TestCase):\n    def test_value(self): subprocess.Popen([sys.executable,"-c","import time; time.sleep(5)"])\n'
        started=time.monotonic(); receipt=self.run_case(code,timeout=1)
        self.assertLess(time.monotonic()-started,4)
        self.assertEqual(receipt['classification'],'failed')

if __name__=='__main__': unittest.main()
