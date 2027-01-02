#!/usr/bin/env python3
# python3 variety.py <site folder>   optional, once, after more.py. Before the size patch.
# With three times as many people the same ten characters meet more often. Here every person's clothes get their own colour:
# the hue of the cloth (not skin, not hair) is turned by an amount that belongs to that person. About a third keep the original colours.
import sys
S=sys.argv[1].rstrip('/')+'/';p=open(S+'people.js',encoding='utf-8').read()
if 'hueT(' in p:sys.exit('already in')
def one(t,o,w,c=1):
    if t.count(o)!=c:sys.exit('not found %d: %s'%(t.count(o),o[:110]))
    return t.replace(o,w)
# the far bodies had no cloth mask: they read it from the same picture the nearer ones use
p=one(p,"const m=new THREE.MeshStandardMaterial({map:T[0],normalMap:l<2?T[1]:null,","const tK={value:T[1]},m=new THREE.MeshStandardMaterial({map:T[0],normalMap:l<2?T[1]:null,")
p=one(p,"Object.assign(s.uniforms,{tM:{value:this.tex},tV:{value:this.lt},...u,...this.hold(pi),...FAN_U});","Object.assign(s.uniforms,{tM:{value:this.tex},tV:{value:this.lt},tK,...u,...this.hold(pi),...FAN_U});")
p=one(p,"vec4 nT;float gF;float hh(vec2 p)","vec4 nT;float gF;uniform sampler2D tK;vec3 hueT(vec3 c,float s){float r=fract(s*17.317);if(r<.34)return c;float a=(r-.34)/.66*5.2+.55,co=cos(a),si=sin(a);vec3 k=vec3(.57735);return c*co+cross(k,c)*si+k*dot(k,c)*(1.-co);}float hh(vec2 p)")
p=one(p,"diffuseColor.rgb*=mix(vec3(1.),vT,nT.w);`:'float roughnessFactor=.88;')","diffuseColor.rgb=mix(diffuseColor.rgb,max(hueT(diffuseColor.rgb,vX.w),0.)*vT,nT.w);`:'float roughnessFactor=.88;{float kw=texture2D(tK,vMapUv).w;diffuseColor.rgb=mix(diffuseColor.rgb,max(hueT(diffuseColor.rgb,vX.w),0.)*vT,kw);}')")
open(S+'people.js','w',encoding='utf-8').write(p);print('clothes: own colours in')
