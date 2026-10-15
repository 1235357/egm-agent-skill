"""Original synthetic software evidence; no actual source reading or review is claimed."""
import contextlib
import copy
import io
import hashlib
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import types
import unittest
from unittest import mock

PACKAGE = Path(__file__).resolve().parents[1]

def source_module(name, path):
    module = types.ModuleType(name)
    module.__file__ = str(path)
    module.__package__ = ''
    source = path.read_bytes()
    module.__egm_source_sha256__ = hashlib.sha256(source).hexdigest()
    sys.modules[name] = module
    exec(compile(source, str(path), 'exec'), module.__dict__)
    return module

G = source_module('egm_gate', PACKAGE / 'scripts/egm_gate.py')

class Workspace(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='egm-synthetic-')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.task = dict(schema_version=1, task_id='synthetic', main_session_id='main',
            mode='implementation', protocol_id='synthetic-v1', scope='Original synthetic software test',
            authority=dict(level='operator_attested', reference='Synthetic fixture only',
                allowed_actions=['Run isolated synthetic tests'], prohibited_actions=[]),
            design_inputs=[], implementation_files=['subject.py'],
            test_files=['tests/__init__.py', 'tests/test_subject.py'], config_files=[],
            acceptance=[dict(id='A1', pass_condition='Test passes', fail_condition='Test fails',
                test_ids=['tests.test_subject.Subject.test_value'])], stop_conditions=['Stop on failure'])
        catalog = json.loads((PACKAGE / 'references/source-catalog.json').read_text())
        self.adoption = dict(schema_version=1, level='operator_attested', status='complete',
            main_session_id='main', catalog_sha256=G.sha256(G.canonical(catalog)),
            sources=[dict(s, read_segments=s['segments'][:], gaps=[]) for s in catalog['sources']],
            limits='Synthetic parser fixture; does not attest real reading')
        self.write('task.json', self.task)
        self.write('adoption.json', self.adoption)
        self.write('design.md', 'Original synthetic design: compare one integer.\n')
        self.write('concepts.md', 'Original synthetic concept: deterministic equality.\n')
        self.write('subject.py', 'VALUE = 1\n')
        self.write('tests/__init__.py', '')
        self.write('tests/test_subject.py', 'import unittest\nimport subject\nclass Subject(unittest.TestCase):\n    def test_value(self):\n        self.assertEqual(subject.VALUE, 1)\n')
        self.ready()

    def write(self, path, value):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(json.dumps(value).encode() if isinstance(value, (dict, list)) else value.encode() if isinstance(value, str) else value)

    def read(self, path):
        return json.loads((self.root / path).read_text())

    def cli(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = G.main([*args, '--root', str(self.root)])
        return rc, out.getvalue(), err.getvalue()

    def review(self, role, manifest):
        paths = [f['path'] for f in manifest['files'] if f['path'] != 'concepts.md']
        return dict(schema_version=1, report_id=role, task_id='synthetic', role=role,
            target_digest=manifest['digest'], session_id='reviewer-' + role, main_session_id='main',
            context='cold', provenance='operator_attested', provided_inputs=paths, read_inputs=paths[:],
            access_gaps=[], interpretation='Synthetic contract fixture', limits='Not a real review',
            verdict='no_blockers', findings=[])

    def ledger(self, scope, manifest):
        return dict(schema_version=1, task_id='synthetic', scope=scope,
            target_digest=manifest['digest'], decisions=[], conflicts=[])

    def ready(self):
        rc, out, err = self.cli('freeze-design')
        self.assertEqual(rc, 0, (out, err))
        manifest = self.read('design-manifest.json')
        for role in ('comprehension', 'criticism', 'readiness'):
            self.write('reviews/' + role + '.json', self.review(role, manifest))
        self.write('design-ledger.json', self.ledger('design', manifest))
        self.assertTrue(G.validate_gate(self.root, 'readiness')['passed'])

    def freeze_implementation(self):
        rc, out, err = self.cli('freeze-implementation')
        self.assertEqual(rc, 0, (out, err))
        manifest = self.read('implementation-manifest.json')
        self.write('reviews/code.json', self.review('code', manifest))
        self.write('code-ledger.json', self.ledger('code', manifest))
        return manifest

    def rejected(self, stage='readiness'):
        report = G.validate_gate(self.root, stage)
        self.assertIs(report['passed'], False, report)
        self.assertTrue(report['checks'])

class GateTests(Workspace):
    def test_readiness_is_read_only_and_nonexecuting(self):
        before = {str(p): p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        with mock.patch.object(subprocess, 'Popen', side_effect=AssertionError('spawn')), mock.patch.object(socket, 'socket', side_effect=AssertionError('network')), mock.patch.object(G, 'atomic_write', side_effect=AssertionError('write')):
            self.assertTrue(G.validate_gate(self.root, 'readiness')['passed'])
        after = {str(p): p.read_bytes() for p in self.root.rglob('*') if p.is_file()}
        self.assertEqual(before, after)

    def test_design_only_never_completes(self):
        self.task.update(mode='design_only', implementation_files=[], test_files=[], config_files=[])
        self.task['acceptance'][0]['test_ids'] = []
        self.write('task.json', self.task)
        self.ready()
        self.rejected('completion')

    def test_missing_review_and_stale_design(self):
        p = self.root / 'reviews/criticism.json'
        old = p.read_bytes(); p.unlink(); self.rejected(); p.write_bytes(old)
        self.write('design.md', 'Changed synthetic design')
        self.rejected()

    def test_cold_metadata_rejections(self):
        name = 'reviews/readiness.json'; original = self.read(name)
        cases = {'session_id': ['main', 'reviewer-criticism'], 'report_id': ['criticism'],
            'role': ['code'], 'context': ['inherited', 'unknown'], 'provenance': ['host_verified'],
            'access_gaps': [['Missing synthetic file']], 'read_inputs': [['design.md']],
            'provided_inputs': [original['provided_inputs'] + ['concepts.md']],
            'target_digest': ['0' * 64], 'verdict': ['blocked']}
        for key, values in cases.items():
            for value in values:
                with self.subTest(key=key, value=value):
                    changed = copy.deepcopy(original); changed[key] = value
                    self.write(name, changed); self.rejected()
        self.write(name, original)

    def test_adoption_requires_complete_fixed_inventory(self):
        original = copy.deepcopy(self.adoption)
        variants = []
        for field, value in [('status', 'incomplete'), ('catalog_sha256', '0'*64), ('main_session_id', 'other')]:
            x = copy.deepcopy(original); x[field] = value; variants.append(x)
        for field in ('segments', 'read_segments'):
            x = copy.deepcopy(original); x['sources'][0][field].pop(); variants.append(x)
            x = copy.deepcopy(original); x['sources'][0][field].append(x['sources'][0][field][0]); variants.append(x)
        x = copy.deepcopy(original); x['sources'].pop(); variants.append(x)
        x = copy.deepcopy(original); x['sources'][0]['sha256'] = '0'*64; variants.append(x)
        for x in variants:
            with self.subTest(value=x):
                self.write('adoption.json', x)
                rc, _, _ = self.cli('freeze-design')
                if rc == 0:
                    manifest = self.read('design-manifest.json')
                    for role in ('comprehension', 'criticism', 'readiness'):
                        self.write('reviews/'+role+'.json', self.review(role, manifest))
                    self.write('design-ledger.json', self.ledger('design', manifest))
                self.rejected()

    def test_opaque_json_inputs_and_mutation(self):
        self.task['design_inputs'] = ['opaque.json']
        self.write('opaque.json', b'{"duplicate":null,"duplicate":NaN}\xff')
        self.write('task.json', self.task); self.ready()
        self.write('opaque.json', b'changed'); self.rejected()

    def test_closed_task_schema_and_limits(self):
        for key, value in [('phase', 'complete'), ('complete', True), ('schema_version', True),
                           ('schema_version', 2), ('scope', None), ('scope', 'x'*4097),
                           ('mode', 'host_verified'), ('stop_conditions', ['x']*257)]:
            with self.subTest(key=key, value=str(value)[:40]):
                x = copy.deepcopy(self.task); x[key] = value; self.write('task.json', x)
                self.assertNotEqual(self.cli('freeze-design')[0], 0)

    def test_test_tree_scans_incrementally_with_entry_cap(self):
        # Real original fixtures stay small; instrumentation detects eager materialization.
        for i in range(1025): self.write('tests/scan%04d.txt'%i,'')
        original=os.scandir
        observations={'consumed':0,'closed':0}
        class TrackedScan:
            def __init__(self,path): self.iterator=original(path)
            def __iter__(self): return self
            def __next__(self):
                entry=next(self.iterator)
                observations['consumed']+=1
                return entry
            def __enter__(self): return self
            def __exit__(self,*args): self.close()
            def close(self):
                self.iterator.close()
                observations['closed']+=1
        with mock.patch.object(os,'scandir',side_effect=TrackedScan), mock.patch.object(os,'listdir',side_effect=AssertionError('Eager listdir is not count bounded')):
            with self.assertRaises(G.GateError): G.validate_test_tree(self.root,'tests',self.task)
        self.assertEqual(observations['consumed'],1025)
        self.assertEqual(observations['closed'],1)

    def test_manifest_byte_and_file_count_bounds(self):
        # At most 20 MiB of synthetic fixture bytes; no external corpus involved.
        self.task['design_inputs']=['large.txt']
        self.write('large.txt',b'x'*(4*1024*1024+1)); self.write('task.json',self.task)
        self.assertNotEqual(self.cli('freeze-design')[0],0)
        (self.root/'large.txt').unlink()
        self.task['design_inputs']=['item%03d.txt'%i for i in range(129)]
        for path in self.task['design_inputs']: self.write(path,b'')
        self.write('task.json',self.task)
        self.assertNotEqual(self.cli('freeze-design')[0],0)
        for path in self.task['design_inputs']: (self.root/path).unlink()
        self.task['design_inputs']=['part%d.txt'%i for i in range(5)]
        for path in self.task['design_inputs']: self.write(path,b'x'*(4*1024*1024))
        self.write('task.json',self.task)
        self.assertNotEqual(self.cli('freeze-design')[0],0)

    def test_acceptance_ids_and_mapping_schema(self):
        variants=[]
        x=copy.deepcopy(self.task); x['acceptance']*=2; variants.append(x)
        x=copy.deepcopy(self.task); x['acceptance'][0]['id']='contains space'; variants.append(x)
        x=copy.deepcopy(self.task); x['acceptance'][0]['test_ids']=[]; variants.append(x)
        x=copy.deepcopy(self.task); x['acceptance'][0]['test_ids']=['tests.*']; variants.append(x)
        for task in variants:
            self.write('task.json',task)
            self.assertNotEqual(self.cli('freeze-design')[0],0)

    def test_gate_cli_rejection_is_machine_readable(self):
        (self.root/'reviews/readiness.json').unlink()
        rc,out,err=self.cli('gate','--stage','readiness')
        self.assertEqual(rc,1,(out,err))
        self.assertFalse(json.loads(out)['passed'])
        self.assertNotIn('Traceback',out+err)
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as raised:
            G.main(['gate','--root',str(self.root),'--stage','unknown'])
        self.assertEqual(raised.exception.code,2)

    def test_strict_json_parser(self):
        cases = [b'{"a":1,"a":2}', b'{"a":{"b":1,"b":2}}', b'{"a":NaN}', b'{"a":Infinity}',
            b'null', b'[]', b'{"a":1.5}', b'{"a":['+b','.join([b'0']*257)+b']}', b'\xff', b'{"a":'+b'['*26+b'0'+b']'*26+b'}', b'{"x":"'+b'x'*4097+b'"}',
            b'{' + b','.join(('"k%d":0'%i).encode() for i in range(65)) + b'}', b' '*1048577]
        for data in cases:
            with self.subTest(prefix=data[:30]), self.assertRaises(G.GateError): G.load_json_bytes(data)

    def test_ledger_scope_and_dispositions(self):
        self.write('reviews/code.json', b'invalid code evidence')
        self.write('code-ledger.json', {'scope':'code', 'conflicts':['open']})
        self.assertTrue(G.validate_gate(self.root, 'readiness')['passed'])
        review = self.read('reviews/criticism.json')
        finding = dict(id='F1', severity='low', blocking=False, location='design.md',
            evidence='Synthetic omission', consequence='Synthetic consequence', required_action='Explain', uncertainty='None')
        review['findings'] = [finding]; self.write('reviews/criticism.json', review)
        ledger = self.read('design-ledger.json'); self.rejected()
        decision = dict(finding_id='criticism:F1', disposition='resolved_verified', rationale='Synthetic reference checked',
            evidence_paths=['design.md'], owner='operator', authority_reference='Synthetic authority')
        ledger['decisions'] = [decision]; self.write('design-ledger.json', ledger)
        self.assertTrue(G.validate_gate(self.root, 'readiness')['passed'])
        for disposition in ('accepted_for_fix', 'investigate', 'human_decision_needed'):
            decision['disposition'] = disposition; self.write('design-ledger.json', ledger); self.rejected()
        decision['disposition'] = 'risk_accepted'
        for key, value in [('evidence_paths', []), ('evidence_paths', ['subject.py']), ('rationale', '')]:
            x = copy.deepcopy(ledger); x['decisions'][0][key] = value; self.write('design-ledger.json', x); self.rejected()
        self.write('design-ledger.json', ledger)
        finding['blocking'] = True; review['findings'] = [finding]; self.write('reviews/criticism.json', review); self.rejected()
        finding['blocking'] = False; finding['severity'] = 'high'; self.write('reviews/criticism.json', review); self.rejected()

    def test_ledger_exact_decisions_and_conflicts(self):
        review = self.read('reviews/criticism.json')
        review['findings'] = [dict(id=i, severity='low', blocking=False, location='design.md',
            evidence='Synthetic evidence', consequence='Synthetic consequence', required_action='Check', uncertainty='None') for i in ('F1','F2')]
        self.write('reviews/criticism.json', review)
        ledger = self.read('design-ledger.json')
        ledger['decisions'] = [dict(finding_id='criticism:'+i, disposition='resolved_verified', rationale='Synthetic check', evidence_paths=['design.md'], owner='operator', authority_reference='Synthetic') for i in ('F1','F2')]
        self.write('design-ledger.json', ledger)
        self.assertTrue(G.validate_gate(self.root, 'readiness')['passed'])
        for decisions in (ledger['decisions'][:1], ledger['decisions']*2,
                          ledger['decisions']+[dict(ledger['decisions'][0], finding_id='unknown:F1')]):
            changed=copy.deepcopy(ledger); changed['decisions']=decisions
            self.write('design-ledger.json',changed); self.rejected()
        conflict=dict(finding_ids=['criticism:F1','criticism:F2'],status='open',rationale='Synthetic conflict',evidence_paths=['design.md'])
        ledger['conflicts']=[conflict]; self.write('design-ledger.json',ledger); self.rejected()
        conflict['status']='resolved'; self.write('design-ledger.json',ledger)
        self.assertTrue(G.validate_gate(self.root,'readiness')['passed'])
        conflict['finding_ids']=['criticism:F1','code:F1']; self.write('design-ledger.json',ledger); self.rejected()

    def test_casefold_inputs_and_reserved_input_names(self):
        for paths in (['extra.md','EXTRA.md'], ['runs/.LOCK'], ['design-manifest.json']):
            changed=copy.deepcopy(self.task); changed['design_inputs']=paths
            for path in paths:
                if path != 'design-manifest.json': self.write(path,'Synthetic')
            self.write('task.json',changed)
            self.assertNotEqual(self.cli('freeze-design')[0],0)

    def test_invalid_paths(self):
        for value in ('', '../x', '/x', 'C:/x', '//host/x', 'a\\b', 'a//b', './x', 'a/../x', 'a/', 'a.', 'CON', 'nul.json', 'COM1.py', 'a b', 'é', 'a\x00b'):
            with self.subTest(value=value), self.assertRaises(G.GateError): G.validate_relative_path(value)

    def test_output_aliases_and_failure(self):
        for output in ('TASK.JSON', 'task.json', 'runs/.lock', 'runs/.LOCK', '../escaped', 'reviews/code.json'):
            with self.subTest(output=output):
                self.assertNotEqual(self.cli('gate', '--stage', 'readiness', '--output', output)[0], 0)
        self.assertFalse((self.root/'runs/.lock').exists())
        (self.root/'directory').mkdir()
        self.assertNotEqual(self.cli('gate', '--stage', 'readiness', '--output', 'directory')[0], 0)
        rc, text, _ = self.cli('gate', '--stage', 'readiness', '--output', 'report.json')
        self.assertEqual(rc, 0, text)
        self.write('design.md', 'stale'); self.rejected()

    @unittest.skipUnless(hasattr(os, 'symlink'), 'symlink unavailable')
    def test_symlink_root_ancestor_inputs_and_outputs(self):
        with tempfile.TemporaryDirectory(prefix='egm-links-') as td:
            alias = Path(td)/'alias'; alias.symlink_to(self.root, target_is_directory=True)
            self.assertFalse(G.validate_gate(alias, 'readiness')['passed'])
            self.assertFalse(G.validate_gate(alias/'tests', 'readiness')['passed'])
        (self.root/'alias.md').symlink_to('design.md')
        with self.assertRaises(G.GateError): G.safe_read(self.root, 'alias.md')
        (self.root/'output.json').symlink_to('design.md')
        self.assertNotEqual(self.cli('gate', '--stage', 'readiness', '--output', 'output.json')[0], 0)

    @unittest.skipUnless(hasattr(os, 'link'), 'hardlinks unavailable')
    def test_hardlink_input_and_output(self):
        os.link(self.root/'concepts.md', self.root/'alias.md'); self.rejected()
        (self.root/'alias.md').unlink()
        os.link(self.root/'design.md', self.root/'output.json')
        self.assertNotEqual(self.cli('gate', '--stage', 'readiness', '--output', 'output.json')[0], 0)

    @unittest.skipUnless(hasattr(os, 'mkfifo'), 'FIFO unavailable')
    def test_special_file_rejected_without_opening(self):
        os.mkfifo(self.root/'fifo')
        with self.assertRaises(G.GateError): G.safe_read(self.root, 'fifo')

    def test_unsupported_identity_and_detected_replacement(self):
        original=os.fstat
        def changed(fd):
            value=original(fd)
            attributes={key:getattr(value,key) for key in dir(value) if key.startswith('st_')}
            attributes['st_ino']=0
            return types.SimpleNamespace(**attributes)
        with mock.patch.object(os,'fstat',side_effect=changed):
            with self.assertRaises(G.GateError): G.safe_read(self.root,'concepts.md')
        calls=[0]
        def raced(fd):
            value=original(fd); calls[0]+=1
            attributes={key:getattr(value,key) for key in dir(value) if key.startswith('st_')}
            attributes['st_mtime_ns']+=calls[0]
            return types.SimpleNamespace(**attributes)
        with mock.patch.object(os,'fstat',side_effect=raced):
            with self.assertRaises(G.GateError): G.safe_read(self.root,'concepts.md')

    def test_explicit_base_inputs_are_deduplicated_across_groups(self):
        self.task['design_inputs']=['task.json','adoption.json','concepts.md','design.md']
        self.task['implementation_files'].append('design.md')
        self.write('task.json',self.task); self.ready()
        manifest=self.freeze_implementation()
        paths=[item['path'] for item in manifest['files']]
        self.assertEqual(len(paths),len(set(paths)))
        self.assertEqual(paths.count('design.md'),1)

    def test_freeze_recaptures_readiness_reviews_before_commit(self):
        original=G._build
        def mutate_after_build(root,kind):
            result=original(root,kind)
            if kind=='implementation':
                review=self.read('reviews/readiness.json'); review['interpretation']='Changed synthetic review'
                self.write('reviews/readiness.json',review)
            return result
        with mock.patch.object(G,'_build',side_effect=mutate_after_build):
            self.assertNotEqual(self.cli('freeze-implementation')[0],0)
        self.assertFalse((self.root/'implementation-manifest.json').exists())
        write=G.atomic_write
        def mutate_at_commit(root,relative,data):
            if relative=='implementation-manifest.json':
                review=self.read('reviews/criticism.json'); review['interpretation']='Changed at commit'
                self.write('reviews/criticism.json',review)
            return write(root,relative,data)
        with mock.patch.object(G,'atomic_write',side_effect=mutate_at_commit):
            rc,out,err=self.cli('freeze-implementation')
        self.assertNotEqual(rc,0,(out,err))
        self.assertFalse(json.loads(out)['passed'])

    def test_manifest_closed_exact_and_digest_validation(self):
        original=self.read('design-manifest.json')
        variants=[]
        x=copy.deepcopy(original); x['digest']='A'*64; variants.append(x)
        x=copy.deepcopy(original); x['files'].pop(); variants.append(x)
        x=copy.deepcopy(original); x['files'].append(x['files'][0]); variants.append(x)
        x=copy.deepcopy(original); x['files'][0]['bytes']=True; variants.append(x)
        x=copy.deepcopy(original); x['complete']=True; variants.append(x)
        for value in variants:
            with self.subTest(value=value):
                self.write('design-manifest.json',value); self.rejected()

    def test_lock_owned_token_and_freeze_rejection(self):
        token = 'a'*32; self.write('runs/.lock', token)
        self.rejected()
        self.assertTrue(G.validate_gate(self.root, 'readiness', lock_token=token)['passed'])
        self.assertFalse(G.validate_gate(self.root, 'readiness', lock_token='b'*32)['passed'])
        self.assertNotEqual(self.cli('freeze-design')[0], 0)
        self.assertEqual((self.root/'runs/.lock').read_text(), token)

if __name__ == '__main__': unittest.main()
