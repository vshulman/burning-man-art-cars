import sys
from shot import run
H="document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}.ui,.shade{display:none!important}</style>');const A=__app;"
def ticks(n,dt=.05): return f"for(let i=0;i<{n};i++){{A.quick=i<{n}-1;A.tick({dt})}}A.quick=0;A.tick(.001);"
k=sys.argv[1]
S={'t':('golden-mean',[('_d',"const T=A.tracks,n=T.n,b=new Uint8Array(256*256*2);let s=[];A.R.readRenderTargetPixels(T.rt,0,0,1,1,new Uint8Array(4));const e=A.R.getContext().getError();const f=new Uint8Array(n*4*64);let c=0;for(let y=0;y<n;y+=64){A.R.readRenderTargetPixels(T.rt,0,y,n,1,f);for(let x=0;x<n;x++)if(Math.abs(f[x*4]-128)>12)c++}window.R_=[c,e,n,f[0],f[1]];"),
 ('g1',"A.set(19.0);A.setMode('drive');A.dustP.emit=()=>{};A.keys.up=1;A.keys.l=1;"+ticks(90)+"A.freecam=[-14,3.2,2,.2,55];"+ticks(1)),('g2',"A.freecam=[-4,1.2,3,.1,50];"+ticks(1))]),
'w':('robot-heart',[('g4',"A.set(19.2);A.setMode('show');A.blendDone();const r=A.rig;for(let q=0;q<4;q++){A.thump(r,20);"+ticks(8,.06)+"}A.thump(r,20);"+ticks(5)),('g5',"A.set(18.7);A.freecam=[40,2.6,20,4,46];"+ticks(3)),('g6',"A.set(19.75);A.freecam=[40,2.6,-28,4,46];"+ticks(3))]),
'd':('el-pulpo-mecanico',[('g3',"A.set(19.3);A.setMode('drive');A.blendDone();A.keys.up=1;A.keys.l=1;"+ticks(70))])}[k]
run([(n,"(()=>{"+H+j+"return window.R_})()") for n,j in S[1]],900,520,q='?still#'+S[0])
