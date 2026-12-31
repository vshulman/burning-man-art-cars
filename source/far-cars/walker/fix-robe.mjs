// node fix-robe.mjs <site folder> [undo] : rebuilds the far shape (third level of detail) of the person in a robe in models/people.json.
// The stored one had lost the robe, body and head (only boots, belt and a scrap of scarf were left). The new one is made from the
// middle level with meshoptimizer and written into the same place in the file, so nothing else moves. Keeps models/people.json.before.
import fs from 'fs';import {execFileSync} from 'child_process';import zlib from 'zlib';import {MeshoptSimplifier as MS} from 'meshoptimizer';await MS.ready;
const[,,SITE,UNDO]=process.argv,F=SITE+'/models/people.json',BK=F+'.before';
if(UNDO=='undo'){fs.copyFileSync(BK,F);fs.unlinkSync(BK);console.log('put back');process.exit(0)}
if(fs.existsSync(BK)){console.log('already done (people.json.before exists)');process.exit(1)}
const b=Buffer.from(zlib.gunzipSync(Buffer.from(JSON.parse(fs.readFileSync(F,'utf8')).glb,'base64'))),n=b.readUInt32LE(0),H=JSON.parse(b.subarray(4,4+n).toString()),D=4+n;
const p=H.people.find(p=>p.id=='robe'),L1=p.lod[1],L2=p.lod[2],old={n:L2.n,t:L2.t};if(old.n!=974||old.t!=1176){console.log('not the file this was made for',old);process.exit(1)}
const A=(C,o,k)=>new C(b.buffer.slice(b.byteOffset+D+o,b.byteOffset+D+o+k*C.BYTES_PER_ELEMENT));
const N=L1.n,pos=A(Int16Array,L1.pos,N*3),nor=A(Int8Array,L1.nor,N*4),uv=A(Uint16Array,L1.uv,N*2),ix=A(Uint8Array,L1.ix,N*4),w=A(Uint8Array,L1.w,N*4),ext=A(Uint16Array,L1.ext,N*2),tri=A(Uint16Array,L1.tri,L1.t*3);
// the far level has no light strips: leave out their triangles, as the other nine people do
const t0=[];for(let i=0;i<tri.length;i+=3)if(!((ext[tri[i]*2+1]|ext[tri[i+1]*2+1]|ext[tri[i+2]*2+1])&2))t0.push(tri[i],tri[i+1],tri[i+2]);
const P=new Float32Array(N*3);for(let i=0;i<N*3;i++)P[i]=pos[i]/8000;const AT=new Float32Array(N*2);for(let i=0;i<N*2;i++)AT[i]=uv[i]/65535;
const TARGET=+(process.env.TRIS||950);let best=null;for(const er of[.02,.04,.08,.15,.3,1]){const[ind,e]=MS.simplifyWithAttributes(new Uint32Array(t0),P,3,AT,2,[.5,.5],null,TARGET*3,er,[]);best=[ind,e];if(ind.length<=TARGET*3*1.02)break}
let[ind,err]=best;const map=new Map(),keep=[];const t2=new Uint16Array(ind.length);for(let i=0;i<ind.length;i++){let v=map.get(ind[i]);if(v==null){v=keep.length;map.set(ind[i],v);keep.push(ind[i])}t2[i]=v}
const n2=keep.length,T=ind.length/3;if(n2>old.n||T>old.t){console.log('does not fit',n2,T);process.exit(1)}
const put=(C,o,src,k)=>{const a=new C(old.n*k);for(let i=0;i<n2;i++)for(let c=0;c<k;c++)a[i*k+c]=src[keep[i]*k+c];Buffer.from(a.buffer).copy(b,D+o)};
put(Int16Array,L2.pos,pos,3);put(Int8Array,L2.nor,nor,4);put(Uint16Array,L2.uv,uv,2);put(Uint8Array,L2.ix,ix,4);put(Uint8Array,L2.w,w,4);put(Uint16Array,L2.ext,ext,2);
{const a=new Uint16Array(old.t*3);a.set(t2);Buffer.from(a.buffer).copy(b,D+L2.tri)}
// the far level blends two joints only: put the two strongest first
{const o=D+L2.ix,q=D+L2.w;for(let i=0;i<n2;i++){const s=[0,1,2,3].map(c=>[b[q+i*4+c],b[o+i*4+c]]).sort((x,y)=>y[0]-x[0]);s.forEach((x,c)=>{b[q+i*4+c]=x[0];b[o+i*4+c]=x[1]})}}
L2.n=n2;L2.t=T;let hs=JSON.stringify(H);hs+=' '.repeat((4-Buffer.byteLength(hs)%4)%4);const h=Buffer.from(hs),out=Buffer.concat([Buffer.alloc(4),h,b.subarray(D)]);out.writeUInt32LE(h.length,0);
fs.copyFileSync(F,BK);// packed with Python's gzip like the original (Node's own gives a file 4% larger)
let gz;try{gz=execFileSync('python3',['-c','import sys,gzip;sys.stdout.buffer.write(gzip.compress(sys.stdin.buffer.read(),9))'],{input:out,maxBuffer:1<<28})}catch(e){gz=zlib.gzipSync(out,{level:9})}const js=JSON.stringify({glb:gz.toString('base64')});fs.writeFileSync(F,js);
console.log(`robe far shape: ${old.t} broken triangles -> ${T} triangles, ${n2} points, error ${err.toFixed(4)}; file ${fs.statSync(BK).size} -> ${js.length} bytes`);
