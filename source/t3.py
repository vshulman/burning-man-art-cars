import sys
from shot import run
G="document.querySelector('#load')?.remove();const A=__app;"
D="A.setMode('drive');EXTRA;A.S.pos.set(%s);A.S.h=%s;A.cc.h=A.S.h;A.S.vx=Math.cos(A.S.h)*%s;A.S.vz=-Math.sin(A.S.h)*%s;A.keys.up=1;A.keys.l=%s;for(let i=0;i<%d;i++){A.quick=i<%d-1;A.tick(.03)}A.keys.up=0;A.keys.l=0"
def d(t,pos,h,v,l,n,extra=''): return "(()=>{"+G+"document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}</style>');"+f"A.set({t});"+(D%(pos,h,v,v,l,n,n)).replace("EXTRA",extra)+"})()"
S={'hero':[(f'h_{n}',"(()=>{"+G+f"A.set({t});for(let i=0;i<3;i++)A.tick(.02)}})()") for n,t in(('rise',6.42),('set',19.84),('night',21.8))],
'drive':[('d_dusk',d(19.95,'60,0,190','2.6','11','1',45)),('d_night',d(21.8,'-150,0,330','1.0','9','0',40)),('d_noon',d(13,'20,0,60','2.2','16','1',45))],
'fire':[('f_night',"(()=>{"+G+"A.set(21.8);A.keys.fire=1;for(let i=0;i<40;i++){A.quick=i<39;A.tick(.025)}A.keys.fire=0})()"),('d_seat',d(19.95,'60,0,190','2.6','11','0',20,"A.state.view=1;")+"")],
}
w,h=(int(x) for x in sys.argv[2].split('x')) if len(sys.argv)>2 else (1100,620)
run(S[sys.argv[1]],w,h,mobile=w<600,q='?still')
