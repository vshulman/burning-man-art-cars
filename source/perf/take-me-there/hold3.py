#!/usr/bin/env python3
"""hold3.py <site before the size patch, with hold2.py in it> [undo]. "Take me there": the picture never opens on an empty spot. After the usual limit (8 s, phones 9, right after Drive 12) it
stays dark only while nothing of the chosen piece can be seen yet, at most 30 s in all, and opens at once if the piece can't be loaded. No new words. Changes app.js and art.js, writes nothing if a line moved."""
import sys,os
S=sys.argv[1];U='undo' in sys.argv[2:]
E={'art.js':[
 ("for(let P;P=L.shift();){try{await this.one(P)}catch(e){console.error(P.id,e)}await next();await l.go()}","for(let P;P=L.shift();){try{await this.one(P)}catch(e){P.no=1;console.error(P.id,e)}await next();await l.go()}"),
 ("if(q>=0)this.one(P).catch(e=>console.error(P.id,e))}","if(q>=0)this.one(P).catch(e=>{P.no=1;console.error(P.id,e)})}"),
 ("  this.todo=L;if(early){","  // someone jumped to a piece before this list was there: that one goes first\n  if(this.goal&&L.includes(this.goal)){L.splice(L.indexOf(this.goal),1);L.unshift(this.goal)}\n  this.todo=L;if(early){"),
],'app.js':[
 ("{pace.first=base_&&base_[0];base_=null;","{pace.first=base_&&base_[0]||new Set();base_=null;"),
 (" base_=base_||[pace.first];"," // is the piece itself there, in any of its versions? no: it could not be loaded, so nobody waits for it\n const here=P=>!gate.on||p.no||!!P&&[P.far,P.near,P.hi].some(g=>g.visible&&g.children.length&&!miss({G:g}));let wait=true;\n base_=base_||[pace.first];"),
 ("try{while(on()&&performance.now()-t0<max){","try{while(on()&&performance.now()-t0<(wait?30000:max)){"),
 ("left=P?miss(P):99;","left=P?miss(P):99;wait=!here(P);"),
]}
out={}
for f,L in E.items():
    t=open(os.path.join(S,f),encoding='utf-8').read()
    for a,b in L:
        if U:a,b=b,a
        if t.count(a)!=1: sys.exit(f"{f}: {t.count(a)}x {a[:70]!r}, nothing written")
        t=t.replace(a,b)
    out[f]=t
for f,t in out.items(): open(os.path.join(S,f),'w',encoding='utf-8').write(t)
print('undone' if U else 'installed')
