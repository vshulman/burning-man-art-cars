// The next wave of cars. One file for all of them: what glows, how, how dusty, and the colours their lamps follow.
import * as THREE from 'three';
// ---------------------------------------------------------------- Walter the Bus: colour runs through the light lines and over the paint beside them, as in the night photos
const WAL_DEFS=`vec3 wh(float h){return clamp(abs(fract(h+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.);}
vec3 walK(vec3 p){vec3 c=wh(.20+.21*p.y+.068*p.x-uTime*.035);return c*c*.97+.012;}
// how much light the lines throw on the paint: belt and V, arches, sill
float walL(vec3 p){float z=min(abs(p.z)/1.2,1.),v=p.x>4.?1.10+1.46*(1.-pow(1.-z,1.7)):2.57,d=abs(p.y-v)*(p.x>4.?.72:1.);float a=min(abs(length(p.xy-vec2(2.35,.62))-.86),abs(length((p.xy-vec2(-2.47,.55))*vec2(1.,1.35))-.84));
 return p.y>2.75?.30:exp(-d*3.)+.45*exp(-a*5.)+.35*exp(-abs(p.y-.6)*5.)+.035;}`;
const lit=`e=emissiveK>.002?walK(vEP)*walL(vEP)*diffuseColor.rgb*emissiveK*mix(.4,1.,vEC.g):vec3(0.);`;
export const N2=/^(wal(body|blue|alu|led|lamp|amb)|rhi(led|lamp))$/;
export const N2_DEFS=nm=>/^wal/.test(nm)?WAL_DEFS:'';
export const N2_GLOW={walbody:lit,walblue:lit,walalu:lit,
 walled:`{float w=step(4.55,vEP.x)*step(abs(vEP.z),.36)*step(1.88,vEP.y)*step(vEP.y,2.56);vec3 k=walK(vEP);e=mix(k,vec3(1.,.80,.58)*1.5,w)*emissiveK*(1.+uBeat*.35);}`};
export const N2_EMIT={walbody:1,walblue:1,walalu:1,walled:1,wallamp:1,walamb:1,rhiled:1,rhilamp:1};
export const N2_DUST={walbody:.42,walblue:.42,walalu:.42,walgrey:.5,wallens:.3,walled:0,wallamp:.12,walamb:.1,bam:.45,flag:.3,flagy:.3,flagd:.3,rhihide:.22,rhihead:.22,rhimesh:.4,rhisteel:.4,rhilamp:.12,rhiled:.05};
export function n2Mat(m,nm){if(N2_GLOW[nm])m.emissive.set(1,1,1);if(nm=='walled'||nm=='rhiled'){m.vertexColors=false;m.userData.noCast=true}if(nm=='walbody'||nm=='walblue')m.color.multiplyScalar(1.25)}
// ---------------------------------------------------------------- colours for the lamps and the glow on the dust, once a frame
const hu=h=>[0,.667,.333].map(o=>{const c=Math.min(1,Math.max(0,Math.abs((((h+o)%1+1)%1)*6-3)-1));return c*c*.94+.03}),walC=(x,y,t)=>hu(.20+.21*y+.068*x-t*.035),mx=(a,b,k)=>a.map((x,i)=>x+(b[i]-x)*k);
const TICK={walter(t,r,me,L){const s=walC(0,.6,t),f=walC(4.8,.8,t),c=walC(2.6,3.4,t),k=walC(-2,3.2,t);r.und=mx(s,f,.35).map(x=>x*.30+.01);r.uKC.value.setRGB(...s);r.tint=s;if(me){L.a.color.setRGB(...s);L.b.color.setRGB(...s);L.c.color.setRGB(...c);L.d.color.setRGB(...k)}}};
export function n2Tick(t,CARS,rigs,rig,L){for(const k in rigs){const f=TICK[CARS[k].id];if(f)f(t,rigs[k],rigs[k]==rig,L)}}
