#!/usr/bin/env python3
"""The art next to the default start (the flowers) loads before all other art, so that it is there when the ride starts.
Art.load() put it far back, because the start screen looks the other way: 34 to 38 s after the start screen on a Mac.
Only for the plain start; links to a car, place or time load in the same order as before.
python3 start-art.py <site folder> [undo]. Needs install.py (link.home). Before or after smoother/install.py. Writes nothing if a line has moved."""
import sys,os
site=sys.argv[1];undo=len(sys.argv)>2 and sys.argv[2]=='undo'
E=[('app.js',"F=[()=>art.load(foc),loadFar","F=[()=>art.load(foc,link.home),loadFar"),
('art.js',"async load(from){await this.pics();","async load(from,home){await this.pics();"),
('art.js',"const L=PIECES.slice().sort((a,b)=>far(a)-far(b));","const L=PIECES.slice().sort((a,b)=>far(a)-far(b));\n  // the ride starts next to one piece, behind the back of the opening camera: that one goes before all others, then the piece the opening picture shows\n  if(home){const d=P=>Math.hypot(P.x-home.x,P.z-home.z),P=L.reduce((a,b)=>d(b)<d(a)?b:a);if(d(P)<60){L.splice(L.indexOf(P),1);__FIRST__}}"),
# its detailed version too, before those of the pieces around it
('art.js',"this.list.push(P);this.onPiece&&this.onPiece(P)}","this.list.push(P);this.onPiece&&this.onPiece(P);if(this.first?.[0]==P)this.want(P)}"),
('art.js',"P.G=G;P.near=new THREE.Group();","P.G=G;if(this.first?.includes(P))pace.first.add(G);P.near=new THREE.Group();"),
# shaders are built three at a time on a Mac or phone, the newest first, so what asks first came last. Not this piece
('load.js',"const[a,r]=JOBS.pop();","const i=pace.first?JOBS.findIndex(j=>urgent(j[0][3])):-1,[a,r]=i<0?JOBS.pop():JOBS.splice(i,1)[0];"),
('load.js',"const JOBS=[];let busy=0;","const JOBS=[];let busy=0;// pace.first: a set of things that go before all others, with everything in them\nexport const urgent=o=>{for(;o;o=o.parent)if(pace.first.has(o))return true;return false};"),
# another mesh of the same kind may be waiting on its behalf
('ahead.js',"if(!J.length)return Promise.resolve();for(const j of J)","if(!J.length)return Promise.resolve();if(pace.first&&urgent(root))for(const j of J){pace.first.add(j[2]);j[0]=-5e4}for(const j of J)"),
('ahead.js',"this.wait.length&&this.open<40)","this.wait.length&&(this.open<40||this.wait[0][0]<-4e4))"), # nor does it wait until forty others are done
('ahead.js',"import {prebuild,gate} from './load.js';","import {prebuild,gate,pace,urgent} from './load.js';"),
# now a piece can be there while "Loading playa..." still shows: its text would lie on top of that and replace the keys. On computers it waits for the end of the caption (phones have room)
('index.html',"body:has(#art.on) #keys{visibility:hidden}","body:has(#art.on):not(:has(#lpl.on)) #keys{visibility:hidden}@media not all and (pointer:coarse){body:has(#lpl.on) #art{opacity:0}}"),
]
FIRST="L.unshift(P);this.first=L.slice(0,2);pace.first=new Set()"
src={};bad=[]
for f,a,b in E:
    b=b.replace('__FIRST__',FIRST)
    p=os.path.join(site,f);src.setdefault(f,open(p,encoding='utf8',newline='').read());x,y=(b,a) if undo else (a,b)
    if not undo and b in src[f]: bad.append(f+' already has it');continue
    if src[f].count(x)!=1: bad.append(f'{f}: found {src[f].count(x)} times: {x[:80]}');continue
    src[f]=src[f].replace(x,y)
if bad: print('NOTHING WRITTEN');print('\n'.join(bad));sys.exit(1)
for f,s in src.items(): open(os.path.join(site,f),'w',encoding='utf8',newline='').write(s)
print('undone' if undo else 'installed',len(E),'edits')
