#!/usr/bin/env python3
# install.py <site> [undo]: same picture, less work for the graphics chip. See README.md
#  1. the ground is drawn after everything else, so its pixels hidden behind cars, art and people are never shaded
#     (the sky stays first: drawing it last is slower on Apple chips)
#  2. switched-off lamps are skipped in every lit shader (lampsoff.js), computers only
import sys,os,shutil
a=sys.argv[2:];site=sys.argv[1];undo='undo' in a;here=os.path.dirname(os.path.abspath(__file__))
E=[('world.js',"o.receiveShadow=true;return{mesh:o,u,make};","o.receiveShadow=true;o.renderOrder=900;m.depthFunc=THREE.LessDepth;return{mesh:o,u,make};")]
A="RE_Direct( directLight, geometryPosition')}\n";IMP="import {lampsOff} from './lampsoff.js';"
E+=[('app.js',A,A+"if(!low)lampsOff(THREE);\n"),('app.js',"",IMP)]
T={}
for f,x,y in E:
    if f not in T:T[f]=open(os.path.join(site,f),encoding='utf8',newline='').read()
    s=T[f]
    if x=="" or y=="":   # the import line, at the very start of app.js
        z=x or y
        if undo:assert s.startswith(z),f;s=s[len(z):]
        else:assert not s.startswith(z),f;s=z+s
    else:
        if undo:x,y=y,x
        assert s.count(x)==1,(f,x[:60],s.count(x));s=s.replace(x,y)
    T[f]=s
for f,s in T.items():open(os.path.join(site,f),'w',encoding='utf8',newline='').write(s)
p=os.path.join(site,'lampsoff.js')
if undo:os.remove(p)
else:shutil.copy(os.path.join(here,'lampsoff.js'),p)
print('undone' if undo else 'installed',', '.join(T),'+ lampsoff.js')
