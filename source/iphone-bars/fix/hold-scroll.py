#!/usr/bin/env python3
"""hold-scroll.py <index.html>...: keeps the 62-point scroll that puts the game behind iPhone Safari's bars.
Cause, seen on real iPhones (iOS 27): the page is overflow:hidden, so Safari may treat it as not scrollable and keeps
putting it back to 0, while the script keeps asking for 62: about 100 flips a second, everything 62 points too low.
Fix: the page may scroll (overflow visible, no finger panning), the script asks at most about 3 times a second, and the picture
reaches at least 98 points below the window; turned sideways the page goes back to 0 (an iPhone 18 Pro Max reports too small a screen). Safe to run twice."""
import sys
P=[("const back=()=>{if(X.t&&Math.abs(scrollY-X.t)>.5)scrollTo(0,X.t)},",
"let at=-1e3;const back=e=>{if(Math.abs(scrollY-X.t)>.5&&(e?.type!='scroll'||performance.now()-at>300)){at=performance.now();scrollTo(0,X.t)}},"),
("X.b=on?s-62:0;","X.b=on?Math.max(s-62,98):0;"),
("addEventListener(n,back)}}","addEventListener(n,back);document.addEventListener('visibilitychange',back);setInterval(back,400)}}"),
(".under{height:auto!important;",".under,.under body{overflow:visible!important;overscroll-behavior:none;touch-action:none}\n.under{height:auto!important;")]
for p in sys.argv[1:]:
    s=open(p,encoding='utf-8').read()
    if 'let at=-1e3' in s:print(p,'already in');continue
    for a,b in P:
        if s.count(a)!=1:sys.exit(f'{p}: found {s.count(a)} times: {a}')
        s=s.replace(a,b)
    open(p,'w',encoding='utf-8').write(s);print(p,'ok')
