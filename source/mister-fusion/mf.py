import sys
from shot import run
k=sys.argv[1]; n=lambda c:"for(let i=0;i<%d;i++)A.tick(.04);"%c
def fc(t,c): return [('p_'+k,"(()=>{const A=__app;A.set(%s);A.freecam=%s;"%(t,c)+n(3)+"document.querySelectorAll('body>*:not(canvas)').forEach(e=>e.style.visibility='hidden')})()")]
J={'day':fc(17.2,'[7.2,1.7,-5.2,.9,38]'),'sun':fc(19.4,'[7.2,1.7,-5.2,.9,38]'),'night':fc(21.8,'[1.5,1.6,-9.5,.9,42]'),'nightf':fc(21.8,'[7.6,1.9,4.6,.9,42]'),'rear':fc(17.2,'[-6.5,2.4,-5,.9,42]'),
'page':[('p_page',"(()=>{const A=__app;A.set(21.8);"+n(4)+"})()")],
'drive':[('_d',"(()=>{const A=__app;A.set(19.2);document.querySelector('#go').click();A.blendDone();A.quick=1;A.keys.up=1;"+n(50)+"const v=A.S.v,h=A.S.h;A.keys.lt=A.keys.left=A.keys.l=1;"+n(12)+"return {v,turned:A.S.h-h,steer:A.rig.wheels.FL.rotation.y,spin:A.rig.wheels.RL.rotation.z,roll:A.S.roll,dig:A.rig.dig}})()"),('p_drive',"(()=>{const A=__app;A.quick=0;"+n(2)+"})()")]}
run(J[k],1200,640,False,q='?still#mister-fusion')
