import sys
from shot import run
H="document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;"
def ticks(n,dt=.05): return f"for(let i=0;i<{n};i++){{A.quick=i<{n}-1;A.tick({dt})}}A.quick=0;A.tick(.001);"
W="await new Promise(r=>{const t=setInterval(()=>{if(A.rigs[%s]){clearInterval(t);r()}},200);setTimeout(r,20000)});"
k,c,o=sys.argv[1:4]
S={'a':[('sa',"A.set(19.35);A.setMode('show');A.blendDone();A.orb.autoRotate=false;"+ticks(30)),('sb',"A.set(21.8);"+ticks(26))],
'c':[('se',"A.set(21.8);A.setMode('show');"+W%o+"A.setMode('drive');A.blendDone();A.freecam=[5,3,13,1.6,64];A.keys.up=1;"+ticks(170,.06)+"A.keys.fire=1;"+ticks(2)+"A.keys.fire=0;A.keys.up=0;A.keys.hb=1;A.freecam=[-3,3,12,1.6,70];"+ticks(12,.06))],
'b':[('sc',"A.set(21.8);A.setMode('show');"+W%o+"A.setMode('drive');A.blendDone();A.freecam=[4,3.4,17,1.6,64];A.keys.up=1;"+ticks(170,.06)),('sd',"A.keys.fire=1;"+ticks(5)+"A.keys.fire=0;A.keys.l=1;"+ticks(60,.06)+"const b=A.rigs[%s],p=A.S?A.S.pos:null;window._b=[b.x,b.z,p&&p.x,p&&p.z];console.log('BUD',JSON.stringify(window._b));"%o)]}
run([(c[0]+n,"(async()=>{"+H+j+"})()") for n,j in S[k]],1000,640,q='?still#'+c)
