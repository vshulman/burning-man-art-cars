# python3 patch-freeze.py <site folder>: when the phone drops the 3D picture, the page comes back by itself, at the same place, and the tour goes on
import sys
D=sys.argv[1]+'/';F={};new=[]
def rd(f):
    if f not in F:F[f]=open(D+f,encoding='utf-8').read()
    return F[f]
def r(f,a,b):
    s=rd(f)
    if s.count(a)!=1:sys.exit('stopped, nothing written: '+f+' '+str(s.count(a))+' '+a[:70])
    F[f]=s.replace(a,b)
if 'rescue' in rd('app.js'):sys.exit('already in')
# where the visitor was, kept for a moment while the page reloads itself
r('link.js',"const Q=new URLSearchParams(location.search),","""export const back=(()=>{try{const v=JSON.parse(sessionStorage.getItem('artcars-back'));sessionStorage.removeItem('artcars-back');return v&&Date.now()-v.at<90000?v:null}catch(e){return null}})();
const Q=new URLSearchParams(back?back.q:location.search),""")
r('app.js',"import {link,parkAt} from './link.js';","import {link,parkAt,back,toLink} from './link.js';")
r('app.js',"canvas.addEventListener('webglcontextlost',()=>{hdrTry=2;if(hdr&&hdr.on)setTimeout(()=>location.reload(),300)});",
"""canvas.addEventListener('webglcontextlost',()=>{hdrTry=2;setTimeout(rescue,300)});
// A phone short of memory takes the 3D picture away: the page lives on, but nothing is drawn any more. So it starts again by itself, where the visitor was, tour included, and a little lighter. At most three times in ten minutes
let rescued=0;function rescue(){if(rescued)return;if(document.hidden)return;let n=[];try{n=JSON.parse(sessionStorage.getItem('artcars-lost')||'[]').filter(t=>Date.now()-t<600000)}catch(e){}if(n.length>2)return;rescued=1;
 try{n.push(Date.now());sessionStorage.setItem('artcars-lost',JSON.stringify(n));sessionStorage.setItem('artcars-back',JSON.stringify({at:Date.now(),q:toLink({car:C.id,x:S.pos.x,z:S.pos.z,h:S.h,t:state.t,air,row:state.mode=='row',drive:state.mode=='drive'}),tour:tour.on,seen:tour.on?tour.seen():[],dpr}))}catch(e){}location.reload()}
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&R.getContext().isContextLost())setTimeout(rescue,600)});setInterval(()=>{if(R.getContext().isContextLost())rescue()},2000);""")
r('app.js',"if(link.drive)setMode('drive');else if(link.row)setMode('row');","if(link.drive)setMode('drive');else if(link.row)setMode('row');if(back&&back.tour)setTour(true,false,back.seen);")
r('app.js',"function setTour(v,leave){","function setTour(v,leave,seen){")
r('app.js',"tour.start(out?20:0);","tour.start(out?20:0,seen);")
r('app.js',"autoHdr().catch(console.error);","if(!back)autoHdr().catch(console.error);")
r('app.js',"1.3e6/(innerWidth*innerHeight)))):1.75","1.3e6/(innerWidth*innerHeight))))*(back?.8:1):1.75")
# a slip in the tour must not take the picture with it
r('app.js',"if(tour.on&&dt>0)tour.tick(dt);","if(tour.on&&dt>0)try{tour.tick(dt)}catch(e){console.error(e);setTour(false)}")
r('tour.js',"T.start=out=>{T.on=true;T.left=[];T.known=null;","T.seen=()=>stops().filter(p=>!T.left.includes(p)&&!T.q.includes(p)&&p!=T.stop).map(p=>p.n);T.start=(out,seen)=>{T.on=true;T.left=[];T.known=null;T.past=new Set(seen||[]);")
r('tour.js',"if(!T.known.has(p)){T.known.add(p);T.left.push(p)}","if(!T.known.has(p)){T.known.add(p);if(!T.past.has(p.n))T.left.push(p)}")
# the HDR picture lies over the ordinary one. If the graphics card stops answering, it would stand still there: take it away
r('hdr.js',"dev.queue.submit([e.finish()])}};","dev.queue.submit([e.finish()]);if(!wait){const id=wait=setTimeout(()=>gone('no answer'),document.hidden?20000:4000);dev.queue.onSubmittedWorkDone().then(()=>{clearTimeout(id);wait=0},()=>gone('failed'))}}};let wait=0;const gone=w=>{if(o.lost||document.hidden){wait=0;return}console.error('HDR layer stopped:',w);o.lost=true;cv.remove()};dev.addEventListener('uncapturederror',e=>gone(e.error&&e.error.message));")
for f in F:open(D+f,'w',encoding='utf-8').write(F[f])
print('done:',', '.join(F))
