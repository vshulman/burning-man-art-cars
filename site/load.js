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
