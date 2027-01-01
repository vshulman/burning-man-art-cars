// Which figure stands in the middle of the playa. This one word is the whole switch:
// 'classic' (the Man) or 'keeper' (the Lantern Keeper). Change the preload line in index.html with it. Adding ?man=keeper to the address previews one without changing it.
export const MAN='classic';
import {haze,shared} from './sky.js';
import {dusty} from './root.js';
import * as THREE from 'three';
const C=(...a)=>new THREE.Color(...a);
// neon: tube colour. glow: colour of the baked lamplight on the boards. hit: radius cars bump into. lights: x,y,z,reach,colour,strength on the ground
export const MEN={
 classic:{file:'models/man-classic.json',neon:C('#ffffff'),tubes:true,hit:7.6,lights:[[0,9,0,60,C(1.15,.86,.62),120],[0,5,3.4,24,C(1.5,.85,.35),60]]},
 keeper:{file:'models/man-keeper.json',neon:C('#ffb066'),glow:C(1.,.50,.17),hit:7.6,lights:[[-6.8,13,1.7,60,C(1.6,.92,.40),130],[0,5,3.4,24,C(1.5,.80,.30),60]]}};
const ask=new URLSearchParams(location.search).get('man');
export const manId=MEN[ask]?ask:MAN,man=MEN[manId];
// the playa's own wood, plus the light of the lamps inside the figure, baked into the vertex alpha
// The tubes of light: yellow outside, pale blue inside, red diamonds. Each point of a tube stands one radius away from its middle along its normal,
// so a tube that would be thinner than a dot of the screen is drawn one dot wide and dimmer instead: thin and steady from any distance
export function manTubes(m){const t=m.clone();t.vertexColors=true;t.emissive.set(0xffffff);t.emissiveIntensity=1;t.color.set(.36,.36,.35);t.roughness=.25;
 const ex=s=>{s.uniforms.uNight=shared.uNight;s.uniforms.uTall=tall_;s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nuniform float uTall,uNight;varying float vThin,vSide,vFar,vTop;varying vec3 vTn,vTv;').replace('#include <begin_vertex>',`#include <begin_vertex>
{vec3 k=vec3(length(instanceMatrix[0].xyz));float r=color.r>.8?(color.g>.3?.017:.013):.015,d=max(.1,length((viewMatrix*modelMatrix*instanceMatrix*vec4(position,1.)).xyz)),w=max(r,d*.62*(.3+.7*uNight)/(projectionMatrix[1][1]*uTall*.5));transformed+=normal*(w-r)/k;vThin=r/w;vFar=pow(smoothstep(50.,280.,d),.7);
 vec3 wp=(modelMatrix*instanceMatrix*vec4(position,1.)).xyz,face=mat3(modelMatrix)*mat3(instanceMatrix)*vec3(0.,0.,1.);/* a board stands behind each tube, so from the other side little of it is seen, except on the head */
 float sd=dot(normalize(face),normalize(cameraPosition-wp))*(wp.z>0.?1.:-1.);vTop=step(16.9,wp.y);vSide=wp.y>16.9?1.:mix(mix(.10,.5,vFar),1.,smoothstep(-.12,.22,sd));vSide*=mix(1.,.66,smoothstep(1.3,4.5,r*projectionMatrix[1][1]*uTall*.5/(d*.62)));/* close by the lines cover more of the screen: less glow, or they drown in it */vTn=normalize(mat3(viewMatrix)*mat3(modelMatrix)*mat3(instanceMatrix)*normal);vTv=-normalize((viewMatrix*modelMatrix*instanceMatrix*vec4(position,1.)).xyz);}`);
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform float uNight;varying float vThin,vSide,vFar,vTop;varying vec3 vTn,vTv;').replace('#include <color_fragment>','').replace('#include <emissivemap_fragment>',`{float f=clamp(dot(normalize(vTn),normalize(vTv)),0.,1.);vec3 c=vColor.rgb*vColor.rgb;c=mix(c*.7,c+.035,f*f);/* from afar the colors run together: a bright, cool white figure, the landmark of the playa, as in photos from a distance. The head stays a little warmer */
 c=mix(c,vTop>.5?vec3(1.,.80,.50):vec3(.56,.66,1.30),vFar*.85);totalEmissiveRadiance=c*vColor.a*vSide*uNight*GAIN*mix(pow(vThin,.5),FAR,vFar);}`.replace('GAIN','1.8').replace('FAR','.80'))};ex.key='mantube';t.onBeforeRender=R=>{const q=R.getRenderTarget();tall_.value=q?q.height:R.getDrawingBufferSize(sz_).y;lit_=1};return haze(t,ex)}
// the soft violet-blue light around the Man when seen from afar. Drawn as one picture that faces the camera, because the page's own glow pulses on lines this thin.
// It is only there while the tubes are: when the burn hides them, it goes too
let lit_=0;
export function manHalo(){const u={uNight:shared.uNight,uOn:{value:0}},h=new THREE.Mesh(new THREE.PlaneGeometry(56,44),new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,toneMapped:false,side:THREE.DoubleSide,uniforms:u,
 vertexShader:'uniform float uNight,uOn;varying vec2 vQ;varying float vK;void main(){vec3 c=vec3(0.,13.,0.),t=cameraPosition-c;float d=length(t);t.y=0.;t=normalize(t);vQ=position.xy;vK=uOn*uNight*smoothstep(45.,270.,d)*exp(-d*.0005);gl_Position=vK<.002?vec4(2.,2.,2.,1.):projectionMatrix*viewMatrix*vec4(c-t*3.+vec3(t.z,0.,-t.x)*position.x+vec3(0.,position.y,0.),1.);}',
 fragmentShader:'varying vec2 vQ;varying float vK;void main(){float d=length(vec2(max(0.,abs(vQ.x)-1.),max(0.,abs(vQ.y)-5.2)));gl_FragColor=vec4(vec3(.42,.31,1.)*vK*(.30*exp(-d/1.5)+.085*exp(-d/5.))*smoothstep(1.,.55,length(vQ/vec2(28.,22.))),1.);}'}));
 h.frustumCulled=false;h.onBeforeRender=()=>{u.uOn.value=lit_;h.material.uniformsNeedUpdate=true;lit_=0};return h}
const tall_={value:900},sz_=new THREE.Vector2();
// the same boards as everywhere on the playa, lit by the tubes next to them (worked out beforehand: yellow, blue and red light on every corner)
export function manBoards(m){const w=m.clone();w.vertexColors=true;
 const ex=s=>{s.uniforms.uNight=shared.uNight;s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nattribute vec4 _lamp;varying vec3 vLamp;').replace('#include <begin_vertex>','#include <begin_vertex>\nvLamp=_lamp.rgb*_lamp.rgb;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform float uNight;varying vec3 vLamp;').replace('#include <emissivemap_fragment>','totalEmissiveRadiance+=diffuseColor.rgb*(vLamp.x*vec3(1.,.42,.05)+vLamp.y*vec3(.20,.48,1.)+vLamp.z*vec3(1.,.02,.03))*(.34*uNight);');dusty(s)};ex.key='manboards';return haze(w,ex)}
export function manWood(m){const w=m.clone();w.vertexColors=true;const u={uMG:{value:man.glow}};
 const ex=s=>{Object.assign(s.uniforms,u,{uNight:shared.uNight});s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform vec3 uMG;uniform float uNight;').replace('#include <emissivemap_fragment>','#ifdef USE_COLOR_ALPHA\ntotalEmissiveRadiance+=diffuseColor.rgb*uMG*(pow(clamp(vColor.a,0.,1.),2.)*18.*uNight);\n#endif');dusty(s)};ex.key='man';return haze(w,ex)}
