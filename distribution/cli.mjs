#!/usr/bin/env node
import fs from 'node:fs';
import {
  run
}
from './lib.mjs';
// Stream errors can arrive asynchronously after write() returned. Never report
// successful command delivery on a closed pipe; filesystem commits remain intact.
process.stdout.on('error',()=>{
  process.exitCode=5;
});
process.stderr.on('error',()=>{
  process.exitCode=5;
});
process.exitCode=run(process.argv.slice(2),{
  fs,stdout:process.stdout,stderr:process.stderr,platform:process.platform
});
