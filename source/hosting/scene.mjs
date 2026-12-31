// node scene.mjs <https url with query> <out.png>: one picture of a scene link, counts page errors
import {createRequire} from 'module';const {chromium}=createRequire('/opt/node22/lib/node_modules/x.js')('playwright');
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'],proxy:{server:process.env.HTTPS_PROXY}});
const p=await b.newPage({viewport:{width:800,height:450}}),e=[];p.on('pageerror',x=>e.push(x.message));p.on('response',r=>{if(r.status()>=400)e.push(r.url())});
await p.goto(process.argv[2]);await p.waitForFunction("document.body.classList.contains('ready')",null,{timeout:80000});await p.waitForTimeout(12000);await p.screenshot({path:process.argv[3]});console.log('errors',e);await b.close();
