import sys
from shot import run
H="document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;"
def ticks(n,dt=.05): return f"for(let i=0;i<{n};i++){{A.quick=i<{n}-1;A.tick({dt})}}A.quick=0;A.tick(.001);"
S={'a':[('sa',"A.set(21.8);A.setMode('show');A.blendDone();A.orb.autoRotate=false;"+ticks(60)),('sb',"A.keys.fire=1;"+ticks(110,.1))],
'b':[('sc',"A.set(21.8);A.setMode('drive');A.blendDone();A.state.view=0;A.keys.up=1;"+ticks(240,.1)),('sd',"A.keys.up=0;A.freecam=[-9,2.4,8,3.4,52];"+ticks(100,.1))]}
run([(n,"(()=>{"+H+j+"})()") for n,j in S[sys.argv[1]]],1000,640,q='?still#sepia-lux')
