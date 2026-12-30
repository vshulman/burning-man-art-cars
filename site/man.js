// Which figure stands in the middle of the playa. This one word is the whole switch:
// 'classic' (the Man) or 'keeper' (the Lantern Keeper). Change the preload line in index.html with it. Adding ?man=keeper to the address previews one without changing it.
export const MAN='classic';
import {haze,shared} from './sky.js';
import {dusty} from './root.js';
import * as THREE from 'three';
const C=(...a)=>new THREE.Color(...a);
// neon: tube colour. glow: colour of the baked lamplight on the boards. hit: radius cars bump into. lights: x,y,z,reach,colour,strength on the ground
export const MEN={
 classic:{file:'models/man-classic.json',neon:C('#2f7bff'),hit:7.6,lights:[[0,9,0,60,C(.45,.7,1.6),120],[0,5,3.4,24,C(1.5,.85,.35),60]]},
 keeper:{file:'models/man-keeper.json',neon:C('#ffb066'),glow:C(1.,.50,.17),hit:7.6,lights:[[-6.8,13,1.7,60,C(1.6,.92,.40),130],[0,5,3.4,24,C(1.5,.80,.30),60]]}};
const ask=new URLSearchParams(location.search).get('man');
export const manId=MEN[ask]?ask:MAN,man=MEN[manId];
// the playa's own wood, plus the light of the lamps inside the figure, baked into the vertex alpha
export function manWood(m){const w=m.clone();w.vertexColors=true;const u={uMG:{value:man.glow}};
 const ex=s=>{Object.assign(s.uniforms,u,{uNight:shared.uNight});s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform vec3 uMG;uniform float uNight;').replace('#include <emissivemap_fragment>','#ifdef USE_COLOR_ALPHA\ntotalEmissiveRadiance+=diffuseColor.rgb*uMG*(pow(clamp(vColor.a,0.,1.),2.)*18.*uNight);\n#endif');dusty(s)};ex.key='man';return haze(w,ex)}
