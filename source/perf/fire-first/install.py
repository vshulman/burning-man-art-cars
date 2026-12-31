#!/usr/bin/env python3
"""The fire is ready first. Its data (5 MB) and shaders came after all the distant art and distant cars, so the Fire button did nothing for the first 10 seconds or more.
Now it downloads while the start's shaders are built and goes ahead of everything else after the start. Until it is there the button is dimmed; whoever holds it already gets the flame the moment it is.
python3 install.py <site folder> [undo]. Works on the live line and on the try-out (perf/before-drive). Writes nothing if a line has moved."""
import sys,os
site=sys.argv[1];undo=len(sys.argv)>2 and sys.argv[2]=='undo'
E=[]
def e(f,a,b,n=1):E.append((f,a,b,n))
OLD=r''' async load(url){const rest=async()=>{const w=bite();if(w)await w},[j,u]=await open(await grab(url),'z');
  const X=j.x,Y=j.y;const d=await inflate(u);
  // blocks go side by side in one volume; the same loop adds up a flat view of each frame, for the reflections in the cars
  const w=X*COLS,h=X*ROWS,v=new Uint8Array(w*h*Y),s=new Float32Array(w*Y*ROWS);let i=0;
  for(let f=0;f<NS;f++){const cx=(f%COLS)*X,cy=Math.floor(f/COLS);for(let z=0;z<Y;z++){for(let y=0;y<X;y++){const o=(z*h+cy*X+y)*w+cx,p=(cy*Y+z)*w+cx;v.set(d.subarray(i,i+X),o);for(let x=0;x<X;x++){const e=d[i+x];if(e>40)s[p+x]+=e-40}i+=X}if(z%16==15)await rest()}}
  const t=new THREE.Data3DTexture(v,w,h,Y);t.format=THREE.RedFormat;t.minFilter=t.magFilter=THREE.LinearFilter;t.unpackAlignment=1;await sendVolume(this.R,t);
  const oz=Math.ceil(Y/8),ox=8,B=X/ox,oc=new Uint8Array(NS*oz*ox*ox);i=0;for(let f=0;f<NS;f++)for(let z=0;z<Y;z++){for(let y=0;y<X;y++)for(let x=0;x<X;x++,i++)if(d[i]>8)oc[((f*oz+Math.floor(z/Y*oz))*ox+Math.floor(y/B))*ox+Math.floor(x/B)]=1;if(z%16==15)await rest()}
  const ow=ox*COLS,oh=ox*ROWS,om=new Uint8Array(ow*oh*oz);for(let f=0;f<NS;f++){const f2=f+1<NS?f+1:LOOP;for(let z=0;z<oz;z++)for(let y=0;y<ox;y++)for(let x=0;x<ox;x++){let v=z<4&&Math.abs(x-3.5)<1&&Math.abs(y-3.5)<1?1:0;for(const g of[f,f2])for(let a=-1;a<2&&!v;a++)for(let b=-1;b<2&&!v;b++)for(let c=-1;c<2&&!v;c++){const X_=x+c,Y_=y+b,Z=z+a;if(X_>=0&&Y_>=0&&Z>=0&&X_<ox&&Y_<ox&&Z<oz)v=oc[((g*oz+Z)*ox+Y_)*ox+X_]}om[(z*oh+Math.floor(f/COLS)*ox+y)*ow+(f%COLS)*ox+x]=v*255}await rest()}
  const O=new THREE.Data3DTexture(om,ow,oh,oz);O.format=THREE.RedFormat;O.minFilter=O.magFilter=THREE.NearestFilter;O.unpackAlignment=1;O.needsUpdate=true;this.R.initTexture(O);await next();
  const c=new Uint8Array(s.length);for(let q=0;q<c.length;q++){c[q]=255*Math.sqrt(Math.min(1,s[q]/(23*X)));if(!(q&65535))await rest()}const f=new THREE.DataTexture(c,w,Y*ROWS,THREE.RedFormat);f.minFilter=f.magFilter=THREE.LinearFilter;f.unpackAlignment=1;f.needsUpdate=true;this.sheet.dispose();this.sheet=f;this.m.uniforms.uS.value=f;
'''
NEW=r''' async load(url,b){const[j,{X,Y,w,h,v,ow,oh,oz,om,c}]=await cooked(await(b?b.catch(()=>grab(url)):grab(url)));
  const t=new THREE.Data3DTexture(v,w,h,Y);t.format=THREE.RedFormat;t.minFilter=t.magFilter=THREE.LinearFilter;t.unpackAlignment=1;await sendVolume(this.R,t);
  const O=new THREE.Data3DTexture(om,ow,oh,oz);O.format=THREE.RedFormat;O.minFilter=O.magFilter=THREE.NearestFilter;O.unpackAlignment=1;O.needsUpdate=true;this.R.initTexture(O);await next();
  const f=new THREE.DataTexture(c,w,Y*ROWS,THREE.RedFormat);f.minFilter=f.magFilter=THREE.LinearFilter;f.unpackAlignment=1;f.needsUpdate=true;this.sheet.dispose();this.sheet=f;this.m.uniforms.uS.value=f;
'''
e('flame.js',OLD,NEW)
e('flame.js',"export class Flames{",r'''// everything the fire needs worked out from its file. It runs in the background (a worker), where it can't hold up the picture; if the browser refuses that, here in small bites
async function cook(j,d,rest,NS,COLS,ROWS,LOOP){const X=j.x,Y=j.y;
  // blocks go side by side in one volume; the same loop adds up a flat view of each frame, for the reflections in the cars
  const w=X*COLS,h=X*ROWS,v=new Uint8Array(w*h*Y),s=new Float32Array(w*Y*ROWS);let i=0;
  for(let f=0;f<NS;f++){const cx=(f%COLS)*X,cy=Math.floor(f/COLS);for(let z=0;z<Y;z++){for(let y=0;y<X;y++){const o=(z*h+cy*X+y)*w+cx,p=(cy*Y+z)*w+cx;v.set(d.subarray(i,i+X),o);for(let x=0;x<X;x++){const e=d[i+x];if(e>40)s[p+x]+=e-40}i+=X}if(z%16==15)await rest()}}
  const oz=Math.ceil(Y/8),ox=8,B=X/ox,oc=new Uint8Array(NS*oz*ox*ox);i=0;for(let f=0;f<NS;f++)for(let z=0;z<Y;z++){for(let y=0;y<X;y++)for(let x=0;x<X;x++,i++)if(d[i]>8)oc[((f*oz+Math.floor(z/Y*oz))*ox+Math.floor(y/B))*ox+Math.floor(x/B)]=1;if(z%16==15)await rest()}
  const ow=ox*COLS,oh=ox*ROWS,om=new Uint8Array(ow*oh*oz);for(let f=0;f<NS;f++){const f2=f+1<NS?f+1:LOOP;for(let z=0;z<oz;z++)for(let y=0;y<ox;y++)for(let x=0;x<ox;x++){let v=z<4&&Math.abs(x-3.5)<1&&Math.abs(y-3.5)<1?1:0;for(const g of[f,f2])for(let a=-1;a<2&&!v;a++)for(let b=-1;b<2&&!v;b++)for(let c=-1;c<2&&!v;c++){const X_=x+c,Y_=y+b,Z=z+a;if(X_>=0&&Y_>=0&&Z>=0&&X_<ox&&Y_<ox&&Z<oz)v=oc[((g*oz+Z)*ox+Y_)*ox+X_]}om[(z*oh+Math.floor(f/COLS)*ox+y)*ow+(f%COLS)*ox+x]=v*255}await rest()}
  const c=new Uint8Array(s.length);for(let q=0;q<c.length;q++){c[q]=255*Math.sqrt(Math.min(1,s[q]/(23*X)));if(!(q&65535))await rest()}
  return{X,Y,w,h,v,ow,oh,oz,om,c}}
const BG=cook=>{self.onmessage=async({data:[u,j,a]})=>{try{const gz=async u=>new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());if(!j){const b=await gz(u),n=new DataView(b.buffer).getUint32(0,true);j=JSON.parse(new TextDecoder().decode(b.subarray(4,4+n)));u=b.subarray(4+n)}const r=await cook(j,await gz(u),()=>{},...a);postMessage([j,r],[r.v.buffer,r.om.buffer,r.c.buffer])}catch(e){postMessage([null,String(e)])}}};
async function cooked(u){const a=[NS,COLS,ROWS,LOOP];let j=null;const bin=u[0]==31&&u[1]==139;if(!bin)[j,u]=await open(u,'z');
 try{const url=URL.createObjectURL(new Blob(['('+BG+')('+cook+')'],{type:'text/javascript'})),w=new Worker(url);try{return await new Promise((ok,no)=>{const h=setTimeout(()=>no(Error('no answer')),20000);w.onmessage=e=>{clearTimeout(h);e.data[0]?ok(e.data):no(Error(e.data[1]))};w.onerror=e=>{clearTimeout(h);no(Error(e.message||'worker refused'))};w.postMessage([u,j,a])})}finally{w.terminate();URL.revokeObjectURL(url)}}
 catch(e){console.warn('fire in the foreground: '+(e.message||e));if(bin)[j,u]=await open(u,'z');return[j,await cook(j,await inflate(u),async()=>{const w=bite();if(w)await w},...a)]}}
'''+"export class Flames{")
e('flame.js',"defines:{VX:'.01',","defines:{VX:(.6/64).toFixed(5),")
e('app.js',"import {Crowd,FAR_LAYER","import {grab as fetch_} from './load.js';\nimport {Crowd,FAR_LAYER")
e('app.js'," mark('shaders asked');"," flameB=fetch_('models/flame.json');flameB.catch(()=>{});mark('shaders asked');")
# ready only when its shaders are built too, or the first flame would freeze the picture
e('app.js',"const lit=()=>fl.load('models/flame.json').then(()=>{uFT.value=fl.sheet;return fire0()}).catch(","const lit=()=>{const b=flameB;flameB=null;return fl.load('models/flame.json',b).then(()=>{uFT.value=fl.sheet;fl.ready=false;return fire0()}).then(()=>{fl.ready=fireOk=true;fireWait();mark('fire')}).catch(")
e('app.js',"setTimeout(lit,30000)}),far=(async()=>{","setTimeout(lit,30000)})},far=(async()=>{const s=fire0().catch(e=>console.error(e));lit();await s;")
e('app.js',"loadFar,lit,people,","loadFar,people,")
# the fire is drawn in a scene of its own, without the playa's lights and fog. Built against the playa they were three other shaders, and the first flame had to wait for the right ones
e('app.js',"const fire0=()=>Promise.all([prebuild(R,scene,","const fireS=new THREE.Scene(),fire0=()=>Promise.all([prebuild(R,fireS,")
e('app.js',"map(([q,t])=>prebuild(R,scene,[cam,t],q._mesh))]);","map(([q,t])=>prebuild(R,fireS,[cam,t],q._mesh))]);")
e('app.js',"function fire(dt){const t=shared.uTime.value,on=(keys","""// the button waits, dimmed, until the first flame can be shown
let flameB=null,fireOk=false;const fireWait=()=>document.querySelectorAll('.fire').forEach(b=>{const w=!fireOk&&!!C.fire.length;b.classList.toggle('wait',w);b.setAttribute('aria-busy',w)});
function fire(dt){const t=shared.uTime.value,on=fireOk&&(keys""")
e('app.js',"b.hidden=!C.fire.length&&!C.whistle&&!C.arms&&!C.pal});","b.hidden=!C.fire.length&&!C.whistle&&!C.arms&&!C.pal});fireWait();")
e('index.html',".fire{user-select:none;-webkit-user-select:none;touch-action:none}",".fire{user-select:none;-webkit-user-select:none;touch-action:none;transition:opacity .4s}.fire.wait{opacity:.4}")
src={};bad=[]
for f,a,b,n in E:
    p=os.path.join(site,f);src.setdefault(f,open(p,encoding='utf8').read());x,y=(b,a) if undo else (a,b)
    if not undo and b in src[f] and b!=a: bad.append(f+' already has: '+b[:70]);continue
    if src[f].count(x)!=n: bad.append(f'{f}: found {src[f].count(x)} times, wanted {n}: {x[:90]}');continue
    src[f]=src[f].replace(x,y)
if bad: print('NOTHING WRITTEN');print('\n'.join(bad));sys.exit(1)
for f,s in src.items(): open(os.path.join(site,f),'w',encoding='utf8').write(s)
print('undone' if undo else 'installed',len(E),'edits in',', '.join(src))
