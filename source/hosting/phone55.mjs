// node phone55.mjs <out | https url> <pic.png> : phone size; waits for the sparkle ponies, turns the film look on, takes a picture, lists missing files and errors
import {createRequire} from 'module';import fs from 'fs';import http from 'http';import path from 'path';const {chromium}=createRequire('/opt/node22/lib/node_modules/x.js')('playwright');
const [src,pic]=process.argv.slice(2),live=/^https/.test(src),srv=http.createServer((q,r)=>{const u=q.url.split('?')[0],f=path.join(src,u=='/'?'index.html':u);if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':{'.html':'text/html','.js':'text/javascript'}[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)});
if(!live)await new Promise(r=>srv.listen(0,'127.0.0.1',r));const base=live?src:'http://127.0.0.1:'+srv.address().port,T=Date.now(),e=[],t=()=>Math.round((Date.now()-T)/1e3)+'s';
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'],proxy:live?{server:process.env.HTTPS_PROXY}:undefined}),p=await b.newPage({viewport:{width:390,height:664},hasTouch:true,isMobile:true});p.setDefaultTimeout(280e3);
p.on('response',r=>{const n=r.url().split('/').pop();if(/pon(y|ies)/.test(n))console.log('  ',r.status(),n);if(r.status()>=400)e.push(r.status()+' '+r.url())});p.on('pageerror',x=>e.push(x.message));p.on('console',m=>m.type()=='error'&&e.push(m.text().slice(0,160)));
await p.goto(base+'/?car=baaahs&drive&test',{waitUntil:'commit'});await p.waitForFunction("window.__app&&document.body.classList.contains('ready')",null,{polling:300});console.log('ready',t());
await p.evaluate("(()=>{const A=__app;window.__r=A.R.render;window.__c=A.comp.render;A.R.render=A.comp.render=()=>{}})()");
let ok=0;while(Date.now()-T<260e3){if(ok=await p.evaluate("!!__app.life?.folk?.ponies"))break;await p.waitForTimeout(5000)}console.log('ponies',ok,t());
await p.evaluate("(()=>{const A=__app;A.R.render=__r;A.comp.render=__c})()");await p.waitForTimeout(9000);await p.screenshot({path:pic,timeout:120e3});
console.log('errors',e.length,e.slice(0,6));await b.close();srv.close();process.exit(ok&&!e.length?0:1)
