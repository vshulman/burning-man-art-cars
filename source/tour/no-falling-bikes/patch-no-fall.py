#!/usr/bin/env python3
# python3 patch-no-fall.py <site> [undo]: parked bikes no longer fall over. One that a car is about to reach dissolves just before, and is back once nobody looks. After rain the stranded bikes stand.
# bikes.js is replaced (bikes-before.js is the old one), exact text swaps in world.js and night.js. Writes nothing if anything has moved. Order: anywhere after the shared site's bikes.js is in, before playa-size/patch-size.py
import sys,os
H=os.path.dirname(os.path.abspath(__file__));rd=lambda p:open(p,encoding='utf8').read()
E={'world.js':[
 ("const fix=m=>{if(mats[m.name])return mats[m.name];","const fix=(m,bk='')=>{const id=m.name+bk;if(mats[id])return mats[id];if(bk)m=m.clone();"),
 ("return mats[m.name]=m};\n const inst=","""if(bk){const o=m.onBeforeCompile,k=m.customProgramCacheKey();m.onBeforeCompile=(s,r)=>{o(s,r);s.vertexShader=s.vertexShader.replace(/void main\\(\\)\\s*\\{/,'attribute float aF;varying float vBf;\\nvoid main(){vBf=aF;');s.fragmentShader=s.fragmentShader.replace(/void main\\(\\)\\s*\\{/,'varying float vBf;\\nvoid main(){if(vBf<.995&&fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))>=vBf)discard;')};m.customProgramCacheKey=()=>k+'bk'}return mats[id]=m};
 // bikes: aF is how much of each one is there (bikes.js)
 const part=(g,n)=>{const b=new THREE.BufferGeometry();b.index=g.index;Object.assign(b.attributes,g.attributes);b.groups=g.groups;b.boundingBox=g.boundingBox;b.boundingSphere=g.boundingSphere;b.setAttribute('aF',new THREE.InstancedBufferAttribute(new Float32Array(n).fill(1),1));return b};
 const inst="""),
 ("fix(own[o.material.name]||o.material);for(const s of S)","fix(own[o.material.name]||o.material,name=='bike'?'~':'');for(const s of S)"),
 ("new THREE.InstancedMesh(o.geometry,m,s.length)","new THREE.InstancedMesh(name=='bike'?part(o.geometry,s.length):o.geometry,m,s.length)")],
 'night.js':[("p.lean=wet&&p.sd&&p.fall?1.28:.16","p.lean=.16")]}
site=sys.argv[1];undo='undo' in sys.argv[2:];out={};bad=0
a,b=rd(H+'/bikes-before.js'),rd(H+'/bikes.js');a,b=(b,a) if undo else (a,b)
if rd(site+'/bikes.js')!=a: print('MOVED bikes.js');bad=1
out['bikes.js']=b
for f,L in E.items():
    s=rd(os.path.join(site,f))
    for x,y in (L[::-1] if undo else L):
        if undo:x,y=y,x
        if s.count(x)!=1: print('MOVED',f,s.count(x),x[:80]);bad=1
        s=s.replace(x,y)
    out[f]=s
if bad: sys.exit('nothing written')
for f,s in out.items(): open(os.path.join(site,f),'w',encoding='utf8').write(s)
print('undone' if undo else 'done')
