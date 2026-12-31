# patch-night-freeze.py <site folder>: a car taken out of memory at night stopped the picture for good (dinoShow read a car that was gone, before the frame was drawn)
import sys
p=sys.argv[1]+'/app.js';s=open(p).read()
for a,b in[("E.song=null;for(const c of lifeE.cars){const me=","E.song=null;for(const c of lifeE.cars){if(!rigs[c.id])continue;const me="),
 ("animate(dt);droneShow(dt);dinoShow(dt);carGlow()","animate(dt);extra_(droneShow,dt);extra_(dinoShow,dt);carGlow()"),
 ("const abs_=Math.abs,dinoE={cars:[]};","const abs_=Math.abs,dinoE={cars:[]};\n// an extra that fails must never stop the picture\nfunction extra_(f,dt){if(f.off>9)return;try{f(dt)}catch(e){f.off=(f.off||0)+1;console.error(e)}}")]:
    assert s.count(a)==1,a;s=s.replace(a,b)
open(p,'w').write(s)
