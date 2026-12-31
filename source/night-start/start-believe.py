#!/usr/bin/env python3
"""BELIEVE, which the opening picture shows behind the car, is read while the loading picture still shows and its shaders are built with those of the car,
so that it stands there when the start screen opens instead of 2 to 4 s later. The page waits at most 0.4 s longer for it than for the car: if it is late it fades in as before.
Only for the plain start. python3 start-believe.py <site folder> [undo], after start-art.py. Writes nothing if a line has moved."""
import sys,os
site=sys.argv[1];undo=len(sys.argv)>2 and sys.argv[2]=='undo'
NEW="art=new Art({R,scene,world,low,model,parse,views,fl,gl:GL_,prepare});art.onPiece=P=>root_.piece(P);"
E=[('app.js',NEW,"if(!art){"+NEW+"}"),
('app.js',"const[g,w,mg]=await Promise.all([A,B,F]);","// what stands behind the car in the opening picture: its pictures are read while the car is on its way\n const seen=link.home&&pace.early&&PIECES.find(P=>P.id=='believe');if(seen){"+NEW+"art.pic1=art.pics();art.pic1.catch(()=>{});ahead('models/art/believe_far.json')}\n const[g,w,mg]=await Promise.all([A,B,F]);"),
('app.js',"await Promise.all([w0,...b,...pics])}","let sn;if(seen){art.world=world;sn=art.open(seen)}await Promise.all([w0,...b,...pics]);if(sn)await Promise.race([sn,nap(400)])}"),
('art.js',"async load(from,home){await this.pics();","// one piece before the page is up\n async open(P){this.seen=P;try{await this.pic1;await this.one(P)}catch(e){console.error(P.id,e);P.G=null}}\n async load(from,home){await(this.pic1||this.pics());"),
('art.js',"const L=PIECES.slice().sort((a,b)=>far(a)-far(b));","const L=PIECES.filter(P=>!P.G).sort((a,b)=>far(a)-far(b));"),
('art.js',"this.first=L.slice(0,2);pace.first=new Set()","this.first=L.slice(0,this.seen?.G?1:2);pace.first=new Set(this.seen?.G?[this.seen.G]:[])"),
('art.js',"await this.prepare?.(P.far,1);P.far.visible=true;P.near.visible=false;if(pop=='fade')enter(","const quick=pace.fast;if(!quick)await this.prepare?.(P.far,1);P.far.visible=true;P.near.visible=false;if(pop=='fade'&&!quick)enter("),
]
src={};bad=[]
for f,a,b in E:
    p=os.path.join(site,f);src.setdefault(f,open(p,encoding='utf8',newline='').read());x,y=(b,a) if undo else (a,b)
    if not undo and b in src[f]: bad.append(f+' already has it');continue
    if src[f].count(x)!=1: bad.append(f'{f}: found {src[f].count(x)} times: {x[:80]}');continue
    src[f]=src[f].replace(x,y)
if bad: print('NOTHING WRITTEN');print('\n'.join(bad));sys.exit(1)
for f,s in src.items(): open(os.path.join(site,f),'w',encoding='utf8',newline='').write(s)
print('undone' if undo else 'installed',len(E),'edits')
