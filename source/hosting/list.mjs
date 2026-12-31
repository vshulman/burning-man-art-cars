// node list.mjs <upload folder>: writes a/files.<hash>.txt, the list (path hash size) of every file in the folder, so the next upload can read it from the live site instead of having it typed in. See README, "The file list"
import fs from 'fs';import path from 'path';import crypto from 'crypto';import {execFileSync} from 'child_process';const d=process.argv[2];
for(const f of fs.readdirSync(d+'/a'))if(/^files\.[0-9a-f]{10}\.txt$/.test(f))fs.unlinkSync(path.join(d,'a',f));
const m=JSON.parse(execFileSync('node',[new URL('upload.mjs',import.meta.url).pathname,'manifest',d]));const t=Object.entries(m).map(([k,v])=>k+' '+v.hash+' '+v.size).join('\n')+'\n';
const n='files.'+crypto.createHash('sha256').update(t).digest('hex').slice(0,10)+'.txt';fs.writeFileSync(path.join(d,'a',n),t);console.log('/a/'+n)
