import sys
from shot import run
H="document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}</style>');const A=__app;"
cid=sys.argv[1]; pre=cid[:2]; w,h=(int(x) for x in (sys.argv[2] if len(sys.argv)>2 else '1000x600').split('x'))
def show(t,extra='',n=3): return "(()=>{"+H+f"A.set({t});{extra};for(let i=0;i<{n};i++){{A.quick=i<{n}-1;A.tick(.03)}}A.quick=0;A.tick(.001)}})()"
steps=[(pre+'_set',show(19.84)),(pre+'_night',show(21.8)),(pre+'_fire',show(21.8,'A.keys.fire=1',45)),(pre+'_drive',"(()=>{"+H+"A.keys.fire=0;A.set(19.95);A.setMode('drive');A.keys.up=1;A.keys.l=1;for(let i=0;i<60;i++){A.quick=i<59;A.tick(.03)}A.keys.up=A.keys.l=0;return A.S.v})()"),(pre+'_seat',"(()=>{__app.state.view=1;__app.quick=0;for(let i=0;i<12;i++){__app.quick=i<11;__app.tick(.02)}})()")]
run(steps,w,h,mobile=w<600,q='?still#'+cid)
