// Every table entry and every a/ name used in the scripts and pages of a build must exist.  node cover.mjs <out>
import fs from 'fs';import path from 'path';const out=process.argv[2],F=new Set(fs.readdirSync(path.join(out,'a')).map(f=>'a/'+f)),seen=new Set();let bad=0;
for(const f of[...F].filter(f=>f.endsWith('.js')).concat(fs.readdirSync(out).filter(f=>f.endsWith('.html')))){const t=fs.readFileSync(path.join(out,f),'utf8');for(const[n]of t.matchAll(/\ba\/[\w-]+\.[0-9a-f]{10}\.\w+/g)){seen.add(n);if(!F.has(n)){bad++;console.log(f,'asks for missing',n)}}}
console.log(seen.size,'names used,',bad,'missing; files nobody names:',[...F].filter(f=>!seen.has(f)).join(' ')||'none');process.exit(bad?1:0)
