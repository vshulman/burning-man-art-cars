import sys
from shot import run
H="document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;"
def ticks(n,dt=.05): return f"for(let i=0;i<{n};i++){{A.quick=i<{n}-1;A.tick({dt})}}A.quick=0;A.tick(.001);"
F="window._f=A.rig.fire.map(o=>o.getWorldPosition(new A.THREE.Vector3()).toArray().map(x=>+x.toFixed(1)));console.log('FIRE',JSON.stringify(window._f));"
C='A.freecam=[-2,6,-24,8.5,50];'
S={'c':[('ge',"A.set(21.8);A.setMode('show');A.blendDone();"+C+"A.keys.fire=1;"+ticks(14)),('gf',ticks(9)),('gg',ticks(12)),('gh',"A.keys.fire=0;A.set(19.9);"+ticks(90,.1)+"A.keys.fire=1;"+ticks(30))],
'a':[('ga',"A.set(21.8);A.setMode('show');A.blendDone();A.orb.autoRotate=false;"+ticks(20)+"A.keys.fire=1;"+ticks(24)+F),('gb',"A.keys.fire=0;"+ticks(190,.1)+"A.keys.fire=1;"+ticks(22))],
'b':[('gc',"A.set(21.8);A.setMode('show');A.setMode('drive');A.blendDone();A.state.las=1;A.keys.up=1;"+ticks(300,.1)+"A.keys.fire=1;"+ticks(20)),('gd',"A.set(20.1);A.keys.fire=0;A.state.las=0;"+ticks(150,.1)+"A.keys.fire=1;"+ticks(20))]}
run([(n,"(()=>{"+H+j+"})()") for n,j in S[sys.argv[1]]],1000,640,q='?still#'+sys.argv[2])
