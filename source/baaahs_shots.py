import sys
from shot import run
H="document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;"
def ticks(n,dt=.05): return f"for(let i=0;i<{n};i++){{A.quick=i<{n}-1;A.tick({dt})}}A.quick=0;A.tick(.001);"
Q="A.blendDone();A.orb.autoRotate=false;"
S={'a':[('b1',"A.set(16.5);A.setMode('show');"+Q+ticks(12)),('b2',"A.set(21.8);"+ticks(12))],
'b':[('b3',"A.set(21.8);A.setMode('drive');A.blendDone();A.freecam=[11,1.7,-8,3,50];"+ticks(12)),('b4',"A.freecam=[-13,2.2,-9,2.9,48];"+ticks(3))],
'c':[('b5',"A.set(17.8);A.setMode('drive');A.blendDone();A.freecam=[-1,1.8,-19,2.9,40];"+ticks(12)),('b6',"A.freecam=[7.5,1.9,-6,3.6,44];"+ticks(3))],
'd':[('b7',"A.set(21.8);A.setMode('drive');A.blendDone();A.keys.fire=1;"+ticks(8,.1)+"A.keys.fire=0;"+ticks(8,.1)+"A.freecam=[-1,1.8,-19,2.9,40];"+ticks(3)),('b8',"A.keys.fire=1;"+ticks(8,.1)+"A.keys.fire=0;"+ticks(8,.1)+"A.freecam=[7,2.2,-14,2.9,48];"+ticks(3)),('b9',"A.keys.fire=1;"+ticks(8,.1)+"A.keys.fire=0;"+ticks(8,.1)+"A.freecam=[9,1.8,-14,2.9,48];"+ticks(3))],
'g':[('b16',"A.set(16.5);A.setMode('drive');A.blendDone();A.freecam=[10,2,11,2.9,44];"+ticks(10)),('b17',"A.state.view=3;A.freecam=null;A.set(21.8);"+ticks(8)),('b18',"A.state.view=0;A.set(16.5);A.freecam=[-12,2.6,-5,2.9,42];"+ticks(4))],
'e':[('b10',"A.set(21.8);A.setMode('drive');A.blendDone();A.keys.up=1;"+ticks(70,.06)),('b11',"A.state.view=3;"+ticks(6,.05)),('b12',"A.state.view=0;A.set(19.4);"+ticks(20,.06))],
'f':[('b13',"A.set(19.5);A.setMode('row');"+ticks(30,.1)),('b14',"A.set(21.8);A.setMode('drive');A.blendDone();A.freecam=[-.3,5.3,-7.5,4.4,44];"+ticks(6)),('b15',"A.freecam=[-13,2.6,2.5,2.9,40];"+ticks(3))]}
for k in sys.argv[1]: run([(n,"(async()=>{"+H+j+"})()") for n,j in S[k]],1000,600,q='?still#baaahs')
