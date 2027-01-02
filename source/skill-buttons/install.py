#!/usr/bin/env python3
"""python3 install.py <site> [undo] : real controls for the car's action buttons. Checks every spot first, writes nothing if one has changed."""
import sys,os,shutil
S=sys.argv[1];undo='undo' in sys.argv[2:];H=os.path.dirname(os.path.abspath(__file__));p=lambda f:os.path.join(S,f)
IMP="import {noise3} from './noise3.js';\n";A=".hidden=!C.lasers);syncTools();setCarLights()}"
E=[('app.js',IMP,IMP+"import {knobs} from './knobs.js';\n"),('app.js',A,".hidden=!C.lasers);knobs(C,state.sel,()=>L.night,()=>pg.g);syncTools();setCarLights()}"),
('cars.js',"act:'Change colour'","act:'Change color'"),('cars.js','Strings of colour-changing lights','Strings of color-changing lights'),('cars.js','It changes colour, so','It changes color, so'),
('index.html','<style id="mcog">','<style id="knobs">\n'+open(H+'/knobs.css').read()+'</style><style id="mcog">'),
('index.html','<link rel="modulepreload" href="garage.js">','<link rel="modulepreload" href="garage.js"><link rel="modulepreload" href="knobs.js">')]
T={f:open(p(f),encoding='utf8').read() for f in('app.js','index.html','cars.js')}
for f,a,b in E:
    if undo:a,b=b,a
    if T[f].count(a)!=1 or not undo and 'knobs.js' in open(p(f),encoding='utf8').read():sys.exit(f'STOP, nothing written: {f}: {a[:70]!r} found {T[f].count(a)} times, or already in')
    T[f]=T[f].replace(a,b)
for f in T:open(p(f),'w',encoding='utf8').write(T[f])
P=[x for x in os.listdir(H+'/tex')]
for s,d in[(H+'/knobs.js','knobs.js')]+[(H+'/tex/'+x,'tex/'+x) for x in P]:
    os.remove(p(d)) if undo else shutil.copy(s,p(d))
print('undone' if undo else 'installed')
