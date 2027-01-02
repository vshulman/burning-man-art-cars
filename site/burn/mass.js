// Thousands more people for the pictures from high above: the page's own people, standing still, each with a few hundred triangles, and the little lights some of them wear.
// Only shown while the camera is high up, so near nobody ever sees how plain they are
import * as THREE from 'three';
export class Mass{
 constructor(B,n,haze){const s=B.P,R=B.D.ring;let sd=4242;const rnd=()=>{sd=sd+0x6D2B79F5|0;let t=Math.imul(sd^sd>>>15,1|sd);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
  const F=B.A.life.folk,np=F.H.people.length,M=new THREE.Matrix4(),q=new THREE.Quaternion(),y=new THREE.Vector3(0,1,0),c=new THREE.Color(),L=[],K=[],all=[],kinds=[];
  // each of the page's people, frozen in two or three poses, with every corner that lies within a few centimetres of another merged into it
  for(let pi=0;pi<np;pi++)for(let j=0;j<3;j++){const c=B.idle[(pi+j)%B.idle.length];kinds.push([pi,j<2?pi*F.fr+c.at+((pi*31+j*47)%c.n):F.base+6+(pi*3+pi%2)*2])}
  const per=kinds.map(()=>[]);let i=0;
  // little groups, close together in front and looser towards the back
  while(i<n){const k=2+Math.floor(rnd()*6),w=rnd()*6.2832,d=R.r0+.5+Math.pow(rnd(),1.7)*(R.dr+4);for(let j=0;j<k&&i<n;j++,i++){const a=w+(j-k/2)*(.62+.25*rnd())/d,r=d+(rnd()-.5)*1.5,h=.93+.14*rnd(),x=s.x+Math.cos(a)*r,z=s.z+Math.sin(a)*r,u=rnd(),f=[.7+.65*rnd(),.7+.65*rnd(),.7+.65*rnd()];per[Math.floor(rnd()*np)*3+(u<.44?0:u<.88?1:2)].push([x,z,Math.atan2(Math.sin(a),-Math.cos(a))+(rnd()-.5)*.5,h,f]);
    if(rnd()<.24){L.push(x,h*(rnd()<.5?1.72:1.15),z);c.setHSL([.5,.58,.83,.92,.33,.12,0][Math.floor(rnd()*7)],.95,.55).multiplyScalar(1.1+1.3*rnd());K.push(c.r,c.g,c.b)}}}
  this.G=new THREE.Group();this.ms=[];const mat={};
  kinds.forEach(([pi,row],k)=>{const l=per[k];if(!l.length)return;const e=()=>{};e.key='burnmass';const m=new THREE.InstancedMesh(frozen(F,pi,row),mat[pi]||(mat[pi]=haze(new THREE.MeshStandardMaterial({map:F.mesh[pi][2].material.map,roughness:.9,side:THREE.DoubleSide}),e)),l.length);l.forEach((a,i)=>{q.setFromAxisAngle(y,a[2]);M.compose(new THREE.Vector3(a[0],0,a[1]),q,new THREE.Vector3(a[3],a[3],a[3]));m.setMatrixAt(i,M);m.setColorAt(i,c.setRGB(...a[4]))});m.castShadow=true;m.receiveShadow=false;m.frustumCulled=false;m.userData.now=1;this.ms.push(m);this.G.add(m)});
  const pg=new THREE.BufferGeometry();pg.setAttribute('position',new THREE.Float32BufferAttribute(L,3));pg.setAttribute('color',new THREE.Float32BufferAttribute(K,3));this.pts=new THREE.Points(pg,new THREE.PointsMaterial({size:.34,vertexColors:true,transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,toneMapped:false}));this.pts.frustumCulled=false;this.pts.userData.now=1;
  this.G.add(this.pts);this.G.visible=false}
 dispose(){for(const o of[...this.ms,this.pts]){o.geometry.dispose();o.material.dispose()}for(const m of this.ms)m.dispose()}
}
function frozen(F,pi,row){const g=F.mesh[pi][2].geometry,P=g.attributes.position,I=g.attributes.aI,W=g.attributes.aW,U=g.attributes.uv,X=g.index,lv=row>=F.base,r=lv?row-F.base:row,M=lv?F.lm:F.mat,e0=(lv?r*60:Math.floor(r/F.tw)*1020+(r%F.tw)*60)*4,id=new Map(),to=[],p=[],uv=[],ct=[];
 for(let i=0;i<P.count;i++){const x=P.getX(i),y=P.getY(i),z=P.getZ(i);let a=0,b=0,c=0,s=0;for(let k=0;k<2;k++){const w=W.getComponent(i,k),o=e0+I.getComponent(i,k)*12;s+=w;a+=w*(M[o]*x+M[o+1]*y+M[o+2]*z+M[o+3]);b+=w*(M[o+4]*x+M[o+5]*y+M[o+6]*z+M[o+7]);c+=w*(M[o+8]*x+M[o+9]*y+M[o+10]*z+M[o+11])}s=s||1;a/=s;b/=s;c/=s;const f=b>1.35?.065:.085,k=[a,b,c].map(v=>Math.round(v/f)).join();let n=id.get(k);if(n===undefined){n=ct.length;id.set(k,n);p.push(0,0,0);uv.push(U.getX(i),U.getY(i));ct.push(0)}to[i]=n;p[n*3]+=a;p[n*3+1]+=b;p[n*3+2]+=c;ct[n]++}
 for(let i=0;i<ct.length;i++)for(let k=0;k<3;k++)p[i*3+k]/=ct[i];const ix=[];for(let i=0;i<X.count;i+=3){const a=to[X.getX(i)],b=to[X.getX(i+1)],c=to[X.getX(i+2)];if(a!=b&&b!=c&&a!=c)ix.push(a,b,c)}
 const o=new THREE.BufferGeometry();o.setAttribute('position',new THREE.Float32BufferAttribute(p,3));o.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2));o.setIndex(ix);o.computeVertexNormals();return o}
