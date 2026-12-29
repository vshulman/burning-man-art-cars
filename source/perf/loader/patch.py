# python3 patch.py <site folder ending in /> : wires load.js in and sets the starting settings. Each replacement must match exactly once. Run it on a copy first.
# Copy load.js into the site folder too.
import sys
D=sys.argv[1]
def P(f,L):
  s=open(D+f).read()
  for a,b in L:
    assert s.count(a)==1,(f,s.count(a),a[:90]);s=s.replace(a,b)
  open(D+f,'w').write(s)
P('app.js',[
("try{const o=JSON.parse(localStorage.getItem('artcars-perf')||'{}');for(const[k,,v]of PF)if(v[o[k]])Q[k]=o[k]}catch(e){}","let mine={};try{const o=JSON.parse(localStorage.getItem('artcars-mine')||'{}');for(const[k,,v]of PF)if(v[o[k]])mine[k]=Q[k]=o[k]}catch(e){}"),
("Q[k]=(Q[k]+1)%v.length;","mine[k]=Q[k]=(Q[k]+1)%v.length;"),
("localStorage.setItem('artcars-perf',JSON.stringify(Q))","localStorage.setItem('artcars-mine',JSON.stringify(mine))"),
("async function glb(u,k){const t=atob(JSON.parse(new TextDecoder().decode(await bin(u,k))).glb),o=new Uint8Array(t.length);for(let i=0;i<o.length;i++)o[i]=t.charCodeAt(i);return o.buffer}",
 "async function glb(u,k){return(await unpack(new Uint8Array(await bin(u,k)),'glb'))[1].buffer}"),
("{const g={},v=new V3();r.body.traverse(o=>{if(!o.isMesh)return;const a=o.geometry.attributes.position;for(let i=0;i<a.count;i++){v.fromBufferAttribute(a,i).applyMatrix4(o.matrixWorld);if(v.y>1.1)continue;const k=Math.round(v.x*4)+'|'+Math.round(v.z*1.5);if(!g[k]||v.y<g[k].y)g[k]=v.clone()}});r.low=Object.values(g)}",""),
("const r=makeRig(g,c);rigs[i]=r;park(i);if(carEnv)for(const m of r.mats){m.envMap=carEnv.texture;m.envMapIntensity=scene.environmentIntensity}setCarLights();if(R.compileAsync){r.root.position.y=-60;await R.compileAsync(r.root,cam,scene).catch(()=>{})}if(!calm&&state.mode=='row'&&Math.abs(i-rowF)<2.2)",
 "const r=makeRig(g,c);if(carEnv)for(const m of r.mats){m.envMap=carEnv.texture;m.envMapIntensity=scene.environmentIntensity}r.root.visible=false;r.low=await lowest(r.body);await warm(R,scene,views,r,r.lasers.slice(0,1),state.sel==i||pend==i?3:1);rigs[i]=r;park(i);if(carEnv)for(const m of r.mats){m.envMap=carEnv.texture;m.envMapIntensity=scene.environmentIntensity*(1+.7*L.night)}setCarLights();if(!calm&&(state.mode=='row'&&Math.abs(i-rowF)<2.2||state.mode=='drive'&&pend!=i))"),
("i=>!rigs[i]&&!jobs[i]&&(!low||Math.abs(i-f)<2)).sort((a,b)=>Math.abs(a-f)-Math.abs(b-f));if(state.mode!='drive'&&o.length)await ensure(o[0]);await new Promise(r=>setTimeout(r,o.length?250:900))",
 "i=>!rigs[i]&&!jobs[i]&&(!low||Math.abs(i-f)<2)),d=state.mode=='drive'?i=>Math.hypot(SLOT[i].x-S.pos.x,SLOT[i].z-S.pos.z):i=>Math.abs(i-f);o.sort((a,b)=>d(a)-d(b));if(o.length)await ensure(o[0]);await new Promise(r=>setTimeout(r,o.length?250:900))"),
("rigs[first]=makeRig(g,CARS[first]);","rigs[first]=makeRig(g,CARS[first]);rigs[first].low=await lowest(rigs[first].body);"),
("inl.length>0||CARS.some((c,i)=>jobs[i]&&!rigs[i]));if(q){dpr=q;resize()}","inl.length>0);if(q){dpr=q;resize()}if(auto_.slow){auto_.slow=0;lighter()}"),
("function cull(){","""// a visitor's own choices stay. Everything else follows what the computer can carry
const setQ=(k,v)=>{if(mine[k]!=null||Q[k]==v)return;Q[k]=v;const p=PF.find(p=>p[0]==k),w=$('#pr [data-q='+k+'] b');if(w)w.textContent=p[2][v][0]};
// a night drive with every light and flame costs LOAD times the first quiet picture (measured). ROOM: milliseconds a frame may take
const LOAD=[1.6,1.35,1.2],ROOM=28;let lite=0;function lighter(n=lite+1){while(lite<n&&lite<2){if(!lite){setQ('cars',0);setQ('fireq',0)}else setQ('refl',0);lite++}applyQ()}
// before the first picture: time a few hidden frames, then start with a resolution and settings that leave room for the other cars and for driving. AutoRes takes it from there
function gauge(){if(qv('res')){applyQ();return}const gl=R.getContext(),px=new Uint8Array(4),max=dpr,T=[],t0=performance.now();for(let i=0;i<14&&(T.length<3||performance.now()-t0<400);i++){const t=performance.now();R.info.reset();tick(0);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);if(i>3||i>1&&t-t0>200)T.push(performance.now()-t)}
 const ms=T.sort((x,y)=>x-y)[T.length>>1],fit=()=>Math.sqrt(ROOM/(ms*LOAD[lite]));while(lite<2&&fit()<[.8,.65][lite])lighter();if(fit()>1.4){setQ('cars',2);applyQ()}dpr=max*clamp(fit(),.55,1);resize();window.__app.gauge={ms,fit:fit(),lite,dpr}}
function cull(){"""),
("if(R.compileAsync)await R.compileAsync(scene,cam);document.body","if(R.compileAsync){const v=views();await prebuild(R,scene,v[0],scene);await prebuild(R,scene,v[1],rig.root);for(const[m,t]of[[kd.sim,kd.a],[kd.w,kd.out]]){kd.quad.material=m;await prebuild(R,kd.sc,[kd.cam,t],kd.quad)}}gauge();pace.ms=3;document.body"),
])
s=open(D+'app.js').read();i=s.index("import {RenderPass}");s=s[:i]+"import {pace,unpack,lowest,warm,prebuild} from './load.js';\n"+s[i:]
a="const TL=new THREE.TextureLoader()";assert s.count(a)==1;s=s.replace(a,"// the two cameras that look at cars: the main one, and the one for reflections on the ground, which leaves the lights out\nconst views=()=>{mir.cam.layers.mask=2;return[[cam,comp.readBuffer],[mir.cam,mir.rt]]};"+a);open(D+'app.js','w').write(s)
P('flame.js',[
("async load(url){const j=await(await fetch(url)).json(),b=atob(j.z),u=new Uint8Array(b.length);for(let i=0;i<u.length;i++)u[i]=b.charCodeAt(i);","async load(url){const rest=async()=>{const w=bite();if(w)await w},[j,u]=await unpack(new Uint8Array(await(await fetch(url)).arrayBuffer()),'z');"),
("i+=X}if(f%16==15)await new Promise(r=>setTimeout(r))}","i+=X}if(z%16==15)await rest()}}"),
("for(let z=0;z<Y;z++)for(let y=0;y<X;y++){const o=","for(let z=0;z<Y;z++){for(let y=0;y<X;y++){const o="),
("t.unpackAlignment=1;t.needsUpdate=true;this.m.uniforms.uV.value=t;","t.unpackAlignment=1;await sendVolume(this.R,t);"),
("for(let f=0;f<NS;f++)for(let z=0;z<Y;z++)for(let y=0;y<X;y++)for(let x=0;x<X;x++,i++)if(d[i]>8)oc[((f*oz+Math.floor(z/Y*oz))*ox+Math.floor(y/B))*ox+Math.floor(x/B)]=1;",
 "for(let f=0;f<NS;f++)for(let z=0;z<Y;z++){for(let y=0;y<X;y++)for(let x=0;x<X;x++,i++)if(d[i]>8)oc[((f*oz+Math.floor(z/Y*oz))*ox+Math.floor(y/B))*ox+Math.floor(x/B)]=1;if(z%16==15)await rest()}"),
("om[(z*oh+Math.floor(f/COLS)*ox+y)*ow+(f%COLS)*ox+x]=v*255}}","om[(z*oh+Math.floor(f/COLS)*ox+y)*ow+(f%COLS)*ox+x]=v*255}await rest()}"),
("O.needsUpdate=true;this.m.uniforms.uO.value=O;","O.needsUpdate=true;this.R.initTexture(O);await next();"),
("for(let q=0;q<c.length;q++)c[q]=255*Math.sqrt(Math.min(1,s[q]/(23*X)));","for(let q=0;q<c.length;q++){c[q]=255*Math.sqrt(Math.min(1,s[q]/(23*X)));if(!(q&65535))await rest()}"),
("this.top=j.top;","this.m.uniforms.uV.value=t;this.m.uniforms.uO.value=O;this.m.defines.VX=(.6/X).toFixed(5);this.m.needsUpdate=true;this.top=j.top;"),
("this.m.defines.VX=(.6/X).toFixed(5);this.m.needsUpdate=true;const d=","const d="),
("constructor(R,low,noise){","constructor(R,low,noise){this.R=R;"),
])
s=open(D+'flame.js').read();i=s.index("import ");s=s[:i]+"import {unpack,bite,next,sendVolume} from './load.js';\n"+s[i:];open(D+'flame.js','w').write(s)

P('perf.js',[('if(m>20.5)','if(m>35.5)'),('(m>30?.82:.9)','(m>50?.82:.9)'),('if(m<17.6&&','if(m<23&&'),('if(m>f.m*.88&&','if(m>f.m*.88&&'),("// Picks the resolution. Drops it when frames run long,","// Picks the resolution. Aims for 30 frames a second or better: drops it when frames run longer than that,"),("this.hold=now+60000;return Math.min(max,f.dpr)","this.hold=now+20000;this.slow=1;return Math.min(max,f.dpr)"),
("if(dpr<=.7)return 0;","if(dpr<=.7){if(++this.low>2){this.low=0;this.slow=1}return 0}"),
("this.hold=0;this.from=null}","this.hold=0;this.from=null;this.low=0;this.slow=0}")])
