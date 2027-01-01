// node shot.js ids : driver's seat, wheel straight / turned the old way / turned the new way
const {chromium}=require('playwright'),fs=require('fs');const SITE='/tmp/w/site/',T='/tmp/w/an/node_modules/three',ids=process.argv[2].split(','),N=+(process.argv[3]||3);
const mt=f=>({js:'text/javascript',html:'text/html',json:'application/json',css:'text/css',webp:'image/webp',png:'image/png',jpg:'image/jpeg'})[f.split('.').pop()]||'application/octet-stream';
async function work(ids){const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const pg=await b.newPage({viewport:{width:560,height:315}});pg.on('pageerror',e=>console.log('ERR',e.message));pg.setDefaultTimeout(140000);
 await pg.route('**/*',r=>{const u=r.request().url().split('?')[0];const f=u.startsWith('http://app.test/')?SITE+(u.slice(16)||'index.html'):u.includes('three@0.186.1')?T+u.split('three@0.186.1')[1]:null;return f&&fs.existsSync(f)?r.fulfill({body:fs.readFileSync(f),contentType:mt(f)}):r.abort()});
 const t=Date.now(),w=ms=>pg.waitForTimeout(ms);let first=1;
 for(const i of ids)try{if(first){first=0;await pg.goto('http://app.test/?car='+i);await pg.waitForFunction("document.body.classList.contains('ready')");console.log('ready',i,(Date.now()-t)/1e3|0)}
  const k=await pg.evaluate("import('/cars.js').then(m=>m.CARS.findIndex(c=>c.id=='"+i+"'))");await pg.evaluate(k=>{__app.select(k)},k);await pg.waitForFunction(k=>!!__app.rigs[k]&&__app.state.sel==k,k);
  await pg.evaluate("__app.set(15,0);__app.setMode('drive');__app.state.view=3;__app.blendDone()");await w(1500);await pg.evaluate("__app.blendDone()");await w(600);
  await pg.addStyleTag({content:'body>*:not(canvas):not(:has(canvas)){opacity:0!important}'});const a=await pg.evaluate("__app.rigs[__app.state.sel].steer.userData.a.toArray().map(x=>+x.toFixed(3))");const s=n=>pg.screenshot({path:`/tmp/w/out/${i}-${n}.png`});await s(0);
  await pg.evaluate(()=>{Object.defineProperty(__app.S,'st',{get:()=>.24,set(){},configurable:true});const d=__app.rigs[__app.state.sel].steer.userData;d.n=d.a.clone();d.a.set(0,1,0)});await w(900);await s(1);
  await pg.evaluate(()=>{const d=__app.rigs[__app.state.sel].steer.userData;d.a.copy(d.n)});await w(900);await s(2);
  await pg.evaluate(()=>{Object.defineProperty(__app.S,'st',{value:0,writable:true,configurable:true})});console.log(i,a.join(),(Date.now()-t)/1e3|0)}catch(e){console.log('FAIL',i,e.message.slice(0,200))}
 await b.close()}
Promise.all(Array.from({length:N},(_,k)=>ids.filter((_,j)=>j%N==k)).filter(a=>a.length).map(work));
