// node film.js <folder> <scene> <style 0-3> : frames to /w/o/<scene>_<style>/ . STILL=1,5,9 saves only those seconds. TIME=1 times the pass instead.
const {chromium}=require('playwright'),fs=require('fs'),http=require('http');const [,,ver,sc,st]=process.argv,e=process.env,port=9000+Math.floor(Math.random()*9000),T0=Date.now();
// eye and target as [metres downwind, metres across, height] from the subject, walk: metres the eye moves, front: where the bank's front edge is at the start, downwind of the subject
const SC={
 far:{o:[-25,50],t:13,eye:[0,0,1.7],look:[-100,8,14],walk:[-10,6],front:-98,len:12},
 over:{o:[-25,50],t:10,eye:[0,0,2],look:[-100,-6,13],walk:[0,0],front:-62,len:18},
 drive:{car:'golden-mean',t:15.5,front:-105,drive:1,len:14},
 dusk:{o:[-25,50],t:19.3,eye:[0,0,1.7],look:[-100,8,14],walk:[-6,4],front:-85,len:8},
 up:{car:'golden-mean',o:[0,-200],t:21.5,eye:[0,0,2],look:[-100,0,26],walk:[-3,1],front:40,len:6},
 cyc:{o:[-25,50],t:15.5,eye:[0,0,1.9],look:[-100,8,14],walk:[-8,5],front:-62,len:60},
 cstand:{car:'golden-mean',t:15.5,front:18,h:5.6,len:10},
 cdrive:{car:'golden-mean',t:15.5,front:+(process.env.CF||15),h:+(process.env.CH||2.3),drive:1,len:10},
 cnight:{car:'golden-mean',t:21.3,front:15,h:5.6,len:10},
 bdrive:{car:'golden-mean',t:21.5,front:-90,h:3.44,drive:1,len:5},
 bday:{car:'golden-mean',t:15.5,front:-90,h:3.44,len:5},
 back:{car:'golden-mean',t:21.5,front:-90,h:3.44,len:6},
 nstand:{car:'golden-mean',t:21.5,front:55,len:6},
 ndrive:{car:'golden-mean',t:21.5,front:20,drive:1,len:8},
 dstand:{car:'golden-mean',t:15,front:55,len:6},
 night:{car:'robot-heart',o:[-25,50],t:21.5,eye:[10,0,2.2],look:[-100,-20,12],walk:[0,4],front:-20,len:8}};
const mt={js:'text/javascript',html:'text/html',json:'application/json',jpg:'image/jpeg',png:'image/png',webp:'image/webp',css:'text/css'};
http.createServer((q,s)=>{let u=decodeURIComponent(q.url.split('?')[0]);let f=u.startsWith('/three/')?'/w/node_modules'+u:'/w/s/'+ver+(u=='/'?'/index.html':u);if(!fs.existsSync(f)||fs.statSync(f).isDirectory()){s.writeHead(404);return s.end()}let b=fs.readFileSync(f);
 if(f.endsWith('index.html'))b=b.toString().replaceAll('https://cdn.jsdelivr.net/npm/three@0.186.1/','/three/');if(f.endsWith('/app.js'))b=b.toString().replace(/checkShaderErrors\s*=\s*[^;,]+/,'checkShaderErrors=true')+'\nwindow.__ev=s=>eval(s);';s.writeHead(200,{'content-type':mt[f.split('.').pop()]||'application/octet-stream'});s.end(b)}).listen(port);
