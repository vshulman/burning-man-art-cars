# four looks at one car: car.py <id>
import sys
from shot import run
H="document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;"
def ticks(n,dt=.05): return f"for(let i=0;i<{n};i++){{A.quick=i<{n}-1;A.tick({dt})}}A.quick=0;A.tick(.001);"
c=sys.argv[1]; k=sys.argv[2] if len(sys.argv)>2 else 'ab'
S={'a':[('_u',"document.querySelectorAll('.ui').length;"),('ca',"A.set(19.35);A.setMode('show');A.blendDone();A.orb.autoRotate=false;"+ticks(30)),('cb',"A.set(21.8);A.keys.fire=1;"+ticks(26))],
'b':[('cc',"A.set(18.3);A.setMode('drive');A.blendDone();A.state.view=1;A.keys.up=1;A.keys.l=1;"+ticks(34)),('cd',"A.set(20.35);A.freecam=[-9,2.4,8,3.4,52];"+ticks(3))]}
run([(n,"(()=>{"+H+j+"})()") for q in k for n,j in S[q]],1000,640,q='?still#'+c)
