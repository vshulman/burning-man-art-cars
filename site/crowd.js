// Light versions of all the cars, for the distance and for cars that are still loading. Every car model is drawn once however many of it there are,
// so 60 cars cost about as many draw calls as 2 detailed ones. Lives on its own layer: the reflection on dry ground skips it.
import * as THREE from 'three';
export const FAR_LAYER=3;const M=new THREE.Matrix4(),Q=new THREE.Quaternion(),UP=new THREE.Vector3(0,1,0),P=new THREE.Vector3(),ONE=new THREE.Vector3(1,1,1);
// numbers in the file are packed into small integers, and the node says how to scale them back
const plain=(a,m)=>{const o=new Float32Array(a.count*3);for(let i=0;i<a.count;i++){P.fromBufferAttribute(a,i).applyMatrix4(m);o[i*3]=P.x;o[i*3+1]=P.y;o[i*3+2]=P.z}return new THREE.BufferAttribute(o,3)};
export class Crowd{
 // dress(mesh, rig): gives a mesh the same look the detailed car has. cap: most copies of one car
 constructor(g,cars,dress,cap=12){this.root=new THREE.Group();this.cap=cap;this.rigs=[];this.n=0;g.scene.updateMatrixWorld(true);
  cars.forEach((c,i)=>{const o=g.scene.getObjectByName(c.id);if(!o)return;const r={c,far:1,mats:[],glows:[],beams:[],mesh:[],uWoof:{value:0},uBeat:{value:0},inv:{value:new THREE.Matrix4()},uKL:{value:new THREE.Vector4(0,2,0,0)},uKC:{value:new THREE.Color()}},seen={};
   o.traverse(m=>{if(!m.isMesh)return;const q=m.geometry;q.setAttribute('position',plain(q.attributes.position,m.matrixWorld));dress(m,r,seen);const s=new THREE.InstancedMesh(q,m.material,cap);s.count=0;s.frustumCulled=false;s.layers.set(FAR_LAYER);s.renderOrder=m.renderOrder;s.castShadow=m.material.name=='far';s.receiveShadow=true;r.mesh.push(s);this.root.add(s)});this.rigs[i]=r})}
 begin(){for(const r of this.rigs)if(r)r.k=0;this.n=0}
 // one car this frame. i: number in CARS, h: heading like the detailed cars. scale 1 is life size
 add(i,x,z,h,y=0){const r=this.rigs[i];if(!r||r.k>=this.cap)return;M.compose(P.set(x,y,z),Q.setFromAxisAngle(UP,h),ONE);for(const s of r.mesh)s.setMatrixAt(r.k,M);r.k++;this.n++}
 end(){for(const r of this.rigs)if(r)for(const s of r.mesh){s.count=r.k;s.visible=r.k>0;if(r.k)s.instanceMatrix.needsUpdate=true}}
}
// where the shader finds the car's own coordinates when many cars share one mesh
export const farVertex=s=>s.replace(/vFW=\(modelMatrix[^]*?\*objectNormal;/,'{mat4 q_=modelMatrix;\n#ifdef USE_INSTANCING\nq_=modelMatrix*instanceMatrix;\n#endif\nvFW=(q_*vec4(position,1.)).xyz;vO=position;vCO=transpose(mat3(q_))*(cameraPosition-q_[3].xyz);vON=normalize(objectNormal);}');
