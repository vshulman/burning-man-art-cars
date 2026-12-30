// Uploads a built folder to Cloudflare in two steps, with the account's sign-in staying in the Cloudflare connector.
//   node upload.mjs manifest <out>               prints the file list for POST .../workers/scripts/driveplaya/assets-upload-session
//   node upload.mjs send <out> <session.json>    session.json = {jwt,buckets} from that call. Writes the completion token to done.jwt
import fs from 'fs';import path from 'path';import crypto from 'crypto';
const [,,cmd,out,ses]=process.argv,ty={'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.txt':'text/plain; charset=utf-8','.jpg':'image/jpeg','.webp':'image/webp','.png':'image/png','.woff2':'font/woff2','.bin':'application/octet-stream','.json':'application/json'};
const M={},by={};for(const f of fs.readdirSync(out,{recursive:true})){const p=path.join(out,f);if(!fs.statSync(p).isFile()||f=='_headers'||path.basename(f).startsWith('.'))continue;const e=path.extname(f);if(!ty[e])throw Error('unexpected file '+f);const b=fs.readFileSync(p),hash=crypto.createHash('sha256').update(b).update(e).digest('hex').slice(0,32);M['/'+f]={hash,size:b.length};by[hash]=[p,ty[e]]}
if(cmd=='manifest')console.log(JSON.stringify(M));
else{const s=JSON.parse(fs.readFileSync(ses));let done=s.buckets.length?null:s.jwt;for(const g of s.buckets){const f=new FormData();for(const x of g){const k=Object.keys(by).filter(k=>k.startsWith(x));if(k.length!=1)throw Error("unknown or unclear hash "+x);const h=k[0];f.append(h,new Blob([fs.readFileSync(by[h][0]).toString('base64')],{type:by[h][1]}),h)}
 const r=await fetch(`https://api.cloudflare.com/client/v4/accounts/${s.account}/workers/assets/upload?base64=true`,{method:'POST',headers:{Authorization:'Bearer '+s.jwt},body:f});const j=await r.json().catch(()=>({}));console.log(r.status,g.length+' files',JSON.stringify(j.errors||''));if(!r.ok)process.exit(1);done=j.result?.jwt||done}
 fs.writeFileSync('done.jwt',done||'');console.log(done?'all sent':'no completion token')}
