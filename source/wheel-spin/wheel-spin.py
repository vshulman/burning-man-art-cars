# wheel-spin.py <site folder>: steering wheels turn around their own middle. Changes only app.js
import sys,os
f=os.path.join(sys.argv[1],'app.js');s=open(f,encoding='utf8',newline='').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
sub("r.steer.userData.q=r.steer.quaternion.clone();","r.steer.userData.q=r.steer.quaternion.clone();r.steer.userData.a=spinAxis(r.steer);")
sub("function makeRig(","""// the line a steering wheel spins around: square to its rim, pointing at the driver. Most wheels are modelled leaning, so it is read from the shape. Works on the rim's points: the direction they spread least in
function spinAxis(o){const P=[],n=new V3(0,1,0),up=new V3(-1,1,0),inv=o.matrixWorld.clone().invert(),m=new THREE.Matrix4();let R=0;o.traverse(c=>{const g=c.isMesh&&c.geometry.attributes.position;if(!g)return;m.multiplyMatrices(inv,c.matrixWorld);const ix=c.geometry.index;for(const i of new Set(ix?ix.array:Array(g.count).keys())){const v=new V3().fromBufferAttribute(g,i).applyMatrix4(m);P.push(v);R=Math.max(R,v.length())}});
 const Q=P.filter(v=>v.length()>R*.75);if(Q.length<9)return n;const c=Q.reduce((s,v)=>s.add(v),new V3()).divideScalar(Q.length);let t=0;for(const v of Q)t+=v.sub(c).lengthSq()/2;
 n.set(-.6,.7,.1);for(let k=0;k<12;k++){const a=n.clone().multiplyScalar(t);for(const v of Q)a.addScaledVector(v,-v.dot(n));n.copy(a.normalize())}
 return n.dot(up.transformDirection(inv))<0?n.negate():n}
function makeRig(""")
sub("setFromAxisAngle(yAx,S.st*5)","setFromAxisAngle(rig.steer.userData.a,S.st*5)")
open(f,'w',encoding='utf8',newline='').write(s);print('ok')
