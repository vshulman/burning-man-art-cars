#!/usr/bin/env python3
"""hold2.py <site before the size patch, with hold.py in it> [undo]. "Take me there": the chosen piece goes ahead of everything that is still loading, also when its distant version isn't there yet,
and once the piece itself is complete the art around it gets only 2 s more (phones: none). Same limits, no new words. Changes app.js and art.js, writes nothing if a line moved."""
import sys,os
S=sys.argv[1];U='undo' in sys.argv[2:]
E={'art.js':[
 ("P.G=G;if(this.first?.includes(P))pace.first.add(G);","P.G=G;if(this.first?.includes(P)||this.goal==P)pace.first.add(G);"),
 (" want(P){if(P.has)return;P.has=1;",""" // goal: the piece someone just jumped to. Until its near version is there no other starts
 rush(p){const q=this.todo?this.todo.findIndex(P=>P.x==p.x&&P.z==p.z):-1,P=q<0?PIECES.find(P=>P.x==p.x&&P.z==p.z):this.todo.splice(q,1)[0];if(!P)return;this.goal=P;if(P.hq&&!P.hOk&&!P.picsQ)P.picsQ=['_a','_b'].flatMap(k=>P.hq.map(h=>fetch('tex/hq/'+h+k+'.webp').then(r=>r.ok?r.blob():null).catch(()=>null)));if(P.G)pace.first.add(P.G);if(q>=0)this.one(P).catch(e=>console.error(P.id,e))}
 want(P){if(P.has||this.goal&&this.goal!=P&&this.goal.has!=2)return;P.has=1;"""),
 ('  try{for(let j=0;j<2;j++){for(let i=0;i<n;i++){',"  // someone waits for this piece in the dark (rush): its pictures are already on their way, and up to six get unpacked side by side\n  const pre=P.picsQ,B=[],make=(i,j)=>again(async()=>{let o=pre&&await pre[j*n+i];if(pre)pre[j*n+i]=null;if(!o){const r=await fetch('tex/hq/'+P.hq[i]+(j?'_b':'_a')+'.webp');if(!r.ok)throw Error(P.hq[i]+' '+r.status);o=await r.blob()}return createImageBitmap(o,{premultiplyAlpha:'none',colorSpaceConversion:'none',...(S<1024?{resizeWidth:S,resizeHeight:S,resizeQuality:'high'}:{})})}),bring=(i,j)=>{const at=j*n+i,to=Math.min(2*n,at+(pre?6:1));P.picsQ=null;for(let k=at;k<to;k++)if(!B[k]){B[k]=make(k%n,k/n|0);B[k].catch(()=>{})}const b=B[at];B[at]=1;return b};\n  try{for(let j=0;j<2;j++){for(let i=0;i<n;i++){"),
 ("const b=await again(async()=>{const r=await fetch('tex/hq/'+P.hq[i]+(j?'_b':'_a')+'.webp');if(!r.ok)throw Error(P.hq[i]+' '+r.status);return createImageBitmap(await r.blob(),{premultiplyAlpha:'none',colorSpaceConversion:'none',...(S<1024?{resizeWidth:S,resizeHeight:S,resizeQuality:'high'}:{})})});await next();",'const b=await bring(i,j);await next();'),
],'app.js':[
 ("let taking=null;const HOLD","let taking=null,base_=null;const HOLD"),
 ("art&&art.todo&&art.todo.sort((a,b)=>near(a)-near(b));tour.hold=true;","base_=base_||[pace.first];pace.first=new Set(base_[0]||[]);if(art){art.todo&&art.todo.sort((a,b)=>near(a)-near(b));art.rush(p)}tour.hold=true;let own=0;"),
 ("ms=pace.ms;let seen=0,top=0,bad=0;","ms=pace.ms;let seen=0,top=0,bad=0,left=99;"),
 ("bad=L.reduce((n,q)=>n+miss(q),0);","left=P?miss(P):99;bad=L.reduce((n,q)=>n+miss(q),0);"),
 ("all=parts.reduce((a,c)=>a+c)/parts.length;\n","all=parts.reduce((a,c)=>a+c)/parts.length;if(parts[2]&&parts[3]&&P.has==2&&!left)own=own||performance.now();else own=0;\n"),
 ("   if(all>.999){if(++seen>2)break}else seen=0}}","   if(all>.999||own&&performance.now()-own>(low?0:2000)){if(++seen>2)break}else seen=0}}"),
 ("if(taking==me){taking=null;","if(taking==me||!taking){pace.first=base_&&base_[0];base_=null;if(art){if(art.goal)art.goal.picsQ=null;art.goal=null}}if(taking==me){taking=null;"),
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
