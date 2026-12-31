# install-better.py <site folder>: white arrows, never back to where you just were, ahead first, one arrow that glides. After install.py and install-nearest.py, before playa-size/patch-size.py. Writes nothing if a spot has changed
import sys,os,re
d=sys.argv[1];F={n:open(os.path.join(d,n),encoding='utf8').read() for n in('index.html','app.js')}
def r(f,a,b):
    n=F[f].count(a)
    if n!=1:sys.exit(f'{f}: stopped, nothing written: found {n} times: {a[:90]}')
    F[f]=F[f].replace(a,b)
r('index.html','#art b path{fill:var(--hot);stroke:#1a100b;stroke-width:1.500;','#art b path{fill:var(--ink);stroke:#1a100b;stroke-width:1.200;')
r('index.html','</svg><span></span></div><div id="art"','</svg><span><b></b><small></small></span></div><div id="art"')
m=re.findall(r'<style>#near\{.*?</style>',F['index.html'],re.S)
if len(m)!=1:sys.exit('index.html: stopped, nothing written: the style of #near is not there once')
r('index.html',m[0],'''<style>#near{left:50%;top:calc(18px + var(--st));transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;gap:5px;pointer-events:none;opacity:0;visibility:hidden;transition:opacity .3s,visibility .3s;text-align:center;text-shadow:0 0 3px #140b07cc,0 1px 5px #140b07b0,0 0 14px #140b0780}.driving:not(.touring) #near.on{opacity:1;visibility:visible;transition:none}
#near svg{width:30px;height:30px;flex:none;overflow:visible;filter:drop-shadow(0 1px 4px #100a)}#near path{fill:var(--ink);stroke:#1a100b;stroke-width:1.200;stroke-linejoin:round}#near span{opacity:0;transition:opacity .3s;max-width:260px;line-height:1.1}#near.on span{opacity:1;transition:opacity .5s .45s}#near b{font-size:17px;line-height:1.1}#near small{font:600 15px/1.1 'Barlow Condensed',sans-serif;opacity:.75;margin-left:7px;white-space:nowrap;font-variant-numeric:tabular-nums}
.touring #art svg{display:none}#art:not(.on) svg{opacity:0}#art svg{transition:opacity .2s}#art.on{transition-duration:.35s}
@media(max-width:820px),(max-height:560px){#near{left:calc(18px + var(--sl));top:calc(92px + var(--st));min-height:36px;flex-direction:row;gap:9px;transform:none;text-align:left}#near svg{width:24px;height:24px}#near b{font-size:16px}#near small{display:none}#near span{max-width:calc(100vw - clamp(140px,100vw - 215px,160px) - 76px)}}
@media(max-height:560px){#near span{max-width:160px}}@media(max-width:380px){#near span{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden}#near b{font-size:14px}}
body:has(#map.big) #near,body:has(#guide.on) #near,body:has(#hear:not([hidden])) #near,body:has(#lpl.on) #near{opacity:0!important;visibility:hidden!important}</style>''')
r('app.js',"import {makeDirectory} from './directory.js';","import {makeDirectory,feet} from './directory.js';")
s=F['app.js'];i=s.find('// no title on screen: the nearest piece');j=s.find('function artAim(dt){',i)
if i<0 or j<0:sys.exit('app.js: stopped, nothing written: nearest() is not there')
F['app.js']=s[:i]+"""// no title on screen: the arrow at the top leads on. The last eight pieces you came close to are left out, what lies ahead of your car counts as nearer, and it changes its mind only after a moment
const went=[],nrB=nrEl.querySelector('b'),nrD=nrEl.querySelector('small');let nrW=0,hadT=false;
const glide=(to,from)=>{if(calm)return;const a=from.getBoundingClientRect(),b=to.getBoundingClientRect();to.animate([{translate:(a.left+a.width/2-b.left-b.width/2)+'px '+(a.top+a.height/2-b.top-b.height/2)+'px'},{translate:'0 0'}],{duration:850,easing:'cubic-bezier(.5,0,.15,1)'})};
function nearest(){for(const p of world.places)if(p.d&&p.near<40&&went[went.length-1]!=p){const i=went.indexOf(p);if(i>=0)went.splice(i,1);went.push(p);if(went.length>8)went.shift()}
 let n=null;if(!blb&&!guide.to&&!tour.on){const free=p=>p.d&&!p.seen&&(p.near<40||!went.includes(p)),cost=p=>{const x=p.x-S.pos.x,z=p.z-S.pos.z;return p.near*(1+.55*(1-(x*Math.cos(S.h)-z*Math.sin(S.h))/(Math.hypot(x,z)||1)))};
  for(const p of world.places)if(free(p)&&(!n||cost(p)<cost(n)))n=p;
  if(n&&nr&&n!=nr&&free(nr)&&world.places.includes(nr)){nrW=cost(n)<cost(nr)*.8?nrW+.25:0;if(nrW<1.5)n=nr}else nrW=0}
 if(n){if(n!=nr)nrB.textContent=n.n;nrD.textContent=feet(n.near);if(!nr&&hadT)glide(nrAr,artAr)}else if(blb&&nr)glide(artAr,nrAr);
 hadT=!!blb;nr=n;nrEl.classList.toggle('on',!!n)}
"""+s[j:]
r('app.js',"Math.cos(w-artA))*Math.min(1,dt*9);artAr","Math.cos(w-artA))*Math.min(1,dt*6);artAr")
for n,t in F.items():open(os.path.join(d,n),'w',encoding='utf8').write(t)
print('The better arrows are in')
