// People who sit on art: the bodies and bench poses of people.js and lying.js, no download, no new draw call.
// A piece has sit:[[x,y,z,heading,pose],...] in its own metres (y up, heading in degrees, 0 looks along +x). Made up, nobody from a photo
import {PIECES} from './art.js';
import {Vector4} from 'three';
const WHO=['coat','vest','afro','hat','suit','furhat'],q=new Vector4();let L=null,T=0;
export function sitters(F,e,dt){T+=dt;L=L||PIECES.filter(p=>p.sit);
 for(const P of L){if(!P.wx)continue;const d=Math.hypot(P.x-e.cam.x,P.z-e.cam.z);if(d>(F.o.low?75:130)+P.rad||e.cars.length>1e3)continue;
  if(!P.so){const ids=WHO.map(w=>F.H.people.findIndex(p=>p.id==w)).filter(i=>i>=0);P.so=P.sit.map((s,i)=>{const[x,z]=P.wx(s[0],s[2]),u=i*.618%1,v=i*.377%1;return{pi:ids[(i*5+(i>5?1:0))%ids.length],x,y:s[1]*(P.s||1),z,h:P.r+s[3]*Math.PI/180+(u-.5)*.5,k:s[4],lean:0,s:.95+v*.1,seed:.1+u*.8,lit:0,g:[1,.72,.42],g2:[1,.72,.42],m1:0,m2:0,tint:[.55+u*.8,.5+v*.75,.5+(u*3%1)*.8],glow:.5,i}})}
  P.so.forEach((o,i)=>{if(F.o.low&&i%2)return;const R=Math.hypot(o.x-e.cam.x,o.y-e.cam.y,o.z-e.cam.z);if(R>6){q.set(o.x,o.y+.5,o.z,1).applyMatrix4(e.cp);if(q.w<0||Math.abs(q.x)>q.w*1.1+2)return}
   const b=o.pi*F.fr+F.lie.at+o.k*2,w=.5+.5*Math.sin(T*(.5+i*.07)+i*2.1);o.r0=b;o.r1=b+1;o.w=.02+.96*w*w*(3-2*w);o.fade=Math.max(0,Math.min(1,((F.o.low?75:130)+P.rad-d)/12));F.add(o,R)})}}
