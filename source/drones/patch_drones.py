# Hooks drones.js into the page. Usage: python3 patch_drones.py <site folder>. Safe to run twice. Stops if a place it needs has changed.
import sys,os
D=sys.argv[1];p=os.path.join(D,'app.js');s=open(p).read()
assert os.path.exists(os.path.join(D,'drones.js')),'copy drones.js into the site folder too'
a="carGlow();camera(dt,t);caption();";b="droneShow(dt);"+a
if b not in s:
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
if 'function droneShow(' not in s:
    s=s.rstrip('\n')+r"""
// ---- the night drone show. Its code is fetched the first time it gets dark, after the page is up
var dsh,dshW;function droneShow(dt){const n=L.night;if(!dshW){if(n>.2&&document.body.classList.contains('ready')){dshW=1;setTimeout(async()=>{try{const{DroneShow}=await import('./drones.js'),d=new DroneShow();d.group.visible=true;d.body.visible=true;await Promise.all(views().flatMap(v=>[prebuild(R,scene,v,d.pts),prebuild(R,scene,v,d.body)]));d.reset();scene.add(d.group);dsh=window.__app.drones=d}catch(e){console.error(e);setTimeout(()=>dshW=0,30000)}},1500)}return}
 if(!dsh)return;const near=[];for(const k in rigs)if(rigs[k].root.visible)near.push([rigs[k].root.position.x,rigs[k].root.position.z]);dsh.update(dt,{cam:cam.position,px:2*Math.tan(cam.fov*Math.PI/360)/(innerHeight*dpr),night:n,wind:Math.min(1,state.wind*.5+state.dust),near,h:innerHeight*dpr,places:world.places})}
"""
open(p,'w').write(s);print('ok')
