"""python3 patch-no-flash.py <site>: only the new signs show on the start screen, never the flat buttons first. After start-buttons/install. Writes nothing if a spot has changed.
The page takes the signs' layout from its first moment, the signs load along with the rest instead of after it. Flat buttons only if the signs fail, or are not there 5 s after the start."""
import sys
S=sys.argv[1].rstrip('/')+'/';a=open(S+'app.js').read();h=open(S+'index.html').read()
if '__sh' in a:sys.exit('already installed')
def r(t,o,n):
    if t.count(o)!=1:sys.exit(f'found {t.count(o)} times, nothing written: {o[:70]}')
    return t.replace(o,n)
i=h.find('<body');j=h.find('>',i)+1
if i<0:sys.exit('no body')
h=h[:j]+"""<script>// the start screen's signs (signs.js): their layout from the first moment, so that nothing jumps when they come
{const w=innerWidth,h=innerHeight,low=h<=560,ph=!low&&(w<=820||w/h<=1.05),s=low||ph?0:Math.max(Math.min(96,w*.05),Math.min(150,(1440-w)/2+48)),b=document.body;window.__sh=s/w;b.classList.add('signs');b.style.setProperty('--sh',-s+'px');b.style.setProperty('--fit',ph?Math.min(1.15,w/390):1)}</script>"""+h[j:]
a=r(a,"P.ox=signs?signs.ox():0;","P.ox=signs?signs.ox():window.__sh||0;")
a=r(a,"+(signs?wide>1.05?","+(signs||window.__sh!=null?wide>1.05?")
a=r(a," putSigns();\n","")
a=r(a,"{const v=views(),b=[prebuild(R,scene,v[0],scene)","putSigns();{const v=views(),b=[prebuild(R,scene,v[0],scene)")
a=r(a,"async function putSigns(){try{","""{const get=u=>{const i=new Image();i.fetchPriority='low';i.src=u;return i};window.__sg=[get('tex/signs.webp'),get('tex/signs_n.webp')];import('./signs.js').catch(()=>{})}
const flat=()=>{if(!signs){window.__sh=null;document.body.classList.remove('signs')}};
async function putSigns(){(async()=>{while(!document.body.classList.contains('ready'))await new Promise(r=>setTimeout(r,250));setTimeout(flat,5000)})();try{""")
k="}catch(e){console.error(e)}}";n=a.rfind("async function putSigns()");m=a.find(k,n)
if m<0:sys.exit('no catch, nothing written')
a=a[:m]+";window.__sg=0}catch(e){console.error(e);flat()}}"+a[m+len(k):]
open(S+'app.js','w').write(a);open(S+'index.html','w').write(h);print('installed')
