// Burnstream Point Lighthouse: the turning 36-inch airport beacon with its two warm beams, the see-through tower of punched aluminium,
// the yellow and blue light ropes, and the twin air horns.
import * as THREE from 'three';
import {beamGeo,beamMat,aim} from './world.js';
export const uBP={value:new THREE.Vector4(1,0,0,0)}; // where the beacon points in the car's own space (x, z), seen from here
export const BPL=/^bpl/,BPL_DEFS='uniform vec4 uBP;';
export const BPL_GLOW={
 // holes on a 9.5 mm grid up close. Further off they blend into a see-through sheet, with the wide bands two sheets of holes make together
 bplperf:`vec2 q=vEU/.0095;q.x+=.5*mod(floor(q.y/.866),2.);vec2 f=vec2(fract(q.x)-.5,(fract(q.y/.866)-.5)*.866);float fw=max(fwidth(vEU.x),fwidth(vEU.y))/.0095,far=smoothstep(.18,.55,fw);float hole=smoothstep(.36-fw*.5,.36+fw*.5,length(f));
  vec3 vd=normalize(vCO-vEP);float gz=abs(dot(normalize(vON),vd)),mo=sin((vEU.x*9.+vEU.y*5.+vd.x*31.+vd.y*17.))*.5+.5;float a=mix(hole,mix(.93,.60,gz)+.07*(smoothstep(.35,.65,mo)-.5),far);diffuseColor.a=a;
  e=vec3(.05,.20,.42)*emissiveK*exp(-max(0.,vEP.y-1.4)*1.5);`,
 bpllens:`vec2 lu=vec2(vEU.x,1.-vEU.y);float r=length(lu),rg=.5+.5*cos(r*r*62.);vec3 vd=normalize(vCO-vec3(0.,7.22,0.));float s=sign(dot(vEP.xz,uBP.xy)),fc=max(0.,dot(vd,vec3(uBP.x,0.,uBP.y)*s));diffuseColor.rgb*=mix(.55,1.,rg)*mix(1.,.82,step(r,.52));
  float hot=exp(-r*r*9.);e=vec3(1.,.55,.14)*emissiveK*((.55+.45*rg)*(.5+1.4*hot)+pow(fc,40.)*(7.+16.*hot));`,
 bplstrip:`float k=step(vEU.y,0.);float bead=.72+.28*smoothstep(-.3,.5,cos(vEU.x*2.*3.14159*36.))*(1.-smoothstep(.01,.03,fwidth(vEU.x)));e=mix(vec3(1.,.62,.03),vec3(.05,.03,1.)*1.5,k)*emissiveK*bead*(1.+uBeat*.5);`,
 bplwhite:`e*=vec3(1.,.95,.86);`};
export const BPL_EMIT={bplperf:1,bpllens:1,bplstrip:1,bplwhite:1},BPL_DUST={bplstone:.35,bplgel:.5,bplperf:.25,bplskin:.3,bplblack:.45,bpllens:.12,bplstrip:.05,bplwhite:.1};
let dep=null;
export function bplMat(m,nm,o){if(nm in BPL_EMIT){m.emissive.set(1,1,1);m.color.setScalar(m.color.r/.75)}if(/skin|black/.test(nm))m.side=THREE.DoubleSide;if(/lens|strip|white/.test(nm)){m.vertexColors=false;m.userData.noCast=true}
 if(nm=='bplperf'){m.side=THREE.DoubleSide;m.alphaToCoverage=true;m.alphaTest=0;m.transparent=false;m.forceSinglePass=true;
  // half the sunlight goes through the holes
  if(!dep){dep=new THREE.MeshDepthMaterial({side:THREE.DoubleSide});dep.onBeforeCompile=s=>{s.fragmentShader=s.fragmentShader.replace('#include <clipping_planes_fragment>','#include <clipping_planes_fragment>\nif(mod(floor(gl_FragCoord.x)+floor(gl_FragCoord.y),2.)<.5)discard;')}}o.customDepthMaterial=dep}}
const Y=new THREE.Vector3(0,1,0),d=new THREE.Vector3(),p=new THREE.Vector3(),o=new THREE.Vector3();let th=.6,was=false,blow=null;
// two trumpets, a third apart, for as long as the button is held
function horns(snd,on){const c=snd&&snd.c;if(!c)return;const t=c.currentTime;if(on&&!blow){const g=c.createGain(),f=c.createBiquadFilter();f.type='lowpass';f.frequency.setValueAtTime(500,t);f.frequency.linearRampToValueAtTime(1900,t+.12);f.Q.value=1.2;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.17,t+.07);g.connect(f);f.connect(snd.m);
  blow={g,o:[138.6,174.6,277.2].map((h,i)=>{const s=c.createOscillator(),v=c.createGain();s.type='sawtooth';s.frequency.setValueAtTime(h*.93,t);s.frequency.exponentialRampToValueAtTime(h,t+.10);v.gain.value=[.6,.55,.18][i];s.connect(v);v.connect(g);s.start(t);return s})}}
 else if(!on&&blow){blow.g.gain.cancelScheduledValues(t);blow.g.gain.setTargetAtTime(0,t,.06);for(const s of blow.o)s.stop(t+.5);blow=null}}
// call once a frame. r: this car's rig, me: it is the car on show, press: the action button is down, A: lamps to colour, E: {scene,cam,night,dusk,lights,wind,gl,snd,calm}
export function bplTick(dt,t,r,me,press,A,E){const b=r.by.beacon;if(!b)return;if(!E.calm)th=(th+dt*.62)%6.28318;b.rotation.set(0,th,0);uBP.value.set(Math.cos(th),-Math.sin(th),0,0);
 if(me||was)horns(E.snd,me&&press);was=me&&press;r.und=[.03,.03,.55];r.tint=[.16,.13,.42];r.uKC.value.setRGB(1,.72,.34);
 if(me){A.a.color.setRGB(1,.62,.22);A.b.color.setRGB(.12,.10,1);A.c.color.setRGB(.35,.66,1);A.d.color.setRGB(1,.66,.10)}
 if(!r.bpb)r.bpb=[1,-1].map(()=>{const m=new THREE.Mesh(beamGeo,beamMat(new THREE.Color(1.,.66,.26),'2.2'));m.material.uniforms.uNight={value:0};m.frustumCulled=false;m.layers.set(1);E.scene.add(m);return m});
 const on=(me&&!E.lights?0:1)*(r.root.visible?1:0),v=Math.max(E.night,E.dusk*.30)*on;
 r.bpb.forEach((m,i)=>{m.visible=v>.04;if(!m.visible)return;const s=i?-1:1;d.set(Math.cos(th)*s,.012,-Math.sin(th)*s).normalize().transformDirection(r.body.matrixWorld);b.getWorldPosition(p);o.copy(p).addScaledVector(d,.45);const D=E.cam.position.distanceTo(p);
  // a beam seen from the side is faint, one that swings past you is not
  aim(m,d,o,E.cam.position,1.5*(1+D*.004),240);const c=(E.cam.position.x-p.x)*d.x+(E.cam.position.z-p.z)*d.z;m.material.uniforms.uNight.value=v*(.34+.5*Math.pow(Math.max(0,c/Math.max(D,1)),6))*(1+(E.wind||0)*.35);if(E.gl)E.gl.beam(o,d,120,m.material.uniforms.uC.value,v*.30,0)})}
