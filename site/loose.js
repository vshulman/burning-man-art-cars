// How much loose dust lies at a spot, from the two maps the ground itself is drawn with, so the dust in the air always agrees with what you see.
// 0: smooth packed crust, 1: a soft dusty patch. Ground churned up by feet and tyres counts as .75, as in the ground's own shader: in real videos that is where even bikes raise dust, and smooth crust gives none. The wheels' dust, its grains and the bikes' wisps all ask this, on the graphics card.
import * as THREE from 'three';
// how much dust flies, from packed to loose ground, for calm air, light wind and a dust storm. 1 is the trail as it was everywhere before. hit: the least a scrape of the body lifts. bike: how much more than before a bike raises on loose ground (it was hardly visible)
export const LOOSE={on:1,calm:[.02,.85],wind:[.04,1],storm:[.28,1.3],hit:.5,bike:2};
export const looseU={uLa:{value:null},uLb:{value:null},uLk:{value:new THREE.Vector4(1,1,1,1)}};
// wind: 0 calm to 1 light wind, storm: 0 to 1. After rain no wheel lifts dust at all (mud.dry, as before)
export function looseAir(wind,storm){const L=LOOSE,m=(a,b,t)=>a+(b-a)*Math.min(1,Math.max(0,t)),f=i=>m(m(L.calm[i],L.wind[i],wind),L.storm[i],storm);L.on?looseU.uLk.value.set(f(0),f(1),L.hit,L.bike):looseU.uLk.value.set(1,1,1,1)}
export const looseGLSL=`uniform sampler2D uLa,uLb;uniform vec4 uLk;
float gH(vec2 p){uvec2 q=uvec2(ivec2(floor(p))+40000);uint h=q.x*374761393u+q.y*668265263u;h=(h^(h>>13))*1274126177u;h^=h>>16;return float(h&0xffffffu)/16777215.;}float gV(vec2 p){vec2 i=floor(p),f=p-i;f=f*f*(3.-2.*f);uvec2 q=uvec2(ivec2(i)+40000);uint a=q.x*374761393u+q.y*668265263u;uvec4 h=uvec4(a,a+374761393u,a+668265263u,a+1043026656u);h=(h^(h>>13))*1274126177u;h^=h>>16;vec4 v=vec4(h&0xffffffu)/16777215.;vec2 m=mix(v.xz,v.yw,f.x);return mix(m.x,m.y,f.y);}
float looseAt(vec2 p){vec2 mu=p*(1./3072.)+.5;float mA=textureLod(uLa,mu,0.).a,mB=textureLod(uLb,mu,0.).a,e=0.;vec2 q=p*.09+mA*.5;float a=.46;for(int i=0;i<3;i++){e+=a*(gV(q)-.5);a*=.68;q=mat2(.80,.60,-.60,.80)*q*2.07+17.3;}
 return max(smoothstep(.5-0.260,.5+0.260,mA+e*0.960+(-0.129)),.75*smoothstep(.5-0.180,.5+0.180,mB+e*0.480));}
// the share of the usual dust this spot gives
float dustAt(vec2 p){float l=looseAt(p);return mix(uLk.x,uLk.y,l*sqrt(l));}
`;