const S=SC[sc],log=(...a)=>console.log(sc,st,((Date.now()-T0)/1000).toFixed(0)+'s',...a);
(async()=>{const br=await chromium.launch({headless:!e.GPU,args:(e.ARGS||'').split(' ').filter(Boolean)});
 const pg=await (await br.newContext(e.PHONE?{...require('playwright').devices['iPhone 14'],viewport:{width:844,height:390}}:{viewport:{width:+(e.W||1280),height:+(e.H||720)}})).newPage();pg.setDefaultTimeout(300000);pg.on('pageerror',x=>log('ERR',String(x.stack).slice(0,300)));pg.on('console',m=>/error|THREE|shader/i.test(m.text())&&!/404/.test(m.text())&&log(m.text().slice(0,900)));
 await pg.addInitScript(()=>{let s=12345;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647}});
 await pg.goto(`http://localhost:${port}/?still&car=${S.car||'golden-mean'}&place=0,-200,0&time=${Math.floor(S.t)}:${String(Math.round(S.t%1*60)).padStart(2,'0')}&weather=${+st?'bank':'wind'}`);await pg.waitForFunction('window.__ev&&document.body.classList.contains("ready")');
 log('ready',await pg.evaluate(()=>{const g=__ev('R.getContext()');return g.getParameter(g.getExtension('WEBGL_debug_renderer_info').UNMASKED_RENDERER_WEBGL)}));
 await pg.addStyleTag({content:'body>*:not(canvas):not(:has(canvas)){opacity:0!important}.ui,.shade,#aud,#load{opacity:0!important}'});
 const info=await pg.evaluate(async([S,st,dp,e_FR,MX,MX_N])=>{const A=__app,W=[.9404,.3401];__ev("setPick('high')");__ev('dpr='+dp+';resize()');A.set(S.t,0);A.setMode('show');A.setMode('drive');A.blendDone();A.snd.on=false;let P=null;
  if(S.o)P={id:'-',x:S.o[0],z:S.o[1]};const at=(a,c)=>[P.x+W[0]*a-W[1]*c,P.z+W[1]*a+W[0]*c];
  if(P){const c=S.car?at(-32,-14):at(16,10);A.S.pos.set(c[0],0,c[1])}const o=P||{x:A.S.pos.x,z:A.S.pos.z};if(S.car)A.S.h=S.h??(S.drive?Math.atan2(W[1],-W[0]):1.2);A.S.v=A.S.vx=A.S.vz=0;
  const R_=A=>A.R.domElement.width+' dust '+A.kd.out.width;const t0=A.tick;let k=0;window.go=(s,draw)=>{let r=(++k*7919)%2147483646+1;Math.random=()=>{r=(r*16807)%2147483647;return r/2147483647};A.quick=draw?0:1;
   if(P){const w=s/S.len,a=at(S.eye[0]+S.walk[0]*w,S.eye[1]+S.walk[1]*w),b=at(S.look[0],S.look[1]);__ev('peek=['+[a[0],S.eye[2]+.03*Math.sin(s*9),a[1],b[0],S.look[2],b[1]]+']')}
   A.keys.up=S.drive&&Math.hypot(A.S.vx,A.S.vz)<11?1:0;t0(1/60)};
  for(let i=0;i<160;i++){go(0,i%40==0);if(i%8==0)await new Promise(r=>setTimeout(r,250))}if(P)for(let i=0;i<(S.o[1]==-200?8:170);i++){go(0,1);const q=A.art&&A.art.list.find(p=>p.id==P.id);if(q&&q.has==2)break;await new Promise(r=>setTimeout(r,250))}if(st&&MX=='mix')A.setAir(2);if(st){window.__sz=__ev('dpr')+' '+R_(A);if(MX!='mix')A.bank.set(st,A.cam,0);A.bank.f=o.x*W[0]+o.z*W[1]+(e_FR??S.front-(st==3?25:0));A.bank.k=1;A.bank.seed=S.seed??.37;A.bank.time=40;if(A.bank.mix){A.bank.n=+(MX_N);A.bank.late=!A.bank.n}}
  if(MX=='storm'){A.setAir(2);for(let i=0;i<260;i++)go(0,0)}
  return{sz:window.__sz,has:A.art&&A.art.list.filter(p=>p.has==2).map(p=>p.id),P:P&&[P.id,P.x,P.z,P.h],}},[S,+st,+(e.DP||1),e.FR?+e.FR:null,e.MX||'',+(e.NB||0)]);log(JSON.stringify(info).slice(0,1500));
 await pg.evaluate(()=>go(0,1));await new Promise(r=>setTimeout(r,+(e.WAIT||3000)));await pg.evaluate(()=>go(0,1));
 if(e.TIME){const out=await pg.evaluate(async()=>{const A=__app,kd=A.kd,R=A.R,gl=R.getContext(),px=new Uint8Array(4);const fin=()=>{R.setRenderTarget(null);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px)};for(let i=0;i<20;i++)go(i/60,1);
   const T=(f,n)=>{fin();const t=performance.now();for(let i=0;i<n;i++)f();fin();return(performance.now()-t)/n},med=a=>+a.sort((x,y)=>x-y)[a.length>>1].toFixed(3),b=A.bank,on=[],off=[],r=[];const k0=b.k;let ra;const r0=kd.render;kd.render=(...a)=>{ra=a;return r0.apply(kd,a)};go(.5,1);kd.render=r0;
   for(let q=0;q<9;q++){b.k=k0;const hold=b.update;b.update=()=>{};r.push(T(()=>kd._draw(b.m,kd.out),300));on.push(T(()=>go(.5,1),30));b.k=0;off.push(T(()=>go(.5,1),30));b.k=k0;b.update=hold}
   return{pass:med(r),frameWith:med(on),frameWithout:med(off),size:[R.domElement.width,R.domElement.height,kd.out.width,kd.out.height],low:__ev('low')}});log('TIME',JSON.stringify(out));await br.close();process.exit(0)}
 if(e.COST){log('COST',await pg.evaluate(async()=>{const A=__app,b=A.bank,g=document.querySelector('canvas').getContext('webgl2'),p=new Uint8Array(4),W=[.9404,.3401],r=[];for(let rep=0;rep<3;rep++)for(const[n,f]of[['clear',-90],['thickening',28],['full',100],['clearing',172]]){b.n=3;b.late=false;b.k=1;b.f=A.cam.position.x*W[0]+A.cam.position.z*W[1]+f;A.state.dust=A.state.dustTo=b.gust;for(let i=0;i<10;i++)A.tick(1/60);const t=[],d0=A.state.dust;for(let i=0;i<150;i++){const a=performance.now();A.tick(1/60);g.readPixels(0,0,1,1,6408,5121,p);t.push(performance.now()-a)}t.sort((x,y)=>x-y);r.push(n+' median '+t[75].toFixed(2)+' p95 '+t[142].toFixed(2)+' max '+t[149].toFixed(1)+' mean '+(t.reduce((a,b)=>a+b)/150).toFixed(2)+' dust '+d0.toFixed(2)+'>'+A.state.dust.toFixed(2))}return r.join(' | ')}));await br.close();process.exit(0)}
 if(e.SIM){log('SIM',await pg.evaluate(async()=>{const A=__app,b=A.bank,W=[.9404,.3401],o=()=>b.f-(A.cam.position.x*W[0]+A.cam.position.z*W[1]),r=[];A.setAir(4);r.push('start '+o().toFixed(0)+' k '+b.k.toFixed(2));let was=0;for(let i=0;i<300*10;i++){b.update(.1,A.cam);const on=b.k>.5;if(on!=was){r.push((i/10)+'s '+(on?'here':'gone')+' front '+o().toFixed(0));was=on}if(!isFinite(b.f+b.k))r.push('BAD')}A.setAir(1);for(let i=0;i<80;i++)b.update(.1,A.cam);r.push('light wind: on '+b.on+' i '+b.i);A.setAir(2);r.push('storm on '+b.on);return r.join(' | ')}));await br.close();process.exit(0)}
 if(e.DBG){log(JSON.stringify(await pg.evaluate(()=>{const A=__app,b=A.bank,o=A.kd.out,c=new Uint16Array(o.width*o.height*4);go(.1,1);A.R.readRenderTargetPixels(o,0,0,o.width,o.height,c);let n=0;for(let i=3;i<c.length;i+=4)if(c[i])n++;const pr=A.R.properties.get(b.m),p=pr.currentProgram;return{on:b.on,k:b.k,f:b.f,i:b.i,to:b.to,cam:A.cam.position.toArray(),n,of:c.length/4,A:b.m.uniforms.uA.value.toArray(),C:b.m.uniforms.uC.value.toArray(),B:b.m.uniforms.uB.value.toArray(),night:b.m.uniforms.uNight.value,amb:b.m.uniforms.uAmb.value.toArray(),key:b.m.uniforms.uKey.value.toArray(),gcol:__ev('gcol').toArray(),exp:A.L.exp,dbg:(()=>{const g=A.R.getContext();return p&&[g.getProgramParameter(p.program,g.LINK_STATUS),g.getProgramInfoLog(p.program),g.getShaderInfoLog(p.fragmentShader)]})(),n3:!!b.m.uniforms.uN.value,nz:!!b.m.uniforms.uNz.value,gerr:A.R.getContext().getError(),dustOn:__ev('grade.uniforms.uDustOn.value'),art:A.art&&A.art.list.length,pieces:__ev('art&&art.list.filter(p=>p.x<-60&&p.x>-90).map(p=>[p.id,p.x,p.z])')}})).slice(0,2500));await br.close();process.exit(0)}
 const d=`/w/o/${sc}_${st}${e.TAG||''}`;fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d,{recursive:true});const ST=e.STILL&&e.STILL.split(',').map(s=>Math.round(s*30));
 const SP=+(e.SP||1);for(let i=0;i<S.len*30/SP;i++){const w=!ST||ST.includes(i);await pg.evaluate(([s,q])=>{for(let k=0;k<q[1]*2-1;k++)go(s+k/60,0);go(s+(q[1]*2-1)/60,q[0])},[i/30*SP,[w,SP]]);if(w)await pg.screenshot({path:`${d}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:93})}
 log('done');await br.close();process.exit(0)})().catch(x=>{console.log('FAIL',sc,st,String(x.stack).slice(0,400));process.exit(1)});
