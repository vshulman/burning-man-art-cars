// node film.js <site folder> <scene> <out folder>: the same drive twice, LOOSE=0 dust as it is today, LOOSE=1 dust by the ground. env: W H DP AIR STEP(draw every n-th of 30 fps) GPU ARGS
const {chromium}=require('playwright'),srv=require('./srv.js'),fs=require('fs');const [,,site,sc,out]=process.argv,e=process.env,T0=Date.now();
const A0={p:[75,75],h:4.014},B0={p:[115,35],h:2.618},C0=B0;// packed 48 m, loose 42 m, packed
const SC={
 side:{...A0,car:'golden-mean',t:17.5,back:22,pre:3.4,len:15,v:9,cam:[-5,3.1,-15,1.3,56]},
 top:{...A0,car:'golden-mean',t:16,back:22,pre:3.4,len:15,v:9,cam:[-22,24,-16,0,58]},
 chase:{...C0,car:'golden-mean',t:18.4,back:22,pre:3.4,len:11.5,v:10,cam:null},
 night:{...B0,car:'golden-mean',t:21.6,back:22,pre:3.4,len:14,v:10,cam:null},
 big:{...B0,car:'mayan-warrior',t:18.2,back:22,pre:3.4,len:15,v:9,cam:[-14,3.6,-19,2.2,56]},
 own2:{...A0,car:'mayan-warrior',t:17.5,back:22,pre:3.4,len:15,v:9,cam:[-9,3.4,-22,1.8,56]},
 air:{...A0,car:'golden-mean',t:16.5,back:22,pre:3.4,len:12,v:9,cam:[-5,3.1,-15,1.3,56]},
 other:{...A0,car:'golden-mean',t:17.5,oth:1,back:22,pre:3.4,len:15,v:0},
 bikes:{...A0,car:'golden-mean',t:18.7,bike:1,pre:3,len:9,v:0}};
