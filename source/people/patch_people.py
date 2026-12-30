"python3 patch_people.py <site folder>: loads the realistic people after everything else. ?old keeps the earlier ones"
import sys
p=sys.argv[1]+'/app.js';s=open(p).read()
if 'people.js' in s:print('already done');sys.exit()
a="scene.add(l.group);GL_.s.add(l.pool);life=l}catch(e){console.error(e)}}"
assert s.count(a)==1,'app.js moved, look for the end of people()'
s=s.replace(a,"scene.add(l.group);GL_.s.add(l.pool);life=l;if(!/[?&]old\\b/.test(location.search))await folk(l)}catch(e){console.error(e)}}\n// the realistic bodies, fetched last. If they fail to load, the simple ones stay\nasync function folk(l){await next();const[{loadFolk},{FOLK_U,LEDTXT}]=await Promise.all([import('./people.js'),import('./night.js')]);const f=await loadFolk({R,low,u:FOLK_U,wire:LEDTXT,haze,max:low?24:40});const v=views(),jobs=[];for(const m of f.mesh.flat()){for(const x of v)jobs.push(prebuild(R,scene,x,m));await next()}await Promise.all(jobs);for(const m of f.mesh.flat())for(const t of[m.material.map,m.material.normalMap])if(t){R.initTexture(t);await next()}scene.add(f.group);l.folk=f}")
open(p,'w').write(s);print('ok')
