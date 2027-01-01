// node bankn.mjs <https url> <picture prefix>: ?weather=bank at night: pictures at about 5, 20 and 40 s of game time
import {createRequire} from 'module';const {chromium}=createRequire('/opt/node22/lib/node_modules/x.js')('playwright');const [,,base,pic]=process.argv;
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'],proxy:process.env.HTTPS_PROXY?{server:process.env.HTTPS_PROXY}:undefined});
const p=await b.newPage({viewport:{width:480,height:270}}),e=[];p.on('pageerror',x=>e.push(x.message));p.on('console',m=>m.type()=='error'&&e.push(m.text().slice(0,200)));
await p.goto(base+'/?still&car=golden-mean&weather=bank&time=night&drive&test');await p.waitForFunction("document.body.classList.contains('ready')",null,{timeout:200000,polling:300});await p.waitForTimeout(4000);
console.log(await p.evaluate("[!!__app.bank,__app.bank&&__app.bank.on]"));await p.evaluate("window.__tk=__app.tick;__app.tick=()=>{};0");
for(const[n,s]of[[5,5],[20,15],[40,20]]){await p.evaluate(`for(let i=0;i<${s*10};i++)__tk.call(__app,.1)`);await p.screenshot({path:`${pic}-${n}.png`,timeout:120000});console.log(n,'s',await p.evaluate("[__app.bank.on,JSON.stringify(__app.bank,(k,v)=>k===''||typeof v=='number'||typeof v=='boolean'?v:undefined)]"))}
console.log('errors',e);await b.close()
