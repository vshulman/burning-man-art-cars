// node page60.mjs <car id>: its preview page has to answer for 60 s without a miss before the id goes into the live rule
import {execFile} from 'child_process';const g=()=>new Promise(r=>execFile('curl',['-s','-m','15','-o','/dev/null','-w','%{http_code}','https://driveplaya.com/c/'+process.argv[2]],(e,o)=>r(o)));
let last=Date.now(),n=0,bad=0;const t0=Date.now();while(Date.now()-last<60e3&&Date.now()-t0<112e3){const R=await Promise.all(Array(8).fill().map(g));n+=8;const b=R.filter(x=>x!='200').length;if(b){bad+=b;last=Date.now()}await new Promise(r=>setTimeout(r,700))}
console.log(process.argv[2]+' page:',n,'asked,',bad,'misses, clean for',Math.round((Date.now()-last)/1e3)+'s');
