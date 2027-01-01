#!/usr/bin/env python3
"""patch-steady-touch.py <site> [undo]: the camera doesn't jump when Safari scrolls the page under the finger.
Seen on driveplaya.com in iPhone Safari: while a finger turned the camera, it flipped between two heights with every picture.
Cause, measured on a real iPhone 18 Pro (aws/results/touch-events/t1.json): with the game behind Safari's bars the page's scroll flips between 0 and 62 points,
and clientY, which counts from the window's edge, flips with it. pageY, which counts from the page's edge, stays smooth.
Now the camera and the driving stick use pageY. Without scrolling (computers, other browsers) both are the same number."""
import sys
E=[('app.js',"if(state.mode=='drive')drag=[e.clientX,e.clientY,e.pointerId];","if(state.mode=='drive')drag=[e.pageX,e.pageY,e.pointerId];"),
('app.js',"cc.yaw-=(e.clientX-drag[0])*.005;cc.pitch=clamp(cc.pitch+(e.clientY-drag[1])*.004,.015,1.1);drag=[e.clientX,e.clientY,e.pointerId];","cc.yaw-=(e.pageX-drag[0])*.005;cc.pitch=clamp(cc.pitch+(e.pageY-drag[1])*.004,.015,1.1);drag=[e.pageX,e.pageY,e.pointerId];"),
('app.js',"y=clamp((e.clientY-r.top)/r.height*2-1,-1,1);inp.touch=true;","y=clamp((e.pageY-scrollY-r.top)/r.height*2-1,-1,1);inp.touch=true;")]
S={};U='undo' in sys.argv[2:]
for f,a,b in E:
    if U:a,b=b,a
    p=sys.argv[1]+'/'+f
    if p not in S:S[p]=open(p,encoding='utf8',newline='').read()
    if S[p].count(a)!=1:sys.exit(f'{f}: found {S[p].count(a)} times, nothing written: {a[:60]}')
    S[p]=S[p].replace(a,b)
for p,s in S.items():open(p,'w',encoding='utf8',newline='').write(s)
print('undone' if U else 'done')
