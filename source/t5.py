import sys
from shot import run
H="document.querySelector('#load')?.remove();document.head.insertAdjacentHTML('beforeend','<style>*{transition:none!important}</style>');const A=__app;"
w,h=map(int,sys.argv[1].split('x'));m=w<600 or h<500
run([('_i',"(()=>{"+H+"__app.set(21.8);const i=A.R.info;i.autoReset=false;__app.tick(.02);i.reset();A.tick(.02);return {calls:i.render.calls,tris:i.render.triangles,wh:null,ov:document.documentElement.scrollWidth}})()"),
 (f'm{w}_show',"void __app.tick(.02)"),(f'm{w}_drive',"(()=>{const A=__app;A.set(19.84);A.setMode('drive');A.keys.up=1;for(let i=0;i<30;i++){A.quick=i<29;A.tick(.03)}A.keys.up=0})()")],w,h,mobile=m,q='?still')
