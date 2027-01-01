#!/usr/bin/env python3
"""The default start a little further from BELIEVE, seen from the other side: open playa behind the car on the start screen, so no large piece is missing there while it loads.
The flowers and the Man are ahead as before. With a new loading picture (poster-2.webp). Links that name a scene are untouched.
python3 move-start.py <site folder> [undo], after install.py, before or after start-art.py and playa-size/patch-size.py. Without start-believe.py. Writes nothing if a line has moved."""
import sys,os,shutil
site=sys.argv[1];undo=len(sys.argv)>2 and sys.argv[2]=='undo';H=os.path.dirname(os.path.abspath(__file__))
M=".multiply(new V3(1,1,link.home&&C.id=='golden-mean'&&Math.hypot(S.pos.x-link.home.x,S.pos.z-link.home.z)<3?-1:1))"
E=[('link.js',"where(touch?'80,-62,217':'80,-62,239')","where(touch?'128,-28,183,135':'122,-52,186,135')"),
('app.js',"// at the default start the snail is seen from its other side: that way BELIEVE stands behind it, and the flowers and the Man ahead\nconst showView=()=>new V3(...C.view)"+M,"const showView=()=>new V3(...C.view)"),
]
src={};bad=[]
if not undo and 'async open(P)' in open(os.path.join(site,'art.js'),encoding='utf8').read():bad.append('start-believe.py is installed: undo it first')
for f,a,b in E:
    p=os.path.join(site,f);src.setdefault(f,open(p,encoding='utf8',newline='').read());x,y=(b,a) if undo else (a,b)
    if src[f].count(x)!=1: bad.append(f'{f}: found {src[f].count(x)} times: {x[:80]}');continue
    src[f]=src[f].replace(x,y)
pic=os.path.join(H,'poster.webp' if undo else 'poster-2.webp')
if not os.path.exists(pic):bad.append('missing '+pic)
if bad: print('NOTHING WRITTEN');print('\n'.join(bad));sys.exit(1)
for f,s in src.items(): open(os.path.join(site,f),'w',encoding='utf8',newline='').write(s)
shutil.copyfile(pic,os.path.join(site,'poster.webp'))
print('undone' if undo else 'installed',len(E),'edits and the loading picture')
