// The film look: colours, soft contrast and grain after scanned Portra 400 photos of the playa. It is part of the last pass over the picture (app.js, grade)
// and reads one small grain picture there, nothing is drawn twice. Switched off it is one skipped branch.
import * as THREE from 'three';
const px=new Uint8Array([128,128,128,255]),grain=new THREE.DataTexture(px,1,1);grain.needsUpdate=true;
// uF: how much film, 0 to 1. uFg: grain picture, uFo: where it lies in this picture (new 24 times a second), uFz: its repeats across the screen, uFd: 1 by day, 0 at night, uFw: how much of its tint pale ground keeps
export const filmU={uF:{value:0},uFg:{value:grain},uFo:{value:new THREE.Vector2()},uFz:{value:new THREE.Vector2(1,1)},uFd:{value:1},uFw:{value:.4}};
export const FILM=`uniform float uF,uFd,uFw;uniform sampler2D uFg;uniform vec2 uFo,uFz;
vec3 filmGrain(vec3 s,vec2 uv){float l=dot(s,vec3(.3,.59,.11));return(texture2D(uFg,uv*uFz+uFo).rgb-.50196)*mix(.05,.10,smoothstep(.04,.45,l))*(1.-.4*smoothstep(.6,1.,l));}
vec3 film(vec3 s,vec2 uv){s=clamp(s,0.,1.);float l=dot(s,vec3(.3,.59,.11)),m=max(s.r,max(s.g,s.b)),ch=m-min(s.r,min(s.g,s.b));
 // dust and sand turn almost grey under a high sun, as in the photos, skin and paint keep their colour. Low sun and lamps stay warm
 vec3 c=mix(vec3(l),s,mix(min(.9,uFw+1.6*max(0.,s.b-s.r)),.90,smoothstep(.09,.34,ch)));
 // dyes: blue leans to cyan, green to olive, red to salmon
 float b=max(0.,s.b-max(s.r,s.g)),g=max(0.,s.g-max(s.r,s.b)),r=max(0.,s.r-max(s.g,s.b));
 c+=b*vec3(-.10,.06,-.06)+g*vec3(.14,-.06,-.02)+r*vec3(-.05,.06,.05);
 // the negative's long soft scale: dark parts never reach black, light ones never white, a clear step in between
 c=1.-pow(1.-min(pow(max(c,0.),vec3(mix(1.08,1.20,uFd))),1.),vec3(mix(1.25,1.95,uFd)));
 vec3 lo=mix(vec3(.034,.046,.046),vec3(.112,.112,.104),uFd),hi=vec3(.895,.895,.845);c=lo+(hi-lo)*c;
 // scanner's cast: a little green in the middle, cream in the light
 c+=vec3(-.002,.004,-.006)*smoothstep(.1,.5,l)*(.4+.6*uFd);
 vec2 q=uv-.5;return c*(1.-dot(q,q)*vec3(.22,.22,.14));}
`;
function make(n=512){const a=[0,1,2,3].map(()=>{const f=new Float32Array(n*n),o=new Float32Array(n*n);for(let i=0;i<f.length;i++)f[i]=Math.random()+Math.random()+Math.random()-1.5;
  // soft clumps about two dots wide, endless in both directions
  const K=[.06,.24,.40,.24,.06];for(let y=0;y<n;y++)for(let x=0;x<n;x++){let s=0;for(let k=-2;k<3;k++)s+=K[k+2]*f[y*n+(x+k+n)%n];o[y*n+x]=s}for(let y=0;y<n;y++)for(let x=0;x<n;x++){let s=0;for(let k=-2;k<3;k++)s+=K[k+2]*o[(y+k+n)%n*n+x];f[y*n+x]=s}return f});
 const d=new Uint8Array(n*n*4);for(let i=0;i<n*n;i++){for(let c=0;c<3;c++)d[i*4+c]=Math.max(0,Math.min(255,128+(a[3][i]*.8+a[c][i]*(c==2?.85:.5))*255));d[i*4+3]=255}
 const t=new THREE.DataTexture(d,n,n);t.wrapS=t.wrapT=THREE.RepeatWrapping;t.minFilter=t.magFilter=THREE.LinearFilter;t.needsUpdate=true;return t}
let want=0,last=0,at=-1;
export const film={set(v){v=+!!v;if(v&&filmU.uFg.value===grain)filmU.uFg.value=make();want=v},get on(){return!!want},
 // once per picture. calm: people who asked for less motion get grain that stands still
 tick(t,W,H,night,sun,calm){const u=filmU,dt=Math.min(.1,Math.max(0,t-last));last=t;if(u.uF.value!=want)u.uF.value=want>u.uF.value?Math.min(want,u.uF.value+dt*3):Math.max(want,u.uF.value-dt*3);if(!u.uF.value)return;
  u.uFd.value=1-night;{const k=Math.max(0,Math.min(1,(sun-.10)/.25));u.uFw.value=.82-.30*k*k*(3-2*k)}u.uFz.value.set(W/307,H/307);const f=Math.floor(t*24);if(f!=at&&!(calm&&at>=0)){at=f;u.uFo.value.set(Math.random(),Math.random())}}};
