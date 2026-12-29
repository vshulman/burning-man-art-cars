import sys
from shot import run
H="document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;"
def ticks(n,dt=.05): return f"for(let i=0;i<{n};i++){{A.quick=i<{n}-1;A.tick({dt})}}A.quick=0;A.tick(.001);"
k=sys.argv[1]
S={'a':('golden-mean',[('g1',"A.set(19.75);A.setMode('drive');A.keys.up=1;A.keys.l=1;"+ticks(80)+"A.freecam=[-9,2.2,3,.8,50];"+ticks(1)),('g2',"A.keys.up=0;A.freecam=[-14,5,-10,0,55];"+ticks(2)),('g3',"A.set(6.5);A.freecam=null;A.state.view=2;A.keys.l=0;A.keys.up=1;"+ticks(50))]),
'b':('robot-heart',[('_g4',"A.set(19.2);A.setMode('show');A.blendDone();const r=A.rig;for(let q=0;q<0;q++){A.thump(r,20);"+ticks(9)+"}"),('g5',"A.set(12);A.freecam=[60,3,20,4,40];"+ticks(60)),('g6',"A.setAir(2);"+ticks(80))])}[k]
run([(n,"(()=>{"+H+j+"return A.S.pos.toArray()})()") for n,j in S[1]],640,380,q='?still#'+S[0])
