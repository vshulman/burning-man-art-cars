// The moon and its phases: where it stands, how it is lit, how much light it gives and how many stars it leaves.
// Evenings show the growing moon, mornings before sunrise the shrinking one, each where the real one stands over Black Rock City in late August
// (the map is turned 45 degrees: its top is real northeast).
import * as THREE from 'three';
// k: how clear the moon's shadows are, 0 to 1. lt: strength of the moonlight, lc its color. lit: lit part of the disc. lum: brightness of the disc. gl: glow around it. es: how well the dark side shows.
// sky: brightness of the night sky. st, mw: stars and Milky Way. col: color of the disc. pm, am: [compass on the map, height, direction of the lit edge (0 right, 90 up)] in degrees
export const PHASES={
 none:{k:0,lt:0,lc:[.58,.72,1],lit:0,lum:0,gl:0,es:0,sky:.80,st:1.5,mw:2.8,col:[1,1,1],pm:[188,15,0],am:[188,15,0]},
 crescent:{k:.10,lt:.062,lc:[.58,.72,1],lit:.30,lum:3.4,gl:1.15,es:1,sky:.88,st:1.2,mw:1.7,col:[1,.74,.36],pm:[188,16,-38],am:[38,27,-137]},
 half:{k:.34,lt:.34,lc:[.60,.74,1],lit:.5,lum:.88,gl:.6,es:.12,sky:1.05,st:.85,mw:.8,col:[1,.90,.70],pm:[158,25,-22],am:[105,60,-160]},
 full:{k:1,lt:1.55,lc:[.66,.80,1],lit:1,lum:.84,gl:.95,es:0,sky:1.6,st:.5,mw:.25,col:[1,.93,.78],pm:[66,20,45],am:[205,16,-45]}};
const ORDER=['crescent','half','full','none'],KEY='artcars-moon',D=Math.PI/180,SIZE=.0105;
const U={uMoonL:{value:new THREE.Vector4(1,0,0,1)},uMoonK:{value:new THREE.Vector4(0,0,0,1)},uMoonC:{value:new THREE.Color(1,1,1)},uStars:{value:new THREE.Vector2(1,1)}};
export const uMoonA={value:1};
const read=()=>{try{return localStorage.getItem(KEY)}catch(e){return null}},write=v=>{try{localStorage.setItem(KEY,v)}catch(e){}};
// fixed: a phase the visitor chose, or null: then each new night brings a random one, never the same twice in a row
export const moon={fixed:null,now:'crescent',k:0,day:false,
 begin(name){if(PHASES[name]){this.now=name;return}const last=read(),o=ORDER.filter(k=>k!=last);this.now=o[Math.random()*o.length|0];write(this.now)},
 get p(){return PHASES[this.phase]},
 group:null,
 get phase(){return this.group||this.fixed||this.now},
 // el: height of the sun in degrees, am: before noon. Turns sky.moon, returns how strong the moonlight is
 set(sky,el,am){if(el>1)this.day=true;else if(this.day&&el<0){this.day=false;if(!am)this.begin()}
  const p=PHASES[this.phase],[az,h,a]=am?p.am:p.pm,v=THREE.MathUtils.smoothstep(-el,-1,7),c=2*p.lit-1;
  sky.moon.set(Math.sin(az*D)*Math.cos(h*D),Math.sin(h*D),-Math.cos(az*D)*Math.cos(h*D));
  U.uMoonL.value.set(Math.cos(a*D),Math.sin(a*D),Math.sqrt(1-c*c),c);U.uMoonK.value.set(p.lum*v,p.gl*v,p.es*v,am&&p.lit<1?-1:1);U.uMoonC.value.setRGB(...p.col);U.uStars.value.set(p.st,p.mw);uMoonA.value=p.sky;return this.k=p.k}};
export const moonU=U;
export const moonGLSL=`uniform vec4 uMoonL,uMoonK;uniform vec3 uMoonC;uniform vec2 uStars;
// the dark seas, where they are on the real moon, north up. a: the spot on the disc
float seas(vec2 a){float s=0.;
#define SEA(x,y,r,w) s+=w*smoothstep(1.45,.15,length(a-vec2(x,y))/(r))
 SEA(-.30,.48,.31,1.);SEA(.27,.44,.20,1.);SEA(.42,.14,.23,1.);SEA(.80,.28,.10,1.);SEA(.68,-.10,.15,.8);SEA(.50,-.27,.10,.8);SEA(-.66,.16,.30,.9);SEA(-.38,.02,.22,.7);SEA(-.60,-.38,.13,.9);SEA(-.24,-.34,.22,.8);SEA(0.,.80,.10,.5);return min(s,1.);}
// c: the sky so far, base: the sky without stars, d: where we look
vec3 moonOn(vec3 c,vec3 base,vec3 d,vec3 m){float mm=dot(d,m);if(mm<.85||uMoonK.y<=0.)return c;
 vec3 mt=normalize(cross(m,vec3(0.,1.,0.)));vec2 q=vec2(dot(d,mt),dot(d,cross(mt,m)))/${SIZE.toFixed(4)};float r=length(q);
 if(r<1.1){float w=fwidth(r)*.75+.01,disc=smoothstep(1.+w,1.-w,r);vec2 a=vec2(dot(q,uMoonL.xy),dot(q,vec2(-uMoonL.y,uMoonL.x)));vec3 n=vec3(a,sqrt(max(0.,1.-r*r)));
  vec2 f=a*uMoonK.w;float l=dot(n,vec3(uMoonL.z,0.,uMoonL.w));
  // craters make the edge between light and dark uneven
  l=smoothstep(-.02,.24,l+(vn(f*17.+9.)+vn(f*31.+4.)-1.)*.055*smoothstep(.40,.05,abs(l)));float g=(1.-.58*seas(f+(vec2(vn(f*6.+20.),vn(f*6.+50.))-.5)*.22))*(.88+.24*vn(f*9.+40.));
  g+=.22*smoothstep(.16,.02,length(f-vec2(-.13,-.68)));c=mix(c,base+uMoonC*(uMoonK.x*l*g+.050*uMoonK.z*g),disc);}
 c+=uMoonC*vec3(1.,.88,.66)*uMoonK.y*(.085*exp(-max(r-1.,0.)*.85)+.0075*exp(-max(r-1.,0.)*.16));
 return c;}`;
