// Big Imagination's 747, parked on the playa: an art piece made with the same materials as the cars (nextcars.js), because its lights live there
import * as THREE from 'three';
export const PLANE={id:'jumbo-747',n:'',w:45,k:3.2,ty:4.8,wb:26.6,fire:[],beams:[],
 rig:{neck:[0x8040ff,60,[8.4,11.2,0]]},
 glow:{jethull:1.5,jetgrey:1.5,jetalu:1.5,jetcarp:1.5,jetwin:2,jetled:2.6,jetrib:2.2,jetprim:1.6,jetpaint:1.6,jetsteel:1.6,jetblk:1.6,jetfloor:1.6,jetgril:1.6,jetcock:1.2,jetlamp:7}};
// one warm light between the wheels, for the steel under the wings
const LAMP=[-12,1.1,0],P=new THREE.Vector3();
// the light version's numbers are packed into small integers and the node says how to scale them back; the shader wants them in metres
const plain=(a,m)=>{const o=new Float32Array(a.count*3);for(let i=0;i<a.count;i++){P.fromBufferAttribute(a,i).applyMatrix4(m);o.set([P.x,P.y,P.z],i*3)}return new THREE.BufferAttribute(o,3)};
// k: what app.js lends: dress, makeRig, env() and lights(). rigs: the two versions, for the page to light up like its cars
export function makePlane(k){const rigs=[];
 const add=(r,G)=>{r.at=G;G.updateWorldMatrix(true,false);r.inv.value.copy(G.matrixWorld).invert();k.env(r);rigs.push(r);return r};
 const art=(o,skip)=>{o.layers.set(0);if(o.material.userData.noCast||skip){o.castShadow=false;o.name='fx'}};
 return{rigs,
  async far(g,G){const r={c:PLANE,far:1,mats:[],glows:[],beams:[],by:{},wheels:{},uWoof:{value:0},uBeat:{value:0},inv:{value:new THREE.Matrix4()},uKL:{value:new THREE.Vector4(...LAMP,0)},uKC:{value:new THREE.Color()}},seen={},L=[];
   g.scene.updateMatrixWorld(true);g.scene.traverse(m=>{if(!m.isMesh)return;m.geometry.setAttribute('position',plain(m.geometry.attributes.position,m.matrixWorld));k.dress(m,r,seen);const o=new THREE.Mesh(m.geometry,m.material);o.name=m.name;o.castShadow=o.receiveShadow=true;art(o);o.geometry.computeBoundingSphere();L.push(o)});add(r,G);return L},
  async near(g,G){const r=k.makeRig(g,PLANE),L=[];r.uKL.value.set(...LAMP,0);r.root.removeFromParent();G.add(r.root);for(const i in r.wheels)r.wheels[i].position.y=r.wheels[i].userData.y;r.root.updateMatrixWorld(true);r.root.traverse(o=>{if(o.isMesh){art(o);o.geometry.boundingSphere||o.geometry.computeBoundingSphere();L.push(o)}});add(r,G);r.near=1;return L},
  drop(){const i=rigs.findIndex(r=>r.near);if(i>=0){for(const m of rigs[i].mats)m.dispose();rigs.splice(i,1)}}}}
