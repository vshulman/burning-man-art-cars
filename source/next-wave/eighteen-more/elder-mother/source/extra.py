# 3,072 light cubes: milky white by day, moving colours at night. Red of the vertex colour is a number of its own for every cube
CUBE='''if(em>.381&&em<.40){float hs=clamp(vColor.r/max(vColor.g,.01),0.,1.),T=uTime,m=mod(T/22.,4.),y=vAw.y,d1=vAw.x*.105+vAw.z*.075;
#define HU(x) clamp(abs(fract((x)+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.)
vec3 k0=HU(d1+y*.035-T*.045+hs*.03),k1=HU(.66+.26*sin(vAw.x*.62+T*.33)+.17*sin(vAw.z*.75-y*.55+T*.26)+.07*hs)*(.55+.55*(.5+.5*sin(d1*31.+y*.9-T*1.1))),
p_=vec3(sin(vAw.x*1.25+T*.31+y*.3),sin(vAw.z*1.15-T*.27-y*.4),sin((vAw.x-vAw.z)*.85+T*.22+y*.7)),
k2=mix(mix(vec3(.62,.03,1.),mix(vec3(.0,.35,1.),vec3(.0,1.,.30),smoothstep(.1,.8,p_.z*.6+hs*.5)),smoothstep(-.25,.35,p_.x+.3*hs)),mix(vec3(1.,.02,.42),vec3(1.,.05,.02),smoothstep(-.2,.3,p_.z)),smoothstep(-.1,.4,p_.y)),
k3=HU(hs*7.3+d1*.6+T*.02)*(.30+1.3*pow(.5+.5*sin(T*1.1+hs*61.),5.));
vec4 w=max(1.-abs(mod(vec4(m)-vec4(0.,1.,2.,3.)+2.,4.)-2.),0.);w=smoothstep(.3,.7,w);vec3 c=(k0*w.x+k1*w.y+k2*w.z+k3*w.w)/max(w.x+w.y+w.z+w.w,.01);
c=c*c*(c*.3+.7);c*=.86/(.40+1.25*dot(c,vec3(.22,.66,.12)));float nd=abs(dot(normalize(vAn),normalize(cameraPosition-vAw)));totalEmissiveRadiance+=c*(.30+.75*nd)*(.75+.45*hs)*uNight*.95;diffuseColor.rgb=vec3(.83,.82,.795)*mix(1.,.16,uNight);}else '''
K_='if(em>.350&&em<.356){'
if 'em>.381&&em<.40' not in art:
    if art.count(K_)!=2:sys.exit('does not fit: cubes')
    art=art.replace(K_,CUBE+K_)
