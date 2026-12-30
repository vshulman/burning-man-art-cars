// The Bull: a hide of brush strokes lit from below by colour lamps, red eyes, and a line of small lights along the horns.
import * as THREE from 'three';
export const BUL=/^bul(hide|col|eye|led|flood)$/;
// lamps (x forward, y up, z right), how strong, and their colour: front right blue, front left red to violet, the back legs cyan, blue under the booths
const L=[[2.02,.86,.86,.55,0],[2.02,.86,-.86,.55,1],[-1.34,.98,.50,.42,2],[-1.34,.98,-.50,.42,2],[.35,1.36,1.02,.16,0],[.35,1.36,-1.02,.16,3]];
const C=`vec3 bulC(float i){float s=.5+.5*sin(uTime*.22+i*1.3);return i<.5?mix(vec3(.03,.30,1.),vec3(.16,.08,1.),s*.6):i<1.5?mix(vec3(1.,.06,.05),vec3(.42,.06,1.),s):i<2.5?mix(vec3(.02,.55,1.),vec3(.10,.25,1.),s*.7):vec3(.24,.10,1.);}`;
export const BUL_DEFS=C;
const flood=`if(emissiveK>.002){vec3 n=normalize(vON);if(!gl_FrontFacing)n=-n;vec3 q=vec3(0.);${L.map(p=>`{vec3 l=vec3(${p.slice(0,3).map(x=>x.toFixed(2)).join(',')})-vEP;float d=dot(l,l);l*=inversesqrt(d+1e-4);q+=bulC(${p[4]}.)*(max(0.,dot(n,l))*.85+.15)*${p[3].toFixed(2)}/(d*1.3+.10);}`).join('')}e=q*diffuseColor.rgb*emissiveK*mix(.4,1.,clamp(vEC.g*1.3,0.,1.));}else e=vec3(0.);`;
export const BUL_GLOW={bulhide:flood,bulcol:flood,
 buleye:`e=mix(vec3(1.,.10,.05),vec3(1.,.62,.52),pow(clamp(dot(normalize(vON),normalize(vCO-vEP)),0.,1.),3.))*emissiveK*step(.3,vEC.r)*(.9+.1*sin(uTime*2.3));`,
 // strips on the horns: a dot every 3 cm, colour drifting along; the string on the booth keeps its bulb colours
 bulled:`if(min(vEC.r,min(vEC.g,vEC.b))>.9){float x=vEU.x/.03,w=fwidth(x),f=abs(fract(x)-.5);vec2 u=vec2(f,(vEU.y-.5)*.75);float o=mix(smoothstep(.30,.16,length(u))*2.4,.62,clamp(w*1.6-.4,0.,1.));float h=floor(x)/33.*.55-uTime*.10;vec3 k=clamp(abs(fract(h+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.);e=mix(k,vec3(1.),.10)*o*emissiveK;}else e=vEC*vEC*emissiveK*1.3;`,
 bulflood:`float i=vEP.x>1.?(vEP.z>0.?0.:1.):vEP.x<-.6?2.:(vEP.z>0.?0.:3.);e=mix(bulC(i),vec3(1.),.22)*emissiveK;`};
export const BUL_EMIT={bulhide:1,bulcol:1,buleye:1,bulled:1,bulflood:1};
export const BUL_DUST={bulhide:.35,bulcol:.35,buleye:.05,bulled:.05,bulflood:.05,pvc:.35,hoop:.5};
export function bulMat(m,nm){m.emissive.set(1,1,1);if(nm=='bulhide'||nm=='bulcol'){m.color.multiplyScalar(1/.82);m.side=THREE.DoubleSide}if(nm=='bulled'||nm=='bulflood')m.userData.noCast=true}
