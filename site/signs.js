// The start screen's buttons as things that stand on the playa: Drive is a painted plank, Art tour an arrow and Garage and Find art photo prints, all hanging on chains from a beam that comes in over the right edge.
// The real buttons (#go, #tour, #gb, #fab) lie over them, see-through, so keys, screen readers and the rest of the page work as before.
import * as THREE from 'three';
const $=q=>document.querySelector(q),F="'Barlow Condensed',Impact,sans-serif",TAU=Math.PI*2,Q=3;
const img=u=>new Promise((r,j)=>{const i=new Image();i.onload=()=>r(i);i.onerror=j;i.src=u});
const ss_=x=>Math.max(0,Math.min(1,x));const TEAL='#0d7f7c';let sd=5;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647;
// ---- drawing, in points
const wheel=(g,x,y,s,c)=>{g.save();g.translate(x,y);g.scale(s/100,s/100);g.fillStyle=g.strokeStyle=c;g.lineWidth=11;g.beginPath();g.arc(50,50,40,0,7);g.stroke();g.beginPath();g.arc(50,50,9,0,7);g.fill();for(const a of[1.571,3.393,-.251]){g.beginPath();g.moveTo(50+8*Math.cos(a),50+8*Math.sin(a));g.lineTo(50+38*Math.cos(a),50+38*Math.sin(a));g.stroke()}g.restore()};
const route=(g,x,y,s,c)=>{g.save();g.translate(x,y);g.scale(s/100,s/100);g.fillStyle=g.strokeStyle=c;g.lineWidth=8;g.lineCap='round';g.setLineDash([.1,15]);g.beginPath();g.moveTo(14,84);g.bezierCurveTo(70,96,80,62,46,56);g.bezierCurveTo(20,50,26,30,66,34);g.stroke();g.beginPath();g.moveTo(80,46);g.bezierCurveTo(58,20,68,4,80,4);g.bezierCurveTo(92,4,102,20,80,46);g.fill();g.beginPath();g.arc(14,84,8,0,7);g.fill();g.restore()};
const fire_=(g,x,y,s)=>{g.save();g.translate(x,y);g.scale(s/100,s/100);for(const[c,k]of[['#ffc65c',1],['#a5260b',.5]]){g.save();g.translate(50,96);g.scale(k,k);g.fillStyle=c;g.beginPath();g.moveTo(-4,0);g.bezierCurveTo(-44,-4,-42,-42,-22,-58);g.bezierCurveTo(-20,-48,-16,-44,-10,-42);g.bezierCurveTo(-16,-66,-6,-84,10,-96);g.bezierCurveTo(8,-76,34,-62,34,-34);g.bezierCurveTo(34,-12,18,0,-4,0);g.fill();g.restore()}g.restore()};
const text=(g,s,x,y,px,c,al='left')=>{g.font=`700 ${px}px ${F}`;g.textAlign=al;g.textBaseline='middle';g.fillStyle=c;g.fillText(s,x,y+px*.04,wideBy(g)>1.12?g.measureText(s).width/wideBy(g):undefined)};
// if the narrow lettering could not be loaded, the replacement is squeezed to the same width, so the words stay on the boards
let wb=0;const wideBy=g=>{if(!wb){const f=g.font;g.font='700 100px '+F;wb=g.measureText('ART TOUR').width/345;g.font=f}return wb};
const layer=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'));return c};
const wear=(g,w,h,n,a)=>{g.save();g.setTransform(1,0,0,1,0,0);g.globalCompositeOperation='destination-out';for(let i=0;i<n;i++){g.globalAlpha=a*rnd();g.fillRect(rnd()*w,rnd()*h,2+rnd()*rnd()*w*.09,.6+rnd()*1.7)}g.restore()};
// wood with paint on it and words on the paint, w by h points at x,y of the sheet
const board=(g,I,x,y,w,h,paint,words,k=Q,worn=.45)=>{const W=w*k,H=h*k;g.drawImage(I,rnd()*90,rnd()*120,400,Math.min(380,400*h/w),x,y,W,H);if(paint){g.globalAlpha=.94;g.drawImage(layer(W,H,q=>{q.fillStyle=paint;q.fillRect(0,0,W,H);wear(q,W,H,W*1.4,.55)}),x,y);g.globalAlpha=1}if(words)g.drawImage(layer(W,H,q=>{q.scale(k,k);words(q,w,h);wear(q,W,H,W*.8,worn)}),x,y)};
// ---- shapes: extruded, with the sheet's part r=[x,y,w,h] on them, all merged per material
const poly=a=>{const s=new THREE.Shape();a.forEach((p,i)=>i?s.lineTo(...p):s.moveTo(...p));return s},rect=(w,h)=>poly([[-w/2,-h/2],[w/2,-h/2],[w/2,h/2],[-w/2,h/2]]);
const arrow=(w,h,t)=>poly([[-w/2,-h/2],[w/2-t,-h/2],[w/2,0],[w/2-t,h/2],[-w/2,h/2],[-w/2+7,h*.12],[-w/2+2,-h*.1]]);
const slab=(s,d,r,S,m,b=1.3)=>{let g=new THREE.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelSize:b,bevelThickness:b,bevelSegments:b>1?2:1});g.computeBoundingBox();const B=g.boundingBox,p=g.attributes.position,u=g.attributes.uv,n=new Float32Array(p.count*2);for(let i=0;i<p.count;i++){const a=(p.getX(i)-B.min.x)/(B.max.x-B.min.x),c=(p.getY(i)-B.min.y)/(B.max.y-B.min.y);n[i*2]=p.getX(i)/210;n[i*2+1]=(p.getY(i)+p.getZ(i))/210;u.setXY(i,(r[0]+1+a*(r[2]-2))/S[0],1-(r[1]+r[3]-1-c*(r[3]-2))/S[1])}g.setAttribute('uv1',new THREE.BufferAttribute(n,2));return g.applyMatrix4(m)};
const M=(x=0,y=0,z=0,rz=0,ry=0)=>new THREE.Matrix4().makeRotationFromEuler(new THREE.Euler(0,ry,rz)).setPosition(x,y,z);
const merge=L=>{const o=new THREE.BufferGeometry();for(const k of Object.keys(L[0].attributes)){const n=L[0].attributes[k].itemSize,A=L.map(g=>g.index?g.toNonIndexed():g),a=new Float32Array(A.reduce((s,g)=>s+g.attributes[k].array.length,0));let i=0;for(const g of A){a.set(g.attributes[k].array,i);i+=g.attributes[k].array.length}o.setAttribute(k,new THREE.BufferAttribute(a,n))}return o};
const dots=(L,r,flat)=>merge(L.map(([x,y,z])=>{const g=new THREE.SphereGeometry(r,10,7);if(flat)g.scale(1,1,.6);return g.translate(x,y,z)}));
const strung=(a,b,y,n)=>Array.from({length:n},(_,i)=>[a+(b-a)*i/(n-1),y+Math.sin(i*2.1)*1.2,11]);
// scene, cam, screen(): {w,h,top,H} of the page and of the picture behind it (iPhones draw past the bars), build(mesh): shaders ready, night(): 0 to 1, sun(): where its light comes from, open(): on the start screen, cars, pieces: how many
export async function makeSigns({scene,cam,screen,build,night,sun,open,cars,pieces,calm}){
 const[I,N]=await Promise.all([img('tex/signs.webp'),img('tex/signs_n.webp')]);await Promise.race([document.fonts.load('700 40px '+F),new Promise(r=>setTimeout(r,3000))]);
 // the see-through buttons
 const box=document.createElement('div');box.id='sg';box.className='ui s';box.setAttribute('role','group');box.setAttribute('aria-label','Start');const fab=document.createElement('button');fab.id='fab';fab.onclick=()=>$('#dirb').click();fab.setAttribute('aria-haspopup','dialog');fab.textContent='Find art';const brn=document.createElement('button');brn.id='brn';brn.textContent='Burn night';brn.disabled=true;
 const go=$('#go'),B={go,tour:$('#tour'),burn:brn,gar:$('#gb'),art:fab};
 const root=new THREE.Group();root.visible=false;const nt=new THREE.Texture(N);nt.wrapS=nt.wrapT=THREE.RepeatWrapping;nt.channel=1;nt.needsUpdate=true;
 const std=(map,o)=>new THREE.MeshStandardMaterial({map,emissive:0xffffff,emissiveMap:map,emissiveIntensity:.1,roughness:.8,metalness:0,fog:false,...o});
 const sheet=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return{c,g:c.getContext('2d'),t}};
 let A,D,wood,photo,plank,paint,bolt=new THREE.MeshStandardMaterial({color:0xa89a88,emissive:0x5a4a3a,emissiveIntensity:.35,metalness:.6,roughness:.45,fog:false}),bulb=new THREE.MeshBasicMaterial({color:0xffc070,fog:false}),lamp=new THREE.MeshBasicMaterial({fog:false}),halo=new THREE.MeshBasicMaterial({color:0xff8a3c,fog:false,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending}),hue=new THREE.Color(),P={},kind='',L=null,said='',lift=calm?1:0;
 const free=()=>{root.traverse(o=>o.geometry?.dispose());root.clear()};
 // the words on the plank: Drive, or how far the car is
 const words=()=>{const s=go.textContent.toUpperCase();if(s==said)return;said=s;sd=11;const[w,h]=L.drive;D.g.clearRect(0,0,D.c.width,D.c.height);board(D.g,I,0,0,w,h,'#ff6b2c',(g,w,h)=>{let px=h*.8;g.font=`700 ${px}px ${F}`;let t=g.measureText(s).width;const i=h*.62,k=Math.min(1,(w-60)/(t+i+14));px*=k;t*=k;const x=(w-t-i-14)/2;wheel(g,x,(h-i)/2,i,'#2a1006');text(g,s,x+i+14,h/2,px,'#2a1006')});D.t.needsUpdate=true};
 function make(){const S=screen(),low=S.h<=560&&S.w>S.h,ph=!low&&(S.w<=820||S.w/S.h<=1.05);const k=low?'low':ph?'phone':'wide',dw=low?Math.min(216,S.w*.3):ph?Math.min(346,S.w-40):372,key=k+Math.round(dw);
  if(key==kind)return;kind=key;said='';free();sd=5;
  // drive [w,h,middle above the bottom edge], tour [w,h], print [w,h]
  L={k,ph,low,drive:[dw,low?50:ph?66:88,low?38:ph?49:82],tour:low?[150,36]:ph?[172,44]:[250,66],print:low?[72,78]:ph?[80,88]:[114,120]};
  A?.t.dispose();D?.t.dispose();wood?.dispose();photo?.dispose();paint?.dispose();plank?.dispose();A=sheet(1024,1110);D=sheet(Math.ceil(dw*Q),L.drive[1]*Q);
  wood=std(A.t,{normalMap:nt,normalScale:new THREE.Vector2(.7,.7)});photo=std(A.t,{roughness:.55});paint=std(A.t,{normalMap:nt,normalScale:new THREE.Vector2(.6,.6),roughness:.6});plank=std(D.t,{normalMap:nt,normalScale:new THREE.Vector2(.7,.7)});
  const g=A.g,Z=[1024,1110],[tw,th]=L.tour,[pw,pht]=L.print,R={tour:[0,0,tw*Q,th*Q],burn:[0,904,tw*Q,th*Q],plain:[0,600,512,296],dark:[520,600,300,40],post:[900,600,60,290]};
  board(g,I,0,0,tw,th,TEAL,(g,w,h)=>{const i=h*.56,px=h*(w>200?.6:.56);route(g,h*.38,(h-i)/2,i,'#ffc65c');text(g,'ART TOUR',h*.38+i+(w>200?8:4),h/2,px,'#fff3da')},Q,.22);
  board(g,I,0,904,tw,th,'#a5260b',(g,w,h)=>{const i=h*.62,px=h*(w>200?.56:.54);fire_(g,h*.34,(h-i)/2,i);text(g,'BURN NIGHT',h*.34+i+(w>200?4:2),h/2,px,'#fff3da')},Q,.22);
  board(g,I,0,600,512/Q,296/Q);board(g,I,520,600,100,40/Q,'#6b2a12');g.save();g.translate(960,600);g.rotate(Math.PI/2);board(g,I,0,0,290/Q,20);g.restore();
  // photo prints: the front one has its name and a number
  const print=(x,y,c,r,name,n)=>{const k=name?Q:1.5,w=pw*k,h=pht*k,m=w*.055,H=h-2*m-(name?h*.235:0),W=w-2*m;g.fillStyle='#fff6e6';g.fillRect(x,y,w,h);const s=Math.max(W/256,H/192),sw=W/s,sh=H/s;g.drawImage(I,512+c*256+(256-sw)/2,r*192+(192-sh)/2,sw,sh,x+m,y+m,W,H);g.save();g.globalCompositeOperation='overlay';g.globalAlpha=.45;g.drawImage(I,512+c*256+(256-sw)/2,r*192+(192-sh)/2,sw,sh,x+m,y+m,W,H);g.restore();if(name){const px=h*.19;text(g,name,x+m+2,y+h-m-h*.105,px,'#1d0e06');text(g,String(n),x+w-m-2,y+h-m-h*.105,px*.86,'#d8480c','right')}return[x,y,w,h]};
  R.g=[print(0,212,0,0,'Garage',cars),print(720,212,0,1),print(720,400,0,2)];R.a=[print(360,212,1,0,'Find art',pieces),print(840,420,1,1),print(840,212,1,2)];
  // pieces, each about its own middle
  const add=(n,parts,at)=>{const G=new THREE.Group();for(const[g,m]of parts)G.add(new THREE.Mesh(g,m));for(const o of G.children){o.renderOrder=4}G.userData={at,h:0,d:0};G.position.set(...at);G.rotation.z=at[3]||0;P[n]=G;return G};
  const[w,h,y]=L.drive,ds=.045*h;
  // Drive hangs free in the air: bulbs all the way round, with a light that runs along them, and a glow behind
  const go_=add('go',[[slab(rect(w-2.6,h-2.6),11,[0,0,D.c.width,D.c.height],[D.c.width,D.c.height],M()),plank]],[0,y,0,0]);root.add(go_);
  {const st=low?14:ph?16:19,nx=Math.round((w-8)/st),ny=Math.max(2,Math.round((h-6)/st)),X=w/2-2,Y=h/2-2,q=[];for(let i=0;i<nx;i++)q.push([-X+2*X*i/nx,Y]);for(let i=0;i<ny;i++)q.push([X,Y-2*Y*i/ny]);for(let i=0;i<nx;i++)q.push([X-2*X*i/nx,-Y]);for(let i=0;i<ny;i++)q.push([-X,-Y+2*Y*i/ny]);
   const o=new THREE.InstancedMesh(new THREE.SphereGeometry(low?3.1:ph?3.7:4.6,12,8),lamp,q.length),m=new THREE.Matrix4();q.forEach((a,i)=>{o.setMatrixAt(i,m.makeTranslation(a[0],a[1],11));o.setColorAt(i,hue.setRGB(1,1,1))});o.frustumCulled=false;o.renderOrder=4;go_.add(o);go_.userData.lamps=o;
   const e=low?34:ph?44:64,k=.5,c=layer((w+4*e)*k,(h+4*e)*k,g=>{g.shadowColor='#fff';g.shadowBlur=e*1.1*k;g.shadowOffsetX=4000;g.fillStyle='#fff';g.fillRect(1.6*e*k-4000,1.6*e*k,(w+.8*e)*k,(h+.8*e)*k)});halo.map?.dispose();halo.map=new THREE.CanvasTexture(c);const b=new THREE.Mesh(new THREE.PlaneGeometry(w+4*e,h+4*e),halo);b.position.z=-6;b.renderOrder=3;go_.add(b)}
  const sign=new THREE.Group();root.add(sign);P.sign=sign;
  const stack=(r,n)=>{const q=[];r.forEach((t,i)=>q.push(slab(rect(pw-.6,pht-.6),.9,t,Z,M(i*pw*.08,i*pw*.045,(2-i)*2.200,-i*.09),.3)));if(n==2)q.pop();return merge(q)};
  const tour=[[slab(arrow(tw-2.6,th-2.6,th*.48),8,R.tour,Z,M()),paint],[dots([[12-tw/2,th*.27,10],[12-tw/2,-th*.3,10]],2.8,1),bolt],[dots(strung(24-tw/2,tw/2-th*.62,th/2+3,ph||low?7:9),low?2.6:3.3),bulb]];
  // the hanger: a beam that comes in over the right edge, everything else hangs from it on chains and swings a little. Its middle is where the beam meets the edge
  const chain=(x,y0,y1,z=2)=>{const n=Math.max(2,Math.round((y0-y1)/7.5)),st=(y0-y1)/n;return Array.from({length:n},(_,i)=>new THREE.TorusGeometry(4.6,1.5,6,10).scale(.72,st*.155,1).rotateY(i%2?1.3:.25).translate(x,y0-st*(i+.5),z))};
  const wrap=(x,w,h)=>[-1,1].map(a=>new THREE.TorusGeometry(h*.72,1.2,6,14).rotateY(Math.PI/2).translate(x+a*3,0,2));
  const swing=new THREE.Group(),lower=new THREE.Group();P.swing=swing;P.lower=lower;sign.add(swing);swing.add(lower);
  const hang=(g,L)=>{const m=new THREE.Mesh(merge(L),bolt);m.renderOrder=4;g.add(m)};
  const burn=[[slab(arrow(tw-2.6,th-2.6,th*.48),8,R.burn,Z,M()),paint],[dots([[12-tw/2,th*.27,10],[12-tw/2,-th*.3,10]],2.8,1),bolt]];
  if(k=='wide'){const rim=(w,h,x,y)=>slab(rect(w,h),8,R.dark,Z,M(x,y,3)),panel=m=>[slab(rect(284,166),7,R.plain,Z,M()),rim(296,11,0,83),rim(296,11,0,-83),rim(11,166,-143,0),rim(11,166,143,0)].map(g=>g.applyMatrix4(m));
   {const X=-200;
    sign.add(add('post',[[slab(rect(420,24),20,R.plain,Z,M(-160,0,-8,.006)),wood]],[0,0,0,0]));
    hang(swing,[-88,88].flatMap(x=>[...wrap(X+x,0,24),...chain(X+x,-14,-37)]));
    swing.add(add('tour',tour,[X,-68,0,0]));
    lower.position.y=-68;hang(lower,[-88,88].flatMap(x=>[...chain(X+x,-32,-45),...chain(X+x,-110,-138)]));lower.add(add('burn',burn,[X,-78,0,0]));
    lower.add(add('panel',[[merge(panel(M())),wood],[dots(strung(-140,140,90,12),3.3),bulb]],[X,-224,0,0]),add('gar',[[stack(R.g,3),photo],[dots([[0,58,9]],4,1),bolt]],[X-71,-223,12,.02]),add('art',[[stack(R.a,3),photo],[dots([[0,58,9]],4,1),bolt]],[X+62,-226,12,-.036]))}}
  else{const T=ph?[-286,-56]:[-104,-42],H=[T[0],T[1]-th-4],G=ph?[-148,-76]:[-146,-143],D=ph?[-58,-77]:[-62,-145];
   sign.add(add('post',[[slab(rect(ph?420:240,ph?15:13),12,R.plain,Z,M(ph?-186:-84,0,-6,.006)),wood]],[0,0,0,0]));
   const up=(x,w,y)=>[-w,w].flatMap(a=>[...wrap(x+a,0,ph?15:13),...chain(x+a,-9,y)]),y=th/2+3;
   hang(swing,ph?[...up(T[0],56,T[1]+y),...up(G[0],22,G[1]+pht/2),...up(D[0],22,D[1]+pht/2)]:[...up(T[0],50,T[1]+y),...[-50,50].flatMap(a=>chain(T[0]+a,T[1]-th/2+2,H[1]+th/2-2)),...[G,D].flatMap(q=>[-16,16].flatMap(a=>chain(q[0]+a,H[1]-th/2,q[1]+pht/2)))]);
   if(ph)hang(swing,[-56,56].flatMap(a=>chain(T[0]+a,T[1]-th/2+2,H[1]+th/2-2)));swing.add(add('tour',tour,[...T,0,0]),add('burn',burn,[...H,0,0]),add('gar',[[stack(R.g,2),photo]],[...G,4,.02]),add('art',[[stack(R.a,2),photo]],[...D,4,-.02]))}
  A.t.needsUpdate=true;words();seat=1}
 // ---- where it all stands: held close to the camera, so that no car can drive into it. One point of the group is one point of the screen
 const v=new THREE.Vector3(),u=new THREE.Vector3(),dir=new THREE.Vector3(),q0=new THREE.Quaternion(),e=new THREE.Euler(0,0,0,'YXZ');let seat=1,sb=0,due=0,time=0,kick=0;
 const shift=()=>{const S=screen();return L.k=='wide'?Math.max(Math.min(96,S.w*.05),Math.min(150,(1440-S.w)/2+48)):0};
 const at=(x,y,d,out)=>{const S=screen();out.set(x/S.w*2-1,1-2*(y+S.top)/S.H,.5).applyMatrix4(cam.projectionMatrixInverse);return out.multiplyScalar(-d/out.z)};
 const rects=()=>{const S=screen(),b=new THREE.Box3();root.updateMatrixWorld(true);for(const n in B){const o=P[n];let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(const m of o.children.slice(0,1)){m.geometry.computeBoundingBox();b.copy(m.geometry.boundingBox);for(let i=0;i<8;i++){v.set(i&1?b.max.x:b.min.x,i&2?b.max.y:b.min.y,i&4?b.max.z:b.min.z).applyMatrix4(m.matrixWorld).project(cam);const X=(v.x+1)/2*S.w,Y=(1-v.y)/2*S.H-S.top;x0=Math.min(x0,X);x1=Math.max(x1,X);y0=Math.min(y0,Y);y1=Math.max(y1,Y)}}const s=B[n].style,put=(k,a)=>{a=Math.round(a)+'px';if(s[k]!=a)s[k]=a};put('left',Math.max(0,x0));put('top',y0);put('width',Math.min(S.w,x1)-Math.max(0,x0));put('height',Math.max(44,y1-y0))}};
 const body=document.body.classList,hide=()=>body.contains('tm')||!$('#perf').hidden;
 function tick(dt){const on=open(),to=on?1:0;if(!on&&lift<=0){root.visible=false;return}
  make();lift=calm?to:Math.max(0,Math.min(1,lift+(on?dt*2:-dt*5)));root.visible=lift>0;if(!root.visible)return;
  cam.updateMatrixWorld();const S=screen(),n=night();{const f=Math.max(0,Math.min(1,(v.copy(sun()).normalize().dot(dir.set(0,0,1).applyQuaternion(cam.quaternion))+.15)*1.7)),b=(1-f)*(1-n);wood.emissiveIntensity=.05+n*.5+b*.3;plank.emissiveIntensity=.1+n*.4+b*1.25}{const w=Math.max(n,ss_((v.copy(sun()).normalize().y-.2)*2.5));plank.color.setRGB(1,1-.32*w,1-.58*w);plank.emissive.setRGB(1,1-.3*w,1-.5*w)}{const w=ss_((v.copy(sun()).normalize().y-.2)*2.5),f=ss_((sun().normalize().dot(dir.set(0,0,1).applyQuaternion(cam.quaternion))+.15)*1.7),b=(1-f)*(1-n);
   photo.color.setScalar(1-.88*w);photo.emissive.setRGB(1,.95,.86);photo.emissiveIntensity=.5-w*.3+b*.22+n*.12;
   paint.color.setScalar(1-.82*w);paint.emissive.setRGB(1,.97,.9);paint.emissiveIntensity=.62-w*.34+b*.35+n*.16;
   wood.color.setRGB(1-.4*w,1-.45*w,1-.52*w);wood.emissive.setRGB(1,.86,.68);wood.emissiveIntensity+=.14*(1-n)}
  bulb.color.set(0xffc070).multiplyScalar(2.5);
  // the running light: every fourth bulb is brightest, one step at a time, softly
  {const o=P.go.userData.lamps,c=B.go.disabled?0:1;for(let i=0;i<o.count;i++){const a=calm?.6:.5+.5*Math.cos((i-time*2.6)*Math.PI/2),f=c?1.7-n*.9+a*a*(3.2-n*1.6):.35;o.setColorAt(i,hue.set(0xffb45c).multiplyScalar(f))}o.instanceColor.needsUpdate=true;halo.opacity=c*(.32-n*.12)*(1+P.go.userData.h*.6)}
  // close enough to stand before the ground at the lower edge
  at(S.w/2,S.h,1,v);dir.copy(v).applyQuaternion(cam.quaternion);const d=dir.y<-.01?Math.min(2.4,Math.max(.4,.7*cam.position.y/-dir.y)):2.4;
  at(0,0,d,u);at(S.w,0,d,v);const k=(v.x-u.x)/S.w,E=1-Math.pow(1-lift,3),off=(1-E)*(L.ph?230:L.low?190:130);
  at(S.w/2,S.h,d,v);root.position.copy(v).applyMatrix4(cam.matrixWorld);root.quaternion.copy(cam.quaternion);root.scale.setScalar(k);
  const hid=hide();P.sign.visible=!hid;P.go.visible=!(hid&&(L.ph||L.low));
  // the sign stands upright in the world, turned a little; seen from high above it leans back so that it can still be read
  P.sign.rotation.set(0,L.k=='wide'?-.2:0,0);P.sign.position.set(S.w/2-(L.k=='wide'?0:sr),sb+(L.k=='wide'?416:L.low?202:91+132*L.fit),0);P.sign.position.x+=(1-E)*420;P.sign.scale.setScalar(L.ph?L.fit:1);
  if(!calm){time+=dt;const a=1-E,w=Math.sin(time*1.1)*.007+Math.sin(time*.47)*.005;if(on&&lift<1)kick=1;kick*=Math.exp(-dt*1.1);P.swing.rotation.set(Math.sin(time*.8)*.02,0,w-a*.12+kick*.05*Math.sin(time*3.4));P.lower.rotation.set(Math.sin(time*.8-.6)*.02,0,w*.7+kick*.04*Math.sin(time*3.4-.9))}
  for(const n in B){const o=P[n],a=o.userData,b=B[n];const h=b.matches(':hover,:focus-visible')&&!b.disabled?1:0,p=a.d?1:0;a.h+=(h-a.h)*Math.min(1,dt*14);a.p=(a.p||0)+(p-(a.p||0))*Math.min(1,dt*26);const s=1+a.h*.045-a.p*.05;o.scale.setScalar(s);o.position.set(a.at[0]-(n=='go'?shift():0),a.at[1]+(n=='go'?sb-off+Math.sin(time*1.3)*(L.k=='wide'?3:1.5):0),a.at[2]+a.h*5-a.p*6);o.rotation.set(-a.h*.05+a.p*.05,0,a.at[3]+(n=='go'?Math.sin(time*.9)*.006:0)+(n=='gar'||n=='art'?a.h*.035:0))}
  if(lift==1&&(seat||(due-=dt)<0)){seat=0;due=.4;rects()}}
 // a long name gets smaller letters, so that it stays between the arrows
 const nm=$('#nm'),fitName=()=>{nm.style.fontSize='';if(!L||L.k!='wide'||!body.contains('signs')||!nm.textContent)return;const r=document.createRange();r.selectNodeContents(nm);nm.style.whiteSpace='nowrap';const w=r.getBoundingClientRect().width,m=Math.min(640,innerWidth-480)-116;nm.style.whiteSpace='';if(w>m)nm.style.fontSize=Math.floor(parseFloat(getComputedStyle(nm).fontSize)*m/w)+'px'};new MutationObserver(fitName).observe(nm,{childList:true,characterData:true,subtree:true});
 const inset=()=>{const s=getComputedStyle(box);sb=parseFloat(s.paddingBottom)||0;sr=parseFloat(s.paddingRight)||0;const S=screen();make();L.fit=L.ph?Math.min(1.15,S.w/390):1;document.body.style.setProperty('--fit',L.fit);document.body.style.setProperty('--sh',-shift()+'px');fitName();seat=1};let sr=0;
 for(const n in B){const b=B[n];for(const t of['pointerdown','keydown'])b.addEventListener(t,x=>{if(t=='pointerdown'||x.code=='Enter'||x.code=='Space')P[n].userData.d=1});for(const t of['pointerup','pointercancel','pointerleave','keyup','blur'])b.addEventListener(t,()=>P[n].userData.d=0)}
 new MutationObserver(words).observe(go,{childList:true,characterData:true,subtree:true});
 document.body.append(box);inset();root.traverse(o=>o.userData.now=1);scene.add(root);addEventListener('resize',inset);
 const all=[];root.traverse(o=>o.isMesh&&all.push(o));await build(all);
 // only now the flat buttons make room
 const r0=$('#info .row');for(const l of r0.querySelectorAll('.las'))$('#lks').append(l);box.append(go,B.tour,brn,B.gar,fab);body.add('signs');inset();
 return{tick,root,kind:()=>L.k,ox:()=>shift()/screen().w}}
