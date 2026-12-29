import sys
from shot import run
H="document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;"
def ticks(n,dt=.05): return f"for(let i=0;i<{n};i++){{A.quick=i<{n}-1;A.tick({dt})}}A.quick=0;A.tick(.001);"
t=float(sys.argv[1]);n=sys.argv[2]
run([(f'{n}_{i}',("(()=>{"+H+(f"A.set({t});A.setMode('show');A.blendDone();A.keys.fire=1;"+ticks(14) if i==0 else ticks(5))+"})()")) for i in range(3)],800,600,mobile=False,q='?still#el-pulpo-mecanico')
