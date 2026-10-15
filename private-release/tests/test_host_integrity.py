"""Offline regressions for the observed 1.1.3 host serialization contract.

This is not a host emulator or evidence of a successful hosted update.
"""
import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
PAYLOAD = ROOT / 'private-package'
VERSION = '1.1.3'
EXCLUDED = {'plugin.json', '.codex-plugin/plugin.json', 'private-package-manifest.json'}
CONTENT_DIGEST = '803cede68e9a7f66eff565feecf99b2403da5ed8b7f98a1ba7d8d88418b62442'
HOST_METADATA_HASH = 'd9cb5a5c80fd71522cc455193db3db3364c4a129fce3136aff3499bf0c4fd419'


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def records(files):
    return [{'path': p, 'bytes': len(b), 'sha256': digest(b)} for p, b in sorted(files.items())]


def verify(files):
    if len(files) != 84 or sum(map(len, files.values())) > 16777216:
        raise ValueError('Payload limits')
    if any(len(b) > 4194304 for b in files.values()):
        raise ValueError('Member limit')
    inner = json.loads(files['private-package-manifest.json'])
    expected = records({p: b for p, b in files.items() if p != 'private-package-manifest.json'})
    if inner['files'] != expected or inner['payload_digest'] != digest(canonical(expected)):
        raise ValueError('Raw inventory mismatch')
    if inner['version'] != VERSION or inner['excludes'] != ['private-package-manifest.json']:
        raise ValueError('Inventory identity')
    for p in ('plugin.json', '.codex-plugin/plugin.json'):
        if json.loads(files[p])['version'] != VERSION:
            raise ValueError('Manifest version')
    if digest(files['.codex-plugin/plugin.json']) != HOST_METADATA_HASH:
        raise ValueError('Observed host serialization changed')
    content = [r for r in expected if r['path'] not in EXCLUDED]
    if len(content) != 81 or digest(canonical(content)) != CONTENT_DIGEST:
        raise ValueError('Immutable content changed')


class HostIntegrityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = {p.relative_to(PAYLOAD).as_posix(): p.read_bytes()
                     for p in PAYLOAD.rglob('*') if p.is_file()}

    def test_complete_payload_and_outer_inventory(self):
        verify(self.files)
        outer = json.loads((ROOT / 'private-release/inventory.json').read_bytes())
        self.assertEqual(outer['version'], VERSION)
        self.assertEqual(outer['files'], records(self.files))
        self.assertEqual(sum(map(len, self.files.values())), 16777193)

    def test_current_manifest_format(self):
        raw = self.files['.codex-plugin/plugin.json']
        obj = json.loads(raw)
        self.assertEqual(raw, (json.dumps(obj, indent=2, ensure_ascii=False) + '\n').encode())
        self.assertEqual(list(obj['author']), ['name', 'email'])
        self.assertIsNone(obj['interface']['defaultPrompt'])
        self.assertEqual(obj['interface']['capabilities'], [])
        self.assertNotIn('skills/elephant-goldfish/distribution.json', self.files)

    def test_all_46_images(self):
        prefix = 'skills/elephant-goldfish/private-lecture-visuals/'
        images = {p for p in self.files if p.startswith(prefix) and p.endswith('.jpg')}
        self.assertEqual(images, {prefix + str(i) + '.jpg' for i in range(1, 47)})

    def test_raw_mutation_fails(self):
        for path in ('.codex-plugin/plugin.json',
                     'skills/elephant-goldfish/private-sources/transcript.original.md',
                     'skills/elephant-goldfish/private-lecture-visuals/1.jpg'):
            with self.subTest(path=path):
                changed = dict(self.files)
                changed[path] += b'x'
                with self.assertRaises(ValueError):
                    verify(changed)

    def test_old_serialization_is_not_exempted(self):
        changed = dict(self.files)
        obj = json.loads(changed['.codex-plugin/plugin.json'])
        obj['author'] = {'email': obj['author']['email'], 'name': obj['author']['name']}
        changed['.codex-plugin/plugin.json'] = json.dumps(obj, indent=2).encode()
        self.assertEqual(json.loads(changed['.codex-plugin/plugin.json']),
                         json.loads(self.files['.codex-plugin/plugin.json']))
        with self.assertRaises(ValueError):
            verify(changed)

    def test_automatic_version_bump_breaks_inventory(self):
        changed = dict(self.files)
        for p in ('plugin.json', '.codex-plugin/plugin.json'):
            changed[p] = changed[p].replace(b'"version": "1.1.3"', b'"version": "1.1.4"')
        with self.assertRaises(ValueError):
            verify(changed)

    def test_extra_missing_and_over_limit_fail(self):
        for change in ('extra', 'missing', 'oversize'):
            with self.subTest(change=change):
                changed = dict(self.files)
                if change == 'extra':
                    changed['stale.json'] = b'{}'
                elif change == 'missing':
                    del changed['plugin.json']
                else:
                    changed['plugin.json'] += b' ' * 24
                with self.assertRaises(ValueError):
                    verify(changed)


if __name__ == '__main__':
    unittest.main()
