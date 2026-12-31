#!/usr/bin/env python3
"""shade-with-people.py <site> [undo]: people's shade comes with them. Fits with or without people-first.py; if both go in, this one after it (undo in reverse order).
Before: people fade in over 1.6 and 1.2 s, but their shadows were at full strength after a few frames, and so was the dark under those lying at Paraluna.
Seen on a Mac: soft dark patches on the ground about 0.3 s before the people.
Now: the dark under lying people fades in with them. Shadows, near and wide, are switched on once the people are half there.
Without the fade (?pop=old) nothing changes."""
import sys
E=[('app.js',"let life=null,lifeM=null;","const halfIn=async o=>{const t=performance.now();while(o.in_<.5&&performance.now()-t<20000)await next()};let life=null,lifeM=null;"),
('app.js',"enter(l.group,1.6);","enter(l.group,1.6,e=>{l.in_=e});"),
('app.js',"life=l;root_.folk([l.pn,l.pf,l.bn,l.bf]);","life=l;await halfIn(l);root_.folk([l.pn,l.pf,l.bn,l.bf]);"),
('app.js',"enter(f.group,1.2);","const fsh=f.mesh.flat().filter(m=>m.castShadow);enter(f.group,1.2,e=>{f.in_=e;f.dark.material.uniforms.uIn.value=e});"),
('app.js',"await prepare(f.group,1);","await prepare(f.group,1);if(f.in_<.5)for(const m of fsh)m.castShadow=false;"),
('app.js',"l.folk=f;root_.folk(f.mesh.flat())","l.folk=f;await halfIn(f);for(const m of fsh)if(!m.castShadow){m.castShadow=true;await next()}root_.folk(f.mesh.flat())"),
('lying.js',"blendDst:THREE.OneMinusSrcAlphaFactor,vertexShader:'attribute vec4 iS,iT;","blendDst:THREE.OneMinusSrcAlphaFactor,uniforms:{uIn:{value:1}},vertexShader:'attribute vec4 iS,iT;"),
('lying.js',"varying float k;void main(){float r=pow(","varying float k;uniform float uIn;void main(){float r=pow("),
('lying.js',"k*smoothstep(1.2,.35,r))","uIn*k*smoothstep(1.2,.35,r))")]
S={}
for f,a,b in (reversed(E) if 'undo' in sys.argv[2:] else E):
    if 'undo' in sys.argv[2:]:a,b=b,a
    p=sys.argv[1]+'/'+f
    if p not in S:S[p]=open(p,encoding='utf8',newline='').read()
    if S[p].count(a)!=1:sys.exit(f'{f}: found {S[p].count(a)} times, nothing written: {a[:60]}')
    S[p]=S[p].replace(a,b)
for p,s in S.items():open(p,'w',encoding='utf8',newline='').write(s)
print('undone' if 'undo' in sys.argv[2:] else 'done')
