# drift/install.py <site> : the clouds move across the sky and lie differently on every visit. Run once, AFTER ../install.py <site> 1. Changes sky.js and app.js
# ?clouds=7 in the address gives layout 7 every time (for pictures and tests), without it chance picks one
import sys
S=sys.argv[1].rstrip('/')+'/';W={}
def R(f,*ab):
    s=W.get(f) or open(S+f,encoding='utf8').read()
    for a,b in ab: assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    W[f]=s
R('sky.js',
 ("export const shared={","// uCld: how far the clouds have moved round, in turns\nexport const shared={uCld:{value:0},"),
 ("uv=vec2(az*.15915494+.5+uTime*6e-6,","uv=vec2(az*.15915494+.5+uCld,"),("az*57.29578+uTime*.00216","az*57.29578+uCld*360."),
 ("vec4 k=textureLod(tCloud,uv,0.);","vec4 k=textureLod(tCloud,uv,0.);k.g=textureLod(tCloud,uv-vec2(uCld*.55,0.),0.).g;"), # the thin high cloud goes slower
 ("uniform sampler2D tCloud;uniform vec3 uCSun;'+SKYLOOK","uniform sampler2D tCloud;uniform vec3 uCSun;uniform float uCld;'+SKYLOOK"),
 ("tCloud:{value:cloudPic(renderer)},","tCloud:{value:cloudPic(renderer)},uCld:shared.uCld,"),
 ("+.5+shared.uTime.value*6e-6)","+.5+shared.uCld.value)"),
 ("uniforms:{K:{value:new THREE.Vector4(...CL)}},","uniforms:{K:{value:new THREE.Vector4(...CL)},Sd:{value:cloudSeed()}},"),
 ("varying vec2 vUv;uniform vec4 K;'+NOISE","varying vec2 vUv;uniform vec4 K;uniform vec2 Sd;'+NOISE"),
 ("vec3 P=vec3(cos(a)*57.3,sin(a)*57.3,el);","vec3 P=vec3(cos(a)*57.3+Sd.x*9.,sin(a)*57.3+Sd.y*9.,el);"),
 ("vec2 p=d.xz/(d.y+.16);\n","vec2 p=d.xz/(d.y+.16)+Sd;\n"),
 ("function cloudPic(r){","function cloudSeed(){const q=new URLSearchParams(location.search).get('clouds'),n=q==null?1+Math.floor(Math.random()*400):+q||0;return new THREE.Vector2(n*7.31%61,n*11.87%53)}\nfunction cloudPic(r){"))
R('app.js',
 ("const t=shared.uTime.value+=dt;if(state.to!=null)","const t=shared.uTime.value+=dt;cloudDrift(dt);if(state.to!=null)"),
 ("const cld=useSun?COVER.at(s):0;","const cld=cldN=useSun?COVER.at(s):0;"),
 ("function applyTime(){","""// the clouds go round once an hour. When one passes the sun, light and shadows follow without working out the whole sky again
var cldN=0,cldT=0;function cloudDrift(dt){shared.uCld.value+=dt*CLDV;if((cldT-=dt)>0)return;cldT=.15;const s=shared.uSunDir.value;if(s.y<-.0209)return;const c=COVER.at(s);if(Math.abs(c-cldN)<.002)return;key.intensity*=(1-.22*c)/(1-.22*cldN);cldN=c;key.userData.sh=1-.40*c;if(key.shadow.intensity>0)key.shadow.intensity=key.userData.sh}
const CLDV=1/3600;
function applyTime(){"""))
for f in W: open(S+f,'w',encoding='utf8').write(W[f])
print('drifting clouds in')
