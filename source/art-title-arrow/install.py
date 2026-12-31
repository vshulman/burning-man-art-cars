# install.py <site folder>: a small arrow left of a nearby piece's title that keeps turning towards the piece. Before playa-size/patch-size.py. Writes nothing if a spot has changed
import sys,os
d=sys.argv[1];F={n:open(os.path.join(d,n),encoding='utf8').read() for n in('index.html','app.js')}
def r(f,a,b):
    n=F[f].count(a)
    if n!=1:sys.exit(f'{f}: stopped, nothing written: found {n} times: {a[:90]}')
    F[f]=F[f].replace(a,b)
r('index.html','<div id="art" class="ui" aria-live="polite"><b></b>','<div id="art" class="ui" aria-live="polite"><b><i><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 0 18.800 23 12 18.200 5.200 23z"/></svg><u></u></i></b>')
r('index.html','</head>','''<style>#art b i{position:relative;display:inline-block;font-style:normal}#art b u{text-decoration:none}#art b svg{position:absolute;right:calc(100% + 10px);top:50%;width:26px;height:26px;margin-top:-13px;overflow:visible;filter:drop-shadow(0 1px 4px #100a)}#art b path{fill:var(--hot);stroke:#1a100b;stroke-width:1.500;stroke-linejoin:round}@media(max-width:820px),(max-height:560px){#art b svg{width:22px;height:22px;margin-top:-11px;right:calc(100% + 8px)}}</style></head>''')
r('app.js',"function blurb(dt){artT+=dt;","""// the arrow by the title: from your car to the piece, as the camera sees it
let artA=null;const artAr=artEl.querySelector('svg');function artAim(dt){const f=cam.getWorldDirection(gdir),x=blb.x-S.pos.x,z=blb.z-S.pos.z,w=Math.atan2(z*f.x-x*f.z,x*f.x+z*f.z);artA=artA==null?w:artA+Math.atan2(Math.sin(w-artA),Math.cos(w-artA))*Math.min(1,dt*9);artAr.style.transform='rotate('+(artA*180/Math.PI).toFixed(1)+'deg)'}
function blurb(dt){if(blb)artAim(dt);artT+=dt;""")
r('app.js',"artEl.children[0].textContent=b.n;","artEl.querySelector('u').textContent=b.n;artA=null;artAim(0);")
for n,t in F.items():open(os.path.join(d,n),'w',encoding='utf8').write(t)
print('The arrow by the title is in')
