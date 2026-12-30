// Don't Panic / Deep Thought: the robot's screen head, the light ropes, the blue strips and the searchlights.
// Two looks, each from a night photo: a green face in front with painted patterns on the side, and a yellow-green face on every side.
import * as THREE from 'three';
import {beamGeo,beamMat,aim} from './world.js';
export const uDP={value:new THREE.Vector4(0,0,1,0)}; // look 0..1, where the eyes point, how far the lids are open, talking
export const DP_DEFS=`uniform vec4 uDP;vec3 dph(float h){return clamp(abs(fract(h+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.);}
vec3 dpface(vec2 q,float look){float i=step(.5,q.x);vec2 p=vec2(fract(q.x*2.),q.y);float lid=mix(.36,.56,uDP.z)+.01*sin(uTime*1.3),x=.47+uDP.y*.17,a=.012;
 float iris=smoothstep(.17+a,.17-a,abs(p.x-x))*step(p.y,lid)*smoothstep(.30-a,.30+a,p.y),line=smoothstep(.024+a,.024-a,abs(p.y-lid-.024));
 float moss=texture2D(uNz,p*vec2(1.3,1.7)+i*.37).r;moss=smoothstep(.40,.62,moss)*smoothstep(.26,.04,p.y);
 vec3 bg=mix(vec3(.004,.030,.016),mix(vec3(0.,.17,.055),vec3(0.,.34,.10),smoothstep(.1,.5,p.y)),step(p.y,lid));bg=mix(bg,vec3(.17,.36,.015),moss);
 vec3 A=mix(bg,vec3(.03,.90,.55),max(line,iris));
 vec3 B=mix(vec3(.26,.36,.018)*(.75+.35*p.y),vec3(.06,.10,.01),max(iris,line*.8));B=mix(B,vec3(.09,.17,.01),step(lid+.048,p.y)*.75);
 return mix(A,B,look);}
// the painted patterns: soft pink clearings with teal diamonds, and crowds of ringed bubbles between them, mirrored down the middle
vec2 dph2(vec2 p){return fract(sin(vec2(dot(p,vec2(127.1,311.7)),dot(p,vec2(269.5,183.3))))*43758.5453);}
vec3 dpart(vec2 q,float t){vec2 p=vec2(abs(q.x-.62)*1.55,q.y);float m=sin(p.x*5.2+t*.11+1.6*sin(p.y*3.1-t*.07))+sin(p.y*6.3+t*.09+1.3*sin(p.x*4.2))+.5*sin((p.x+p.y)*9.-t*.13);
 float g=length(fract(p*1.6+vec2(t*.01,.3))-.5);vec3 pk=mix(vec3(1.,.70,.86),vec3(.80,.24,.52),smoothstep(.05,.62,g));
 vec2 a=p*6.5+vec2(.35*sin(p.y*7.),.35*sin(p.x*6.+t*.1)),c=floor(a),h=dph2(c),f=fract(a)-.5-(h-.5)*.4;float w=h.x*3.;f=mat2(cos(w),-sin(w),sin(w),cos(w))*f;float dm=abs(f.x)*1.4+abs(f.y),z=.15+.14*h.y;pk=mix(pk,mix(vec3(.02,.36,.60),vec3(.01,.02,.12),smoothstep(z-.09,z-.04,dm)),smoothstep(z+.02,z-.01,dm)*step(.3,h.x));
 vec2 b=p*(15.+3.*sin(t*.05)),o=floor(b);float d1=9.;vec2 id=vec2(0.);for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){vec2 k=o+vec2(x,y),r=dph2(k);float d=length(b-k-.5-(r-.5)*.7)/(.38+.34*r.x);if(d<d1){d1=d;id=k;}}
 vec2 r=dph2(id+7.);vec3 bb=mix(mix(vec3(.34,.12,.72),vec3(.86,.42,.86),r.x),vec3(.03,.44,.62),step(.70,r.y));bb=mix(bb,vec3(.95,.80,.98),smoothstep(.42,.28,d1)*.8);bb=mix(bb,bb*.25,smoothstep(.10,.02,abs(d1-.52)));bb=mix(bb,vec3(.01,.02,.13),smoothstep(.82,.98,d1));
 vec3 o_=mix(bb,pk,smoothstep(.25,.38,m));o_=mix(o_,vec3(.02,.20,.42),smoothstep(.10,.02,abs(m-.29))*.8);return o_*o_*.66;}
`;
export const DP_GLOW={
 dpscr:`vec2 q=vec2(vEU.x,1.-vEU.y);float rt=step(.7,vON.z),t=uTime;vec2 G=vec2(208.,136.),c=(floor(q*G)+.5)/G,f=fract(q*G)-.5;float fw=max(fwidth(q.x)*G.x,fwidth(q.y)*G.y),px=mix(smoothstep(.52,.30,max(abs(f.x),abs(f.y)))*1.55,1.,smoothstep(.25,.8,fw));
  vec3 F=dpface(c,uDP.x),A=rt>.5?mix(dpart(c,t),F,uDP.x):F;diffuseColor.rgb=vec3(.012);e=A*px*max(emissiveK,.55)*(1.+uBeat*.22);`,
 dpblue:`e=vec3(.012,.075,1.)*emissiveK*(.8+.2*sin(vEP.x*6.-uTime*2.))*(1.+uBeat*.8);`,
 dprope:`float k=floor(vEU.y);vec3 c=dph(vEU.x*.30-uTime*.10+k*.27+.02);diffuseColor.rgb*=.8;e=c*c*emissiveK;`,
 dpring:`e=mix(vec3(1.,.006,.012),vec3(1.,.05,.09),smoothstep(.5,1.,sin(uTime*1.1)*.5+.5)*.5)*emissiveK*(.75+uBeat*.6);`,
 dpwhite:`e*=vec3(1.,.97,.92);`};
