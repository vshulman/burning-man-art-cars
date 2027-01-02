// node hidden.js <url> <hide|stay> <out prefix>: hides the game's tab for 20 s during loading by opening another tab, then goes back. Raw browser control, since Playwright pretends every tab is visible
const{spawn}=require('child_process'),fs=require('fs');const[url,mode,out]=process.argv.slice(2),port=9300+Math.floor(Math.random()*500);
const b=spawn('/opt/pw-browsers/chromium',['--headless=new','--no-sandbox','--remote-debugging-port='+port,'--user-data-dir=/tmp/prof'+port,'--window-size=1000,640','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','about:blank'],{stdio:'ignore'});
const nap=t=>new Promise(r=>setTimeout(r,t));(async()=>{let v;for(let i=0;i<40&&!v;i++){await nap(300);try{v=await(await fetch(`http://127.0.0.1:${port}/json/version`)).json()}catch{}}
const ws=new WebSocket(v.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);let n=0;const w={},errs=[];ws.onmessage=e=>{const m=JSON.parse(e.data);if(m.id)w[m.id]?.(m);else if(m.method=='Runtime.exceptionThrown')errs.push(m.params.exceptionDetails.exception?.description?.slice(0,200))};
const c=(method,params={},sessionId)=>new Promise(r=>{w[++n]=r;ws.send(JSON.stringify({id:n,method,params,sessionId}))});
const T=(await c('Target.createTarget',{url:'about:blank'})).result.targetId,S=(await c('Target.attachToTarget',{targetId:T,flatten:true})).result.sessionId;await c('Runtime.enable',{},S);
const ev=async x=>(await c('Runtime.evaluate',{expression:x,returnByValue:true},S)).result?.result?.value;const st=()=>ev(`JSON.stringify({vis:document.visibilityState,pct:document.querySelector('#pct')?.textContent,cls:document.body.className,load:!!document.querySelector('#load'),low:document.querySelector('#qb')?.dataset.l})`);
const t0=Date.now(),s=()=>((Date.now()-t0)/1000).toFixed(1);c('Page.navigate',{url},S);await nap(2500);console.log(s(),await st());
if(mode=='hide'){ // a click on the link itself opens the other tab
 const r=JSON.parse(await ev(`(()=>{const r=document.querySelector('#lrn').getBoundingClientRect();return JSON.stringify([r.x+20,r.y+r.height/2])})()`));
 for(const type of['mousePressed','mouseReleased'])c('Input.dispatchMouseEvent',{type,x:r[0],y:r[1],button:'left',clickCount:1},S);await nap(1500);
 const L=(await c('Target.getTargets')).result.targetInfos.filter(x=>x.type=='page');console.log(s(),'tabs',L.map(x=>x.url+(x.openerId?' opener':'')));
 const o=L.find(x=>/burningman/.test(x.url)||x.openerId)||L.find(x=>x.targetId!=T);await c('Target.activateTarget',{targetId:o.targetId});for(let i=0;i<4;i++){await nap(5000);console.log(s(),await st())}
 await c('Target.activateTarget',{targetId:T})}
for(let i=0;i<14;i++){await nap(5000);const q=await st();console.log(s(),q);if(q&&!JSON.parse(q).load)break}
await nap(3000);const p=await c('Page.captureScreenshot',{format:'jpeg'},S);if(p.result)fs.writeFileSync(out+'.jpg',Buffer.from(p.result.data,'base64'));console.log('errors',errs);b.kill();process.exit()})();
