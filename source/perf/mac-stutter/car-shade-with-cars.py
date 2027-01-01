#!/usr/bin/env python3
"""car-shade-with-cars.py <site> [undo]: needs shade-with-people.py first (undo in reverse order). The shade of distant cars comes with them.
Before: distant cars fade in over 2 s, but all their shade was there at full strength at once (seen on a Mac: a dark shadow under a car still see-through, about half a second).
Now: the soft shade under them grows with the car; near and wide shadows are switched on once the car is half there. Detailed cars and the car you drive are left alone.
Without the fade (?pop=old) nothing changes."""
import sys
E=[('app.js',"enter(c.root,2);farCars=c;","{const q=[];c.root.traverse(o=>{if(o.castShadow)q.push(o)});enter(c.root,2,e=>{c.in_=e});if(c.in_<.5){for(const o of q)o.castShadow=false;halfIn(c).then(async()=>{for(const o of q){o.castShadow=true;await next()}})}}farCars=c;"),
('app.js',"const me=r==rig&&r;W.push([i,","const me=r==rig&&r;if(r||!(farCars?.in_<.5))W.push([i,"),
('app.js',"for(const q of extra)W.push([q.i,q.x,q.z,q.h]);","if(!(farCars?.in_<.5))for(const q of extra)W.push([q.i,q.x,q.z,q.h]);"),
('app.js',"L.push([i,x,z,me?S.h:q.h,w,","L.push([i,x,z,me?S.h:q.h,r?w:w*(farCars?.in_??1),")]
S={}
U='undo' in sys.argv[2:]
p=sys.argv[1]+'/app.js'
if 'const halfIn=' not in open(p,encoding='utf8').read():sys.exit('shade-with-people.py is not in there, nothing written')
for f,a,b in (reversed(E) if U else E):
    if U:a,b=b,a
    p=sys.argv[1]+'/'+f
    if p not in S:S[p]=open(p,encoding='utf8',newline='').read()
    if S[p].count(a)!=1:sys.exit(f'{f}: found {S[p].count(a)} times, nothing written: {a[:60]}')
    S[p]=S[p].replace(a,b)
for p,s in S.items():open(p,'w',encoding='utf8',newline='').write(s)
print('undone' if U else 'done')
