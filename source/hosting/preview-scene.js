const V=A.THREE.Vector3,Y=new V(0,1,0);A.set(TIME);A.tick(.001);const f=A.cam.getWorldDirection(new V());f.y=0;f.normalize();const r=new V(-f.z,0,f.x),b=Math.atan2(-f.z,f.x),P=A.S.pos.clone();
const put=(g,p,h)=>{g.x=p.x;g.z=p.z;g.h=h;g.root.position.set(p.x,0,p.z);g.root.rotation.y=h;g.root.updateMatrixWorld(true);g.inv.value.copy(g.root.matrixWorld).invert()};
for(const k in A.rigs)if(k!=4&&k!=7)put(A.rigs[k],new V(9000,0,9000),0);
const O=P.clone().addScaledVector(r,-PX).addScaledVector(f,-PD);put(A.rigs[7],O,b-2.4);A.S.h=b+PH;
const c=O.clone().addScaledVector(f,-DIST).addScaledVector(r,SIDE),l=O.clone().addScaledVector(r,SIDE),o=c.clone().sub(P).applyAxisAngle(Y,-A.S.h);const look=A.cam.lookAt;A.cam.lookAt=function(){look.call(this,l.x,3.6,l.z)};A.freecam=[o.x,1.2,o.z,3.6,42];
for(let i=0;i<1065;i++){A.quick=1;A.tick(.05)}A.inp.fire=true;
// used: PX 18.9 PD 24 PH -2.0 DIST 13 SIDE 2.7, hash el-pulpo-mecanico, need [4,7], 50 ticks
