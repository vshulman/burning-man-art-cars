# python3 around-art.py <site folder>, once, on a copy, AFTER install.py. Ground a little dustier, unevenly, near the popular art, the Man and the Temple; slow changes elsewhere. Subtle on purpose.
import sys
f=sys.argv[1]+'/world.js';s=open(f,encoding='utf8').read()
def r(a,b):
    global s
    n=s.count(a);assert n==1,(n,a[:80]);s=s.replace(a,b)
r("export function ground(texC,texN,noise){","""// where feet and wheels have ground the crust to dust: one grey value every 12 m, .5 is the plain mix, more is dustier. Loosely tied to the pieces that draw a crowd: uneven, off to one side, never a ring
export const DUSTY={near:.34,far:58,open:-.10,vary:.20,loved:'space-whale pulse-and-bloom tree-of-tenere big-rig-jig believe mariposa raygun-gothic-rocketship serpent-mother uchronia flybrary shrumen-lumen trojan-horse dance-dance-immolation embrace sonic-runway-2 the-orb mazu'.split(' ')}; // added at most, metres it reaches, added in the open, slow changes, the popular ones
function dustMap(){const N=256,W=3072,d=new Uint8Array(N*N),T=at(12,CITY_R),h=(i,j)=>{const q=Math.sin(i*127.1+j*311.7)*43758.5453;return q-Math.floor(q)},e=t=>t*t*(3-2*t),v=(x,y)=>{const i=Math.floor(x),j=Math.floor(y),a=e(x-i),b=e(y-j);return(h(i,j)*(1-a)+h(i+1,j)*a)*(1-b)+(h(i,j+1)*(1-a)+h(i+1,j+1)*a)*b};
 const L=[[0,0,14,1],[T.x,T.z,14,1],...PIECES.map((p,i)=>[p.x,p.z,p.rad,DUSTY.loved.includes(p.id)?.5+.5*h(i,3):.3*h(i,5)])].map(([x,z,r,k],i)=>{const a=h(i,11)*6.283,o=4+10*h(i,17);return[x+Math.cos(a)*o,z+Math.sin(a)*o,r,k]});
 for(let j=0;j<N;j++)for(let i=0;i<N;i++){const x=((i+.5)/N-.5)*W,z=((j+.5)/N-.5)*W,wob=.35+1.3*v(x/27+9,z/27+4),edge=e(Math.min(1,Math.max(0,(1500-Math.hypot(x,z))/200)));let m=1;
  for(const[a,b,rad,k]of L){const q=Math.hypot(x-a,z-b)-rad,R=DUSTY.far*(.6+.4*k)*wob;if(q<R)m*=1-k*e(1-Math.max(0,q)/R)*(.35+.65*v(x/19+1,z/19+8))}
  const o=DUSTY.open+(v((x*.8+z*.6)/190+3+wob*.12,(z*.8-x*.6)/190+7)*.6+v((x*.5-z*.87)/71,(z*.5+x*.87)/71+5)*.4-.5)*2*DUSTY.vary*edge;d[j*N+i]=Math.round(255*Math.min(1,Math.max(0,.5+o*m+DUSTY.near*(1-m))))}
 const t=new THREE.DataTexture(d,N,N,THREE.RedFormat);t.minFilter=t.magFilter=THREE.LinearFilter;t.unpackAlignment=1;t.needsUpdate=true;return t}
export function ground(texC,texN,noise){""")
# the map rides in the unused fourth channel of the dust texture: the ground already uses 15 pictures at once and many phones and Macs stop at 16
r("uniforms:{t:{value:t},k:{value:0}}","uniforms:{t:{value:t},du:{value:dustMap()},k:{value:0}}")
r("fragmentShader:'uniform sampler2D t;uniform int k;","fragmentShader:'uniform sampler2D t,du;uniform int k;")
r("texelFetch(t,p+ivec2(2048,0),0).r,1.);}","texelFetch(t,p+ivec2(2048,0),0).r,k==1?texture2D(du,gl_FragCoord.xy/1024.).r:1.);}")
r("t.dispose();m.dispose();","t.dispose();m.uniforms.du.value.dispose();m.dispose();")
r("cb=(cv-.5)*1.8-.10+.16*uPG.x,","cb=(cv-.5)*1.8-.10+.16*uPG.x+textureLod(uN,p*(1./3072.)+.5,0.).a-.502,")
open(f,'w',encoding='utf8').write(s);print('ok')
