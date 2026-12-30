const V=A.THREE.Vector3,I=7;A.set(TIME);A.tick(.001);const f=A.cam.getWorldDirection(new V());f.y=0;f.normalize();const r=new V(-f.z,0,f.x);
for(const k in A.rigs)if(k!=I){const g=A.rigs[k];g.root.position.set(9000,0,9000);g.x=g.z=9000;g.root.updateMatrixWorld(true);g.inv.value.copy(g.root.matrixWorld).invert()}
A.S.h=Math.atan2(-f.z,f.x)+HP;const c=f.clone().multiplyScalar(-DIST).addScaledVector(r,SIDE).applyAxisAngle(new V(0,1,0),-A.S.h);A.freecam=[c.x,CY,c.z,LY,FOV];
// used: TIME 20.6 HP -2.4 DIST 13 SIDE .9 CY 1.2 LY 3.4 FOV 42, hash baaahs, action pressed 3 times (purple lights), 40 ticks
