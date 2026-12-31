#!/usr/bin/env python3
"""people-first.py <site> [undo]: after install.py and start-whole.py. A shadow waits for its thing, and people do not wait behind everything else.
Before: the gate in load.js held back a new thing's picture but not its shadow, so on a slow machine people's shadows lay on the ground without them
(real iPhone 14: 4 s in one drive, at least 20 s in another). They were last in line because each other new shader is followed by a pause.
Now: no shadow for a thing that is still held back. People and bikes (userData.first) take the next free turn, without the pause. Still one build at a time."""
import sys
E=[('load.js',"WANT=new Set();export const gate=","WANT=new Set(),HELD=new WeakSet();export const gate="),
('load.js',"if(sc!==scene||FINE.has(m))return old.call(R,cam,sc,geo,m,o,grp);if(pace.fast","if(sc===null&&HELD.has(o.material)&&!FINE.has(o.material))return;if(sc!==scene||FINE.has(m))return old.call(R,cam,sc,geo,m,o,grp);HELD.add(m);if(pace.fast"),
('load.js',"ASKED.add(m);gate.ask.push(o)}","ASKED.add(m);o.userData.first?gate.ask.unshift(o):gate.ask.push(o)}"),
('load.js',"if(gate.busy||performance.now()<gate.free||WANT.size&&!WANT.has(m))return;","if(gate.busy||!o.userData.first&&(performance.now()<gate.free||WANT.size&&!WANT.has(m)))return;"),
('app.js',"enter(l.group,1.6);scene.add(l.group);","enter(l.group,1.6);l.group.traverse(o=>{o.userData.first=1});scene.add(l.group);"),
('app.js',"scene.add(f.group);l.folk=f;","f.group.traverse(o=>{o.userData.first=1});scene.add(f.group);l.folk=f;")]
S={}
for f,a,b in E:
    if 'undo' in sys.argv[2:]:a,b=b,a
    p=sys.argv[1]+'/'+f
    if p not in S:S[p]=open(p,encoding='utf8',newline='').read()
    if S[p].count(a)!=1:sys.exit(f'{f}: found {S[p].count(a)} times, nothing written: {a[:60]}')
    S[p]=S[p].replace(a,b)
for p,s in S.items():open(p,'w',encoding='utf8',newline='').write(s)
print('undone' if 'undo' in sys.argv[2:] else 'done')
