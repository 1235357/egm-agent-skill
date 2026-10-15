"""Independent offline acceptance oracles using actual files and CLI processes.

Synthetic versions and fault records below are software fixtures, never evidence
of real source adoption, external publication, or Windows capability on Linux.
"""
import base64
import ctypes
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath, PureWindowsPath
import re
import shutil
import stat
import subprocess
import sys
import tarfile
import tempfile
import time
import types
import unittest
import urllib.parse
from unittest import mock
import zipfile

ROOT = Path(__file__).resolve().parents[2]
COMMIT = 'c186b5c941b9ed40d97d9b98f9b751ea31014526'
SKILL = 'elephant-goldfish'
LOCK = '.egm-elephant-goldfish.lock'
PINS = {
 'elephant-goldfish/scripts/egm_gate.py': '80a76da218ef09a27a436fbf93e775d2b43895f357ef46eaa78fc7f0d894be62',
 'elephant-goldfish/scripts/egm_runner.py': 'a39388bdf55730cce5d4649281929099362adaad85302a54db71f7cf5aead0e4',
 'elephant-goldfish/references/source-catalog.json': '42f0a6c44dd8f1b83edacc20d778293cd602e13f367db71f80ecdfa148f35509',
}
# Literal reviewed set: not derived from the candidate's own allowlist.
EXPECTED = set('''.gitattributes
.github/workflows/distribution.yml
.gitignore
AGENTS.md
README.md
distribution/build.py
distribution/cli.mjs
distribution/config.json
distribution/layout.json
distribution/lib.mjs
distribution/materialize.mjs
distribution/tests/__init__.py
distribution/tests/test_distribution.py
docs/DISTRIBUTION.md
docs/INSTALLATION.md
elephant-goldfish/SKILL.md
elephant-goldfish/agents/openai.yaml
elephant-goldfish/references/agent-protocol.md
elephant-goldfish/references/evidence-contract.md
elephant-goldfish/references/optional-hook.md
elephant-goldfish/references/self-application.md
elephant-goldfish/references/source-catalog.json
elephant-goldfish/references/source-guide.md
elephant-goldfish/scripts/check_public_export.py
elephant-goldfish/scripts/egm_gate.py
elephant-goldfish/scripts/egm_runner.py
elephant-goldfish/templates/adoption.json
elephant-goldfish/templates/ledger.json
elephant-goldfish/templates/review.json
elephant-goldfish/templates/task.json
elephant-goldfish/tests/__init__.py
elephant-goldfish/tests/test_export.py
elephant-goldfish/tests/test_gate.py
elephant-goldfish/tests/test_public_package.py
elephant-goldfish/tests/test_runner.py
examples/minimal/README.md
examples/self-application/README.md
package.json
plugin.json
public-files.json
schemas/README.md'''.splitlines())
SKILL_INPUTS = {p for p in EXPECTED if p.startswith(SKILL + '/') and not p.endswith('/test_public_package.py')}
NPM_INPUTS = SKILL_INPUTS | {SKILL + '/tests/test_public_package.py', 'examples/self-application/README.md', 'README.md', 'public-files.json', 'package.json', 'plugin.json', 'distribution/config.json', 'distribution/layout.json', 'distribution/lib.mjs', 'distribution/cli.mjs', 'distribution/materialize.mjs', 'distribution/build.py', 'docs/INSTALLATION.md', 'docs/DISTRIBUTION.md'}


def canonical(value, newline=True):
    return (json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False) + ('\n' if newline else '')).encode()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def inventory(root):
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob('*') if p.is_file() and not p.is_symlink()}


def records(files):
    return [dict(path=p, bytes=len(b), sha256=sha(b)) for p, b in sorted(files.items())]


def module_at(name, path):
    module = types.ModuleType(name)
    module.__file__ = str(path)
    sys.modules[name] = module
    exec(compile(path.read_bytes(), str(path), 'exec'), module.__dict__)
    return module


class DistributionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory(prefix='egm-distribution-offline-')
        cls.addClassCleanup(cls.temp.cleanup)
        cls.base = Path(cls.temp.name)
        cls.counter = 0
        cls.node = shutil.which('node')
        if not cls.node:
            raise AssertionError('Required Node 24 toolchain unavailable')
        cls.env = {k: os.environ[k] for k in ('PATH', 'SystemRoot', 'SYSTEMROOT', 'WINDIR', 'COMSPEC', 'PATHEXT') if k in os.environ}
        cls.env.update(HOME=str(cls.base), USERPROFILE=str(cls.base), TMPDIR=str(cls.base), TEMP=str(cls.base), TMP=str(cls.base), PYTHONDONTWRITEBYTECODE='1', NO_COLOR='1')
        cls.builder = module_at('egm_distribution_builder_test', ROOT / 'distribution/build.py')
        cls.source = cls.base / 'source'
        cls.source.mkdir()
        for relative in sorted(EXPECTED):
            target = cls.source / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes((ROOT / relative).read_bytes())
        cls.out = cls.base / 'release-a'
        cls.builder.build(cls.source, cls.out, COMMIT)
        cls.skill_archive = cls.out / 'elephant-goldfish-1.1.0.skill.zip'
        with zipfile.ZipFile(cls.skill_archive) as z:
            cls.skill_files = {n[len(SKILL)+1:]: z.read(n) for n in z.namelist()}

    def fresh(self, name='case'):
        type(self).counter += 1
        p = self.base / (name + '-' + str(self.counter))
        p.mkdir()
        return p

    def clone(self, version=None):
        p = self.fresh('source')
        for rel in sorted(EXPECTED):
            dest = p / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes((self.source / rel).read_bytes())
        if version is not None:
            for rel in ('package.json', 'plugin.json', 'distribution/config.json'):
                obj = json.loads((p / rel).read_bytes())
                obj['version'] = version
                (p / rel).write_bytes(canonical(obj))
        return p

    def process(self, argv, cwd=None, timeout=10, env=None):
        p = subprocess.run([str(a) for a in argv], cwd=cwd or self.base, env=env or self.env,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout)
        self.assertLessEqual(len(p.stdout), 1024 * 1024)
        self.assertLessEqual(len(p.stderr), 1024 * 1024)
        return p

    def cli(self, command, target=None, source=None, extra=(), success=True):
        args = [self.node, (source or self.source) / 'distribution/cli.mjs', command]
        if target is not None:
            args += ['--target', target]
        p = self.process(args + list(extra))
        if success:
            self.assertEqual(p.returncode, 0, (p.stdout, p.stderr))
        else:
            self.assertNotEqual(p.returncode, 0, (p.stdout, p.stderr))
        if command in ('--help', '--version') and success:
            return p, None
        obj = json.loads(p.stdout)
        self.assertEqual(set(obj), {'schema_version', 'ok', 'command', 'status', 'version', 'target', 'code', 'detail', 'transaction', 'backup'})
        self.assertLessEqual(len(obj['detail'].encode()), 2048)
        self.assertEqual(obj['ok'], p.returncode == 0)
        return p, obj

    def installed(self, source=None):
        target = self.fresh('skills target 空间')
        self.cli('install', target, source)
        return target

    def assert_receipt(self, live, version):
        files = inventory(live)
        receipt = json.loads(files.pop('.egm-install.json'))
        self.assertEqual(receipt['version'], version)
        self.assertEqual(receipt['files'], records(files))
        self.assertEqual(receipt['payload_manifest_sha256'], sha(files['distribution.json']))
        self.assertEqual(receipt['manager'], 'egm-agent-skill')
        manifest = json.loads(files['distribution.json'])
        self.assertEqual(manifest['files'], records({p:b for p,b in files.items() if p != 'distribution.json'}))
        return receipt

    def test_reproducible_build(self):
        other = self.base / 'release-b'
        self.builder.build(self.source, other, COMMIT)
        expected = {'elephant-goldfish-1.1.0.skill.zip', 'egm-agent-skill-1.1.0.plugin.zip', 'egm-agent-skill-1.1.0.tgz', 'release-manifest.json', 'SHA256SUMS'}
        self.assertEqual(set(inventory(self.out)), expected)
        expected_dirs={''}|{'/'.join(path.split('/')[:n]) for path in EXPECTED for n in range(1,len(path.split('/')))}
        self.assertEqual(self.builder.expected_source_directories(sorted(EXPECTED)),expected_dirs)
        # Path-flavor regression, not native Windows filesystem evidence.
        with mock.patch.object(self.builder,'Path',PureWindowsPath):
            self.assertEqual(self.builder.expected_source_directories(sorted(EXPECTED)),expected_dirs)
        self.assertTrue(all('\\' not in p for p in expected_dirs))
        self.assertEqual(inventory(self.out), inventory(other))
        before = inventory(self.out)
        for dest in (self.out, self.source / 'output', self.source.parent):
            with self.subTest(dest=dest), self.assertRaises(Exception):
                self.builder.build(self.source, dest, COMMIT)
        self.assertEqual(inventory(self.out), before)
        changed = self.clone()
        (changed / 'README.md').write_bytes((changed / 'README.md').read_bytes() + b'\nSynthetic fixture.\n')
        mutated = self.base / 'release-mutated'
        self.builder.build(changed, mutated, COMMIT)
        a = json.loads((self.out / 'release-manifest.json').read_bytes())
        b = json.loads((mutated / 'release-manifest.json').read_bytes())
        self.assertNotEqual(a['source_digest'], b['source_digest'])
        self.assertEqual(a['source_digest'], sha(canonical(a['source_files'], False)))
        # An observable competing destination at the final check is preserved.
        destination=self.base/'appearing-output'; real=self.builder.os.path.lexists; count=0
        def appearing(path):
            nonlocal count
            if Path(path)==destination:
                count+=1
                if count==2:
                    destination.mkdir();(destination/'foreign').write_bytes(b'preserve')
            return real(path)
        with mock.patch.object(self.builder.os.path,'lexists',appearing),self.assertRaises(Exception):
            self.builder.build(self.source,destination,COMMIT)
        self.assertEqual(inventory(destination),{'foreign':b'preserve'})

    def test_artifact_inventories(self):
        expected_skill = {p[len(SKILL)+1:] for p in SKILL_INPUTS} | {'references/verification-record.md', 'distribution.json'}
        self.assertEqual(set(self.skill_files), expected_skill)
        with zipfile.ZipFile(self.out / 'egm-agent-skill-1.1.0.plugin.zip') as z:
            plugin = {n: z.read(n) for n in z.namelist()}
        self.assertEqual(plugin, {'plugin.json': (self.source / 'plugin.json').read_bytes(), **{'skills/'+SKILL+'/'+p:b for p,b in self.skill_files.items()}})
        with tarfile.open(self.out / 'egm-agent-skill-1.1.0.tgz') as t:
            npm = {m.name.removeprefix('package/'): t.extractfile(m).read() for m in t.getmembers()}
        self.assertEqual(set(npm), NPM_INPUTS | {'distribution/provenance.json'})
        for path in NPM_INPUTS:
            self.assertEqual(npm[path], (self.source / path).read_bytes(), path)
        for path, digest in PINS.items():
            self.assertEqual(sha(self.skill_files[path[len(SKILL)+1:]]), digest)
        for path in (self.skill_archive, self.out / 'egm-agent-skill-1.1.0.plugin.zip'):
            with zipfile.ZipFile(path) as z:
                self.assertEqual(z.namelist(), sorted(z.namelist()))
                for i in z.infolist():
                    self.assertEqual(i.date_time, (1980, 1, 1, 0, 0, 0))
                    self.assertEqual(i.compress_type, zipfile.ZIP_STORED)
                    self.assertEqual(i.external_attr >> 16, stat.S_IFREG | 0o644)
                    self.assertEqual(i.extra + i.comment, b'')
        self.assertIn(b'references/verification-record.md', self.skill_files['SKILL.md'])
        self.assertIn((COMMIT + '/elephant-goldfish/tests/test_public_package.py').encode(), self.skill_files['references/verification-record.md'])
        # Independent closure check for every inline link in delivered Markdown.
        for path, data in self.skill_files.items():
            if not path.endswith('.md'):
                continue
            for destination in re.findall(r'\]\(([^\s)]+)\)', data.decode('utf-8')):
                if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', destination):
                    self.assertTrue(destination.startswith('https://'), destination)
                    continue
                destination = urllib.parse.unquote(destination)
                target, _, fragment = destination.partition('#')
                self.assertNotIn('?', target)
                normalized = os.path.normpath(str(Path(path).parent / target)).replace('\\', '/') if target else path
                self.assertFalse(normalized.startswith('../'), normalized)
                self.assertIn(normalized, self.skill_files)
                if fragment:
                    text = self.skill_files[normalized].decode()
                    headings = re.findall(r'^#{1,6}\s+(.+?)\s*#*$', text, re.M)
                    anchors = [re.sub(r'[^a-z0-9 _-]', '', h.lower()).replace(' ', '-') for h in headings]
                    self.assertTrue(fragment in anchors or ('id="'+fragment+'"') in text or ('name="'+fragment+'"') in text, (path, destination))
        for bad in ('[escape](../../outside.md)', '[missing](references/missing.md)', '[fragment](references/source-guide.md#nonexistent-anchor)', '[encoded](%2e%2e/secret)', '[scheme](javascript:alert)', '[reference][bad]\n\n[bad]: ../../secret', '[query](references/source-guide.md?x=1)', '[shortcut]\n\n[shortcut]: ../../outside', '<file:///outside>', '[double](%252e%252e/secret)'):
            source = self.clone()
            p = source / SKILL / 'SKILL.md'
            p.write_bytes(p.read_bytes() + ('\n'+bad+'\n').encode())
            self.cli('install', self.fresh(), source, success=False)

    def test_privacy_and_archive_boundaries(self):
        source = self.clone()
        (source / 'private-lecture.txt').write_text('Private fixture sentinel')
        with self.assertRaises(Exception):
            self.builder.build(source, self.base / 'private-output', COMMIT)
        for mutation in ('symlink', 'hardlink', 'oversize', 'utf8', 'duplicate-json'):
            source = self.clone()
            p = source / SKILL / 'SKILL.md'
            if mutation in ('symlink', 'hardlink'):
                external = self.fresh() / 'outside'
                external.write_bytes(p.read_bytes())
                p.unlink()
                try:
                    os.symlink(external, p) if mutation == 'symlink' else os.link(external, p)
                except OSError as e:
                    self.fail('Required file identity capability unavailable: '+str(e))
            elif mutation == 'oversize':
                p.write_bytes(b'x' * (4*1024*1024+1))
            elif mutation == 'utf8':
                p.write_bytes(p.read_bytes() + b'\xff')
            else:
                p = source / 'distribution/config.json'
                p.write_bytes(p.read_bytes().replace(b'{', b'{"schema_version":1,', 1))
            self.cli('install', self.fresh(), source, success=False)
        # Real filesystem sparse fixtures cover both source-only and shipped input.
        for relative in ('distribution/tests/__init__.py','README.md'):
            source=self.clone();p=source/relative
            with p.open('wb') as f: f.truncate(8192)
            self.assertTrue(hasattr(p.stat(),'st_blocks'),'UNSUPPORTED: allocation metadata unavailable')
            self.assertLess(p.stat().st_blocks*512,p.stat().st_size,'UNSUPPORTED: filesystem did not create an underallocated file')
            out=self.base/('sparse-output-'+str(self.counter));before=inventory(source)
            with self.assertRaises(self.builder.BuildError) as failure:self.builder.build(source,out,COMMIT)
            self.assertEqual(failure.exception.code,'E_PATH');self.assertRegex(str(failure.exception).lower(),'sparse|allocat')
            self.assertFalse(out.exists());self.assertEqual(inventory(source),before)
            if relative=='README.md':
                t=self.fresh();(t/'sentinel').write_bytes(b'preserve');before=inventory(t)
                p,result=self.cli('install',t,source,success=False)
                self.assertEqual((p.returncode,result['code']),(3,'E_PATH'));self.assertEqual(inventory(t),before)
        # Explicitly synthetic metadata probes supplement, never replace, native CI.
        for attributes,tag in ((0x400,0),(0,0xA0000003)):
            metadata=types.SimpleNamespace(st_file_attributes=attributes,st_reparse_tag=tag)
            with self.assertRaises(self.builder.BuildError) as failure:self.builder.reject_reparse(metadata)
            self.assertEqual(failure.exception.code,'E_PATH')
        for missing in (None,-1):
            metadata=types.SimpleNamespace(st_file_attributes=0,st_size=1)
            if missing is not None:metadata.st_blocks=missing
            with self.assertRaises(self.builder.BuildError) as failure:self.builder.reject_sparse(metadata)
            self.assertEqual(failure.exception.code,'E_PATH')
        t=self.fresh();(t/'sentinel').write_bytes(b'unchanged');before=inventory(t)
        injection="const lst=wrapped.lstatSync;wrapped.lstatSync=(p,...a)=>{const st=lst(p,...a);if(st.isFile())Object.defineProperty(st,'blocks',{value:undefined});return st;};"
        p=self.harness(self.source,t,'install',injection)
        self.assertEqual(p.returncode,3,(p.stdout,p.stderr));self.assertEqual(json.loads(p.stdout)['code'],'E_PLATFORM');self.assertEqual(inventory(t),before)
        # Real counterexample: a hole can coexist with allocation >= logical size.
        source=self.clone();counterexample=source/'distribution/tests/__init__.py'
        with counterexample.open('wb') as f:f.write(b'X');f.truncate(8192)
        libc=ctypes.CDLL(None,use_errno=True)
        self.assertTrue(hasattr(libc,'fallocate'),'Required controlled Linux allocation probe unavailable')
        fallocate=libc.fallocate;fallocate.argtypes=[ctypes.c_int,ctypes.c_int,ctypes.c_longlong,ctypes.c_longlong];fallocate.restype=ctypes.c_int
        with counterexample.open('r+b') as f:
            rc=fallocate(f.fileno(),1,16384,16384)  # KEEP_SIZE allocation beyond EOF.
            self.assertEqual(rc,0,('Controlled preallocation probe unavailable',ctypes.get_errno()))
            self.assertTrue(hasattr(os,'SEEK_HOLE'),'Required hole observation unavailable')
            hole=os.lseek(f.fileno(),0,os.SEEK_HOLE)
        st=counterexample.stat();self.assertLess(hole,st.st_size);self.assertGreaterEqual(st.st_blocks*512,st.st_size)
        expected_bytes=counterexample.read_bytes();data,_=self.builder.read_file(counterexample)
        self.assertEqual(data,expected_bytes)
        captured,_=self.builder.capture_source(source)
        self.assertEqual(captured['distribution/tests/__init__.py'],expected_bytes)
        # Acceptance here is bounded content hashing, never a hole-free certificate.
        self.assertEqual(sha(captured['distribution/tests/__init__.py']),sha(expected_bytes))
        unsafe = ('../outside', '/absolute', 'C:/drive', 'a\\b', 'CON', 'aux.txt', 'a/'*25+'x')
        for name in unsafe:
            with self.subTest(path=name), self.assertRaises(Exception):
                self.builder.validate_path(name)
        cases = [[('../outside', b'x')], [('/absolute', b'x')], [('CON', b'x')], [('a', b'1'), ('a', b'2')], [('A', b'1'), ('a', b'2')], [('A/x',b'1'),('a/y',b'2')], [('x',b'1'),('x/y',b'2')], [('a/'*25+'x', b'x')], [('x', b'x'*(4*1024*1024+1))], [('f'+str(i), b'') for i in range(257)]]
        for index, entries in enumerate(cases):
            path = self.fresh() / 'unsafe.zip'
            with zipfile.ZipFile(path, 'w') as z:
                for name, data in entries:
                    info=zipfile.ZipInfo(SKILL+'/'+name)
                    info.create_system=3
                    info.external_attr=(stat.S_IFREG|0o644)<<16
                    z.writestr(info, data)
            with self.subTest(archive=index), self.assertRaises(Exception):
                self.builder.validate_zip(path)
        for names in (('package/../outside',),('/absolute',),('other/x',),('package/CON',),('package/x','package/x'),('package/A/x','package/a/y'),('package/x','package/x/y')):
            p=self.fresh()/'names.tgz'
            with tarfile.open(p,'w:gz',format=tarfile.USTAR_FORMAT) as t:
                for name in names:
                    entry=tarfile.TarInfo(name);entry.size=1;t.addfile(entry,io.BytesIO(b'x'))
            with self.subTest(tar_names=names),self.assertRaises(Exception):self.builder.validate_tar(p)
        p=self.fresh()/'oversize.zip';p.write_bytes(self.skill_archive.read_bytes()+b'0'*(20*1024*1024))
        with self.assertRaises(Exception):self.builder.validate_zip(p)
        for kind in (tarfile.SYMTYPE, tarfile.LNKTYPE, tarfile.FIFOTYPE, tarfile.GNUTYPE_SPARSE, b'Z', tarfile.XHDTYPE):
            p = self.fresh() / 'unsafe.tgz'
            with tarfile.open(p, 'w:gz', format=tarfile.USTAR_FORMAT) as t:
                entry = tarfile.TarInfo('package/unsafe')
                entry.type = kind
                entry.linkname = '../outside' if kind in (tarfile.SYMTYPE, tarfile.LNKTYPE) else ''
                t.addfile(entry)
            with self.subTest(tar_type=kind), self.assertRaises(Exception):
                self.builder.validate_tar(p)

    def test_plugin_and_npm_contracts(self):
        package = json.loads((self.source / 'package.json').read_bytes())
        self.assertEqual(package['license'], 'UNLICENSED')
        for key in ('scripts', 'dependencies', 'devDependencies', 'optionalDependencies', 'peerDependencies'):
            self.assertNotIn(key, package)
        self.assertEqual(package['bin'], {'egm-skill': 'distribution/cli.mjs'})
        self.assertEqual(set(package['files']), (NPM_INPUTS - {'package.json'}) | {'distribution/provenance.json'})
        self.assertEqual(package['engines']['node'], '>=24')
        for field in ('scripts','dependencies','devDependencies','optionalDependencies','peerDependencies'):
            source=self.clone();p=source/'package.json';obj=json.loads(p.read_bytes());obj[field]={};p.write_bytes(canonical(obj))
            self.cli('install',self.fresh(),source,success=False)
        plugin = json.loads((self.source / 'plugin.json').read_bytes())
        self.assertEqual(set(plugin), {'$schema', 'name', 'version', 'description', 'repository'})
        self.assertEqual(plugin['name'], 'egm-agent-skill')
        prefix = self.fresh('npm-local')
        env = dict(self.env)
        for name in ('userconfig', 'globalconfig'):
            p = prefix / name
            p.write_bytes(b'')
            env['npm_config_'+name] = str(p)
        env.update(npm_config_cache=str(prefix/'cache'), npm_config_audit='false', npm_config_fund='false', npm_config_offline='true')
        node, npm_cli = self.builder.toolchain()
        self.assertTrue(str(npm_cli).replace('\\', '/').endswith('/npm/bin/npm-cli.js'))
        p = self.process([node, npm_cli, 'install', '--offline', '--ignore-scripts', '--no-audit', '--no-fund', '--package-lock=false', '--prefix', prefix, self.out/'egm-agent-skill-1.1.0.tgz'], env=env)
        self.assertEqual(p.returncode, 0, (p.stdout, p.stderr))
        installed_package = prefix / 'node_modules/egm-agent-skill'
        for option in ('--help','--version'):
            p=self.process([prefix/'node_modules/.bin/egm-skill',option]);self.assertEqual(p.returncode,0,(p.stdout,p.stderr));self.assertTrue(p.stdout)
        target = self.installed(installed_package)
        files = inventory(target/SKILL)
        files.pop('.egm-install.json')
        self.assertEqual(files, self.skill_files)
        receipt = self.assert_receipt(target/SKILL, '1.1.0')
        self.assertEqual(receipt['source_commit'], COMMIT)
        self.assertEqual(receipt['provenance_kind'], 'release')
        # Cross-inventory consistency is independent of the outer digest.
        pristine=json.loads((installed_package/'distribution/provenance.json').read_bytes())
        for path in ('README.md',SKILL+'/scripts/egm_gate.py'):
            for field in ('sha256','bytes'):
                contradictory=json.loads(canonical(pristine))
                record=next(r for r in contradictory['source_files'] if r['path']==path)
                record[field]='0'*64 if field=='sha256' else record['bytes']+1
                contradictory['source_digest']=sha(canonical(contradictory['source_files'],False))
                provenance=installed_package/'distribution/provenance.json'
                provenance.write_bytes(canonical(contradictory))
                before_package=inventory(installed_package)
                p=self.process([self.node,installed_package/'distribution/materialize.mjs','--root',installed_package,'--provenance',provenance])
                self.assertEqual(p.returncode,3,(path,field,p.stdout,p.stderr));self.assertEqual(p.stdout,b'')
                self.assertEqual(json.loads(p.stderr)['code'],'E_PROVENANCE')
                t=self.fresh('contradictory-target');(t/'sentinel').write_bytes(b'untouched');before=inventory(t)
                p,result=self.cli('install',t,installed_package,success=False)
                self.assertEqual((p.returncode,result['code']),(3,'E_PROVENANCE'))
                self.assertEqual(inventory(t),before);self.assertEqual(inventory(installed_package),before_package)
        (installed_package/'distribution/provenance.json').write_bytes(canonical(pristine))
        (installed_package / 'README.md').write_text('Mutated package fixture')
        self.cli('install', self.fresh(), installed_package, success=False)
        (installed_package/'README.md').write_bytes((self.source/'README.md').read_bytes())
        (installed_package/'distribution/provenance.json').unlink()
        t=self.installed(installed_package);receipt=self.assert_receipt(t/SKILL,'1.1.0')
        self.assertIsNone(receipt['source_commit']);self.assertEqual(receipt['provenance_kind'],'source-package')
        self.assertEqual(receipt['source_digest'],sha(canonical(records({p:(installed_package/p).read_bytes() for p in NPM_INPUTS}),False)))
        self.cli('verify',t,installed_package)
        for relative in ('package.json','plugin.json','distribution/config.json'):
            p=installed_package/relative;obj=json.loads(p.read_bytes());obj['version']='1.2.0';p.write_bytes(canonical(obj))
        self.cli('upgrade',t,installed_package);receipt=self.assert_receipt(t/SKILL,'1.2.0');self.assertIsNone(receipt['source_commit'])

    def test_cli_usage_and_dry_run(self):
        self.cli('--help')
        p, _ = self.cli('--version')
        self.assertEqual(p.stdout.strip(), b'1.1.0')
        target = self.fresh()
        sentinel = target / 'unrelated'
        sentinel.write_bytes(b'untouched')
        before = inventory(self.base)
        _, result = self.cli('install', target, extra=['--dry-run'])
        self.assertEqual(result['status'], 'planned')
        self.assertEqual(inventory(self.base), before)
        bad_arguments = [['install'], ['verify', '--dry-run'], ['install', '--target', str(target), '--target', str(target)], ['install', '--target', str(target), '--dry-run', '--dry-run'], ['recover'], ['install', '--force'], ['install', '--yes'], ['uninstall'], ['--version', '--target', str(target)]]
        for args in bad_arguments:
            p = self.process([self.node, self.source/'distribution/cli.mjs', *args])
            self.assertEqual(p.returncode, 2, (args, p.stdout, p.stderr))
        for invalid_target in ('relative',target/'missing'):
            p,result=self.cli('install',invalid_target,success=False)
            self.assertEqual((p.returncode,result['code']),(3,'E_PATH'))
        link = self.fresh() / 'link'
        try:
            link.symlink_to(target, target_is_directory=True)
        except OSError as e:
            self.fail('Required symlink probe unavailable: '+str(e))
        self.cli('install', link, success=False)
        for path in ('distribution/lib.mjs', 'distribution/cli.mjs', 'distribution/materialize.mjs'):
            text = (self.source/path).read_text()
            self.assertNotRegex(text, r"(?:from\s*|import\s*\(|require\s*\()\s*['\"](?:node:)?(?:https?|net|tls|child_process|worker_threads)['\"]")
        self.assertEqual(sentinel.read_bytes(), b'untouched')
        for platform in ('darwin','win32'):
            for command,extra in (('install',[]),('verify',[]),('upgrade',[]),('install',['--dry-run']),('upgrade',['--dry-run'])):
                script="import {run} from "+json.dumps((self.source/'distribution/lib.mjs').as_uri())+";let calls=0,output='';const fs=new Proxy({}, {get(){calls++;throw new Error('unexpected filesystem access');}});const rc=run("+json.dumps([command,'--target',str(target),*extra])+",{fs,platform:"+json.dumps(platform)+",stdout:{write(s){output+=s;}},stderr:{write(){}}});if(rc!==3||JSON.parse(output).code!=='E_PLATFORM'||calls!==0)throw new Error(JSON.stringify({rc,output,calls}));"
                p=self.process([self.node,'--input-type=module','-e',script]);self.assertEqual(p.returncode,0,(p.stdout,p.stderr))

    def test_install_verify_idempotence(self):
        target = self.installed()
        receipt = self.assert_receipt(target/SKILL, '1.1.0')
        self.assertIsNone(receipt['source_commit'])
        self.assertEqual(receipt['provenance_kind'], 'source-package')
        before = inventory(target)
        _, result = self.cli('install', target)
        self.assertEqual(result['status'], 'unchanged')
        self.assertEqual(inventory(target), before)
        _, result = self.cli('verify', target, self.clone('1.2.0'))
        self.assertEqual(result['version'], '1.1.0')
        self.assertEqual(inventory(target), before)
        for mutate in ('extra', 'duplicate', 'invalid'):
            t = self.installed()
            p = t/SKILL/'.egm-install.json'
            if mutate == 'extra':
                r=json.loads(p.read_bytes()); r['unexpected']=1; p.write_bytes(canonical(r))
            elif mutate == 'duplicate':
                p.write_bytes(p.read_bytes().replace(b'{', b'{"schema_version":1,',1))
            else:
                p.write_bytes(b'not json')
            before=inventory(t)
            self.cli('install', t, success=False)
            self.cli('verify', t, success=False)
            self.assertEqual(inventory(t), before)
        t=self.fresh(); (t/SKILL).mkdir(); (t/SKILL/'user.txt').write_text('owned by user')
        before=inventory(t); self.cli('install',t,success=False); self.assertEqual(inventory(t),before)

    def test_upgrade_refusals(self):
        target = self.installed()
        old = inventory(target/SKILL)
        newer = self.clone('1.2.0')
        _, result = self.cli('upgrade', target, newer)
        self.assertEqual(result['status'], 'upgraded')
        self.assertEqual(inventory(Path(result['backup'])), old)
        self.assert_receipt(target/SKILL, '1.2.0')
        for version in ('1.1.0', '1.2.0-alpha', '01.3.0', '1.3.0+meta', '1.3', '1.3.0-01'):
            before = inventory(target/SKILL)
            self.cli('upgrade', target, self.clone(version), success=False)
            self.assertEqual(inventory(target/SKILL), before)
        same=self.clone('1.2.0'); (same/'README.md').write_text('Different source, same version')
        self.cli('upgrade',target,same,success=False)
        for mutation in ('changed','missing','extra','repository','pin'):
            t=self.installed(); source=newer
            p=t/SKILL/'SKILL.md'
            if mutation=='changed': p.write_bytes(p.read_bytes()+b'\nlocal edit\n')
            elif mutation=='missing': p.unlink()
            elif mutation=='extra': (t/SKILL/'extra.txt').write_text('local')
            else:
                source=self.clone('1.2.0')
                if mutation=='repository':
                    p=source/'distribution/config.json'; r=json.loads(p.read_bytes()); r['repository']='attacker/other'; p.write_bytes(canonical(r))
                else:
                    p=source/SKILL/'scripts/egm_gate.py'; p.write_bytes(p.read_bytes()+b'\n# altered\n')
            before=inventory(t); self.cli('upgrade',t,source,success=False); self.assertEqual(inventory(t),before)
        self.cli('upgrade',self.fresh(),newer,success=False)
        for previous,candidate in (('1.2.0-9007199254740992','1.2.0-9007199254740993'),('9007199254740992.0.0','9007199254740993.0.0')):
            t=self.installed(self.clone(previous))
            _,result=self.cli('upgrade',t,self.clone(candidate))
            self.assertEqual(result['status'],'upgraded');self.assert_receipt(t/SKILL,candidate)

    def harness(self, source, target, command, injection='', timeout=10):
        script = "import fs from 'node:fs'; import {run} from " + json.dumps((source/'distribution/lib.mjs').as_uri()) + ";\n"
        script += "const target="+json.dumps(str(target))+"; const native=fs; const wrapped={...fs}; const options={fs:wrapped,stdout:process.stdout,stderr:process.stderr,platform:process.platform};\n"
        script += "const norm=p=>String(p).split(String.fromCharCode(92)).join('/');\n"
        script += injection.replace("String(","norm(") + "\nprocess.exitCode=run("+json.dumps([command,'--target',str(target)])+",options);\n"
        return self.process([self.node,'--input-type=module','-e',script], timeout=timeout)

    def test_locks_and_recapture(self):
        target=self.installed(); before=inventory(target)
        (target/LOCK).write_text('{"fixture":"existing owner"}')
        for command, extra in (('install',()),('verify',()),('upgrade',()),('install',('--dry-run',))):
            p,result=self.cli(command,target,extra=extra,success=False)
            self.assertEqual((p.returncode,result['code']),(4,'E_BUSY'))
        (target/LOCK).unlink(); self.assertEqual(inventory(target),before)
        newer=self.clone('1.2.0')
        for mutation in ('live','lock'):
            t=self.installed()
            inj="let hit=false; const original=wrapped.renameSync; wrapped.renameSync=(a,b)=>{const result=original(a,b); if(!hit && String(b).endsWith('journal.json')) {const j=JSON.parse(native.readFileSync(b)); if(j.phase==='prepared'){hit=true; "+("native.appendFileSync(target+'/elephant-goldfish/SKILL.md','\\nconcurrent edit\\n');" if mutation=='live' else "native.writeFileSync(target+'/.egm-elephant-goldfish.lock','foreign lock');")+"}} return result;};"
            p=self.harness(newer,t,'upgrade',inj)
            self.assertNotEqual(p.returncode,0,(p.stdout,p.stderr))
            if mutation=='live': self.assertTrue((t/SKILL/'SKILL.md').read_bytes().endswith(b'concurrent edit\n'))
            else: self.assertEqual((t/LOCK).read_bytes(),b'foreign lock')

        # Two actual processes compete while the first owns the exclusive lock.
        t=self.fresh(); signal=self.fresh()/'lock-acquired'
        script="import fs from 'node:fs';import {run} from "+json.dumps((self.source/'distribution/lib.mjs').as_uri())+";const f={...fs};let fd=null;const open=f.openSync;f.openSync=(p,...a)=>{let n=open(p,...a);if(String(p).endsWith('.lock')&&a[0]==='wx')fd=n;return n;};const write=f.writeSync;f.writeSync=(n,...a)=>{let v=write(n,...a);if(n===fd){fd=null;fs.writeFileSync("+json.dumps(str(signal))+",'ready');Atomics.wait(new Int32Array(new SharedArrayBuffer(4)),0,0,800);}return v;};process.exitCode=run("+json.dumps(['install','--target',str(t)])+",{fs:f});"
        child=subprocess.Popen([self.node,'--input-type=module','-e',script],env=self.env,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        try:
            deadline=time.monotonic()+5
            while not signal.exists() and time.monotonic()<deadline and child.poll() is None: time.sleep(.01)
            self.assertTrue(signal.exists(),'First process never acquired lock')
            p,result=self.cli('install',t,success=False)
            self.assertEqual((p.returncode,result['code']),(4,'E_BUSY'))
            out,err=child.communicate(timeout=10)
            self.assertEqual(child.returncode,0,(out,err))
            self.assertEqual(len(list(t.glob('.egm-elephant-goldfish-txn-*'))),1)
            self.assert_receipt(t/SKILL,'1.1.0')
        finally:
            if child.poll() is None: child.kill();child.communicate()
        # A source file modified during its actual bounded read must fail closed.
        source=self.clone(); t=self.fresh()
        inj="let fd=null,done=false;const open=wrapped.openSync;wrapped.openSync=(p,...a)=>{let n=open(p,...a);if(String(p).endsWith('/elephant-goldfish/SKILL.md')&&a[0]==='r')fd=n;return n;};const read=wrapped.readSync;wrapped.readSync=(n,...a)=>{let v=read(n,...a);if(n===fd&&!done){done=true;native.appendFileSync("+json.dumps(str(source/SKILL/'SKILL.md'))+",'\\nsource changed\\n');}return v;};"
        p=self.harness(source,t,'install',inj)
        self.assertNotEqual(p.returncode,0,(p.stdout,p.stderr));self.assertEqual(inventory(t),{})
        # Lexical target replacement after staging is observable and preserves data.
        t=self.installed(); moved=t.with_name(t.name+'-moved');old=inventory(t/SKILL)
        inj="let hit=false;const rename=wrapped.renameSync;wrapped.renameSync=(a,b)=>{let v=rename(a,b);if(!hit&&String(b).endsWith('journal.json')&&JSON.parse(native.readFileSync(b)).phase==='prepared'){hit=true;native.renameSync(target,"+json.dumps(str(moved))+");native.mkdirSync(target);native.writeFileSync(target+'/sentinel','foreign target');}return v;};"
        p=self.harness(newer,t,'upgrade',inj)
        self.assertNotEqual(p.returncode,0,(p.stdout,p.stderr));self.assertEqual(inventory(moved/SKILL),old);self.assertEqual((t/'sentinel').read_bytes(),b'foreign target')

    def test_transaction_failure_retention(self):
        newer=self.clone('1.2.0')
        # Faults are native fs wrappers, never a production environment backdoor.
        cases=[('stage-write',"String(p).includes('/stage/')"),('journal-write',"String(p).includes('journal')")]
        for label,predicate in cases:
            t=self.installed(); old=inventory(t/SKILL)
            inj="let hit=false; const orig=wrapped.openSync; wrapped.openSync=(p,...a)=>{if(!hit && a[0]==='wx' && ("+predicate+")){hit=true;throw Object.assign(new Error('fixture failure'),{code:'EIO'});}return orig(p,...a);};"
            p=self.harness(newer,t,'upgrade',inj)
            self.assertNotEqual(p.returncode,0,(label,p.stdout,p.stderr)); self.assertEqual(inventory(t/SKILL),old)
        for boundary in ('staging','prepared','old_moved','activated','committed','move-old','activate-new'):
            t=self.installed();old=inventory(t/SKILL)
            condition=("String(b).endsWith('/backup')" if boundary=='move-old' else "String(a).endsWith('/stage')&&String(b).endsWith('/elephant-goldfish')" if boundary=='activate-new' else "String(b).endsWith('journal.json')&&JSON.parse(native.readFileSync(a)).phase==="+json.dumps(boundary))
            inj="let hit=false;const rename=wrapped.renameSync;wrapped.renameSync=(a,b)=>{if(!hit&&("+condition+")){hit=true;throw new Error('boundary fixture');}return rename(a,b);};"
            p=self.harness(newer,t,'upgrade',inj)
            self.assertEqual(p.returncode,5,(boundary,p.stdout,p.stderr));self.assertEqual(inventory(t/SKILL),old)
            self.assertFalse((t/LOCK).exists(),boundary)
        for first_install in (False,True):
            t=self.fresh() if first_install else self.installed(); old=inventory(t/SKILL) if not first_install else None
            inj="let armed=false,hit=false; const rename=wrapped.renameSync; wrapped.renameSync=(a,b)=>{const v=rename(a,b); if(String(a).endsWith('/stage')&&String(b).endsWith('/elephant-goldfish'))armed=true;return v;};const read=wrapped.openSync;wrapped.openSync=(p,...a)=>{if(armed&&!hit&&a[0]==='r'&&String(p).includes('/elephant-goldfish/')){hit=true;throw Object.assign(new Error('post-activation fixture'),{code:'EIO'});}return read(p,...a);};"
            p=self.harness(newer,t,'install' if first_install else 'upgrade',inj)
            self.assertEqual(p.returncode,5,(p.stdout,p.stderr))
            if first_install: self.assertFalse((t/SKILL).exists())
            else: self.assertEqual(inventory(t/SKILL),old)
            self.assertFalse((t/LOCK).exists())
            self.assertTrue(list(t.glob('.egm-elephant-goldfish-txn-*/failed-new')))
        for failure in ('unlock','stdout'):
            t=self.installed()
            inj = "const unlink=wrapped.unlinkSync;wrapped.unlinkSync=(p,...a)=>{if(String(p).endsWith('.lock'))throw new Error('cleanup failure');return unlink(p,...a);};" if failure=='unlock' else "options.stdout={write(){throw new Error('output failure');}};"
            p=self.harness(newer,t,'upgrade',inj)
            self.assertEqual(p.returncode,4 if failure=='unlock' else 5,(p.stdout,p.stderr))
            self.assert_receipt(t/SKILL,'1.2.0')
            journals=[json.loads(p.read_bytes()) for p in t.glob('.egm-elephant-goldfish-txn-*/journal.json')]
            self.assertTrue(any(j['phase']=='committed' and j['kind']=='upgrade' for j in journals))
        # The filesystem may commit before a wrapped syscall reports failure.
        for initial in (False,True):
            t=self.fresh() if initial else self.installed()
            inj="let hit=false;const rename=wrapped.renameSync;wrapped.renameSync=(a,b)=>{let v=rename(a,b);if(!hit&&String(b).endsWith('journal.json')&&JSON.parse(native.readFileSync(b)).phase==='committed'){hit=true;throw new Error('committed delivery failure');}return v;};"
            p=self.harness(newer,t,'install' if initial else 'upgrade',inj)
            self.assertNotEqual(p.returncode,0,(p.stdout,p.stderr));self.assert_receipt(t/SKILL,'1.2.0')
            self.assertTrue(any(json.loads(j.read_bytes())['phase']=='committed' for j in t.glob('.egm-elephant-goldfish-txn-*/journal.json')))
        # Actual abrupt child termination leaves a lock and transition evidence.
        for phase in ('staging','prepared','old_moved','activated'):
            t=self.installed()
            inj="const rename=wrapped.renameSync;wrapped.renameSync=(a,b)=>{const r=rename(a,b);if(String(b).endsWith('journal.json')&&JSON.parse(native.readFileSync(b)).phase==="+json.dumps(phase)+")process.exit(91);return r;};"
            p=self.harness(newer,t,'upgrade',inj)
            self.assertEqual(p.returncode,91,(phase,p.stdout,p.stderr))
            self.assertTrue((t/LOCK).exists())
            before=inventory(t); p,result=self.cli('upgrade',t,newer,success=False)
            self.assertEqual(result['code'],'E_BUSY');self.assertEqual(inventory(t),before)

        for moved_name in ('backup','elephant-goldfish'):
            t=self.installed()
            condition="String(b).endsWith('/backup')" if moved_name=='backup' else "String(a).endsWith('/stage')&&String(b).endsWith('/elephant-goldfish')"
            inj="const rename=wrapped.renameSync;wrapped.renameSync=(a,b)=>{let v=rename(a,b);if("+condition+")process.exit(92);return v;};"
            p=self.harness(newer,t,'upgrade',inj);self.assertEqual(p.returncode,92,(p.stdout,p.stderr))
            self.assertTrue((t/LOCK).exists());before=inventory(t)
            self.cli('upgrade',t,newer,success=False);self.assertEqual(inventory(t),before)
        for fault in ('mutated-live','safe-move','terminal-journal','destination-appears'):
            t=self.installed(); old=inventory(t/SKILL)
            if fault=='destination-appears':
                inj="let armed=false,hit=false;const rename=wrapped.renameSync;wrapped.renameSync=(a,b)=>{let v=rename(a,b);if(String(b).endsWith('journal.json')&&JSON.parse(native.readFileSync(b)).phase==='old_moved')armed=true;return v;};const lst=wrapped.lstatSync;wrapped.lstatSync=(p,...a)=>{if(armed&&!hit&&String(p).endsWith('/stage')){hit=true;native.mkdirSync(target+'/elephant-goldfish');native.writeFileSync(target+'/elephant-goldfish/foreign','preserve');}return lst(p,...a);};"
            else:
                action="native.appendFileSync(target+'/elephant-goldfish/SKILL.md','\\nforeign edit\\n');throw new Error('activation fixture');" if fault=='mutated-live' else "throw new Error('activation fixture');"
                inj="let hit=false;const rename=wrapped.renameSync;wrapped.renameSync=(a,b)=>{if("+("String(b).endsWith('/failed-new')" if fault=='safe-move' else "false")+")throw new Error('safe move fixture');if("+("String(b).endsWith('journal.json')&&JSON.parse(native.readFileSync(a)).phase==='rolled_back'" if fault=='terminal-journal' else "false")+")throw new Error('terminal journal fixture');let v=rename(a,b);if(!hit&&String(b).endsWith('journal.json')&&JSON.parse(native.readFileSync(b)).phase==='activated'){hit=true;"+action+"}return v;};"
            p=self.harness(newer,t,'upgrade',inj)
            self.assertNotEqual(p.returncode,0,(fault,p.stdout,p.stderr));self.assertTrue((t/LOCK).exists(),fault)
            if fault=='destination-appears':
                self.assertEqual((t/SKILL/'foreign').read_bytes(),b'preserve')
                backups=list(t.glob('.egm-elephant-goldfish-txn-*/backup'));self.assertTrue(any(inventory(b)==old for b in backups))
            elif fault=='mutated-live': self.assertTrue((t/SKILL/'SKILL.md').read_bytes().endswith(b'foreign edit\n'))
            before=inventory(t);self.cli('verify',t,success=False);self.assertEqual(inventory(t),before)
        # No lock but nonterminal transaction remains: never guess or auto-recover.
        t=self.installed();txn=list(t.glob('.egm-elephant-goldfish-txn-*'))[0]
        j=json.loads((txn/'journal.json').read_bytes());j['phase']='prepared';(txn/'journal.json').write_bytes(canonical(j))
        before=inventory(t);p,result=self.cli('install',t,success=False)
        self.assertEqual((p.returncode,result['code']),(4,'E_RECOVERY_REQUIRED'));self.assertEqual(inventory(t),before)

    def test_relocated_runtime_smoke(self):
        target=self.installed(); gate=target/SKILL/'scripts/egm_gate.py'
        for path,digest in PINS.items(): self.assertEqual(sha((target/path).read_bytes()),digest)
        task=self.fresh('incomplete-task')
        obj=json.loads((target/SKILL/'templates/task.json').read_bytes())
        obj.update(task_id='synthetic-incomplete',main_session_id='synthetic-main',protocol_id='synthetic-v1',scope='Isolated incomplete runtime smoke fixture')
        (task/'task.json').write_bytes(canonical(obj));(task/'design.md').write_text('Synthetic incomplete design.\n');(task/'concepts.md').write_text('Synthetic incomplete concepts.\n')
        adoption=json.loads((target/SKILL/'templates/adoption.json').read_bytes());adoption['main_session_id']='synthetic-main'
        (task/'adoption.json').write_bytes(canonical(adoption))
        p=self.process([sys.executable,'-B',gate,'freeze-design','--root',task])
        self.assertEqual(p.returncode,0,(p.stdout,p.stderr))
        p=self.process([sys.executable,'-B',gate,'gate','--stage','readiness','--root',task])
        self.assertNotEqual(p.returncode,0,(p.stdout,p.stderr))
        report=json.loads(p.stdout);self.assertFalse(report['passed']);self.assertIn('adoption',json.dumps(report).lower())
        # No complete adoption or review is fabricated for this incomplete task.
        self.assertEqual(json.loads((task/'adoption.json').read_bytes())['status'],'incomplete')
        # A separate synthetic positive observation establishes an actual stale
        # absolute-runner-path refusal after relocating byte-identical runtime.
        if sys.platform=='linux':
            script = "import sys,json,subprocess\nsys.path.insert(0,"+repr(str(self.source/SKILL/'tests'))+")\nfrom test_gate import Workspace,source_module,PACKAGE\nw=Workspace('runTest');w.setUp()\ntry:\n w.freeze_implementation()\n r=source_module('egm_runner_relocation_fixture',PACKAGE/'scripts/egm_runner.py')\n receipt=r.run_tests(w.root,'tests',timeout=5,output_limit=65536)\n assert receipt['classification']=='passed',receipt\n p=subprocess.run([sys.executable,'-B',"+repr(str(gate))+",'gate','--stage','completion','--root',str(w.root)],capture_output=True,timeout=10)\n report=json.loads(p.stdout)\n assert p.returncode!=0 and not report['passed'],report\n assert any('argv' in c.get('detail','').lower() or 'command' in c.get('detail','').lower() for c in report['checks']),report\n print('Synthetic observation rejected after runtime relocation')\nfinally:w.doCleanups()\n"
            p=self.process([sys.executable,'-B','-c',script],timeout=15)
            self.assertEqual(p.returncode,0,(p.stdout,p.stderr))

    def test_release_contract_and_status(self):
        self.builder.validate_release(self.out)
        original=inventory(self.out)
        for field,value in (('repository','other/repository'),('version','1.2.0'),('tag','v9.0.0'),('source_digest','0'*64),('artifacts',[])):
            p=self.fresh('bad-release')
            for rel,data in original.items(): (p/rel).write_bytes(data)
            m=json.loads((p/'release-manifest.json').read_bytes());m[field]=value;(p/'release-manifest.json').write_bytes(canonical(m))
            # Recompute outer hash list so rejection cannot rely only on stale SHA256SUMS.
            sums=''.join(sha((p/n).read_bytes())+'  '+n+'\n' for n in sorted(set(original)-{'SHA256SUMS'}))
            (p/'SHA256SUMS').write_text(sums)
            with self.subTest(field=field),self.assertRaises(Exception):self.builder.validate_release(p)
        p=self.fresh();
        for rel,data in original.items(): (p/rel).write_bytes(data)
        (p/'egm-agent-skill-1.1.0.tgz').write_bytes(b'corrupt')
        with self.assertRaises(Exception):self.builder.validate_release(p)
        workflow=(self.source/'.github/workflows/distribution.yml').read_text()
        wf=json.loads(workflow)
        self.assertEqual(wf['permissions'],{'contents':'read'})
        self.assertIn('windows-2025',workflow);self.assertIn('ubuntu-24.04',workflow)
        self.assertTrue(any(step.get('with',{}).get('persist-credentials') is False for job in wf['jobs'].values() for step in job['steps']))
        self.assertNotRegex(workflow,r'id-token|secrets\.|npm publish|contents:\s*write|gh release|deploy')
        for job in wf['jobs'].values():
            for step in job['steps']:
                if 'uses' in step: self.assertRegex(step['uses'],r'@[0-9a-f]{40}$')
                if step.get('shell')=='python {0}': compile(step['run'],'workflow-step','exec')
        pins_path=ROOT.parent/'actions-pins.json'
        if pins_path.is_file():
            pins=json.loads(pins_path.read_bytes());expected_actions={a['repository']+'@'+a['sha'] for a in pins['actions']}
            self.assertEqual({step['uses'] for job in wf['jobs'].values() for step in job['steps'] if 'uses' in step},expected_actions)
        steps=[step for job in wf['jobs'].values() for step in job['steps']]
        refusal=[step for step in steps if 'WindowsPlatformRefusalTests' in step.get('run','')]
        self.assertEqual(len(refusal),1);self.assertIn('Windows',refusal[0].get('if',''))
        for step in steps:
            if 'upload-artifact@' in step.get('uses','') or 'distribution/build.py' in step.get('run',''):
                self.assertIn('Linux',step.get('if',''))
        docs='\n'.join((self.source/p).read_text() for p in ('docs/DISTRIBUTION.md','docs/INSTALLATION.md')).lower()
        for term in ('github','npm','plugin','pending','windows','manual','backup','source-package','linux-only','e_platform','allocation'):
            self.assertIn(term,docs)

    def test_canonical_public_export(self):
        self.assertEqual(set(json.loads((self.source/'public-files.json').read_bytes())['files']),EXPECTED)
        self.assertEqual(set(json.loads((self.source/'distribution/layout.json').read_bytes())['source_files']),EXPECTED)
        task_path=ROOT.parent/'task.json'
        if task_path.is_file():
            task=json.loads(task_path.read_bytes())
            declared=set().union(*(set(task[k]) for k in ('implementation_files','test_files','config_files')))
            self.assertEqual({p.removeprefix('candidate/') for p in declared},EXPECTED)
        scanner=self.source/SKILL/'scripts/check_public_export.py'
        p=self.process([sys.executable,'-B',scanner,'--root',self.source,'--allowlist',self.source/'public-files.json'])
        self.assertEqual(p.returncode,0,(p.stdout,p.stderr))
        bad=self.clone();(bad/'lecture-private.zip').write_bytes(b'private')
        p=self.process([sys.executable,'-B',scanner,'--root',bad,'--allowlist',bad/'public-files.json'])
        self.assertNotEqual(p.returncode,0)
        if sys.platform=='linux':
            for optimize in ([],['-O']):
                p=self.process([sys.executable,'-B',*optimize,'-m','unittest','discover','-s',self.source/SKILL/'tests','-v'],cwd=self.source,timeout=45)
                self.assertEqual(p.returncode,0,(p.stdout,p.stderr))
                self.assertRegex(p.stderr.decode(),r'Ran 60 tests')
                self.assertNotIn(b'skipped=',p.stderr)
        else:
            self.fail('Unsupported test platform')


class WindowsPlatformRefusalTests(unittest.TestCase):
    """Actual Windows fail-closed evidence only; never operational support."""
    def setUp(self):
        self.assertEqual(sys.platform,'win32','This explicit class requires actual Windows; no simulated native pass')
        self.temp=tempfile.TemporaryDirectory(prefix='egm-windows-refusal-');self.addCleanup(self.temp.cleanup)
        self.base=Path(self.temp.name);self.target=self.base/'target';self.target.mkdir()
        (self.target/'sentinel').write_bytes(b'unchanged Windows sentinel')
        self.provenance=self.base/'unread-provenance.json';self.provenance.write_bytes(b'not valid provenance; must not read')
        self.node=shutil.which('node');self.assertIsNotNone(self.node)
        self.env={k:os.environ[k] for k in ('PATH','SystemRoot','SYSTEMROOT','WINDIR','COMSPEC','PATHEXT') if k in os.environ}
        self.env.update(HOME=str(self.base),USERPROFILE=str(self.base),TEMP=str(self.base),TMP=str(self.base),PYTHONDONTWRITEBYTECODE='1')
        self.before=inventory(self.base)

    def process(self,argv):
        p=subprocess.run([str(a) for a in argv],cwd=self.base,env=self.env,capture_output=True,timeout=10)
        self.assertLessEqual(len(p.stdout),1024*1024);self.assertLessEqual(len(p.stderr),1024*1024)
        self.assertEqual(inventory(self.base),self.before)
        return p

    def test_actual_cli_refuses_operations(self):
        cli=ROOT/'distribution/cli.mjs'
        for command in ('--help','--version'):
            p=self.process([self.node,cli,command]);self.assertEqual(p.returncode,0,(p.stdout,p.stderr));self.assertTrue(p.stdout)
            if command=='--version':self.assertEqual(p.stdout.strip(),b'1.1.0')
        for target in (self.target,self.base/'nonexistent'):
            for command,extra in (('install',[]),('verify',[]),('upgrade',[]),('install',['--dry-run']),('upgrade',['--dry-run'])):
                p=self.process([self.node,cli,command,'--target',target,*extra])
                self.assertEqual(p.returncode,3,(p.stdout,p.stderr));result=json.loads(p.stdout)
                self.assertEqual(result['code'],'E_PLATFORM');self.assertFalse(result['ok']);self.assertEqual(result['status'],'error')

    def test_direct_entrypoints_do_not_access_paths(self):
        library=(ROOT/'distribution/lib.mjs').as_uri()
        script="import fs from 'node:fs';import {run,materializeSkill,validateManagedTree,readProvenanceFile} from "+json.dumps(library)+";if(process.platform!=='win32')throw new Error('actual Windows required');let calls=0;const deny=()=>{calls++;throw new Error('unexpected supplied-path access');};for(const key of Object.keys(fs)){if(typeof fs[key]==='function'&&key.endsWith('Sync'))fs[key]=deny;}const wrapped=new Proxy({},{get(){return deny;}});for(const command of ['install','verify','upgrade'])for(const extra of (command==='verify'?[[]]:[[],['--dry-run']])){let output='';const code=run([command,'--target',"+json.dumps(str(self.target))+",...extra],{platform:'linux',fs:wrapped,stdout:{write(s){output+=s;}},stderr:{write(){}}});if(code!==3||JSON.parse(output).code!=='E_PLATFORM')throw new Error('platform override bypassed refusal');}for(const action of [()=>materializeSkill("+json.dumps(str(self.target))+",null,wrapped),()=>validateManagedTree("+json.dumps(str(self.target))+"),()=>readProvenanceFile("+json.dumps(str(self.provenance))+")]){let caught=false;try{action();}catch(e){if(e.code!=='E_PLATFORM')throw e;caught=true;}if(!caught)throw new Error('direct entrypoint accepted');}if(calls!==0)throw new Error('filesystem called before platform refusal');"
        p=self.process([self.node,'--input-type=module','-e',script]);self.assertEqual(p.returncode,0,(p.stdout,p.stderr))
        # Import actual executable materializer with supplied-path guards installed.
        script="import fs from 'node:fs';let calls=0;const inputs="+json.dumps([str(self.target),str(self.provenance)])+";for(const key of ['lstatSync','statSync','openSync','readFileSync','opendirSync']){const original=fs[key];fs[key]=function(p,...args){if(inputs.includes(String(p))){calls++;throw new Error('supplied-path access before refusal');}return original.call(fs,p,...args);};}process.argv=[process.execPath,"+json.dumps(str(ROOT/'distribution/materialize.mjs'))+",'--root',"+json.dumps(str(self.target))+",'--provenance',"+json.dumps(str(self.provenance))+"];await import("+json.dumps((ROOT/'distribution/materialize.mjs').as_uri())+");if(calls!==0)throw new Error('guard observed path access');"
        p=self.process([self.node,'--input-type=module','-e',script]);self.assertEqual(p.returncode,3,(p.stdout,p.stderr));self.assertEqual(json.loads(p.stderr)['code'],'E_PLATFORM');self.assertEqual(p.stdout,b'')

    def test_actual_materializer_and_builder_refuse(self):
        for source in (self.target,self.base/'nonexistent'):
            p=self.process([self.node,ROOT/'distribution/materialize.mjs','--root',source,'--provenance',self.provenance])
            self.assertEqual(p.returncode,3,(p.stdout,p.stderr));self.assertEqual(json.loads(p.stderr)['code'],'E_PLATFORM');self.assertEqual(p.stdout,b'')
            p=self.process([sys.executable,'-B',ROOT/'distribution/build.py','--root',source,'--out',self.base/'output','--source-commit',COMMIT])
            self.assertNotEqual(p.returncode,0,(p.stdout,p.stderr));self.assertEqual(json.loads(p.stderr)['code'],'E_PLATFORM');self.assertEqual(p.stdout,b'');self.assertFalse((self.base/'output').exists())
        builder=module_at('egm_windows_refusal_builder',ROOT/'distribution/build.py')
        with mock.patch.object(builder,'checked_directory',side_effect=AssertionError('source/output traversal before refusal')) as traversal, mock.patch.object(builder,'toolchain',side_effect=AssertionError('npm discovery before refusal')) as toolchain, mock.patch.object(builder.subprocess,'Popen',side_effect=AssertionError('process before refusal')) as process:
            with self.assertRaises(builder.BuildError) as failure:builder.build(self.target,self.base/'output',COMMIT)
            self.assertEqual(failure.exception.code,'E_PLATFORM');traversal.assert_not_called();toolchain.assert_not_called();process.assert_not_called()
        self.assertEqual(inventory(self.base),self.before)


def load_tests(loader, tests, pattern):
    # Managed Linux observation must retain exactly its twelve mapped identities.
    # Explicit class invocation on Windows bypasses this discovery selector.
    selected=DistributionTests if sys.platform=='linux' else WindowsPlatformRefusalTests
    return loader.loadTestsFromTestCase(selected)


if __name__ == '__main__':
    unittest.main()
