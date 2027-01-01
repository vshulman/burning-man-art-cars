// node cred.mjs <https url> <picture>: the Credits page at phone size
import {createRequire} from 'module';const {chromium}=createRequire('/opt/node22/lib/node_modules/x.js')('playwright');const [,,base,pic]=process.argv;
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'],proxy:process.env.HTTPS_PROXY?{server:process.env.HTTPS_PROXY}:undefined});
const p=await b.newPage({viewport:{width:390,height:844}}),e=[];p.on('pageerror',x=>e.push(x.message));await p.goto(base+'/');await p.waitForFunction("document.querySelector('#abt')",null,{timeout:80000,polling:300});
await p.evaluate("document.querySelector('#crb').click()");await p.waitForTimeout(1500);console.log(await p.evaluate("[document.querySelector('#cred').open,document.querySelector('#abt').innerText,document.querySelector('#cred').scrollWidth-document.querySelector('#cred').clientWidth]"),'errors',e);
await p.screenshot({path:pic,timeout:90000});await b.close()
