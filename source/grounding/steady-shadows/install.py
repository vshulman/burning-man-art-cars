# python3 install.py <site folder>: sun and moon shadows stop flickering on whatever moves while your car stands still. Run once.
# They were redrawn every second frame unless you drove, so the shadow of a walker or bike lagged, caught up, lagged, 30 times a second.
import sys
f=sys.argv[1].rstrip('/')+'/app.js';t=open(f,encoding='utf8').read()
E=[("(state.mode=='drive'&&mvg)||(nF_&1)==1)","(state.mode=='drive'&&mvg)||(nF_&1)==1||stir())"),
("function shadows(){","""// does anything near enough to show its shadow move or dance? Then the shadow has to be drawn anew with every picture
let stirX={};function stir(){const X=cam.position.x,Z=cam.position.z,D=low?40:70,near=(x,z)=>(x-X)**2+(z-Z)**2<D*D;let y=false;if(life&&!life.off)for(const a of life.a)if(a.fade>.02&&!a.hid&&near(a.x,a.z)){y=true;break}
 for(const k in rigs){const r=rigs[k];if(!r||r==rig||!r.root.visible)continue;const p=r.root.position,o=stirX[k]||(stirX[k]={x:p.x,z:p.z});if(!y&&Math.hypot(p.x-o.x,p.z-o.z)>.002&&near(p.x,p.z))y=true;o.x=p.x;o.z=p.z}return y}
function shadows(){""")]
assert 'function stir()' not in t,'already in'
for a,b in E:assert t.count(a)==1,(t.count(a),a);t=t.replace(a,b)
open(f,'w',encoding='utf8').write(t);print('steady shadows: ok')
