# install-nearest.py <site folder>: while no title shows, the arrow stands at the top and points to the nearest piece, with its name. After install.py, before playa-size/patch-size.py. Writes nothing if a spot has changed
import sys,os
d=sys.argv[1];F={n:open(os.path.join(d,n),encoding='utf8').read() for n in('index.html','app.js')}
def r(f,a,b):
    n=F[f].count(a)
    if n!=1:sys.exit(f'{f}: stopped, nothing written: found {n} times: {a[:90]}')
    F[f]=F[f].replace(a,b)
r('index.html','<div id="art" class="ui" aria-live="polite">','<div id="near" class="ui" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 0 18.800 23 12 18.200 5.200 23z"/></svg><span></span></div><div id="art" class="ui" aria-live="polite">')
r('index.html','</head>','''<style>#near{left:50%;top:calc(24px + var(--st));transform:translate(-50%,26px);display:flex;align-items:center;gap:9px;pointer-events:none;opacity:0;visibility:hidden;transition:opacity .5s,visibility .5s,transform .6s cubic-bezier(.2,.8,.3,1);text-shadow:0 0 3px #140b07cc,0 1px 5px #140b07b0,0 0 14px #140b0780}.driving:not(.touring) #near.on{opacity:1;visibility:visible;transform:translate(-50%,0)}
#near svg{width:24px;height:24px;flex:none;overflow:visible;filter:drop-shadow(0 1px 4px #100a)}#near path{fill:var(--hot);stroke:#1a100b;stroke-width:1.500;stroke-linejoin:round}#near span{font:600 17px/1.1 'Barlow Condensed',sans-serif;max-width:230px}
@media(max-width:820px),(max-height:560px){#near{left:calc(18px + var(--sl));top:calc(92px + var(--st));min-height:36px;transform:translateY(18px)}.driving:not(.touring) #near.on{transform:none}#near svg{width:22px;height:22px}#near span{font-size:16px;max-width:calc(100vw - clamp(140px,100vw - 215px,160px) - 74px)}}
@media(max-height:560px){#near span{max-width:160px}}@media(max-width:380px){#near span{font-size:14px;display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden}}
body:has(#map.big) #near,body:has(#guide.on) #near,body:has(#hear:not([hidden])) #near,body:has(#lpl.on) #near{opacity:0!important;visibility:hidden!important}</style></head>''')
r('app.js',"const artAr=artEl.querySelector('svg');function artAim(dt){const f=cam.getWorldDirection(gdir),x=blb.x-S.pos.x,z=blb.z-S.pos.z,","""const artAr=artEl.querySelector('svg'),nrEl=$('#near'),nrAr=nrEl.querySelector('svg');let nr=null;
// no title on screen: the nearest piece whose title you haven't just read. It changes only for one that is clearly nearer
function nearest(){let n=null;if(!blb&&!guide.to&&!tour.on){for(const p of world.places)if(p.d&&!p.seen&&(!n||p.near<n.near))n=p;if(n&&nr&&nr!=n&&!nr.seen&&world.places.includes(nr)&&nr.near<n.near*1.12+4)n=nr}if(n&&n!=nr)nrEl.lastElementChild.textContent=n.n;nr=n;nrEl.classList.toggle('on',!!n)}
function artAim(dt){const q=blb||nr,f=cam.getWorldDirection(gdir),x=q.x-S.pos.x,z=q.z-S.pos.z,""")
r('app.js',"artAr.style.transform='rotate('+","artAr.style.transform=nrAr.style.transform='rotate('+")
r('app.js',"function blurb(dt){if(blb)artAim(dt);","function blurb(dt){if(blb||nr)artAim(dt);")
r('app.js',"artEl.children[2].textContent=b.d;artEl.classList.add('on')}}","artEl.children[2].textContent=b.d;artEl.classList.add('on')}nearest()}")
for n,t in F.items():open(os.path.join(d,n),'w',encoding='utf8').write(t)
print('The arrow to the nearest piece is in')
