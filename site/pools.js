// Light on the ground under every lamp and lit artwork on the playa, not only the nearest 22: one draw, a soft pool each. The nearest ones are left to the ground's own, finer light.
import * as THREE from 'three';
import {shared,FOG} from './sky.js';
export class Pools{
 constructor(scene,nz){this.scene=scene;this.nz=nz;this.n=0;this.t=0;this.k=.04;this.off=/[?&]pools=0\b/.test(location.search)}
 build(L){const n=this.n=L.length,p=new THREE.PlaneGeometry(2,2).rotateX(-Math.PI/2),g=new THREE.InstancedBufferGeometry();g.index=p.index;g.setAttribute('position',p.attributes.position);
  this.A=new THREE.InstancedBufferAttribute(new Float32Array(n*4),4);this.B=new THREE.InstancedBufferAttribute(new Float32Array(n*3),3).setUsage(THREE.DynamicDrawUsage);L.forEach((l,i)=>this.A.setXYZW(i,l[0],l[1],l[2],l[3]));g.setAttribute('iA',this.A);g.setAttribute('iB',this.B);g.instanceCount=n;
  if(this.mesh){this.mesh.geometry.dispose();this.mesh.geometry=g;return}
  this.mesh=new THREE.Mesh(g,new THREE.ShaderMaterial({name:'pools',transparent:true,depthWrite:false,toneMapped:false,polygonOffset:true,polygonOffsetFactor:-2,polygonOffsetUnits:-2,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor,blendSrcAlpha:THREE.ZeroFactor,blendDstAlpha:THREE.OneFactor,uniforms:{tSky:shared.tSky,uFog:shared.uFog,uGlow:shared.uGlow,uN:{value:this.nz}},
   vertexShader:'attribute vec4 iA;attribute vec3 iB;varying vec3 vP,vC;varying vec4 vA;void main(){vA=iA;vC=iB;vP=vec3(iA.x+position.x*iA.w,.012,iA.z+position.z*iA.w);gl_Position=dot(iB,vec3(1.))<=0.?vec4(2.,2.,2.,1.):projectionMatrix*viewMatrix*vec4(vP,1.);}',
   fragmentShader:'varying vec3 vP,vC;varying vec4 vA;uniform sampler2D uN;'+FOG+'void main(){vec2 q=vP.xz-vA.xz;float d2=dot(q,q)+vA.y*vA.y,r2=vA.w*vA.w,w=max(0.,1.-d2*d2/(r2*r2));if(w<=0.)discard;float n=texture2D(uN,vP.xz*.031+.37).r*.35+.82;gl_FragColor=vec4(vC*vec3(.48,.44,.37)*(n*w*w*vA.y*inversesqrt(d2)/(d2+1.)*(1.-fogAmt(vP-cameraPosition))),0.);}'}));
  this.mesh.frustumCulled=false;this.mesh.renderOrder=1;this.mesh.name='pools';this.scene.add(this.mesh)}
 // near: the ground's own list, nearest first, NL of them drawn there
 tick(L,near,NL,night){if(this.off)return;if(L.length!=this.n)this.build(L);const v=night>.01;this.mesh.visible=v;if(!v||this.t++%2)return;
  const B=this.B.array,F=this.F||(this.F=new Map());F.clear();for(let i=0;i<Math.min(NL,near.length);i++)F.set(near[i][1],i>NL-6?1-(NL-i)/6:0);
  for(let i=0;i<L.length;i++){const l=L[i],k=(F.get(l)??1)*l[5]*this.k*night,c=l[4];B[3*i]=c.r*k;B[3*i+1]=c.g*k;B[3*i+2]=c.b*k}this.B.needsUpdate=true}
}
