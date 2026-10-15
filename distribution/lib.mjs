import nativeFs from 'node:fs';
import path from 'node:path';
import {
  fileURLToPath
}
from 'node:url';
import {
  createHash, randomUUID
}
from 'node:crypto';
const ROOT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const REPO='1235357/egm-agent-skill', SKILL='elephant-goldfish', MANAGER='egm-agent-skill';
const PREFIX='.egm-elephant-goldfish-txn-', LOCK='.egm-elephant-goldfish.lock';
const MAX_FILE=4*1024*1024, MAX_TOTAL=16*1024*1024, MAX_JSON=1024*1024;
const HEX=/^[a-f0-9]{64}$/, COMMIT=/^[a-f0-9]{40}$/, UUID=/^[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}$/;
export const PINS={
  'elephant-goldfish/scripts/egm_gate.py':'80a76da218ef09a27a436fbf93e775d2b43895f357ef46eaa78fc7f0d894be62', 'elephant-goldfish/scripts/egm_runner.py':'a39388bdf55730cce5d4649281929099362adaad85302a54db71f7cf5aead0e4', 'elephant-goldfish/references/source-catalog.json':'42f0a6c44dd8f1b83edacc20d778293cd602e13f367db71f80ecdfa148f35509'
};
export class Failure extends Error {
  constructor(code,detail){
    super(detail);
    this.code=code;
  }
}
function fail(code,detail){
  throw new Failure(code,detail);
}
export function canonical(value){
  function sort(v){
    if(Array.isArray(v))return v.map(sort);
    if(v&&typeof v==='object')return Object.fromEntries(Object.keys(v).sort().map(k=>[k,sort(v[k])]));
    return v;
  }
  return JSON.stringify(sort(value));
}
export function sha256(b){
  return createHash('sha256').update(b).digest('hex');
}
function jsonBytes(o){
  return Buffer.from(canonical(o)+'\n');
}
export function parseJSON(bytes,code='E_LAYOUT'){
  if(bytes.length>MAX_JSON)fail(code,'JSON size limit');
  let s;
  try{
    s=new TextDecoder('utf-8',{
      fatal:true
    }).decode(bytes);
  }
  catch{
    fail(code,'Invalid UTF-8');
  }
  let i=0;
  const ws=()=>{
    while(/\s/.test(s[i]||'')&&i<s.length)i++;
  };
  function val(depth=0){
    if(depth>24)fail(code,'JSON depth limit');
    ws();
    const c=s[i];
    if(c==='{'||c==='['){
      i++;
      const obj=c==='{'?Object.create(null):[],seen=new Set();
      ws();
      if(s[i]===(c==='{'?'}':']')){
        i++;
        return obj;
      }
      while(true){
        ws();
        if(c==='{'){
          if(s[i]!== '"')fail(code,'Invalid JSON key');
          const key=str();
          if(seen.has(key))fail(code,'Duplicate JSON key');
          seen.add(key);
          ws();
          if(s[i++]!==':')fail(code,'Invalid JSON');
          obj[key]=val(depth+1);
        }
        else obj.push(val(depth+1));
        ws();
        const end=s[i++];
        if(end===(c==='{'?'}':']'))break;
        if(end!==',')fail(code,'Invalid JSON');
      }
      return obj;
    }
    if(c==='"')return str();
    for(const [t,v]of [['true',true],['false',false],['null',null]])if(s.slice(i,i+t.length)===t){
      i+=t.length;
      return v;
    }
    const m=/^-?(?:0|[1-9][0-9]*)/.exec(s.slice(i));
    if(!m)fail(code,'Invalid JSON value');
    i+=m[0].length;
    const n=Number(m[0]);
    if(!Number.isSafeInteger(n))fail(code,'Unsafe JSON integer');
    return n;
  }
  function str(){
    const start=i++;
    while(i<s.length){
      if(s[i]==='\\'){
        i+=2;
        continue;
      }
      if(s[i++]==='"'){
        try{
          return JSON.parse(s.slice(start,i));
        }
        catch{
          fail(code,'Invalid JSON string');
        }
      }
    }
    fail(code,'Unterminated JSON string');
  }
  const result=val();
  ws();
  if(i!==s.length)fail(code,'Invalid trailing JSON');
  return result;
}
function exact(o,keys,code='E_LAYOUT'){
  if(!o||typeof o!=='object'||Array.isArray(o)||canonical(Object.keys(o).sort())!==canonical([...keys].sort()))fail(code,'Unexpected object fields');
}
export function safePath(p){
  if(typeof p!=='string'||p.length>1024||!p||!/^[A-Za-z0-9_.\/-]+$/.test(p)||p.startsWith('/')||p.split('/').length>25)fail('E_PATH','Unsafe relative path');
  for(const c of p.split('/'))if(!c||c==='.'||c==='..'||c.endsWith('.')||/^(con|prn|aux|nul|com[0-9]|lpt[0-9])(?:\.|$)/i.test(c))fail('E_PATH','Unsafe path component');
  return p;
}
function paths(ps){
  if(!Array.isArray(ps)||ps.length>256)fail('E_LAYOUT','Invalid path inventory');
  let prev='';
  const seen=new Set(), spellings=new Map(), files=new Set(ps.map(p=>typeof p==='string'?p.toLowerCase():p));
  for(const p of ps){
    safePath(p);
    if(p<=prev||seen.has(p.toLowerCase()))fail('E_LAYOUT','Unsorted or colliding inventory');
    seen.add(p.toLowerCase());
    const parts=p.split('/');
    for(let i=1; i<=parts.length; i++){
      const prefix=parts.slice(0,i).join('/'), folded=prefix.toLowerCase();
      if(spellings.has(folded)&&spellings.get(folded)!==prefix)fail('E_LAYOUT','Case-colliding path component');
      if(i<parts.length&&files.has(folded))fail('E_LAYOUT','File used as directory');
      spellings.set(folded,prefix);
    }
    prev=p;
  }
  return ps;
}
function normalizeStat(s){
  return {
    dev:s.dev,ino:s.ino,size:Number(s.size),blocks:typeof s.blocks==='bigint'?Number(s.blocks):null,nlink:Number(s.nlink),mode:Number(s.mode),mtimeMs:String(s.mtimeNs),ctimeMs:String(s.ctimeNs),isFile:()=>s.isFile(),isDirectory:()=>s.isDirectory(),isSymbolicLink:()=>s.isSymbolicLink()
  };
}
function stat(f,p){
  return normalizeStat(f.lstatSync(p,{
    bigint:true
  }));
}
function fstat(f,fd){
  return normalizeStat(f.fstatSync(fd,{
    bigint:true
  }));
}
function identity(s){
  if(typeof s.dev!=='bigint'||typeof s.ino!=='bigint'||s.ino===0n)fail('E_PATH','Filesystem identity unavailable');
  return `${s.dev}:${s.ino}`;
}
function stamp(s){
  return `${identity(s)}:${s.size}:${s.mtimeMs}:${s.ctimeMs}:${s.mode}:${s.nlink}:${s.blocks}`;
}
function exists(f,p){
  try{
    return stat(f,p);
  }
  catch(e){
    if(e.code==='ENOENT')return null;
    throw e;
  }
}
function ancestors(f,p){
  if(typeof p!=='string'||!path.isAbsolute(p)||p!==path.resolve(p)||p.includes('\0'))fail('E_PATH','Target must be a normalized absolute directory');
  const parts=[];
  let cur=p;
  while(true){
    parts.unshift(cur);
    const parent=path.dirname(cur);
    if(parent===cur)break;
    cur=parent;
  }
  return parts.map(q=>{
    let s;
    try{s=stat(f,q);}catch{fail('E_PATH','Directory ancestor is unavailable');}
    if(!s.isDirectory()||s.isSymbolicLink())fail('E_PATH','Unsafe directory ancestor');
    return [q,identity(s)];
  });
}
function sameAncestors(f,snapshot){
  for(const [p,id] of snapshot){
    const s=stat(f,p);
    if(!s.isDirectory()||s.isSymbolicLink()||identity(s)!==id)fail('E_RECOVERY_REQUIRED','Directory identity changed');
  }
}
function readFile(f,p,limit=MAX_FILE){
  ancestors(f,path.dirname(p));
  const pre=stat(f,p);
  if(pre.blocks===null||!Number.isSafeInteger(pre.blocks)||pre.blocks<0){
    fail('E_PLATFORM','Required file allocation metadata is unavailable');
  }
  if(!pre.isFile()||pre.isSymbolicLink()||pre.nlink!==1||pre.size>limit||pre.size<0||pre.blocks*512<pre.size)fail('E_PATH','Unsafe regular file');
  const fd=f.openSync(p,'r');
  try{
    const a=fstat(f,fd);
    if(stamp(a)!==stamp(pre))fail('E_MODIFIED','File changed while opening');
    const b=Buffer.alloc(a.size);
    let offset=0;
    while(offset<b.length){
      const n=f.readSync(fd,b,offset,b.length-offset,offset);
      if(!n)fail('E_MODIFIED','File changed while reading');
      offset+=n;
    }
    if(stamp(fstat(f,fd))!==stamp(a)||stamp(stat(f,p))!==stamp(a))fail('E_MODIFIED','File changed while reading');
    return b;
  }
  finally{
    f.closeSync(fd);
  }
}
function readJSON(f,p,code='E_LAYOUT'){
  return parseJSON(readFile(f,p,MAX_JSON),code);
}
export function readProvenanceFile(p,f=nativeFs){
  if(process.platform!=='linux')fail('E_PLATFORM','Filesystem operations are supported on Linux only');
  ancestors(f,path.dirname(p));
  return readJSON(f,p,'E_PROVENANCE');
}
function inventory(map){
  return [...map].sort(([a],[b])=>a.localeCompare(b,'en')).map(([p,b])=>({
    path:p,bytes:b.length,sha256:sha256(b)
  })).sort((a,b)=>a.path<b.path?-1:1);
}
function entries(f,p){
  const d=f.opendirSync(p);
  const out=[];
  try{
    let e;
    while((e=d.readSync())!==null){
      if(out.length>=1024)fail('E_PATH','Directory entry limit');
      out.push(e.name);
    }
  }
  finally{
    d.closeSync();
  }
  return out.sort();
}
function tree(f,root,entryLimit=1024){
  const map=new Map(),meta=[];
  let count=0,total=0;
  function visit(dir,rel,depth){
    if(depth>24)fail('E_PATH','Tree depth limit');
    const st=stat(f,dir);
    if(!st.isDirectory()||st.isSymbolicLink())fail('E_PATH','Unsafe directory');
    const names=entries(f,dir),fold=new Set();
    meta.push([rel,identity(st),names]);
    for(const n of names){
      if(++count>entryLimit)fail('E_PATH','Tree entry limit');
      safePath(n);
      if(fold.has(n.toLowerCase()))fail('E_PATH','Case collision');
      fold.add(n.toLowerCase());
      const r=rel?rel+'/'+n:n,p=path.join(dir,n),s=stat(f,p);
      if(s.isDirectory()&&!s.isSymbolicLink())visit(p,r,depth+1);
      else{
        safePath(r);
        const b=readFile(f,p);
        total+=b.length;
        if(total>MAX_TOTAL||map.size>=256)fail('E_PATH','Tree size limit');
        map.set(r,b);
        meta.push([r,stamp(s)]);
      }
    }
    if(identity(stat(f,dir))!==identity(st)||canonical(entries(f,dir))!==canonical(names))fail('E_MODIFIED','Directory changed');
  }
  visit(root,'',0);
  for(const m of meta){
    const q=m[0]?path.join(root,...m[0].split('/')):root;
    if(m.length===3){
      const st=stat(f,q);
      if(!st.isDirectory()||st.isSymbolicLink()||identity(st)!==m[1]||canonical(entries(f,q))!==canonical(m[2]))fail('E_MODIFIED','Tree membership changed');
    }
    else if(stamp(stat(f,q))!==m[1]||!readFile(f,q).equals(map.get(m[0])))fail('E_MODIFIED','Tree file changed during capture');
  }
  return {
    map,meta,files:inventory(map)
  };
}
function captureInputs(f,root,ps){
  const chain=ancestors(f,root),map=new Map(),meta=[];
  let total=0;
  for(const p of paths(ps)){
    const full=path.join(root,...p.split('/'));
    ancestors(f,path.dirname(full));
    const b=readFile(f,full);
    total+=b.length;
    if(total>MAX_TOTAL)fail('E_LAYOUT','Input size limit');
    map.set(p,b);
    meta.push([p,stamp(stat(f,full)),sha256(b)]);
  }
  sameAncestors(f,chain);
  return {
    map,meta,chain
  };
}
function recaptureInputs(f,root,snap){
  sameAncestors(f,snap.chain);
  for(const [p,st,hash]of snap.meta){
    const q=path.join(root,...p.split('/'));
    ancestors(f,path.dirname(q));
    if(stamp(stat(f,q))!==st||sha256(readFile(f,q))!==hash)fail('E_MODIFIED','Materialization input changed');
  }
}
export function semver(v){
  if(typeof v!=='string'||v.length>128||!/^[\x00-\x7f]+$/.test(v))fail('E_VERSION','Invalid SemVer');
  const m=/^(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)(?:-([0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?$/.exec(v);
  if(!m)fail('E_VERSION','Invalid SemVer');
  const pre=m[4]?.split('.')||[];
  for(const n of pre)if(/^[0-9]+$/.test(n)&&n.length>1&&n[0]==='0')fail('E_VERSION','Leading zero prerelease');
  return {
    core:m.slice(1,4).map(BigInt),pre
  };
}
function compare(a,b){
  a=semver(a);
  b=semver(b);
  for(let i=0; i<3; i++)if(a.core[i]!==b.core[i])return a.core[i]>b.core[i]?1:-1;
  if(!a.pre.length||!b.pre.length)return a.pre.length===b.pre.length?0:a.pre.length?-1:1;
  for(let i=0; i<Math.max(a.pre.length,b.pre.length); i++){
    if(a.pre[i]===undefined)return -1;
    if(b.pre[i]===undefined)return 1;
    const x=a.pre[i],y=b.pre[i];
    if(x===y)continue;
    const xn=/^\d+$/.test(x),yn=/^\d+$/.test(y);
    return xn&&yn?(BigInt(x)>BigInt(y)?1:-1):xn!==yn?(xn?-1:1):(x>y?1:-1);
  }
  return 0;
}
function records(rs,code='E_PROVENANCE'){
  if(!Array.isArray(rs))fail(code,'Invalid hash inventory');
  paths(rs.map(r=>r.path));
  let total=0;
  for(const r of rs){
    exact(r,['path','bytes','sha256'],code);
    if(!Number.isSafeInteger(r.bytes)||r.bytes<0||r.bytes>MAX_FILE||!HEX.test(r.sha256))fail(code,'Invalid hash record');
    total+=r.bytes;
  }
  if(total>MAX_TOTAL)fail(code,'Inventory size limit');
}
function provenanceFields(o,code){
  semver(o.version);
  if(o.schema_version!==1||o.repository!==REPO||!HEX.test(o.source_digest))fail(code,'Invalid provenance');
  if(o.provenance_kind==='release'){
    if(!COMMIT.test(o.source_commit))fail(code,'Invalid release commit');
  }
  else if(o.provenance_kind!=='source-package'||o.source_commit!==null)fail(code,'Invalid provenance kind');
}
const BASE='https://github.com/1235357/egm-agent-skill/blob/c186b5c941b9ed40d97d9b98f9b751ea31014526/';
const REWRITES={
  'SKILL.md':[['../examples/self-application/README.md','references/verification-record.md']], 'references/self-application.md':[['../../examples/self-application/README.md','verification-record.md']], 'references/evidence-contract.md':[['../../examples/self-application/README.md','verification-record.md']], 'references/verification-record.md':[ ['../../elephant-goldfish/references/self-application.md','self-application.md'],['../../elephant-goldfish/scripts/egm_gate.py','../scripts/egm_gate.py'],['../../elephant-goldfish/scripts/egm_runner.py','../scripts/egm_runner.py'],['../../elephant-goldfish/references/source-catalog.json','source-catalog.json'],['../../elephant-goldfish/tests/test_gate.py','../tests/test_gate.py'],['../../elephant-goldfish/tests/test_runner.py','../tests/test_runner.py'],['../../elephant-goldfish/tests/test_public_package.py',BASE+'elephant-goldfish/tests/test_public_package.py'],['../../elephant-goldfish/scripts/check_public_export.py','../scripts/check_public_export.py'],['../../elephant-goldfish/tests/test_export.py','../tests/test_export.py'],['../../README.md#check-a-public-export',BASE+'README.md#check-a-public-export'],['../../public-files.json',BASE+'public-files.json']]
};
function text(b){
  try{
    return new TextDecoder('utf-8',{
      fatal:true
    }).decode(b);
  }
  catch{
    fail('E_LAYOUT','Invalid text encoding');
  }
}
// Supported Markdown: ordinary inline links and full/collapsed reference links.
// Heading anchors: lowercase ASCII, remove punctuation except hyphen/underscore,
// whitespace to hyphen; repeated headings receive -1, -2, ... suffixes.
export function validateLinks(map){
  for(const [p,b]of map){
    if(!p.endsWith('.md'))continue;
    let s=text(b).replaceAll('[A-Za-z0-9][A-Za-z0-9_.-]{0,63}', 'ASCII_ID_NOTATION').replace(/^```[^\n]*\n[\s\S]*?^```\s*$/gm,'').replace(/`[^`\n]*`/g,'');
    const refs=new Map();
    s=s.replace(/^\s*\[([^\]\n]+)\]:\s*(\S+)\s*$/gm,(_,k,d)=>{
      if(refs.has(k.toLowerCase()))fail('E_LAYOUT','Duplicate Markdown reference'); refs.set(k.toLowerCase(),d); return '';
    });
    const dest=[...refs.values()];
    s=s.replace(/!?\[([^\]\n]*)\]\(([^()\n]*)\)/g,(_,label,d)=>{
      if(!d||/\s/.test(d))fail('E_LAYOUT','Unsupported Markdown destination'); dest.push(d); return '';
    });
    s=s.replace(/!?\[([^\]\n]+)\]\[([^\]\n]*)\]/g,(_,label,id)=>{
      const d=refs.get((id||label).toLowerCase()); if(!d)fail('E_LAYOUT','Undefined Markdown reference in '+p+' '+id); dest.push(d); return '';
    });
    s=s.replace(/\[([^\]\n]+)\]/g,(whole,label)=>{
      const d=refs.get(label.toLowerCase()); if(d){
        dest.push(d); return '';
      }
      return whole;
    });
    s=s.replace(/<([^<>\s]+)>/g,(whole,d)=>{
      if(/^[A-Za-z][A-Za-z0-9+.-]*:/.test(d)){
        dest.push(d); return '';
      }
      return whole;
    });
    if(/\]\s*\(|\]\[|<\/?(?:a|img)\b[^>]*(?:href|src)\s*=/i.test(s))fail('E_LAYOUT','Unsupported local link syntax in '+p);
    for(const d0 of dest){
      if(/^https:\/\//.test(d0)){
        try{
          const u=new URL(d0);
          if(u.username||u.password)fail('E_LAYOUT','URL credentials unsupported');
        }
        catch{
          fail('E_LAYOUT','Invalid external URL');
        }
        continue;
      }
      if(/^[A-Za-z][A-Za-z0-9+.-]*:/.test(d0)||d0.startsWith('//'))fail('E_LAYOUT','Unsupported URL scheme');
      let d;
      try{
        d=decodeURIComponent(d0);
      }
      catch{
        fail('E_LAYOUT','Invalid URL encoding');
      }
      if(d.includes('?')||d.includes('\\')||d.startsWith('/')||d.includes('\0'))fail('E_LAYOUT','Unsafe local link');
      const pieces=d.split('#');
      if(pieces.length>2)fail('E_LAYOUT','Invalid fragment');
      const target=pieces[0]?path.posix.normalize(path.posix.join(path.posix.dirname(p),pieces[0])):p;
      safePath(target);
      if(!map.has(target))fail('E_LAYOUT','Missing local link target');
      if(pieces.length===2){
        const t=text(map.get(target)),anchors=new Set(),seen=new Map();
        for(const m of t.matchAll(/^#{1,6}\s+(.+?)\s*#*\s*$/gm)){
          let a=m[1].toLowerCase().replace(/[^a-z0-9_\-\s]/g,'').trim().replace(/\s+/g,'-');
          const n=seen.get(a)||0;
          seen.set(a,n+1);
          anchors.add(a+(n?'-'+n:''));
        }
        for(const m of t.matchAll(/<a\s+(?:name|id)=["']([^"']+)["']\s*>/g))anchors.add(m[1]);
        if(!anchors.has(pieces[1]))fail('E_LAYOUT','Missing local heading anchor');
      }
    }
  }
}
function packageInputs(f,root){
  const config=readJSON(f,path.join(root,'distribution/config.json')),layout=readJSON(f,path.join(root,'distribution/layout.json'));
  exact(config,['schema_version','repository','version','skill_name','package_name','plugin_name','runtime_pins','historical_snapshot_commit']);
  exact(layout,['skill_source_files','npm_source_files','source_files']);
  for(const k of Object.keys(layout))paths(layout[k]);
  if(config.schema_version!==1||config.repository!==REPO||config.skill_name!==SKILL||config.package_name!==MANAGER||config.plugin_name!==MANAGER||config.historical_snapshot_commit!=='c186b5c941b9ed40d97d9b98f9b751ea31014526'||canonical(config.runtime_pins)!==canonical(PINS))fail('E_LAYOUT','Configuration mismatch');
  semver(config.version);
  const snap=captureInputs(f,root,layout.npm_source_files);
  if(canonical(parseJSON(snap.map.get('distribution/config.json')||Buffer.alloc(0)))!==canonical(config)||canonical(parseJSON(snap.map.get('distribution/layout.json')||Buffer.alloc(0)))!==canonical(layout))fail('E_MODIFIED','Configuration changed during capture');
  const pkg=parseJSON(snap.map.get('package.json')||Buffer.alloc(0));
  if(pkg.name!==MANAGER||pkg.version!==config.version||pkg.type!=='module'||pkg.license!=='UNLICENSED'||pkg.private!==false||canonical(pkg.bin)!==canonical({
    'egm-skill':'distribution/cli.mjs'
  })||['scripts','dependencies','devDependencies','optionalDependencies','peerDependencies'].some(k=>Object.hasOwn(pkg,k)))fail('E_LAYOUT','Unsafe package metadata');
  const plugin=parseJSON(snap.map.get('plugin.json')||Buffer.alloc(0));
  exact(plugin,['$schema','name','version','description','repository']);
  if(plugin.$schema!=='https://agent-plugins.org/schemas/1.0.0/plugin.schema.json'||plugin.name!==MANAGER||plugin.version!==config.version||plugin.repository!=='https://github.com/'+REPO||typeof plugin.description!=='string'||!plugin.description.trim())fail('E_LAYOUT','Invalid plugin manifest');
  for(const [p,h]of Object.entries(PINS))if(!snap.map.has(p)||sha256(snap.map.get(p))!==h)fail('E_PROVENANCE','Runtime pin mismatch');
  return {
    config,layout,snap
  };
}
export function materializeSkill(sourceRoot,provenance,fs=nativeFs){
  if(process.platform!=='linux')fail('E_PLATFORM','Filesystem operations are supported on Linux only');
  const {
    config,layout,snap
  }
  =packageInputs(fs,sourceRoot);
  let kind,commit,digest;
  if(provenance){
    exact(provenance,['schema_version','repository','version','source_commit','npm_source_files','source_files','source_digest'],'E_PROVENANCE');
    records(provenance.source_files);
    records(provenance.npm_source_files);
    if(provenance.schema_version!==1||provenance.repository!==REPO||provenance.version!==config.version||!COMMIT.test(provenance.source_commit)||canonical(provenance.source_files.map(x=>x.path))!==canonical(layout.source_files)||sha256(canonical(provenance.source_files))!==provenance.source_digest||canonical(provenance.npm_source_files)!==canonical(inventory(snap.map)))fail('E_PROVENANCE','Release provenance mismatch');
    // Both inventories describe the same canonical source snapshot. A valid
    // digest of the full inventory cannot excuse contradictory shipped records.
    const sourceRecords=new Map(provenance.source_files.map(record=>[record.path,record]));
    for(const shipped of provenance.npm_source_files){
      const source=sourceRecords.get(shipped.path);
      if(!source||source.path!==shipped.path||source.bytes!==shipped.bytes||source.sha256!==shipped.sha256){
        fail('E_PROVENANCE','Shipped input contradicts full source provenance');
      }
    }
    kind='release';
    commit=provenance.source_commit;
    digest=provenance.source_digest;
  }
  else{
    kind='source-package';
    commit=null;
    digest=sha256(canonical(inventory(snap.map)));
  }
  const out=new Map();
  for(const p of layout.skill_source_files){
    if(!p.startsWith(SKILL+'/')||p===SKILL+'/tests/test_public_package.py'||!snap.map.has(p))fail('E_LAYOUT','Invalid skill layout');
    out.set(p.slice(SKILL.length+1),snap.map.get(p));
  }
  const example=snap.map.get('examples/self-application/README.md');
  if(!example)fail('E_LAYOUT','Missing verification record');
  out.set('references/verification-record.md',example);
  for(const [p,rs]of Object.entries(REWRITES)){
    if(!out.has(p))fail('E_LAYOUT','Missing rewrite input');
    let s=text(out.get(p));
    for(const [from,to]of rs){
      const needle=']('+from+')';
      if(s.split(needle).length!==2)fail('E_LAYOUT','Rewrite occurrence mismatch');
      s=s.replace(needle,']('+to+')');
    }
    out.set(p,Buffer.from(s));
  }
  const skill=text(out.get('SKILL.md')||Buffer.alloc(0)),yaml=text(out.get('agents/openai.yaml')||Buffer.alloc(0));
  if(!/^---\nname: elephant-goldfish\ndescription: [^\n]+\n---\n/.test(skill)||!/^interface:\n  display_name: "[^"\n]+"\n  short_description: "[^"\n]+"\n  default_prompt: "[^"\n]+"\npolicy:\n  allow_implicit_invocation: true\n$/.test(yaml))fail('E_LAYOUT','Unsupported skill metadata');
  validateLinks(out);
  out.set('distribution.json',jsonBytes({
    schema_version:1,repository:REPO,version:config.version,source_commit:commit,provenance_kind:kind,source_digest:digest,files:inventory(out)
  }));
  recaptureInputs(fs,sourceRoot,snap);
  return new Map([...out].sort(([a],[b])=>a<b?-1:1));
}
function validateTree(f,p){
  if(!exists(f,path.join(p,'.egm-install.json')))fail('E_UNMANAGED','Managed receipt is missing');
  const shot=tree(f,p),receipt=parseJSON(shot.map.get('.egm-install.json'),'E_MODIFIED');
  exact(receipt,['schema_version','manager','skill','version','repository','source_commit','provenance_kind','source_digest','payload_manifest_sha256','files','transaction'],'E_MODIFIED');
  provenanceFields(receipt,'E_MODIFIED');
  if(receipt.manager!==MANAGER||receipt.skill!==SKILL||!UUID.test(receipt.transaction)||!HEX.test(receipt.payload_manifest_sha256))fail('E_MODIFIED','Invalid managed receipt');
  records(receipt.files,'E_MODIFIED');
  const expectedDirs=new Set();
  for(const file of shot.map.keys()){
    const parts=file.split('/');
    for(let i=1; i<parts.length; i++)expectedDirs.add(parts.slice(0,i).join('/'));
  }
  for(const m of shot.meta)if(m.length===3&&m[0]&&!expectedDirs.has(m[0]))fail('E_MODIFIED','Unexpected managed directory');
  const payload=new Map(shot.map);
  payload.delete('.egm-install.json');
  if(canonical(inventory(payload))!==canonical(receipt.files))fail('E_MODIFIED','Managed payload was modified');
  const mb=payload.get('distribution.json');
  if(!mb||sha256(mb)!==receipt.payload_manifest_sha256)fail('E_MODIFIED','Payload manifest digest mismatch');
  const manifest=parseJSON(mb,'E_MODIFIED');
  exact(manifest,['schema_version','repository','version','source_commit','provenance_kind','source_digest','files'],'E_MODIFIED');
  provenanceFields(manifest,'E_MODIFIED');
  records(manifest.files,'E_MODIFIED');
  payload.delete('distribution.json');
  if(canonical(inventory(payload))!==canonical(manifest.files))fail('E_MODIFIED','Payload manifest inventory mismatch');
  for(const k of ['version','repository','source_commit','provenance_kind','source_digest'])if(receipt[k]!==manifest[k])fail('E_MODIFIED','Receipt provenance mismatch');
  for(const [r,h]of Object.entries(PINS)){
    const b=payload.get(r.slice(SKILL.length+1));
    if(!b||sha256(b)!==h)fail('E_MODIFIED','Managed runtime pin mismatch');
  }
  return {
    receipt,manifest,files:shot.files,meta:shot.meta,receipt_sha256:sha256(shot.map.get('.egm-install.json'))
  };
}
export function validateManagedTree(p){
  if(process.platform!=='linux')fail('E_PLATFORM','Filesystem operations are supported on Linux only');
  ancestors(nativeFs,p);
  return validateTree(nativeFs,p);
}
function matchTree(f,p,snap){
  const current=validateTree(f,p);
  if(canonical(current.files)!==canonical(snap.files)||canonical(current.meta)!==canonical(snap.meta))fail('E_MODIFIED','Managed tree changed since capture');
  return current;
}
function matchesContent(f,p,snap){
  const current=validateTree(f,p);
  if(canonical(current.files)!==canonical(snap.files)||canonical(current.meta)!==canonical(snap.meta))fail('E_MODIFIED','Managed tree changed since staging');
  return current;
}
function validateJournal(j,target,tx){
  exact(j,['schema_version','transaction','target','kind','phase','old_receipt_sha256','new_receipt_sha256','live_name'],'E_RECOVERY_REQUIRED');
  if(j.schema_version!==1||j.transaction!==tx||j.target!==target||!['install','upgrade'].includes(j.kind)||!['staging','prepared','old_moved','activated','committed','aborted','rolled_back','rollback_failed'].includes(j.phase)||j.live_name!==SKILL||!HEX.test(j.new_receipt_sha256)||(j.kind==='install'?j.old_receipt_sha256!==null:!HEX.test(j.old_receipt_sha256)))fail('E_RECOVERY_REQUIRED','Invalid transaction journal');
}
function checkState(f,target){
  const names=entries(f,target);
  let scanned=names.length;
  for(const n of names){
    if(n===LOCK){
      const s=stat(f,path.join(target,n));
      if(!s.isFile()||s.isSymbolicLink()||s.nlink!==1)fail('E_PATH','Unsafe operation lock');
      fail('E_BUSY','An operation lock exists; manual inspection required');
    }
  }
  for(const n of names){
    if(!n.startsWith(PREFIX))continue;
    const tx=n.slice(PREFIX.length);
    if(!UUID.test(tx))fail('E_RECOVERY_REQUIRED','Unrecognized transaction directory');
    const p=path.join(target,n);
    try{
      const s=stat(f,p);
      if(!s.isDirectory()||s.isSymbolicLink())fail('E_RECOVERY_REQUIRED','Unsafe transaction directory');
      const shot=tree(f,p,1024-scanned),jb=shot.map.get('journal.json');
      scanned+=shot.meta.length-1;
      if(!jb)fail('E_RECOVERY_REQUIRED','Missing transaction journal');
      const j=parseJSON(jb,'E_RECOVERY_REQUIRED');
      validateJournal(j,target,tx);
      for(const name of entries(f,p))if(!['journal.json','stage','backup','failed-new'].includes(name)&&!/^journal-[a-f0-9-]{36}\.tmp$/.test(name))fail('E_RECOVERY_REQUIRED','Unknown retained transaction entry');
      if(!['committed','aborted','rolled_back'].includes(j.phase))fail('E_RECOVERY_REQUIRED','Incomplete transaction requires manual recovery');
    }
    catch(e){
      if(e instanceof Failure)throw e;
      fail('E_RECOVERY_REQUIRED','Cannot inspect retained transaction');
    }
  }
}
function exclusiveFile(f,p,b,mode){
  const fd=f.openSync(p,'wx',mode);
  try{
    let offset=0;
    while(offset<b.length){
      const n=f.writeSync(fd,b,offset,b.length-offset);
      if(!n)throw new Error('Short write');
      offset+=n;
    }
  }
  finally{
    f.closeSync(fd);
  }
}
function installTransaction(f,target,command,candidate,old,initialAncestors,context){
  const tx=randomUUID(),lockPath=path.join(target,LOCK),op=path.join(target,PREFIX+tx),live=path.join(target,SKILL),stage=path.join(op,'stage'),backup=path.join(op,'backup'),failed=path.join(op,'failed-new');
  const manifest=parseJSON(candidate.get('distribution.json'));
  const receipt={
    schema_version:1,manager:MANAGER,skill:SKILL,version:manifest.version,repository:REPO,source_commit:manifest.source_commit,provenance_kind:manifest.provenance_kind,source_digest:manifest.source_digest,payload_manifest_sha256:sha256(candidate.get('distribution.json')),files:inventory(candidate),transaction:tx
  };
  const rb=jsonBytes(receipt);
  let lockId=null,lockBytes=jsonBytes({
    schema_version:1,transaction:tx,pid:process.pid,command,target
  }),ownedOp=false,oldMoved=false,activated=false,committed=false,staged=null,opId=null;
  let journal={
    schema_version:1,transaction:tx,target,kind:old?'upgrade':'install',phase:'staging',old_receipt_sha256:old?.receipt_sha256||null,new_receipt_sha256:sha256(rb),live_name:SKILL
  };
  function ownLock(){
    const s=stat(f,lockPath);
    if(!s.isFile()||s.nlink!==1||identity(s)!==lockId||!readFile(f,lockPath,MAX_JSON).equals(lockBytes))fail('E_RECOVERY_REQUIRED','Operation lock identity changed');
  }
  function guard(){
    sameAncestors(f,initialAncestors);
    ownLock();
    if(ownedOp){
      const s=stat(f,op);
      if(!s.isDirectory()||s.isSymbolicLink()||identity(s)!==opId)fail('E_RECOVERY_REQUIRED','Transaction directory identity changed');
    }
  }
  function unlock(){
    guard();
    f.unlinkSync(lockPath);
  }
  function persist(phase){
    guard();
    journal={
      ...journal,phase
    };
    const temp=path.join(op,'journal-'+randomUUID()+'.tmp');
    exclusiveFile(f,temp,jsonBytes(journal),0o600);
    guard();
    const jp=path.join(op,'journal.json');
    const before=exists(f,jp);
    if(before&&(!before.isFile()||before.isSymbolicLink()||before.nlink!==1))fail('E_RECOVERY_REQUIRED','Unsafe journal destination');
    f.renameSync(temp,jp);
  }
  function move(src,dst,expected){
    guard();
    const s=stat(f,src);
    if(!s.isDirectory()||s.isSymbolicLink()||identity(s)!==expected)fail('E_RECOVERY_REQUIRED','Rename source changed');
    if(exists(f,dst))fail('E_RECOVERY_REQUIRED','Rename destination unexpectedly exists');
    f.renameSync(src,dst);
  }
  try{
    sameAncestors(f,initialAncestors);
    try{
      exclusiveFile(f,lockPath,lockBytes,0o600);
    }
    catch(e){
      if(e.code==='EEXIST')fail('E_BUSY','An operation lock exists');
      throw e;
    }
    lockId=identity(stat(f,lockPath));
    context.transaction=tx;
    guard();
    if(old)matchTree(f,live,old);
    else if(exists(f,live))fail('E_MODIFIED','Live destination appeared');
    f.mkdirSync(op,{
      mode:0o700
    });
    ownedOp=true;
    opId=identity(stat(f,op));
    persist('staging');
    f.mkdirSync(stage,{
      mode:0o700
    });
    const dirs=new Set();
    for(const [r,b]of [...candidate,['.egm-install.json',rb]]){
      const parts=r.split('/');
      let d=stage;
      for(const name of parts.slice(0,-1)){
        d=path.join(d,name);
        if(!dirs.has(d)){
          f.mkdirSync(d,{
            mode:0o755
          });
          dirs.add(d);
        }
      }
      exclusiveFile(f,path.join(stage,...parts),b,0o644);
    }
    staged=validateTree(f,stage);
    persist('prepared');
    guard();
    if(old)matchTree(f,live,old);
    else if(exists(f,live))fail('E_MODIFIED','Live destination appeared');
    if(old){
      move(live,backup,old.meta[0][1]);
      oldMoved=true;
      context.backup=backup;
      persist('old_moved');
    }
    move(stage,live,staged.meta[0][1]);
    activated=true;
    persist('activated');
    matchesContent(f,live,staged);
    persist('committed');
    committed=true;
    try{
      unlock();
    }
    catch{
      fail('E_RECOVERY_REQUIRED','Filesystem commit completed; lock cleanup requires manual inspection');
    }
    return {
      transaction:tx,backup:old?backup:null
    };
  }
  catch(error){
    if(committed)throw error;
    if(lockId===null)throw error;
    try{
      guard();
    }
    catch{
      fail('E_RECOVERY_REQUIRED','State changed; transaction and lock retained');
    }
    if(!ownedOp){
      try{
        unlock();
      }
      catch{
        fail('E_RECOVERY_REQUIRED','Preflight failed and lock cleanup requires inspection');
      }
      throw error;
    }
    // Journal persistence is the commit point, even if a filesystem wrapper reports
    // an exception after completing its rename. Inspect physical state, not flags.
    try{
      const jp=path.join(op,'journal.json');
      if(exists(f,jp)){
        const actual=readJSON(f,jp,'E_RECOVERY_REQUIRED');
        validateJournal(actual,target,tx);
        if(actual.phase==='committed'){
          if(!staged)fail('E_RECOVERY_REQUIRED','Committed transaction lacks captured payload');
          matchesContent(f,live,staged);
          fail('E_RECOVERY_REQUIRED','Filesystem commit completed; command cleanup requires manual inspection');
        }
      }
    }
    catch(e){
      if(e instanceof Failure&&e.code==='E_RECOVERY_REQUIRED')throw e;
      fail('E_RECOVERY_REQUIRED','Cannot establish transaction commit state');
    }
    try{
      if(staged&&exists(f,live)&&identity(stat(f,live))===staged.meta[0][1])activated=true;
      if(old&&exists(f,backup)&&identity(stat(f,backup))===old.meta[0][1])oldMoved=true;
      if(activated){
        matchesContent(f,live,staged);
        if(old){
          matchesContent(f,backup,old);
        }
        move(live,failed,staged.meta[0][1]);
        if(old){
          move(backup,live,old.meta[0][1]);
          context.backup=null;
        }
        persist(old?'rolled_back':'aborted');
        unlock();
      }
      else if(oldMoved){
        if(exists(f,live))fail('E_ROLLBACK','Live destination blocks rollback');
        matchesContent(f,backup,old);
        move(backup,live,old.meta[0][1]);
        context.backup=null;
        persist('rolled_back');
        unlock();
      }
      else{
        persist('aborted');
        unlock();
      }
    }
    catch{
      try{
        persist('rollback_failed');
      }
      catch{
        /* Preserve every tree and lock if journal persistence also fails. */
      }
      fail('E_ROLLBACK','Rollback could not be completed; retained trees and lock require manual inspection');
    }
    fail('E_IO','Operation failed; original state restored and transaction evidence retained');
  }
}
function parseArgs(argv){
  if(argv.length===1&&['--help','--version'].includes(argv[0]))return {
    command:argv[0]
  };
  if(!['install','upgrade','verify'].includes(argv[0]))fail('E_USAGE','Expected install, upgrade, verify, --help or --version');
  const command=argv[0];
  let target=null,dry=false;
  for(let i=1; i<argv.length; i++){
    if(argv[i]==='--target'&&target===null&&typeof argv[i+1]==='string'&&!argv[i+1].startsWith('--'))target=argv[++i];
    else if(argv[i]==='--dry-run'&&!dry&&command!=='verify')dry=true;
    else fail('E_USAGE','Unknown, duplicate or incomplete argument');
  }
  if(target===null)fail('E_USAGE','An explicit --target is required');
  return {
    command,target,dry
  };
}
function statusCode(code){
  if(code==='E_USAGE')return 2;
  if(['E_BUSY','E_RECOVERY_REQUIRED'].includes(code))return 4;
  if(['E_IO','E_ROLLBACK'].includes(code))return 5;
  return 3;
}
function boundedDetail(s){
  return Buffer.from(String(s)).subarray(0,2048).toString('utf8').replace(/\uFFFD$/,'');
}
export function run(argv,{
  fs=nativeFs,stdout=process.stdout,stderr=process.stderr,platform=process.platform
}
={
}){
  let command=argv[0]||'',target=null,version=null,transaction=null,backup=null;
  function output(o){
    stdout.write(canonical(o)+'\n');
  }
  try{
    const args=parseArgs(argv);
    command=args.command;
    target=args.target||null;
    if(command==='--help'){
      stdout.write('egm-skill --help | --version | install --target ABS [--dry-run] | verify --target ABS | upgrade --target ABS [--dry-run]\n');
      return 0;
    }
    if(command==='--version'){
      const pkg=readJSON(fs,path.join(ROOT,'package.json'));
      semver(pkg.version);
      stdout.write(pkg.version+'\n');
      return 0;
    }
    if(platform!=='linux'||process.platform!=='linux')fail('E_PLATFORM','Filesystem operations are supported on Linux only');
    const chain=ancestors(fs,target);
    checkState(fs,target);
    const live=path.join(target,SKILL);
    let old=null;
    if(exists(fs,live)){
      ancestors(fs,live);
      old=validateTree(fs,live);
    }
    if(command==='verify'){
      if(!old)fail('E_UNMANAGED','No managed installation exists');
      version=old.receipt.version;
      output({
        schema_version:1,ok:true,command,status:'verified',version,target,code:'OK',detail:'Recorded installed payload verified independently of CLI version',transaction:null,backup:null
      });
      return 0;
    }
    const pp=path.join(ROOT,'distribution/provenance.json'), provenanceStat=exists(fs,pp);
    const provenance=provenanceStat?readJSON(fs,pp,'E_PROVENANCE'):null;
    if(provenanceStat&&(!provenance||typeof provenance!=='object'))fail('E_PROVENANCE','Invalid generated provenance');
    const candidate=materializeSkill(ROOT,provenance,fs),manifest=parseJSON(candidate.get('distribution.json'));
    if(provenanceStat){
      if(stamp(stat(fs,pp))!==stamp(provenanceStat)||canonical(readJSON(fs,pp,'E_PROVENANCE'))!==canonical(provenance))fail('E_PROVENANCE','Generated provenance changed');
    }
    else if(exists(fs,pp))fail('E_PROVENANCE','Generated provenance appeared during capture');
    version=manifest.version;
    let unchanged=false;
    if(old){
      const equal=old.receipt.version===version&&old.receipt.source_digest===manifest.source_digest&&canonical(old.receipt.files)===canonical(inventory(candidate));
      if(equal)unchanged=true;
      else if(command==='install')fail('E_VERSION','A different managed version exists; use explicit upgrade');
      else if(compare(version,old.receipt.version)<=0||(!semver(old.receipt.version).pre.length&&semver(version).pre.length))fail('E_VERSION','Candidate is not an allowed strictly newer version');
    }
    else if(command==='upgrade')fail('E_UNMANAGED','Upgrade requires an existing managed installation');
    let status;
    if(args.dry)status='planned';
    else if(unchanged)status='unchanged';
    else{
      const context={
      };
      try{
        installTransaction(fs,target,command,candidate,old,chain,context);
      }
      finally{
        transaction=context.transaction||null;
        backup=context.backup||null;
      }
      status=old?'upgraded':'installed';
    }
    output({
      schema_version:1,ok:true,command,status,version,target,code:'OK',detail:args.dry?'Validated plan; no files written':(semver(version).pre.length?'Prerelease payload; explicit local installation':'Payload validated'),transaction,backup
    });
    return 0;
  }
  catch(e){
    const code=e instanceof Failure?e.code:'E_IO';
    try{
      output({
        schema_version:1,ok:false,command,status:'error',version,target,code,detail:boundedDetail(e instanceof Failure?e.message:'Filesystem or output operation failed'),transaction,backup
      });
    }
    catch{
      try{
        stderr.write('egm-skill: output delivery failed\n');
      }
      catch{
      }
      return 5;
    }
    return statusCode(code);
  }
}
