import sys
from shot import run
H="document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}</style>');const A=__app;"
def ticks(n,dt=.05): return f"for(let i=0;i<{n};i++){{A.quick=i<{n}-1;A.tick({dt})}}A.quick=0;A.tick(.001);"
run([('ph_a',"(()=>{"+H+"A.set(19.4);"+ticks(8)+"return [document.documentElement.scrollWidth,innerWidth]})()"),('ph_b',"(()=>{"+H+"A.setMode('show');A.blendDone();"+ticks(3)+"})()"),('ph_c',"(()=>{"+H+"A.set(21.8);A.setMode('drive');A.blendDone();A.toggleLas();A.keys.up=1;"+ticks(40)+"})()"),('ph_d',"(()=>{"+H+"A.setMode('row');A.blendDone();"+ticks(4)+"})()")],390,844,mobile=True,q='?still#mayan-warrior')