export const DP_EMIT={dpscr:1,dpblue:1,dprope:1,dpring:1,dpwhite:1},DP_DUST={dpscr:.05,dpglass:.35,dpblue:.05,dprope:.05,dpring:.1,dpwhite:.05,dpside:.2,dpbody:.45,dpdull:.5,dpnet:.75,dpfoil:.3,dpfoil2:.45,dpduct:.5};
export function dpMat(m,nm){if(nm in DP_EMIT){m.emissive.set(1,1,1);m.vertexColors=false;m.userData.noCast=nm!='dpscr'}if(nm=='dpnet'){m.side=THREE.DoubleSide;m.alphaToCoverage=true;m.alphaTest=0;m.transparent=false;m.forceSinglePass=true}if(nm=='dpfoil')m.normalScale.setScalar(.9)}
const sm=(x,a,b)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
let look=0,to=0,hold=0,was=false,gaze=0,gt=0,gn=0,bk=3;const d=new THREE.Vector3(),p=new THREE.Vector3(),o=new THREE.Vector3(),SKY=['L','R','B'];
// call once a frame. r: this car's rig, me: it is the car on show, press: the action button is down, L: the lamps to colour, E: {scene,cam,night,lights,wind,calm}
export function dpTick(dt,t,r,me,press,L,E){const u=uDP.value;hold+=dt;if(hold>24||(me&&press&&!was)){to=1-to;hold=0}was=press;look+=Math.sign(to-look)*Math.min(Math.abs(to-look),dt*1.6);
 gn-=dt;if(gn<0){gn=1.6+Math.random()*3.5;gt=[-1,0,0,1][Math.random()*4|0]*(.5+.5*Math.random())}gaze+=(gt-gaze)*Math.min(1,dt*7);bk-=dt;if(bk<0)bk=2.5+Math.random()*5;const open=bk<.22?Math.abs(bk-.11)/.11:1;u.set(sm(look,0,1),gaze,open,0);
 r.und=[.03,.09,.80];r.tint=[.05,.13,1];r.uKC.value.setRGB(1,.95,.86);
 if(!r.shp)r.shp=SKY.map(()=>{const b=new THREE.Mesh(beamGeo,beamMat(new THREE.Color(.62,.76,1.),'2.6'));b.material.uniforms.uNight={value:0};b.frustumCulled=false;b.layers.set(1);E.scene.add(b);return b});
 const vis=E.night*(me&&!E.lights?0:1)*(r.root.visible?1:0),w=E.calm?.15:1;
 r.shp.forEach((b,i)=>{b.visible=vis>.25;if(!b.visible)return;r.by['dpsky_'+SKY[i]].getWorldPosition(p);const a=.10*Math.sin(t*.21*w+i*2.1)+(i-.5)*.10,f=.13*Math.sin(t*.17*w+i*1.3)-(i==2?.16:0);
  d.set(f,1,a).normalize().transformDirection(r.body.matrixWorld);o.copy(p).addScaledVector(d,.02);aim(b,d,o,E.cam.position,.15*(1+E.cam.position.distanceTo(p)*.006),150);b.material.uniforms.uNight.value=vis*.62*(1+(E.wind||0)*.35)})}
