// node pack.mjs <old man-classic.json> <folder with neon.json> <new man-classic.json>
// Puts the new tubes in place of the old ones, adds the battens, and works out how much yellow, blue and red light falls on every corner of the boards
import {NodeIO} from '@gltf-transform/core';import {ALL_EXTENSIONS,EXTMeshoptCompression} from '@gltf-transform/extensions';import {reorder,quantize,prune} from '@gltf-transform/functions';import {MeshoptEncoder,MeshoptDecoder} from 'meshoptimizer';import fs from 'fs';import zlib from 'zlib';
await MeshoptEncoder.ready;await MeshoptDecoder.ready;const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.encoder':MeshoptEncoder,'meshopt.decoder':MeshoptDecoder});
const [,,A,D,O]=process.argv;let b=Buffer.from(JSON.parse(fs.readFileSync(A)).glb,'base64');if(b[0]==0x1f)b=zlib.gunzipSync(b);
const d=await io.readBinary(new Uint8Array(b)),J=JSON.parse(fs.readFileSync(D+'/neon.json')),root=d.getRoot(),buf=root.listBuffers()[0]||d.createBuffer();
const node=n=>root.listNodes().find(x=>x.getName()==n),acc=(t,a,n=false)=>d.createAccessor().setType(t).setArray(a).setNormalized(n).setBuffer(buf);
const flat=(n,p,s)=>{const a=p.getAttribute(s),o=[],e=[],t=n.getTranslation(),k=n.getScale();for(let i=0;i<a.getCount();i++){a.getElement(i,e);if(s=='POSITION')for(let q=0;q<3;q++)e[q]=e[q]*k[q]+t[q];o.push(...e)}return o};
// tubes
{const n=node('man_neon'),p=n.getMesh().listPrimitives()[0];n.setTranslation([0,0,0]).setScale([1,1,1]);for(const s of p.listSemantics())p.setAttribute(s,null);
 p.setAttribute('POSITION',acc('VEC3',new Float32Array(J.pos))).setAttribute('NORMAL',acc('VEC3',new Float32Array(J.nor))).setAttribute('COLOR_0',acc('VEC4',new Uint8Array(J.col),true)).setIndices(acc('SCALAR',new Uint16Array(J.idx)))}
// boards
{const n=node('man_wood'),p=n.getMesh().listPrimitives()[0];const pos=flat(n,p,'POSITION').concat(J.wp),nor=flat(n,p,'NORMAL').concat(J.wn),uv=flat(n,p,'TEXCOORD_0').concat(J.wu),col=flat(n,p,'COLOR_0').map(v=>Math.round(v*255)),n0=p.getAttribute('POSITION').getCount(),ix=[...p.getIndices().getArray()].concat(J.wi.map(i=>i+n0)),N=pos.length/3;
 while(col.length<N*4)col.push(215,215,215,255);
 const g=new Float32Array(N*3);let m=0;for(let i=0;i<N;i++){const x=pos[i*3],y=pos[i*3+1],z=pos[i*3+2];if(y<5)continue;for(const s of J.S){const a=s[0]-x,b_=s[1]-y,c=s[2]-z,r2=a*a+b_*b_+c*c;if(r2>9)continue;const r=Math.sqrt(r2),l=(a*nor[i*3]+b_*nor[i*3+1]+c*nor[i*3+2])/r;/* light also creeps round the edge of a thin board */g[i*3+s[3]]+=s[4]*Math.max(0,l*.8+.2)/(r2+.012)}for(let q=0;q<3;q++)m=Math.max(m,g[i*3+q])}
 const u=new Uint8Array(N*3);let over=0;const TOP=26;for(let i=0;i<N*3;i++){const v=Math.sqrt(Math.min(1,g[i]/TOP));if(g[i]>TOP)over++;u[i]=Math.round(v*255)}console.log('brightest',m.toFixed(1),'clipped',over);
 const pad=new Uint8Array(N*4);for(let i=0;i<N;i++)pad.set(u.subarray(i*3,i*3+3),i*4);
 n.setTranslation([0,0,0]).setScale([1,1,1]);p.setAttribute('POSITION',acc('VEC3',new Float32Array(pos))).setAttribute('NORMAL',acc('VEC3',new Float32Array(nor))).setAttribute('TEXCOORD_0',acc('VEC2',new Float32Array(uv))).setAttribute('COLOR_0',acc('VEC4',new Uint8Array(col),true)).setAttribute('_LAMP',acc('VEC4',pad,true)).setIndices(acc('SCALAR',N>65535?new Uint32Array(ix):new Uint16Array(ix)))}
await d.transform(prune({keepAttributes:true}),quantize({quantizePosition:16,quantizeNormal:8,quantizeTexcoord:14,pattern:/^(POSITION|NORMAL|TEXCOORD_0)$/}),reorder({encoder:MeshoptEncoder,target:'size'}));
d.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({method:EXTMeshoptCompression.EncoderMethod.FILTER});
const o=zlib.gzipSync(Buffer.from(await io.writeBinary(d)),{level:9});fs.writeFileSync(O,JSON.stringify({glb:o.toString('base64')}));console.log('packed size for PACK in app.js:',o.length);
