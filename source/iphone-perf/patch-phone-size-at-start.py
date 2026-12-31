#!/usr/bin/env python3
"""patch-phone-size-at-start.py <site folder> [undo]: a phone's resolution follows the page's real size, not the size at the first moment.
Before: dprCap was worked out once, when the script started. In the Claude app the page seems to be larger at that moment (832,000 points or more), so the cap
fell to its lowest, 1.25 instead of 2, and stayed there: with the sharpened picture 0.78 pixels a point. Seen on a phone: canvas 1.25 in the app, 2 in Safari.
Now: resize() works it out again when the page's area has changed by more than 15% (not for the address bar). Computers run the same lines (their cap is fixed).
Works with or without patch-phone-sharp-climb.py."""
import sys
P=[("let dprCap=low?Math.min(2,Math.max(1.25,Math.sqrt(1.3e6/(innerWidth*innerHeight))))*(back?.8:1):1.75,",
 "let capA=innerWidth*innerHeight;const capOf=()=>low?Math.min(2,Math.max(1.25,Math.sqrt(1.3e6/capA)))*(back?.8:1):1.75;let dprCap=capOf(),"),
("function resize(){","function reCap(){const a=innerWidth*innerHeight;if(!low||!a||Math.abs(a/capA-1)<.15)return;capA=a;const c=capOf(),d=devicePixelRatio||1,k=Math.min(d,c)/Math.min(d,dprCap);dprCap=c;if(k!=1){auto_.cap=9;if(maxed&&was)was.dpr*=k;if(!qv('res'))dpr*=k}}\nfunction resize(){reCap();")]
f=sys.argv[1]+'/app.js';s=open(f,encoding='utf8').read();undo=sys.argv[2:]==['undo']
for a,b in (P[::-1] if undo else P):
    if undo:a,b=b,a
    if s.count(a)!=1:sys.exit(f'found {s.count(a)} times, nothing written: {a[:70]}')
    s=s.replace(a,b)
open(f,'w',encoding='utf8').write(s);print('undone' if undo else 'done')
