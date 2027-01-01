# whole.py <site> [undo]: the parked 747's far version stays until every part of the close one has been drawn once, so the plane is never seen in pieces while its parts are still being built.
# Until then the close parts are drawn wherever the camera looks, or a part behind it would keep both versions up for good. Close to it, the seven parts of the far version go ahead of everything else that waits to be built. Only art.js
import sys
p=sys.argv[1].rstrip('/')+'/art.js';s=open(p,encoding='utf8').read()
a="P.near.visible=n&&!P.hOn;P.far.visible=!n}\n"
b="P.near.visible=n&&!P.hOn;P.far.visible=!n;if(P.own&&gate.on){P.nWt=n;P.near.traverse(o=>{if(o.isMesh){if(n)o.userData.fc??=o.frustumCulled;o.frustumCulled=n?false:o.userData.fc??true}})}}if(P.own&&!P.fF&&d<this.NEAR+P.rad){P.fF=1;P.far.traverse(o=>{if(o.isMesh)o.userData.first=1})}if(P.nWt){P.nWt=n&&!gate.drawn(P.near);P.far.visible=!n||P.nWt;if(!P.nWt)P.near.traverse(o=>{if(o.isMesh)o.frustumCulled=o.userData.fc??true})}\n"
if sys.argv[2:]==['undo']:a,b=b,a
assert s.count(a)==1,s.count(a)
open(p,'w',encoding='utf8').write(s.replace(a,b));print('done')
