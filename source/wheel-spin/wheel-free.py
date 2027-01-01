# wheel-free.py <site folder>, after wheel-spin.py: Walter's and the rhino's steering wheels are part of the bodywork in the model, so they never turned. Changes app.js and cars.js
import sys,os
def edit(name,subs):
    f=os.path.join(sys.argv[1],name);s=open(f,encoding='utf8',newline='').read()
    for a,b in subs: assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
    open(f,'w',encoding='utf8',newline='').write(s)
edit('cars.js',[("seat:[2.74,3.28,-.42]","free:[-.72,.70,0,.26],seat:[2.74,3.28,-.42]"),("seat:[3.22,2.16,-.27]","free:[-.80,.60,0,.19],seat:[3.22,2.16,-.27]"),
 ("// seat: the driver's eyes.","// free: for a steering wheel that is part of the bodywork in the model: the way it faces and its radius, the middle is the `steer` point. seat: the driver's eyes.")])
edit('app.js',[("function makeRig(","""// cuts a steering wheel out of the bodywork, so that it can turn. Same points, only the list of triangles is split in two
function freeWheel(o,w,all){const n=new V3(w[0],w[1],w[2]).normalize(),c=o.getWorldPosition(new V3()),v=new V3(),ms=[];all.traverse(m=>{if(m.isMesh&&m.geometry.index)ms.push(m)});
 for(const m of ms){const g=m.geometry,p=g.attributes.position,ix=g.index.array,on=new Uint8Array(p.count),a=[],b=[];for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i).applyMatrix4(m.matrixWorld).sub(c);on[i]=v.length()<w[3]*1.13&&Math.abs(v.dot(n))<.05?1:0}
  for(let i=0;i<ix.length;i+=3)(on[ix[i]]&&on[ix[i+1]]&&on[ix[i+2]]?a:b).push(ix[i],ix[i+1],ix[i+2]);if(!a.length)continue;
  const h=new THREE.BufferGeometry();for(const k in g.attributes)h.setAttribute(k,g.attributes[k]);h.setIndex(a);h.boundingSphere=new THREE.Sphere(m.worldToLocal(c.clone()),w[3]*1.2/m.matrixWorld.getMaxScaleOnAxis());g.setIndex(b);const t=new THREE.Mesh(h,m.material);t.name='steer_'+m.material.name;m.parent.add(t);t.position.copy(m.position);t.quaternion.copy(m.quaternion);t.scale.copy(m.scale);t.updateMatrixWorld(true);o.attach(t)}}
function makeRig("""),("g.scene.updateMatrixWorld(true);\n g.scene.traverse(o=>{by[","g.scene.updateMatrixWorld(true);if(c.free)freeWheel(g.scene.getObjectByName('steer'),c.free,g.scene);\n g.scene.traverse(o=>{by[")])
print('ok')
