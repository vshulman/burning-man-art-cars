// node art.mjs <https url> <picture.jpg> <art id> <x> <z as written in art.js> <distance> [time]: real drawing of one art piece up close on the live site
import {createRequire} from 'module';import fs from 'fs';const {chromium}=createRequire('/opt/node22/lib/node_modules/x.js')('playwright');
const [src,pic,id,X,Z,d,time='day']=process.argv.slice(2),D=+d,e=[],got=[],T=Date.now(),say=m=>console.log(Math.round((Date.now()-T)/1e3)+'s',m);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'],proxy:{server:process.env.HTTPS_PROXY}}),p=await b.newPage({viewport:{width:480,height:270}});p.setDefaultTimeout(200e3);
p.on('pageerror',x=>e.push(x.message));p.on('console',m=>m.type()=='error'&&e.push(m.text().slice(0,160)));p.on('response',r=>{if(r.url().includes('/'+id))got.push(r.status()+' '+r.url().split('/').pop());if(r.status()>=400)e.push(r.status()+' '+r.url())});
await p.goto(`${src}/?car=baaahs&place=${X},${+Z+D+9},0&time=${time}&drive&test`);await p.waitForFunction("window.__app&&document.body.classList.contains('ready')&&__app.art?.list?.some(a=>a.id=='"+id+"')",null,{polling:300});
say(await p.evaluate(`(()=>{const A=__app,q=A.art.list.find(a=>a.id=='${id}');window.__q=q;A.S.pos.x=q.x;A.S.pos.z=q.z+${D}+9;return JSON.stringify([q.x,q.z,q.rad,A.art.list.length])})()`));
await p.waitForTimeout(45000);say(got.join(', '));
await p.evaluate(`(()=>{const A=__app,r=A.comp.render;let n=0;A.comp.render=function(d){const c=A.cam;c.position.set(__q.x+${D}*.5,2.6,__q.z+${D}*.87);c.lookAt(__q.x,1.8,__q.z);c.updateMatrixWorld(true);const o=r.call(this,d);if(++n==8)window.__pic=document.querySelector('canvas#c').toDataURL('image/jpeg',.9);return o}})()`);
await p.waitForFunction("window.__pic",null,{polling:500});fs.writeFileSync(pic,Buffer.from((await p.evaluate("__pic")).split(',')[1],'base64'));say('errors '+e.length+' '+e.slice(0,3));await b.close();process.exit(0)
