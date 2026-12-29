import sys
from shot import run
H="document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;"
def ticks(n,dt=.05): return f"for(let i=0;i<{n};i++){{A.quick=i<{n}-1;A.tick({dt})}}A.quick=0;A.tick(.001);"
n=sys.argv[1]
run([(n+'0',"(()=>{"+H+"A.set(20.1);A.setMode('show');A.blendDone();A.state.las=1;A.keys.fire=1;"+ticks(16)+"A.tick(.05);})()"),(n+'1',"(()=>{"+H+"A.tick(.05);A.tick(.1);A.tick(.1);})()")],700,500,q='?still#mayan-warrior')
