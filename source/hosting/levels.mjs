// node levels.mjs <https url>: picks each quality level on a computer and says what it sets; drawing stays on for one frame each
import {createRequire} from 'module';const {chromium}=createRequire('/opt/node22/lib/node_modules/x.js')('playwright');
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'],proxy:{server:process.env.HTTPS_PROXY}});
const p=await b.newPage({viewport:{width:1000,height:700}}),e=[];p.setDefaultTimeout(120e3);p.on('pageerror',x=>e.push(x.message));p.on('console',m=>m.type()=='error'&&e.push(m.text().slice(0,160)));
await p.goto(process.argv[2]+'/?test');await p.waitForFunction("window.__app&&document.body.classList.contains('ready')",null,{polling:300});
const st=()=>p.evaluate("JSON.stringify({bt:document.querySelector('#qb')?.dataset.l,own:[...document.querySelectorAll('#perf [data-q]')].map(x=>x.dataset.q+'='+x.querySelector('b').textContent).join(' '),px:document.querySelector('canvas#c').width})");
console.log('start',await st());const L=await p.evaluate("[...document.querySelectorAll('#qy [data-l],#qy input,#qy button')].map(x=>x.outerHTML.slice(0,140))");console.log(L.join('\n'));
for(const l of['low','medium','high','auto']){console.log(l,await p.evaluate(l=>{const t=[...document.querySelectorAll('#qy button[role=radio]')].find(x=>x.textContent.trim().toLowerCase()==l);t?.click();return !!t},l));await p.waitForTimeout(6000);console.log(await st())}
console.log('errors',e);process.exit(0)
