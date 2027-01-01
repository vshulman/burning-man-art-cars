# python3 add.py <site folder>: Moth into art.js. Run once. Writes nothing if something doesn't fit
import sys,os
S=sys.argv[1].rstrip('/');here=os.path.dirname(os.path.abspath(__file__));art=open(S+'/art.js').read();P=open(here+'/pieces.txt').read()
def rep(a,b):
    global art
    if art.count(a)!=1:sys.exit(f'does not fit ({art.count(a)}): '+a[:80])
    art=art.replace(a,b)
if "id:'moth'" in art:sys.exit('already in')
rep("export const PIECES=[\n","export const PIECES=[\n"+P);rep('const SURF={','const SURF={moth:[0,.10,.10,2.9],scroll:[0,.10,.10,0],')
# steel under lamps: it shows where the light is, with a bright heart and a wide soft edge, and the lit dust below. No even wash of colour
rep("const HEAD='varying vec4 vPk;",'''const MOL=`{vec3 wn=inverseTransformDirection(normal,viewMatrix),wv=normalize(cameraPosition-vAw),R_=reflect(-wv,wn),a_=vec3(0.);float ro=material.roughness,sh=mix(70.,9.,smoothstep(.12,.55,ro));
 for(int i=0;i<3;i++){vec3 L=uAL[i].xyz-vAw;float d2=dot(L,L),r=uAL[i].w,w=clamp(1.-d2*d2/(r*r*r*r),0.,1.);if(w<=0.)continue;vec3 l=L*inversesqrt(d2+1e-4),c=uAC[i]*w*w*(14./(d2+3.));float nl=vAw.y<.08&&wn.y>.9?.26:dot(wn,l),q=max(dot(R_,l),0.),q2=q*q;a_+=c*(mix(.24,.62,smoothstep(.27,.33,ro))*max(nl,0.)+.03+(.20*q+1.1*q2*q2*q+(.10+.035*sh)*pow(q,sh))*smoothstep(-.3,.25,nl));}
 a_+=uAC[0]*.42*smoothstep(.10,-.75,R_.y)/(1.+.10*vAw.y*vAw.y);reflectedLight.directSpecular+=a_*material.specularColor*uNight;}`;
const HEAD='varying vec4 vPk;''')
# a warm old bulb in the lantern, dull glass by day
rep("  if(U.mz&&(kind=='solid'","   if(U.mo)f=f.replace('vec3(1.,.86,.62)*7.','vec3(1.,.60,.22)*2.6').replace(/\\bvPk\\b/g,'cPk').replace('varying vec4 cPk','varying vec4 vPk').replace(/\\bvColor\\b/g,'cCo').replace(HOLE,HOLE+'\\n#define cPk clamp(vPk,0.,1.)\\n#define cCo clamp(vColor,0.,1.)');\n   if(U.mz&&(kind=='solid'")
rep("+LAMP+(kind!='hq'","+(U.mo?MOL:LAMP)+(kind!='hq'")
rep("+(U.mz?'mz':'')+","+(U.mz?'mz':'')+(U.mo?'mo':'')+")
rep("...(P.or?{or:P.or}:{}),","...(P.or?{or:P.or}:{}),...(P.mo?{mo:1}:{}),")
# the wind left dust over the edges of its steel plate (root.js, pile): highest along the rim, thin around the feet. Same shader as all mounds, one number tells them apart
root=open(S+'/root.js').read()
for a,b in(("return .19*(1.-exp(-m/.19));}`;","if(uMo.z>.5){vec2 p=l*uCl.z+uMo.xy-vec2(-.12,.33);float e=length(p);p+=.16*vec2(sin(p.y*5.3+1.)+sin(p.y*11.7-p.x*4.),sin(p.x*4.7)+sin(p.x*9.1+p.y*5.));float n=.5*sin(p.x*5.1+.7)*sin(p.y*4.3+1.1)+.3*sin(p.x*9.7+p.y*6.1)*sin(p.y*10.3-p.x*3.);return max(0.,smoothstep(1.6,.8,e)*(.012+.046*smoothstep(.2,.8,e)+.036*n*smoothstep(1.35,.75,e)));}return .19*(1.-exp(-m/.19));}`;"),
 ("uniform vec3 uCl;uniform vec2 uCs;vec2 cu(","uniform vec3 uCl,uMo;uniform vec2 uCs;vec2 cu("),
 ("uniform float uAK;'+H);return sh}","uniform float uAK;'+H).replace('vec3 k_=mix(','if(uMo.z>.5)o_*=.30;vec3 k_=mix(');return sh}"),
 ("uCs:{value:new THREE.Vector2(c,q)}});","uCs:{value:new THREE.Vector2(c,q)},uMo:{value:new THREE.Vector3(k.x,k.z,k.id=='moth'?1:0)}});")):
    if root.count(a)!=1:sys.exit('does not fit: root.js '+a[:50])
    root=root.replace(a,b)
open(S+'/root.js','w').write(root);open(S+'/art.js','w').write(art);print('added moth')
