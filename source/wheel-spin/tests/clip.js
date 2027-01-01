// node clip.js site id outprefix : frames of the wheel going left, right, back; old way and new way
const {chromium}=require('playwright'),fs=require('fs');const [,,S0,id,mode]=process.argv;const SITE=S0+'/',T='/tmp/w/an/node_modules/three';
const mt=f=>({js:'text/javascript',html:'text/html',json:'application/json',css:'text/css',webp:'image/webp',png:'image/png',jpg:'image/jpeg'})[f.split('.').pop()]||'application/octet-stream';
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const pg=await b.newPage({viewport:{width:mode=="still"?560:480,height:mode=="still"?315:300}});pg.on('pageerror',e=>console.log('ERR',e.message));pg.setDefaultTimeout(140000);
 await pg.route('**/*',r=>{const u=r.request().url().split('?')[0];const f=u.startsWith('http://app.test/')?SITE+(u.slice(16)||'index.html'):u.includes('three@0.186.1')?T+u.split('three@0.186.1')[1]:null;return f&&fs.existsSync(f)?r.fulfill({body:fs.readFileSync(f),contentType:mt(f)}):r.abort()});
 await pg.goto('http://app.test/?car='+id);await pg.waitForFunction("document.body.classList.contains('ready')");await pg.waitForFunction(i=>__app.rigs[__app.state.sel]?.c.id==i,id);
 await pg.evaluate("__app.set(15,0);__app.setMode('drive');__app.state.view=3;__app.blendDone()");await pg.addStyleTag({content:'body>*:not(canvas):not(:has(canvas)){opacity:0!important}canvas#map,#map,#mini{opacity:0!important}'});await pg.waitForTimeout(1500);
 await pg.evaluate(()=>{window.ST=0;__app.blendDone();Object.defineProperty(__app.S,'st',{get:()=>ST,set(){},configurable:true})});
 const d=`/tmp/w/clip/${id}`;fs.mkdirSync(d,{recursive:true});const N=mode=='still'?2:16;
 for(const way of mode=='still'?['new']:['old','new']){await pg.evaluate(w=>{const a=__app.rigs[__app.state.sel].steer.userData;a.n??=a.a.clone();w=='old'?a.a.set(0,1,0):a.a.copy(a.n)},way);
  for(let k=0;k<N;k++){await pg.evaluate(v=>new Promise(r=>{ST=v;requestAnimationFrame(()=>requestAnimationFrame(r))}),.42*Math.sin(k/N*6.2832));await pg.screenshot({path:`${d}/${way}-${String(k).padStart(2,'0')}.png`})}}
 if(mode=='still'){await pg.evaluate(()=>new Promise(r=>{ST=.25;requestAnimationFrame(()=>requestAnimationFrame(r))}));await pg.screenshot({path:`${d}/new-02.png`})}
 console.log(id,'ok',await pg.evaluate("__app.rigs[__app.state.sel].steer.userData.a.toArray().join()+' parts '+__app.rigs[__app.state.sel].steer.children.map(c=>c.name+':'+(c.geometry?.index.count/3)).join()"));await b.close()})();
