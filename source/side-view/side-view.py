# Default driving view on computers: behind the car and off to one side. Usage: python3 side-view.py <site folder>
# Checks every spot first and changes nothing if one is missing.
import sys,os
f=os.path.join(sys.argv[1],'app.js');s=open(f,encoding='utf-8').read()
E=[
("ang:2,lead:0,","ang:2,lead:0,q:.55,up:.09,"),
("const VIEWS=['Showcase','Cinematic','Behind','Driver’s seat'];",
 "// computers start behind the car and off to one side (4, Default), phones straight behind (2). cc.q: how far to the side, cc.up: how much higher, both in radians\nconst VIEWS=['Showcase','Cinematic','Behind','Driver','Default'],VORD=touch?[0,1,2,3]:[4,0,1,2,3],HOME=touch?2:4;"),
("const want=show?lerp(1.98,.42,busy):0;",
 "const qv=state.view==4,sw=clamp(wide/1.6,.45,1);\n   // off to the side: aims ahead of the car, so the way ahead stays in the picture. It comes in a little when you steer to the side the picture shows less of\n   const want=qv?cc.q*sw*(1-.35*clamp(-S.st*cc.side/.4,0,1)):show?lerp(1.98,.42,busy):0;"),
("pit=cc.pitch*(show?.62:1);","pit=cc.pitch*(show?.62:1)+(qv?cc.up:0);"),
("cc.lead+=(clamp(v,-4,12)*(show?.26:.06)-cc.lead)","cc.lead+=((qv?cc.d*.34*sw*Math.max(0,Math.cos(cc.yaw)):0)+clamp(v,-4,12)*(show?.26:.06)-cc.lead)"),
("[cc.side*1.98,-cc.side*1.98,0,.6,-.6],cc.d*1.15,cam.position);state.view=touch?2:0;","[cc.side*cc.q,-cc.side*cc.q,0,1.98,-1.98],cc.d*1.15,cam.position);state.view=HOME;"),
("cc.ang=touch?0:1.98;cc.lead=0;","cc.ang=touch?0:cc.q;cc.lead=0;"),
("state.view=touch?2:0;showCamera();canvas","state.view=HOME;showCamera();canvas"),
("state.view=(state.view+1)%4;","state.view=VORD[(VORD.indexOf(state.view)+1)%VORD.length];"),
("...(state.view?{turn:w+.22}:{side:w})};\n  if(!state.view)cc.side=C.sf||(C.view[2]<0?-1:1);",
 "...(state.view==4?{side:-SD*w,turn:-SD*cc.q}:state.view?{turn:w+.22}:{side:w})};\n  if(!state.view||state.view==4)cc.side=SD;"),
("const A=everyCar(),tall=innerWidth<innerHeight,","const SD=C.sf||(C.view[2]<0?-1:1),A=everyCar(),tall=innerWidth<innerHeight,"),
]
for a,b in E:
 n=s.count(a)
 if n!=1:sys.exit(f'{n} places for: {a[:90]}')
g=os.path.join(sys.argv[1],'link.js');l=open(g,encoding='utf-8').read()
L=[("(p.side??.22)","(p.side??(drive&&!touch?-sd*.4:.22))"),
("-(c.sf||(c.view[2]<0?-1:1))*1.98)","-sd*.55)"),
("let first=null;for(const pass of[1,0])","const sd=c.sf||(c.view[2]<0?-1:1);let first=null;for(const pass of[1,0])"),
("from beside the car on a computer, from behind it on a touch screen","from behind and off to one side on a computer, from behind on a touch screen")]
for a,b in L:
 if l.count(a)!=1:sys.exit('link.js: no single place for: '+a)
for a,b in L:l=l.replace(a,b)
for a,b in E:s=s.replace(a,b)
open(g,'w',encoding='utf-8').write(l)
open(f,'w',encoding='utf-8').write(s);print('ok',len(E),'edits')
