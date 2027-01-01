// node film.js <site> <out folder> [every nth frame]: three shots, drawn picture by picture
const fs=require('fs');const N=+process.argv[4]||1;let s=fs.readFileSync('/w/shots.js','utf8');fs.mkdirSync(process.argv[3],{recursive:true});
s=s.replace("width:1200,height:900","width:960,height:1080").replace(/const V=\{.*?\};\n/s,"const V={b:['22:00',[0,2,60],[0,12,0],40]};\n").replace("?place=man&time=","?still&place=man&time=").replace(/for\(const\[n,v\]of L\)\{.*?\.png'\}\)\}/s,`
await p.evaluate(()=>{const A=__app,c=A.cam,P=Object.getPrototypeOf(c),la=P.lookAt,up=P.updateProjectionMatrix,e=x=>x*x*(3-2*x),m=(a,b,t)=>a+(b-a)*t;c.lookAt=()=>{};const o=A.comp.render.bind(A.comp);window.__T=0;
 const at=t=>{if(t<8.5){const k=t/8.5,q=k<.5?2*k*k:1-2*(1-k)*(1-k),r=500*Math.pow(24/500,.12*k+.88*q),a=m(.95,.42,e(k));return[[Math.sin(a)*r,2.4,Math.cos(a)*r],[0,m(9.5,11.4,q),0],m(26,45,q)]}const k=e(Math.min(1,(t-8.5)/5.5)),a=m(-.55,.5,k),r=m(13,11.5,k);return[[Math.sin(a)*r,m(7.5,13.5,k),Math.cos(a)*r],[0,m(12.2,15,k),0],46]};
 A.comp.render=(...x)=>{const[a,l,f]=at(__T);c.clearViewOffset();c.fov=f;c.position.set(...a);la.call(c,...l);up.call(c);c.updateMatrixWorld(true);return o(...x)}});
await p.evaluate(async()=>{for(let i=0;i<150;i++){__app.tick(1/30);await new Promise(r=>setTimeout(r,25))}});
let n=0;for(let i=0;i<420;i+=${N}){const d=await p.evaluate(i=>{__T=i/30;__app.tick(1/30);return __app.R.domElement.toDataURL('image/jpeg',.95)},i);fs.writeFileSync(OUT+'/'+String(n++).padStart(4,'0')+'.jpg',Buffer.from(d.split(',')[1],'base64'))}console.log('frames',n,await p.evaluate("__app.R.domElement.width+'x'+__app.R.domElement.height"))`);
fs.writeFileSync('/w/film_.js',s);
