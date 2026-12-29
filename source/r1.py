import sys
from shot import run
H="document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}</style>');const A=__app;"
w,h=(int(x) for x in sys.argv[2].split('x')); k=sys.argv[1]
def ticks(n,dt=.05): return f"for(let i=0;i<{n};i++){{A.quick=i<{n}-1;A.tick({dt})}}A.quick=0;A.tick(.001);"
wait="await new Promise(r=>{const t=setInterval(()=>{if(Object.keys(A.rigs).length>=%d){clearInterval(t);r()}},200)});"
S={'row':[('row_a',"(async()=>{"+H+wait%4+"A.set(19.84);A.select(0);"+ticks(70)+"})()"),('row_b',"(()=>{"+H+"A.select(1);"+ticks(60)+"})()"),('row_c',"(()=>{"+H+"A.set(21.8);A.select(2);"+ticks(60)+"})()"),('row_d',"(()=>{"+H+"A.select(3);"+ticks(60)+"})()")],
'fire':[('fi_a',"(async()=>{"+H+"A.set(21.8);A.blendDone();A.setMode('show');A.blendDone();A.keys.fire=1;"+ticks(22)+"})()"),('fi_b',"(()=>{"+H+ticks(6)+"})()"),('fi_c',"(()=>{"+H+"A.set(18.6);"+ticks(8)+"})()")],
'drive':[('dr_a',"(async()=>{"+H+"A.set(19.6);A.setMode('drive');A.blendDone();A.keys.up=1;"+ticks(90,.033)+"return A.S.v})()"),('dr_b',"(()=>{"+H+"A.keys.l=1;"+ticks(60,.033)+"A.state.view=2;"+ticks(20,.033)+"return [A.S.v,A.S.rat]})()"),('dr_c',"(()=>{"+H+"A.keys.l=0;A.state.view=1;"+ticks(3)+"})()"),('dr_d',"(()=>{"+H+"A.state.view=3;"+ticks(3)+"})()")]}[k]
run(S,w,h,mobile=w<600,q='?still#'+(sys.argv[3] if len(sys.argv)>3 else 'golden-mean'))
