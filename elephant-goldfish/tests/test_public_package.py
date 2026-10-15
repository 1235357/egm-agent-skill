"""Bounded public layout checks. Git history and copyright clearance remain manual audits."""
import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[2]
ALLOWLIST = {
    '.gitattributes',
    '.github/workflows/distribution.yml',
    '.gitignore',
    'AGENTS.md',
    'README.md',
    'distribution/build.py',
    'distribution/cli.mjs',
    'distribution/config.json',
    'distribution/layout.json',
    'distribution/lib.mjs',
    'distribution/materialize.mjs',
    'distribution/tests/__init__.py',
    'distribution/tests/test_distribution.py',
    'docs/DISTRIBUTION.md',
    'docs/INSTALLATION.md',
    'elephant-goldfish/SKILL.md',
    'elephant-goldfish/agents/openai.yaml',
    'elephant-goldfish/references/agent-protocol.md',
    'elephant-goldfish/references/evidence-contract.md',
    'elephant-goldfish/references/optional-hook.md',
    'elephant-goldfish/references/self-application.md',
    'elephant-goldfish/references/source-catalog.json',
    'elephant-goldfish/references/source-guide.md',
    'elephant-goldfish/scripts/check_public_export.py',
    'elephant-goldfish/scripts/egm_gate.py',
    'elephant-goldfish/scripts/egm_runner.py',
    'elephant-goldfish/templates/adoption.json',
    'elephant-goldfish/templates/ledger.json',
    'elephant-goldfish/templates/review.json',
    'elephant-goldfish/templates/task.json',
    'elephant-goldfish/tests/__init__.py',
    'elephant-goldfish/tests/test_export.py',
    'elephant-goldfish/tests/test_gate.py',
    'elephant-goldfish/tests/test_public_package.py',
    'elephant-goldfish/tests/test_runner.py',
    'examples/minimal/README.md',
    'examples/self-application/README.md',
    'package.json',
    'plugin.json',
    'public-files.json',
    'schemas/README.md',
}

class PublicPackageTests(unittest.TestCase):
    def actual_public_files(self):
        files=set()
        for path in ROOT.rglob('*'):
            relative=path.relative_to(ROOT)
            if '.git' in relative.parts or '__pycache__' in relative.parts: continue
            self.assertFalse(path.is_symlink(),str(relative))
            if path.is_file(): files.add(relative.as_posix())
        return files

    def test_reviewed_positive_allowlist(self):
        self.assertEqual(self.actual_public_files(),ALLOWLIST)

    def test_public_manifest_exact_reviewed_files(self):
        def unique_object(pairs):
            result={}
            for key,value in pairs:
                self.assertNotIn(key,result,'Duplicate public manifest key')
                result[key]=value
            return result
        def reject_constant(value):
            self.fail('Nonfinite public manifest value: '+value)
        raw=(ROOT/'public-files.json').read_bytes()
        self.assertLessEqual(len(raw),1024*1024)
        manifest=json.loads(raw.decode('utf-8'),object_pairs_hook=unique_object,parse_constant=reject_constant)
        self.assertIs(type(manifest),dict)
        self.assertEqual(set(manifest),{'schema_version','files'})
        self.assertIs(type(manifest['schema_version']),int)
        self.assertEqual(manifest['schema_version'],1)
        files=manifest['files']
        self.assertIs(type(files),list)
        self.assertTrue(files)
        self.assertLessEqual(len(files),256)
        for path in files: self.assertIs(type(path),str)
        self.assertEqual(files,sorted(set(files)))
        self.assertEqual(len(files),len({path.casefold() for path in files}))
        self.assertEqual(set(files),ALLOWLIST)
        self.assertEqual(set(files),self.actual_public_files())

    def test_catalog_contains_metadata_only(self):
        catalog=json.loads((ROOT/'elephant-goldfish/references/source-catalog.json').read_text())
        self.assertEqual(set(catalog),{'schema_version','catalog_id','sources'})
        self.assertEqual({s['id'] for s in catalog['sources']},{'lecture','article'})
        for source in catalog['sources']:
            self.assertEqual(set(source),{'id','sha256','segments'})
            self.assertEqual(len(source['segments']),11 if source['id']=='lecture' else 7)

    def test_templates_do_not_claim_actual_completed_adoption(self):
        adoption=json.loads((ROOT/'elephant-goldfish/templates/adoption.json').read_text())
        self.assertEqual(adoption['status'],'incomplete')
        self.assertEqual(adoption['level'],'operator_attested')

    def test_public_documents_disclose_assurance_limits(self):
        paths=['README.md','elephant-goldfish/references/evidence-contract.md','elephant-goldfish/references/source-guide.md']
        text='\n'.join((ROOT/p).read_text().lower() for p in paths)
        for term in ['operator_attested','tool_observed','host_verified','unittest','source','license']:
            self.assertIn(term,text)
        self.assertTrue('forge' in text or 'forgery' in text or 'unauthenticated' in text)
        self.assertTrue('not bundled' in text or 'not included' in text or 'outside' in text)

if __name__=='__main__': unittest.main()
