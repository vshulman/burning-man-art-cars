import sys
from shot import run
H="document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;"
def ticks(n,dt=.05): return f"for(let i=0;i<{n};i++){{A.quick=i<{n}-1;A.tick({dt})}}A.quick=0;A.tick(.001);"
Q="A.blendDone();A.orb.autoRotate=false;"
S={'a':[('l1',"A.set(19.35);A.setMode('show');"+Q+ticks(12)),('l2',"A.set(21.8);"+ticks(12))],
'b':[('l3',"A.set(21.8);A.setMode('drive');A.blendDone();A.freecam=[-9.5,1.7,9.5,2.9,50];"+ticks(12)),('l4',"A.freecam=[9,1.8,-9.5,2.7,50];"+ticks(3))],
'c':[('l5',"A.set(15.5);A.setMode('drive');A.blendDone();A.freecam=[0,2,24,2.8,30];"+ticks(12)),('l6',"A.set(17.8);A.freecam=[6,2,7,2.2,46];"+ticks(3))],
'd':[('l7',"A.set(21.8);A.setMode('drive');A.blendDone();A.keys.fire=1;"+ticks(4,.1)+"A.keys.fire=0;"+ticks(20,.1)+"A.freecam=[-1,2,17,2.8,38];"+ticks(3)),('l8',"A.keys.up=1;A.freecam=null;"+ticks(60,.06))],
'f':[('l11',"A.set(20.1);A.setMode('drive');A.blendDone();A.state&&(A.state.view=3);A.freecam=null;"+ticks(20)),('l12',"A.set(21.8);A.setMode('row');"+ticks(40,.1))],
'e':[('l9',"A.set(20.1);A.setMode('drive');A.blendDone();A.freecam=[4.5,1.7,5.5,2,50];"+ticks(12)),('l10',"A.set(21.8);A.freecam=[-14,2.4,-2,2.9,40];"+ticks(3))]}
for k in sys.argv[1]: run([(n,"(async()=>{"+H+j+"})()") for n,j in S[k]],1000,600,q='?still#lucy-escargo')
