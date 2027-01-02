// node guest.mjs <https url> <picture>: a driver with a car, then a guest who opens /ride/<code>, sees the question on the loading screen and rides along
import {createRequire} from 'module';const {chromium}=createRequire('/opt/node22/lib/node_modules/x.js')('playwright');
const [base,pic]=process.argv.slice(2),room='hostcheck'+Date.now().toString(36),T=Date.now(),say=(...m)=>console.log(Math.round((Date.now()-T)/1e3)+'s',...m);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'],proxy:{server:process.env.HTTPS_PROXY}});const err=[];
const page=async(n,v)=>{const p=await(await b.newContext({viewport:v})).newPage();p.setDefaultTimeout(150e3);p.on('pageerror',e=>err.push(n+' '+e.message));p.on('console',m=>m.type()=='error'&&err.push(n+' '+m.text().slice(0,160)));return p};
const st=p=>p.evaluate("(()=>{const t=window.__tg;return JSON.stringify({body:document.body.className,ask:document.querySelector('dialog[open]')?.innerText.replace(/\\s+/g,' ').slice(0,200),me:t&&[t.me.id,t.me.car,t.me.ride],peers:t&&[...t.peers.values()].map(p=>[p.id,p.car])})})()").catch(e=>e.message.slice(0,90));
try{const a=await page('driver',{width:240,height:150});await a.goto(`${base}/?with=${room}&car=golden-mean`,{waitUntil:'commit'});
await a.waitForFunction("window.__app&&document.body.matches('.ready:not(.joining)')",null,{polling:500});await a.evaluate("__app.setMode('drive')");say('driver',await st(a));
const q=await page('guest',{width:640,height:400});await q.goto(`${base}/ride/${room}`,{waitUntil:'commit'});
await q.waitForFunction("document.querySelector('dialog[open]')",null,{polling:300});say('guest asked',q.url().replace(base,''),await st(q));if(pic)await q.screenshot({path:pic,timeout:60e3}).catch(()=>say('no picture'));
await q.evaluate("document.querySelector('dialog[open] .go').click()");
await q.waitForFunction("window.__tg?.me.ride&&!document.body.classList.contains('joining')",null,{polling:500}).catch(()=>say('NOT RIDING'));say('guest',await st(q));say('driver',await st(a))}catch(e){say('FAILED',e.message.slice(0,200))}
console.log('errors',JSON.stringify(err.slice(0,5)));await b.close();process.exit(0)
