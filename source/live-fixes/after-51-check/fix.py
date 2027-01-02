"""fix.py <site>: two repairs found by the full check of 51. After people/more-dancers/more.py and skill-buttons/install-caked, before the size patch.
1. Burn night's crowd: more.py keeps a person's 28 numbers in one block (geometry._b) instead of seven lists (_a). burnnight.js still enlarged the lists and stopped.
2. Upright phones: the Lasers switch stood under the tab of the picture button. It moves to the left of the tab."""
import sys
S=sys.argv[1].rstrip('/')+'/'
def one(f,a,b):
    t=open(S+f,encoding='utf8').read();assert t.count(a)==1,(f,t.count(a),a[:80]);open(S+f,'w',encoding='utf8').write(t.replace(a,b))
t=open(S+'burn/burnnight.js',encoding='utf8').read();i=t.index('for(const m of F.mesh.flat()){const g=m.geometry,A=g._a');j=t.index('A[i]=n})',i)+len('A[i]=n})')
old=t[i:j];assert 'g.attributes[k]==b)g.setAttribute(k,n)' in old and len(old)<500,old
new="for(const m of F.mesh.flat()){const g=m.geometry,b=g._b;if(b.count>=cap)continue;const n=new THREE.InstancedInterleavedBuffer(new Float32Array(cap*28),28);n.setUsage(THREE.DynamicDrawUsage);for(let i=0;i<7;i++)g.setAttribute('i'+i,new THREE.InterleavedBufferAttribute(n,4,i*4));g._b=n"
open(S+'burn/burnnight.js','w',encoding='utf8').write(t[:i]+new+t[j:])
a='@media(pointer:coarse) and (max-height:480px){#hud .acts:has(.knob){flex-direction:row;margin-right:24px}'
one('index.html',a,'@media(pointer:coarse) and (orientation:portrait) and (max-height:799px){#hud .knob[data-knob=laser]{margin-right:46px}}'+a)
print('burn crowd and lasers switch')
# 3. The distant (simple) Dust City Diner glowed by day: its bare panels took the daylight meant for the detailed version's dusty ones, and a few far too bright pixels low at the front blinded the light glow
one('art.js',"+(U.dc?DCL+(kind=='hq'","+(U.dc?(kind=='hq'?DCL:DCL.replace('vec3(4.2,3.7,2.9)','vec3(.1,.08,.05)').replace('if(y_)','if(y_)reflectedLight.indirectDiffuse*=.75,reflectedLight.directDiffuse*=.55,'))+(kind=='hq'")
one('art.js',"reflectedLight.directSpecular=min(reflectedLight.directSpecular,vec3(12.));","'+(U.dc&&kind!='hq'?'reflectedLight.directSpecular=min(reflectedLight.directSpecular,vec3(.6));reflectedLight.indirectSpecular=min(reflectedLight.indirectSpecular,vec3(.8));reflectedLight.directDiffuse=min(reflectedLight.directDiffuse,vec3(1.5));reflectedLight.indirectDiffuse=min(reflectedLight.indirectDiffuse,vec3(1.));':'reflectedLight.directSpecular=min(reflectedLight.directSpecular,vec3(12.));')+'")
print('distant diner')
