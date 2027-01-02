"""ride-weather.py <site>, right AFTER multiplayer/next-invite/install.py: a guest who opened a ride link while the group had other weather than Light wind got an error, because the room's first message came before the ground existed, and then had another moon, clouds and clock. The weather now waits until the ground is there. One place in app.js. Does nothing if install.py already has it."""
import sys
p=sys.argv[1].rstrip('/')+'/app.js';s=open(p,encoding='utf8').read();b='v3:new V3(),setAir:i=>{if(mud)setAir(i);else link.air=i},go,';a='v3:new V3(),setAir,go,'
if b in s:sys.exit(print('already in'))
assert s.count(a)==1;open(p,'w',encoding='utf8').write(s.replace(a,b));print('guests get the weather of the group')
