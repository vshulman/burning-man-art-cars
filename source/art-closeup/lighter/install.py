# python3 install.py <site folder> : after batch6 (it brings the depth-first option). Fourteen close-ups without the triangles nobody can see, and for nine of them depth drawn first (`pre:1`). Same pictures, less work. Safe to run again.
import sys,os,shutil
S=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));t=open(S+'/art.js',encoding='utf8').read()
for i in'big-rig-jig black-rock-lighthouse church-trap trojan-horse pulse-and-bloom raygun-gothic-rocketship red-hood tree-of-tenere ursa-mater'.split():
    o="{id:'%s',"%i
    if t.count(o)!=1:sys.exit('does not fit, nothing written: '+i)
    if o+'pre:' not in t:t=t.replace(o,o+'pre:1,')
o='P.hi.add(o);if(P.pre){'
if o in t:t=t.replace(o,"P.hi.add(o);if(P.pre&&k!='leaf'&&k!='glow'){")
elif "if(P.pre&&k!='leaf'" not in t:sys.exit('does not fit, nothing written: depth first')
for f in sorted(os.listdir(H+'/models/art')):shutil.copyfile(f'{H}/models/art/{f}',f'{S}/models/art/{f}')
open(S+'/art.js','w',encoding='utf8').write(t);print('ok, art.js and close-up models')
