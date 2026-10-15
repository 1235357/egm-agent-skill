#!/usr/bin/env node
import path from 'node:path';
import fs from 'node:fs';
import {
  materializeSkill,readProvenanceFile,canonical,sha256,Failure
}
from './lib.mjs';
process.stdout.on('error',()=>{
  process.exitCode=5;
});
process.stderr.on('error',()=>{
  process.exitCode=5;
});
try {
  const args=process.argv.slice(2), opts=new Map();
  for(let i=0; i<args.length; i+=2){
    if(!['--root','--provenance'].includes(args[i])||opts.has(args[i])||!args[i+1]||!path.isAbsolute(args[i+1]))throw new Error('Expected exact absolute --root and --provenance arguments');
    opts.set(args[i],args[i+1]);
  }
  if(opts.size!==2)throw new Error('Both --root and --provenance are required');
  if(process.platform!=='linux')throw new Failure('E_PLATFORM','Materialization is supported on Linux only');
  const provenancePath=opts.get('--provenance');
  const stamp=s=>[s.dev,s.ino,s.size,s.mtimeNs,s.ctimeNs,s.mode,s.nlink].map(String).join(':');
  const provenanceStamp=stamp(fs.lstatSync(provenancePath,{
    bigint:true
  }));
  const provenance=readProvenanceFile(provenancePath);
  if(!provenance||typeof provenance!=='object')throw new Error('Release provenance object required');
  const files=[...materializeSkill(opts.get('--root'),provenance)].map(([p,b])=>({
    path:p,bytes:b.length,sha256:sha256(b),data_base64:b.toString('base64')
  }));
  if(stamp(fs.lstatSync(provenancePath,{
    bigint:true
  }))!==provenanceStamp||canonical(readProvenanceFile(provenancePath))!==canonical(provenance))throw new Error('Provenance changed during materialization');
  if(files.length>256||files.reduce((s,f)=>s+f.bytes,0)>16777216)throw new Error('Payload bounds exceeded');
  process.stdout.write(canonical({
    schema_version:1,files
  })+'\n');
}
catch(e){
  process.stderr.write(canonical({
    ok:false,code:e.code||'E_LAYOUT',detail:'Materialization refused: '+String(e.message).slice(0,512)
  })+'\n');
  process.exitCode=3;
}
