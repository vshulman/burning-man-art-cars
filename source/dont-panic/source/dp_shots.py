import sys
from shot import run
H="document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;"
def ticks(n,dt=.05): return f"for(let i=0;i<{n};i++){{A.quick=i<{n}-1;A.tick({dt})}}A.quick=0;A.tick(.001);"
D="A.setMode('drive');A.blendDone();"
S={'n':[('d1',"A.set(21.8);"+D+"A.freecam=[6.6,1.5,8.6,2.5,42];"+ticks(10)),('d2',"A.freecam=[4.6,2.2,4.4,2.3,46];"+ticks(3)),('d3',"A.freecam=[-6.5,1.3,-5.5,3.3,50];"+ticks(3))],
'd':[('d4',"A.set(16.5);"+D+"A.freecam=[6.6,1.5,8.6,2.5,42];"+ticks(10)),('d5',"A.freecam=[8,1.8,-6.5,2.4,42];"+ticks(3)),('d6',"A.freecam=[-9,2.6,5.5,2.4,42];"+ticks(3))],
's':[('d7',"A.set(19.5);"+D+"A.freecam=[-1.2,1.6,11,2.5,42];"+ticks(10)),('d8',"A.set(21.8);A.keys.fire=1;"+ticks(8,.1)+"A.keys.fire=0;"+ticks(8,.1)+"A.freecam=[9,1.6,-5,2.6,42];"+ticks(3))],
'p':[('d9',"A.set(21.8);A.setMode('show');A.blendDone();A.orb.autoRotate=false;"+ticks(12)),('d10',"A.setMode('drive');A.blendDone();A.keys.up=1;"+ticks(70,.06)),('d11',"A.state.view=3;"+ticks(6))]}
for k in sys.argv[1]: run([(n,"(async()=>{"+H+j+"})()") for n,j in S[k]],1100,640,q='?still#dont-panic')
