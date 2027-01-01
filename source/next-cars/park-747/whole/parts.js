// node ptime.js pc|phone : the parked 747 shown and removed in turn, every frame, on one page. Then the first drive up to it, looking for freezes
const phone=process.argv[2]=='phone',N='/w/node_modules',{chromium}=require(N+'/playwright'),fs=require('fs'),http=require('http'),mode=process.argv[3]||'cost';
const mt={js:'text/javascript',html:'text/html',json:'application/json',jpg:'image/jpeg',png:'image/png',webp:'image/webp'},port=9300+Math.floor(Math.random()*500);
http.createServer((q,s)=>{let u=decodeURIComponent(q.url.split('?')[0]);let f=u.startsWith('/three/')?N+u:'/w/'+(process.env.VER||'v26')+(u=='/'?'/index.html':u);if(!fs.existsSync(f)){s.writeHead(404);return s.end()}let b=fs.readFileSync(f);if(f.endsWith('index.html'))b=b.toString().replaceAll('https://cdn.jsdelivr.net/npm/three@0.186.1/','/three/');if(process.env.SLOW&&f.endsWith('/load.js')){const n=b.length;b=b.toString().replace('gate.busy=gate.rush?1:4;','gate.busy=gate.rush?1:4;for(const q=performance.now();performance.now()-q<'+process.env.SLOW+';);');if(b.length==n)console.log('slow?')}if(f.endsWith('/app.js'))b=b.toString().replace('async take(p){guide.stop()','take:window.__take=async function(p){guide.stop()')+'\nwindow.__ev=s=>eval(s);window.__evA=s=>eval("(async()=>{"+s+"})()");';s.writeHead(200,{'content-type':mt[f.split('.').pop()]||'application/octet-stream'});s.end(b)}).listen(port);
(async()=>{const br=await chromium.launch({headless:false,args:['--no-sandbox','--disable-dev-shm-usage','--js-flags=--max-old-space-size=8000','--use-gl=angle','--use-angle=vulkan','--enable-features=Vulkan','--ignore-gpu-blocklist','--disable-renderer-backgrounding','--enable-webgl-developer-extensions','--autoplay-policy=no-user-gesture-required','--disable-gpu-shader-disk-cache']});
 const errs=[],c=await br.newContext(phone?{viewport:{width:402,height:874},deviceScaleFactor:3,isMobile:true,hasTouch:true,userAgent:'Mozilla/5.0 (iPhone; CPU iPhone OS 19_0 like Mac OS X) AppleWebKit/605.1.15 Version/19.0 Mobile/15E148 Safari/604.1'}:{viewport:{width:1470,height:840},deviceScaleFactor:2}),pg=await c.newPage();pg.setDefaultTimeout(300000);pg.on('pageerror',e=>{errs.push(''+e);console.log('ERR',''+e)});pg.on('console',m=>{if(m.type()=='error')console.log('CON',m.text().slice(0,200),m.location().url)});
 await pg.addInitScript(()=>{let s=12345;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647}});
 await pg.route(/\/note$|\/note\?|driveplaya/,r=>r.abort());
 await pg.goto(`http://localhost:${port}/`);await pg.waitForFunction('window.__ev&&document.body.classList.contains("ready")');

 const wait=+(process.argv[4]||6),hour=+(process.argv[5]||14),out=process.argv[6]||'x';
 console.log(mode,'hour',hour,'ready; starting after',wait,'s');
 await pg.evaluate(()=>{__ev("setMode('drive')")});await pg.waitForTimeout(wait*1000);await pg.waitForFunction("window.__gate&&__ev('art')&&__ev('art').list.find(p=>p.own)?.G");
 const r=await pg.evaluate(async([mode,hour,phone,LEN])=>{const gate=window.__gate,S=__ev('S'),foc=__ev('foc'),cam=__ev('cam'),art=__ev('art'),P=art.list.find(p=>p.own),A=P.G.position,H=P.G.rotation.y,T=await import('three'),fr=new T.Frustum(),m4=new T.Matrix4();
  const at=(u,w)=>[A.x+u*Math.cos(H)+w*Math.sin(H),A.z-u*Math.sin(H)+w*Math.cos(H)],put=(u,w,v)=>{const[x,z]=at(u,w);S.pos.set(x,0,z);S.h=Math.atan2(-(A.z-z),A.x-x);S.v=v;foc.copy(S.pos)};
  __ev(`state.t=${hour};state.to=null;applyTime()`);
  const miss=g=>{let n=0,k=0,t=0,mt=0;g.traverseVisible(o=>{if(!o.isMesh||!fr.intersectsObject(o))return;const c=(o.geometry.index?o.geometry.index.count:o.geometry.attributes.position.count)/3*(o.isInstancedMesh?o.count:1);n++;t+=c;if(!gate.drawn(o)){k++;mt+=c}});return[n,k,t,mt]};
  const TL=[],F=[],shots=[],cv=__ev('R').domElement;let lastShot=-1e9,t0=performance.now(),prev=t0,done=0,seen=0;
  const go=/take|away/.test(mode)?window.__take(P):null;if(go)go.then(()=>done=1);
  const L=LEN;
  await new Promise(res=>{const f=()=>{const now=performance.now(),t=now-t0;cam.updateMatrixWorld();fr.setFromProjectionMatrix(m4.multiplyMatrices(cam.projectionMatrix,cam.matrixWorldInverse));
   const n=P.near.visible?miss(P.near):[0,0,0,0],fa=P.far.visible?miss(P.far):[0,0,0,0],state=(P.near.visible?'N'+(n[1]?'-':n[0]?'+':'0'):'')+(P.far.visible?'F'+(fa[1]?'-':fa[0]?'+':'0'):'');
   F.push([t,now-prev,state,n,fa,Math.round(P.dist),P.has,document.querySelector('#dip').classList.contains('on')?1:0]);prev=now;if(F.length%120==0)TL.push([Math.round(t),'has'+P.has,n[1]+'/'+n[0],fa[1]+'/'+fa[0],'built',gate.n,'ask',gate.ask.length]);
   if((/-/.test(state)||/N.F/.test(state))&&now-lastShot>200&&shots.length<40){lastShot=now;const q=t;shots.push(createImageBitmap(cv,{resizeWidth:phone?300:600,resizeHeight:phone?652:343}).then(b=>[q,state,b]))}
   if(mode=='away'&&done){const[x,z]=[S.pos.x,S.pos.z];S.h=Math.atan2(A.z-z,-(A.x-x));S.v=0;}if(mode=='leave'){const k=Math.floor(t/9000)%2;put(k?420:0,k?0:38,0)}if(mode=='drive'){const k=Math.max(.16,1-t/1000*14/250);put(150*k,200*k,k>.16?14:0)}
   if(t>L)return res();requestAnimationFrame(f)};requestAnimationFrame(f)});
  // runs of the same state
  const runs=[];for(const f of F){const l=runs[runs.length-1],k=f[2]+(f[7]?' black':'');if(l&&l.s==k){l.ms+=f[1];l.to=f[5];l.fr++;l.maxf=Math.max(l.maxf,f[1]);l.part=Math.max(l.part,f[3][1]);l.tri=Math.max(l.tri,f[3][3]/(f[3][2]||1))}else runs.push({s:k,at:Math.round(f[0]),ms:f[1],from:f[5],to:f[5],fr:1,maxf:f[1],part:f[3][1],of:f[3][0],tri:f[3][3]/(f[3][2]||1)})}
  const S2=[];for(const p of shots){const[q,s,b]=await p,c=document.createElement('canvas');c.width=b.width;c.height=b.height;c.getContext('2d').drawImage(b,0,0);S2.push([Math.round(q),s,c.toDataURL('image/jpeg',.8)])}
  const d=F.map(f=>f[1]).sort((a,b)=>a-b);
  return{TL,runs:runs.map(r=>({...r,ms:Math.round(r.ms),maxf:Math.round(r.maxf),tri:+r.tri.toFixed(2)})),shots:S2,med:d[d.length>>1],worst:d.slice(-6).map(Math.round)}},[mode,hour,phone,+(process.env.LEN||25000)]);
 for(const x of r.runs)console.log(JSON.stringify(x));console.log(r.TL.map(x=>x.join(' ')).join(' | '));console.log('frame median',r.med.toFixed(1),'worst',r.worst.join(' '));
 fs.mkdirSync('/w/sh_'+out,{recursive:true});for(const[q,s,u]of r.shots)fs.writeFileSync(`/w/sh_${out}/${String(q).padStart(5,'0')}_${s}.jpg`,Buffer.from(u.split(',')[1],'base64'));
 console.log('shots',r.shots.length,'errors',errs.slice(0,6));await br.close();process.exit(0)})().catch(e=>{console.log(''+e.stack);process.exit(1)});
