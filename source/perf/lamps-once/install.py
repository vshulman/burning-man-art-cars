#!/usr/bin/env python3
# install.py <site> [undo]: shaders built ahead for a car that already stands in the scene no longer count its lamps twice. See README.md
import sys,os
f=os.path.join(sys.argv[1],'load.js');s=open(f,encoding='utf8',newline='').read()
E=[("function build(R,scene,[cam,target],o,solo){","""// compile() counts the lamps of the scene and then those of o. What is already in the scene would have its lamps counted twice, and get shaders nobody ever draws with
const once=(o,scene)=>{if(o==scene||/[?&]lamps=2\\b/.test(location.search))return o;let r=o;while(r.parent)r=r.parent;return r==scene?{traverseVisible(){},traverse:f=>o.traverse(f)}:o};
function build(R,scene,[cam,target],o,solo){"""),("of[...R.compile(o,cam,scene),","of[...R.compile(once(o,scene),cam,scene),")]
if sys.argv[2:]==['undo']:E=[(b,a)for a,b in E]
for a,b in E:
    n=s.count(a)
    if n!=1:sys.exit(f'load.js: expected 1, found {n}: {a[:80]}')
    s=s.replace(a,b)
open(f,'w',encoding='utf8',newline='').write(s);print('undone' if sys.argv[2:] else 'installed')
