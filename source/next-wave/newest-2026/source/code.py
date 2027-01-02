# night light worked out beforehand (flag nb, strength nk) and the height of the wind's dust (pd). exec'd by add.py with art, rep and S
if 'const NITE=' not in art:
    rep("const HEAD='varying vec4 vPk;",'''// nb: lamp light with shadows and bounces, worked out beforehand for every corner (_night). nb 1: its true colours, nb 2: three groups of lamps that change colour by themselves, nb 3: true colours that slowly drift. uNk: strength
const NITE=n=>`{vec3 k_=clamp(vNl,0.,1.);k_*=k_;float re_=clamp(1.+1.3*dot(normal-nonPerturbedNormal,(viewMatrix*vec4(.35,-.62,.48,0.)).xyz),.45,1.7);`+(n==2?`vec3 h_=fract(uTime*vec3(.021,.017,.026)+vec3(.62,.80,.50)+vAw.y*vec3(.012,.02,.016)),s_;
 #define NHU(h) mix(vec3(1.),clamp(abs(fract(h+vec3(0.,.667,.333))*6.-3.)-1.,0.,1.),.94)
 k_=NHU(h_.x)*k_.x+NHU(h_.y)*k_.y+NHU(h_.z)*k_.z;`:'')+(n==3?`float a_=.30*sin(uTime*.23+vAw.x*.16+vAw.y*.30)+.16*sin(uTime*.11-vAw.x*.33),c_=cos(a_),s_=sin(a_)*.57735,g_=(k_.x+k_.y+k_.z)*.33333*(1.-c_);k_=max(k_*c_+vec3(k_.z-k_.y,k_.x-k_.z,k_.y-k_.x)*s_+g_,0.);`:'')+`totalEmissiveRadiance+=nbC*k_*re_*uNk*uNight;}`;
const HEAD='varying vec4 vPk;''')
    rep("  if(U.mz&&(kind=='solid'","  if(U.nb&&(kind=='solid'||kind=='hq')){s.vertexShader=s.vertexShader.replace(HOLE,HOLE+'\\nattribute vec4 _night;varying vec3 vNl;').replace('#include <begin_vertex>','#include <begin_vertex>\\nvNl=_night.rgb;');f=f.replace(HOLE,HOLE+'\\nvarying vec3 vNl;uniform float uNk;').replace('#include <emissivemap_fragment>','#include <emissivemap_fragment>').replace('#include <lights_physical_fragment>',NITE(U.nb)+'\\n#include <lights_physical_fragment>').replace('#include <normal_fragment_begin>','vec3 nbC=diffuseColor.rgb;\\n#include <normal_fragment_begin>')}\n   if(U.mz&&(kind=='solid'")
    rep("+(U.mz?'mz':'')+","+(U.mz?'mz':'')+(U.nb?'nb'+U.nb:'')+");rep("...(P.or?{or:P.or}:{}),","...(P.or?{or:P.or}:{}),...(P.nb?{nb:P.nb,uNk:{value:P.nk||1}}:{}),")
# pd: how high the wind piles dust against a piece (1 as before), and how dusty its lower edge gets
if 'U.pd' not in art:
    import re as re_
    k_=re_.findall(r"dusty\(s\)(?=[;}])",art);o_=art
    if len(k_)!=1:sys.exit('does not fit: dusty(s)')
    art=re_.sub(r"dusty\(s\)(?=[;}])",lambda m:"{dusty(s);if(U.pd!=null)s.fragmentShader=s.fragmentShader.replace('b*.80)','b*'+(.8*U.pd).toFixed(3)+')').replaceAll('b*.8)','b*'+(.8*U.pd).toFixed(3)+')')}",art)
    rep("+(U.mz?'mz':'')+","+(U.mz?'mz':'')+(U.pd??'')+")
    rep("...(P.nb?{nb:","...(P.pd!=null?{pd:P.pd}:{}),...(P.nb?{nb:")
    q=open(S+'/root.js').read()
    for a,b in(("piece(P){this.still(P.id,P.far,[{p:{x:P.x,z:P.z},r:P.r,s:P.s||1}],true);","piece(P){this.still(P.id,P.far,[{p:{x:P.x,z:P.z},r:P.r,s:P.s||1}],true);if(P.pd!=null&&this.kinds[P.id])this.kinds[P.id].pd=P.pd;"),("uniforms:{uH:{value:this.hr.texture},uS:{value:1}}","uniforms:{uH:{value:this.hr.texture},uS:{value:1},uPd:{value:1}}"),("uniform float uS;float s2","uniform float uS,uPd;float s2"),("dr/dw*k","dr/dw*k*uPd"),("this.am.uniforms.uS.value=k.half;","this.am.uniforms.uS.value=k.half;this.am.uniforms.uPd.value=k.pd??1;")):
        if q.count(a)!=1:sys.exit('root.js does not fit: '+a[:60])
        q=q.replace(a,b)
    ROOT=q
