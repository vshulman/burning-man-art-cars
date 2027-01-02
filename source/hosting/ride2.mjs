// node ride2.mjs <https url> <picture>: two pages open the same ride link, both drive; do they see each other, and does one see the other move
import {createRequire} from 'module';import fs from 'fs';const {chromium}=createRequire('/opt/node22/lib/node_modules/x.js')('playwright');
const [base,pic]=process.argv.slice(2),room='hostcheck'+Date.now().toString(36),T=Date.now(),say=(...m)=>console.log(Math.round((Date.now()-T)/1e3)+'s',...m);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'],proxy:{server:process.env.HTTPS_PROXY}});const err=[];
const open=async(n,car)=>{const c=await b.newContext({viewport:{width:240,height:150}}),p=await c.newPage();p.setDefaultTimeout(150e3);p.on('pageerror',e=>err.push(n+' '+e.message));p.on('console',m=>m.type()=='error'&&err.push(n+' '+m.text().slice(0,160)));p.on('websocket',w=>say(n,'connects to',w.url().replace(/\?.*/,'?..')));
 await p.goto(car?`${base}/?with=${room}&car=${car}`:`${base}/ride/${room}`,{waitUntil:'commit'});await p.waitForFunction("window.__app&&document.body.classList.contains('ready')",null,{polling:500});await p.evaluate("__app.setMode('drive')");say(n,'ready',p.url().replace(base,''));return p};
const a=await open('A','robot-heart'),q=await open('B');
const st=p=>p.evaluate("(()=>{const t=window.__tg;return t?{me:[t.me.id,t.me.car],peers:[...t.peers.values()].map(p=>[p.id,p.car,p.pos&&[+p.pos.x.toFixed(1),+p.pos.z.toFixed(1)]]),note:document.querySelector('#tgt')?.textContent}:'no __tg'})()");
await q.waitForTimeout(8000);say('A',JSON.stringify(await st(a)));say('B',JSON.stringify(await st(q)));await a.evaluate("__app.keys.up=1");await q.waitForTimeout(15000);say('A',JSON.stringify(await st(a)));say('B',JSON.stringify(await st(q)));
console.log('errors',err.slice(0,5));await b.close();process.exit(0)
