// Is every file of a build on the public site yet?  node gate.mjs <out> [seconds=45] [url]
// Asks for every file under a throwaway address (?g=...), so it reaches the host itself and leaves no early 404 in a cache.
// Passes (exit 0) only after a full stretch of <seconds> without one bad answer; one bad answer starts the stretch again. Gives up after 5 minutes.
import fs from 'fs';import path from 'path';import {execFile} from 'child_process';
const [,,out,secs=45,url='https://driveplaya.com']=process.argv,T=Date.now(),names=fs.readdirSync(path.join(out,'a')).map(f=>'a/'+f);
const size=Object.fromEntries(names.map(f=>[f,fs.statSync(path.join(out,f)).size]));const s=()=>((Date.now()-T)/1000).toFixed(0)+'s';
// a new curl each time means a new connection, and so possibly another server
const ask=f=>new Promise(r=>execFile('curl',['-sI','-m','15','-w','\n%{http_code}',`${url}/${f}?g=${Date.now()}${Math.random()}`],(e,o='')=>r(+o.trim().split('\n').pop()==200)));
let clean=Date.now(),n=0,bad=0;while(Date.now()-T<300e3){const q=[...names];const miss=[];await Promise.all(Array.from({length:8},async()=>{let f;while(f=q.pop()){n++;if(!await ask(f))miss.push(f)}}));
 if(miss.length){bad+=miss.length;clean=Date.now();console.log(s(),'not there yet:',miss.join(' '))}else if(Date.now()-clean>secs*1000){console.log(`${s()} all ${names.length} files there for ${secs}s, ${n} requests, ${bad} bad`);process.exit(0)}
 await new Promise(r=>setTimeout(r,1000))}console.log('gave up, do not go on to the next step');process.exit(1)
