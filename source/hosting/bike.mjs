// node bike.mjs <out | https url> <picture start> [car ids, default beater-bike,e-bike]: each bike with three stickers in the album (?stickers=7), opens the album, lists files that failed
import {createRequire} from 'module';import fs from 'fs';import http from 'http';import path from 'path';const {chromium}=createRequire('/opt/node22/lib/node_modules/x.js')('playwright');
const [src,pic,ids='beater-bike,e-bike']=process.argv.slice(2),live=/^https/.test(src),srv=http.createServer((q,r)=>{const u=q.url.split('?')[0],f=path.join(src,u=='/'?'index.html':u);if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':{'.html':'text/html','.js':'text/javascript'}[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)});
if(!live)await new Promise(r=>srv.listen(0,'127.0.0.1',r));const base=live?src:'http://127.0.0.1:'+srv.address().port;let bad=0;
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'],proxy:live?{server:process.env.HTTPS_PROXY}:undefined});
for(const id of ids.split(',')){const e=[],ok=new Set(),p=await b.newPage({viewport:{width:900,height:520}});p.setDefaultTimeout(90e3);p.on('pageerror',x=>e.push(x.message));p.on('console',m=>m.type()=='error'&&e.push(m.text().slice(0,160)));
 p.on('response',r=>{const n=r.url().split('/').pop().split('?')[0];if(r.status()>399)e.push(r.status()+' '+n);else if(/^(beater|e-bike|rider|bikes-far|mariposa_|airpusher_|raygun_|bk\w+_c|knob-(bell|leds))/.test(n))ok.add(n)});
 try{await p.goto(base+'/?car='+id+'&stickers=7&drive&test',{waitUntil:'commit'});await p.waitForFunction("window.__app&&document.body.classList.contains('ready')",null,{polling:300});await p.waitForTimeout(12000);
  await p.screenshot({path:pic+'-'+id+'.png',timeout:60e3});await p.evaluate("document.querySelector('#stt').click()");await p.waitForTimeout(9000);await p.screenshot({path:pic+'-'+id+'-album.png',timeout:60e3});
  console.log(id,'car now',await p.evaluate("location.search+' '+(__app.CARS?.[__app.state.sel]?.id||'')"))}catch(x){e.push('FAILED '+x.message.slice(0,200))}
 console.log([...ok].sort().join(' '));console.log(id,'errors',e.length,e.slice(0,4));bad+=e.length;await p.close().catch(()=>{})}
await b.close();srv.close();process.exit(bad?1:0)
