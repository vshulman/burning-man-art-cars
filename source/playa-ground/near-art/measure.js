// SITE=.. node stat.js : how worn, dusty and holed the playa is by distance to the nearest art
const {chromium}=require('/opt/node22/lib/node_modules/playwright'),fs=require('fs'),path=require('path');const SITE=process.env.SITE,T='/tmp/w/three/node_modules/three';
const MT={'.js':'text/javascript','.json':'application/json','.html':'text/html','.webp':'image/webp','.css':'text/css'};
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:320,height:200}});p.setDefaultTimeout(280000);
p.on('pageerror',e=>console.log('ERR',String(e.stack||e).slice(0,600)));
await p.route('**/*',r=>{const u=r.request().url().split('?')[0];let f=u.startsWith('http://app.test/')?path.join(SITE,u.slice(16)||'index.html'):u.includes('three@0.186.1')?T+u.split('three@0.186.1')[1]:null;if(!f||!fs.existsSync(f))return r.abort();let d=fs.readFileSync(f);r.fulfill({status:200,body:d,contentType:MT[path.extname(f)]||'application/octet-stream'})});
await p.goto('http://app.test/?still');await p.waitForFunction("document.body.classList.contains('ready')");await new Promise(r=>setTimeout(r,4000));
const o=await p.evaluate(async()=>{const B=await import('/bounce.js'),A=await import('/art.js'),W=await import('/world.js'),t=W.at(12,W.CITY_R),L=[{x:0,z:0,rad:16,id:'man'},{x:t.x,z:t.z,rad:18,id:'temple'},...A.PIECES];
 const ss=(x,a,b)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
 const E=[0,10,25,50,75,100,150,200,300,500,2000],S=E.map(()=>({n:0,w:0,d:0,wf:0,h:0,hn:0,v:0}));let k=7;const r=()=>{k=(k*16807)%2147483647;return k/2147483647};
 for(let i=0;i<60000;i++){const a=r()*6.2832,q=1250*Math.sqrt(r()),x=Math.cos(a)*q,z=Math.sin(a)*q;let m=1e9;for(const P of L)m=Math.min(m,Math.hypot(P.x-x,P.z-z)-(P.rad||0));m=Math.max(0,m);let j=0;while(m>=E[j+1])j++;const g=B.groundAt(x,z),s=S[j],w=g[0],d=g[1];s.n++;s.w+=w;s.d+=d;s.wf+=w>.5;const pp=B.thin?B.thin(x,z):1;
  {const C=1.35,I=Math.floor(x/C),J=Math.floor(z/C),N=B.noiseAt,keep=(.05+.40*ss(N(I*.13+7,J*.13+2),.50,.72))*pp;const rr=Math.max(w,d*.6),p=ss(rr,.22,.7);if(p&&N(I*3+11,J*3+5)<=.25+.75*p&&N(I*5+3,J*7+29)<=keep)s.v++;if(B.holeAt(x,z))s.h++}}
 const near=L.map(P=>{let w=0,n=0;for(let a=0;a<6.28;a+=.26)for(const e of[4,10,18]){const g=B.groundAt(P.x+Math.cos(a)*((P.rad||8)+e),P.z+Math.sin(a)*((P.rad||8)+e));w+=g[0];n++}return P.id+' '+(w/n).toFixed(2)});
 return{c:A.PIECES.length,t:S.map((s,j)=>s.n?[E[j],(100*s.n/60000).toFixed(0)+'%','worn '+(s.w/s.n).toFixed(2),'worn>half '+(100*s.wf/s.n).toFixed(0)+'%','dust '+(s.d/s.n).toFixed(2),'bike holes '+(1e3*s.h/s.n).toFixed(1),'rider holes/100m2 '+(100/1.8225*s.v/s.n).toFixed(1)].join('  '):''),near}});
console.log(o.c,o.t.join('\n'));console.log(o.near.join(', '));await b.close()})()
