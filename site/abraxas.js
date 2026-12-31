// Abraxas, the golden dragon: stretched cloth lit at night by flood lamps on arms, big glowing eyes and fire from the mouth.
import * as THREE from 'three';
export const ABX=/^ab(skin|face|in|cop|wing|tab|eye|flood)$/;
// where the flood lamps hang (x forward, y up, z right), and the soft light that comes up from the ground
const L=[[3.1,3.96,-3.34],[3.1,3.96,3.34],[-5.65,3.09,-2.96],[-5.65,3.09,2.96],[6.6,2.3,0],[.15,5.4,0]],W=[2.0,2.0,1.6,1.6,.55,.7];
const flood=(d,s)=>`if(emissiveK>.002){vec3 n=normalize(vON);if(!gl_FrontFacing)n=-n;vec3 v=normalize(vCO-vEP),q=vec3(0.);${L.map((p,i)=>`{vec3 l=vec3(${p.map(x=>x.toFixed(2)).join(',')})-vEP;float d=dot(l,l);l*=inversesqrt(d+1e-4);float a=max(0.,dot(n,l)*.80+.20),h=pow(max(0.,dot(n,normalize(l+v))),22.);q+=${i>3?'vec3(1.,.50,.18)':'vec3(1.,.74,.42)'}*(a*${d}+h*${s})*${W[i].toFixed(2)}/(d*.75+.32);}`).join('')}e=q*diffuseColor.rgb*emissiveK*mix(.45,1.,clamp(vEC.g*1.4,0.,1.));}else e=vec3(0.);`;
export const ABX_GLOW={abskin:flood('1.','.55'),abcop:flood('.85','1.3'),abface:flood('.85','1.3'),abwing:flood('1.1','.9'),abtab:flood('1.','.3'),abin:flood('.55','.0'),
 abeye:`float r=length(vEU);float ir=smoothstep(.57,.52,r),pu=smoothstep(.32,.27,r);e=mix(mix(vec3(1.,.86,.58),vec3(1.,.30,.05),ir),vec3(.02),pu)*emissiveK*(1.-.25*r)*(.92+.08*sin(uTime*1.7));`,
 abflood:`e=vec3(1.,.80,.50)*emissiveK;`};
export const ABX_EMIT={abskin:1,abface:1,abcop:1,abwing:1,abtab:1,abin:1,abeye:1,abflood:1};
export const ABX_DUST={abskin:.10,abface:.08,abcop:.14,abwing:.15,abtab:.4,abin:.4,abeye:.05,abflood:.05,bone:.4,rope:.6};
export function abxMat(m,nm){m.color.multiplyScalar(1/.82);m.emissive.set(1,1,1);if(/skin|face|in|wing|tab|cop/.test(nm))m.side=THREE.DoubleSide;if(nm=='abflood')m.userData.noCast=true;if(m.normalMap)m.normalScale.setScalar({abskin:1,abface:1,abcop:.26,abwing:.4}[nm]||.45)}
