// Gets things ready in small bites between frames, so that cars can keep arriving while someone drives.
import * as THREE from 'three';
export const pace={ms:40};let t0=0,q=[];
// wait for the next frame. A hidden tab has no frames, so a timer stands in
export const next=()=>new Promise(r=>{q.push(r);if(q.length>1)return;let d=0,h;const go=()=>{if(d)return;d=1;clearTimeout(h);t0=performance.now();const a=q;q=[];for(const f of a)f()};h=setTimeout(go,250);requestAnimationFrame(go)});
// call inside a long loop: goes on until this frame's share is used up, then waits for the next one
export const bite=()=>performance.now()-t0<(document.hidden?150:pace.ms)?0:next();
const B=new Uint8Array(256);[...'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/'].forEach((c,i)=>B[c.charCodeAt(0)]=i);
const TD=new TextDecoder();
// u: the bytes of a .json file with one very long base64 text under `key`. Returns the other fields and that text as bytes, without ever making it a string
export async function unpack(u,key){const k=[...'"'+key+'"'].map(c=>c.charCodeAt(0));let a=-1;for(let i=u.indexOf(34);i>=0&&a<0;i=u.indexOf(34,i+1))if(k.every((c,j)=>u[i+j]==c))a=u.indexOf(34,i+k.length)+1;if(a<1)throw Error('no '+key);
 const z=u.indexOf(34,a);let n=z-a;while(n&&u[a+n-1]==61)n--;const o=new Uint8Array(n*3>>2);let p=0;const m=a+(n&~3);
 for(let i=a;i<m;){const e=Math.min(m,i+131072);for(;i<e;i+=4){const v=B[u[i]]<<18|B[u[i+1]]<<12|B[u[i+2]]<<6|B[u[i+3]];o[p]=v>>16;o[p+1]=v>>8;o[p+2]=v;p+=3}const w=bite();if(w)await w}
 if(n&3){const v=B[u[m]]<<18|B[u[m+1]]<<12|((n&3)==3?B[u[m+2]]<<6:0);o[p++]=v>>16;if((n&3)==3)o[p]=v>>8}
 return[JSON.parse(TD.decode(u.subarray(0,a))+TD.decode(u.subarray(z))),o]}