const S={...SC[sc]};S.p=[S.p[0]-Math.cos(S.h)*(S.back||0),S.p[1]+Math.sin(S.h)*(S.back||0)];
const log=(...a)=>console.log(sc,e.LOOSE,((Date.now()-T0)/1000).toFixed(0)+'s',...a);
(async()=>{const port=await srv(site,__dirname+'/node_modules');const br=await chromium.launch({headless:!e.GPU,args:(e.ARGS||'--use-angle=swiftshader --enable-unsafe-swiftshader').split(' ')});const pg=await br.newPage({viewport:{width:+(e.W||960),height:+(e.H||540)}});pg.setDefaultTimeout(600000);pg.on('pageerror',x=>log('ERR',String(x).slice(0,300)));pg.on('console',m=>m.type()=='error'&&log('CON',m.location().url,m.text().slice(0,600)));
 await pg.addInitScript(()=>{let s=12345;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647}});
 await pg.goto(`http://localhost:${port}/?still&wear=0#${S.car}`);await pg.waitForFunction('window.__ev&&document.body.classList.contains("ready")');log('ready');
 await pg.addStyleTag({content:'body>*:not(canvas):not(:has(canvas)){opacity:0!important}.ui,.shade,#aud,#load{opacity:0!important}'});await new Promise(r=>setTimeout(r,+(e.WAIT||0)));
 if(!e.NOPE){for(let i=0;i<(S.oth?0:500);i++){if(await pg.evaluate(OT=>{for(let i=0;i<4;i++)__app.tick(1/30);return __ev('life&&life.folk&&life.in_>.98&&life.folk.in_>.98'+(OT?'&&traffic.cars.some(q=>!q.me&&rigs[q.i]&&!CARS[q.i].walk)':'')+'?1:0')},!!S.oth))break;await new Promise(r=>setTimeout(r,150))}log('people',await pg.evaluate(()=>__ev('!!(life&&life.folk)')));}
 await pg.evaluate(async([S,dp,air,lo,pick])=>{const A=__app;__ev("setPick('"+pick+"')");__ev('dpr='+dp+';resize()');await new Promise(r=>setTimeout(r,400));__ev('dpr='+dp+';resize()');A.loose.on=lo;A.set(S.t,0);A.setAir(air);A.setMode('show');A.setMode('drive');A.blendDone();A.snd.on=false;A.freecam=S.cam||null;A.S.pos.set(S.p[0],0,S.p[1]);A.S.h=S.h;A.S.v=A.S.vx=A.S.vz=0;A.state.wind=A.state.windTo;A.state.dust=A.state.dustTo;A.mud.wet=A.mud.to;
  // keep the self-driving cars out of the picture
  for(const q of A.traffic.cars)if(!q.me){const d=Math.hypot(q.x-S.p[0],q.z-S.p[1]);if(d<170){q.x+=900;q.z+=300}}
  if(S.bike||S.oth){__ev("window.pose=null;{const o=cam.lookAt;cam.lookAt=function(a,b,c){const f=window.pose;if(f){cam.position.set(f[0],f[1],f[2]);cam.fov=f[6];cam.clearViewOffset();return o.call(cam,f[3],f[4],f[5])}return o.call(cam,a,b,c)}}");if(S.oth){const C=__ev('CARS'),ni=C.findIndex(c=>c.id=='robot-heart');await __ev('ensure')(ni);for(let i=0;i<300&&!A.traffic.cars.some(q=>q.i==ni);i++){A.tick(1/30);await new Promise(r=>setTimeout(r,200))}const q=A.traffic.cars.find(q=>q.i==ni);window.OT={q,T:-S.pre};A.S.pos.set(S.p[0]+60*Math.sin(S.h),0,S.p[1]+60*Math.cos(S.h))}}if(S.bike){const L=A.life,R=L.a.filter(a=>a.k=='ride').slice(0,2);window.BK={R,T:0};for(const a of L.a)if(!R.includes(a)){a.x+=400;a.tx=a.x}A.S.pos.set(S.p[0]+40*Math.sin(S.h),0,S.p[1]+40*Math.cos(S.h))}
  const t0=A.tick;let k=0;window.go=(s,draw)=>{let r=(++k*7919)%2147483646+1;Math.random=()=>{r=(r*16807)%2147483647;return r/2147483647};const K=A.keys;K.up=Math.hypot(A.S.vx,A.S.vz)<S.v?1:0;A.quick=draw?0:1;
   if(window.BK){const T=(BK.T+=1/60),c=Math.cos(S.h),q=-Math.sin(S.h);BK.R.forEach((a,i)=>{const d=18+5.5*T-i*3,o=i*1.2;Object.assign(a,{lead:null,fol:null,fade:1,out:0,face:null,x:S.p[0]+c*d-q*o,z:S.p[1]+q*d+c*o,h:S.h,v:5.5,cr:5.5,tr:0});a.tx=a.x+c*30;a.tz=a.z+q*30});const d=18+5.5*T-2.4;const P=(f,l)=>[S.p[0]+c*(d+f)-q*l,S.p[1]+q*(d+f)+c*l],a=P(-1.5,-4.2),b=P(-.6,0);window.pose=[a[0],1.1,a[1],b[0],.45,b[1],46]}
   if(window.OT){const T=(OT.T+=1/60),c=Math.cos(S.h),q=-Math.sin(S.h),d=9*(T+S.pre),o=__app.rigs[OT.q.i],ta=__app.traffic.A[OT.q.i];if(ta){ta.v=9;ta.wait=0}o.x=S.p[0]+c*d;o.z=S.p[1]+q*d;o.h=S.h;o.v=9;window.pose=[S.p[0]+c*(d-7)-q*-19,3.4,S.p[1]+q*(d-7)+c*-19,S.p[0]+c*(d-4),1.4,S.p[1]+q*(d-4),56]}
   t0(1/60)};for(let i=-S.pre*60;i<0;i++)go(i/60,0)},[S,+(e.DP||1),+(e.AIR||1),+e.LOOSE,e.PICK||'medium']);
 await pg.evaluate(()=>go(-1/60,1));await new Promise(r=>setTimeout(r,+(e.SETTLE||1500)));const d=`${out}/${sc}_${e.LOOSE}${e.TAG||''}`;fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d,{recursive:true});const step=+(e.STEP||1),tr=[];let m=0;
 for(let i=0;i<S.len*30;i++){await pg.evaluate(([s,q])=>{go(s,0);go(s+1/60,q)},[i/30,i%step==0]);if(i%step)continue;await pg.screenshot({path:`${d}/${String(m++).padStart(4,'0')}.jpg`,type:'jpeg',quality:93});if(m%15==1)tr.push(await pg.evaluate(()=>[__app.S.pos.x|0,__app.S.pos.z|0,+Math.hypot(__app.S.vx,__app.S.vz).toFixed(1)]))}
 log('done',m,JSON.stringify(tr),await pg.evaluate(()=>JSON.stringify([__app.kd.q,__app.kd.live,__app.mud.wet,__app.state.wind])));await br.close();process.exit(0)})().catch(x=>{console.log('FAIL',sc,String(x.stack).slice(0,500));process.exit(1)});
