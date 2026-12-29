# fire styles side by side: ft.py <time> <prefix> <car> styles...
import sys
from shot import run
H="document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;"
def ticks(n,dt=.05): return f"for(let i=0;i<{n};i++){{A.quick=i<{n}-1;A.tick({dt})}}A.quick=0;A.tick(.001);"
t,n,car=sys.argv[1:4]
run([(f'{n}{k}',"(()=>{"+H+f"A.set({t});A.setMode('show');A.blendDone();A.freecam=[11,5.4,9.5,6.3,46];A.orb.autoRotate=false;A.setFst({k});A.keys.fire=0;"+ticks(60)+"A.keys.fire=1;"+ticks(32)+"})()") for k in sys.argv[4].split(",")],640,620,q='?still#'+car)