// The one place that fetches a model. index.html says which form this site has: <meta name="models" content="bin"> for gzipped .glb files,
// or "json" for the same bytes as base64 text, which is the only form that loads for people on a shared claude.ai link
const FORM=document.querySelector('meta[name=models]')?.content||'json';export const modelUrl=u=>u.replace(/json$/,FORM);
const gunzip=async u=>u[0]==31&&u[1]==139?new Uint8Array(await new Response(new Blob([u]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()):u;
// a download that gets cut off is tried three more times, each after a longer wait. n: 0 for the first try
const WAIT=[500,1500,4000];export async function again(job){for(let n=0;;n++)try{return await job(n)}catch(e){if(e.final||n>=WAIT.length)throw e;console.warn('trying again: '+(e.message||e));await new Promise(r=>setTimeout(r,WAIT[n]))}}
// the bytes behind an address. Nothing arriving for 20 seconds counts as cut off. A second try goes past the browser's cache, which may have kept a bad answer
export const grab=(u,seen=()=>{})=>again(async t=>{const ac=new AbortController();let h;const live=()=>{clearTimeout(h);h=setTimeout(()=>ac.abort(Error(u+' stalled')),20000)};live();
 try{const r=await fetch(u,t?{signal:ac.signal,cache:'reload'}:{signal:ac.signal});if(!r.ok){const e=Error(u+' '+r.status);e.final=r.status<500&&![404,408,425,429].includes(r.status);throw e}
  const rd=r.body.getReader(),ch=[];let n=0;for(;;){const{done,value}=await rd.read();if(done)break;live();ch.push(value);n+=value.length;seen(n)}const o=new Uint8Array(n);let i=0;for(const c of ch){o.set(c,i);i+=c.length}return o}finally{clearTimeout(h)}});
export async function model(u,seen){u=modelUrl(u);let o=await grab(u,seen);if(u.endsWith('json'))o=(await unpack(o,'glb'))[1];return(await gunzip(o)).buffer}
// Pictures that several cars use are files of their own, fetched and sent to the graphics card once. PICS: which ones each car needs
export const PICS={'axolotl':['alu_n','alu_c','alu_orm','leather_n','matte_n','matte_c','matte_orm','mosaic_c','paint_n','paint_c','paint_orm','steel_n','steel_c','steel_orm'],'baaahs':['alu_n','alu_c','alu_orm','matte_n','matte_c','matte_orm','steel_n','steel_c','steel_orm','wood_n','wood_c','paint_n','paint_c','paint_orm'],'dont-panic':['alu_n','alu_c','alu_orm','canvas_n','crinkle_n','steel_n','dpnet_c','dpside_c','leather_n','matte_n','matte_c','matte_orm','steel_c','steel_orm','wood_n','wood_c','paint_n','paint_c','paint_orm'],'el-pulpo-magnifico':['alumag_n','alumag_c','alumag_orm','aluham_n','aluham_c','aluham_orm','matte_n','matte_c','matte_orm'],'el-pulpo-mecanico':['alu_n','alu_c','alu_orm','paint_n','paint_c','paint_orm','rust_n','rust_c','rust_orm','steel_n','steel_c','steel_orm','leather_n','wood_n','wood_c'],'ghost':['alu_n','alu_c','alu_orm','leather_n','matte_n','matte_c','matte_orm','steel_n','steel_c','steel_orm','wood_n','wood_c','paint_n','paint_c','paint_orm'],'golden-mean':['steel_n','steel_c','steel_orm','copper_n','copper_c','copper_orm','leather_n','perf_c'],'la-contessa':['canvas_n','paint_n','paint_c','paint_orm','sail_c','steel_n','steel_c','steel_orm','wood_n','wood_c'],'lucy-escargo':['alu_n','alu_c','alu_orm','leather_n','crinkle_n','matte_n','matte_c','matte_orm','paint_n','paint_c','paint_orm','steel_n','steel_c','steel_orm'],'mayan-warrior-galaxyer':['canvas_n','alu_n','matte_n','matte_c','matte_orm','steel_n','steel_c','steel_orm','paint_n','paint_c','paint_orm'],'mayan-warrior':['canvas_n','disc_c','face_n','face_c','mandala_c','matte_n','matte_c','matte_orm','paint_n','paint_c','paint_orm','steel_n','steel_c','steel_orm','wood_n','wood_c'],'mister-fusion':['alu_n','alu_c','alu_orm','leather_n','matte_n','matte_c','matte_orm','steel_n','steel_c','steel_orm','paint_n','paint_c','paint_orm'],'neverwas-haul':['alu_n','alu_c','alu_orm','canvas_n','leather_n','matte_n','matte_c','matte_orm','paint_n','paint_c','paint_orm','rust_n','rust_c','rust_orm','steel_n','steel_c','steel_orm','wood_n','wood_c'],'retroman':['alu_n','alu_c','alu_orm','canvas_n','leather_n','matte_n','matte_c','matte_orm','steel_n','steel_c','steel_orm','paint_n','paint_c','paint_orm'],'robot-heart':['alu_n','alu_c','alu_orm','canvas_n','graf_c','graf_rear','graf_side','leather_n','matte_n','matte_c','matte_orm','paint_n','paint_c','paint_orm','rust_n','rust_c','rust_orm','steel_n','steel_c','steel_orm','wood_n','wood_c'],'sepia-lux':['alu_n','alu_c','alu_orm','canvas_n','leather_n','matte_n','matte_c','matte_orm','steel_n','steel_c','steel_orm','paint_n','paint_c','paint_orm'],'valyrian-steel':['leather_n','hose_n','steel_n']};
const PC={};let picMax=0;export const picSize=n=>picMax=n;
export const pic=n=>PC[n]||(PC[n]=(async()=>{const r=await fetch('tex/cars/'+n+'.webp');if(!r.ok)throw Error(n+' '+r.status);const b=await r.blob(),o={premultiplyAlpha:'none',colorSpaceConversion:'none'};let m=await createImageBitmap(b,o);if(picMax&&m.width>picMax){const s=await createImageBitmap(m,{...o,resizeWidth:picMax,resizeHeight:Math.max(1,Math.round(picMax*m.height/m.width)),resizeQuality:'high'}).catch(()=>null);if(s){m.close();m=s}}
 const t=new THREE.Texture(m);t.name=n;t.flipY=false;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.userData.shared=1;t.needsUpdate=true;return t})().catch(e=>{delete PC[n];throw e}));
export const picPlugin=p=>({name:'shared_pictures',loadTexture(i){const u=p.json.images[p.json.textures[i].source]?.uri;return u?pic(u.replace('.webp','')):null}});
// phones: pictures at half the size take a quarter of the memory
export async function shrink(g,max){const T=new Set();g.scene.traverse(o=>{if(o.isMesh)for(const v of Object.values(o.material))if(v&&v.isTexture&&v.image&&v.image.width>max)T.add(v)});const M=new Map();
 for(const t of T){const m=t.image;if(!M.has(m)){const w=max,h=Math.max(1,Math.round(max*m.height/m.width));M.set(m,await createImageBitmap(m,{resizeWidth:w,resizeHeight:h,resizeQuality:'high',premultiplyAlpha:'none',colorSpaceConversion:'none'}).catch(()=>m))}t.source=new THREE.Source(M.get(m))}
 for(const[a,b]of M)if(a!==b&&a.close)a.close();return g}
// gives back everything a car holds on the graphics card
export function unload(r){r.root.removeFromParent();for(const l of[...r.lasers,...(r.shp||[])])l.removeFromParent();const G=new Set(),X=new Set(),M=new Set();for(const o of[r.root,...r.lasers,...(r.shp||[])])o.traverse(o=>{if(!o.isMesh)return;if(o!==r.root&&!r.lasers.includes(o)&&!(r.shp||[]).includes(o))G.add(o.geometry);for(const m of[].concat(o.material)){M.add(m);for(const k in m){const v=m[k];if(v&&v.isTexture&&k!='envMap'&&!v.userData.shared)X.add(v)}}});
 for(const g of G)g.dispose();for(const m of M)m.dispose();for(const t of X){t.dispose();t.image&&t.image.close&&t.image.close()}}
// lowest points of the car body, one per small patch: that is where it scrapes the ground
export async function lowest(body){const g={},v=new THREE.Vector3(),L=[];body.updateWorldMatrix(true,true);const inv=body.matrixWorld.clone().invert(),m4=new THREE.Matrix4();body.traverse(o=>o.isMesh&&o.geometry.attributes.position&&!o.material.isShaderMaterial&&L.push([o,m4.clone().multiplyMatrices(inv,o.matrixWorld)]));
 for(const[o,m]of L){const a=o.geometry.attributes.position;for(let i=0;i<a.count;i++){if(!(i&2047)){const w=bite();if(w)await w}v.fromBufferAttribute(a,i).applyMatrix4(m);if(v.y>1.1)continue;const k=Math.round(v.x*4)+'|'+Math.round(v.z*1.5);if(!g[k]||v.y<g[k].y)g[k]=v.clone()}}
 return Object.values(g)}
export function prebuild(R,scene,[cam,target],o){const old=R.getRenderTarget(),v=o.visible;R.setRenderTarget(target);o.visible=true;try{return R.compileAsync(o,cam,scene).catch(()=>{})}finally{o.visible=v;R.setRenderTarget(old)}}
// Puts a new car on the graphics card a little at a time, out of sight under the ground: textures, then shaders, then shapes.
// views: the cameras that will see it and what they draw into. Shaders built for anything else are the wrong ones and get built again on first sight.
export async function warm(R,scene,views,r,extra,n=1){const root=r.root,ms=[],tx=new Set(),one=new Map();root.visible=false;root.position.y=-60;
 root.traverse(o=>{if(!o.isMesh)return;ms.push([o,o.visible,o.frustumCulled]);if(!one.has(o.material))one.set(o.material,o);for(const v of Object.values(o.material))if(v&&v.isTexture&&!v.isRenderTargetTexture&&v.image)tx.add(v)});
 let i=0;for(const t of tx){R.initTexture(t);if(++i%n==0)await next()}
 for(const v of views()){const jobs=[];for(const o of[...one.values(),...extra]){jobs.push(prebuild(R,scene,v,o));const w=bite();if(w)await w}await Promise.all(jobs)}
 for(const[o]of ms){o.frustumCulled=false;o.visible=false}root.visible=true;
 // a wheel hub or the body can hold other meshes, so each one is shown together with its parents
 const met=new Set();for(i=0;i<ms.length;){for(let k=0;k<5*n&&i<ms.length;){let o=ms[i++][0];k+=met.has(o.material)?1:5;met.add(o.material);for(;o&&o!=root;o=o.parent)o.visible=true}await next()}
 await next();for(const[o,v,f]of ms){o.visible=v;o.frustumCulled=f}root.position.y=0}
// sends a big 3D texture over in layers instead of all at once
export async function sendVolume(R,t,layers=8){const im=t.image,gl=R.getContext(),{width:w,height:h,depth:d,data}=im;t.source.dataReady=false;t.needsUpdate=true;R.initTexture(t);const id=R.properties.get(t).__webglTexture;
 for(let z=0;z<d;z+=layers){const n=Math.min(layers,d-z);R.state.activeTexture(gl.TEXTURE0);R.state.bindTexture(gl.TEXTURE_3D,id);for(const[k,v]of[[gl.UNPACK_FLIP_Y_WEBGL,false],[gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false],[gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE],[gl.UNPACK_ALIGNMENT,1],[gl.UNPACK_ROW_LENGTH,0]])R.state.pixelStorei(k,v);gl.texSubImage3D(gl.TEXTURE_3D,0,0,0,z,w,h,n,gl.RED,gl.UNSIGNED_BYTE,data,z*w*h);R.state.unbindTexture();await next()}
 t.source.dataReady=true}
