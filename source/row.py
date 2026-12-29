import sys
from shot import run
H="document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}</style>');const A=__app;"
def ticks(n,dt=.05): return f"for(let i=0;i<{n};i++){{A.quick=i<{n}-1;A.tick({dt})}}A.quick=0;A.tick(.001);"
w,h=(int(x) for x in sys.argv[2].split('x'))
run([(sys.argv[4]+n,"(async()=>{"+H+"await new Promise(r=>{const t=setInterval(()=>{if(Object.keys(A.rigs).length>=3){clearInterval(t);r()}},200)});"+f"A.set({t});"+ticks(k)+"})()") for n,t,k in(('1',19.75,60),('2',21.6,4))],w,h,mobile=w<600,q='?still#'+sys.argv[1])
