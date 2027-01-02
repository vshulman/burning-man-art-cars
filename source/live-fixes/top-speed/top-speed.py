"""top-speed.py <site>: no car you drive goes faster than 30 mph (13.41 m/s) on the speedometer, and "Remove speed limit" in the settings (off by default, remembered) gives every car today's own top speed back. Changes app.js only.
Only golden-mean, mister-fusion and valyrian-steel ever passed 30 mph (46 to 48). Pulling away stays as it was up to about 25 mph, a soft limit takes over above that.
topOf: with the limit on, the three fast cars have their engine sound, gears and camera at 30 mph as they were at the old full speed. cars.js keeps the real numbers.
Before or after patch-size.py. Undo: throw the copy away."""
import sys
p=sys.argv[1].rstrip('/')+'/app.js';s=open(p,encoding='utf8').read()
E=[("function drive(dt){","// 30 mph is the limit, unless the visitor takes it away in the settings. topOf: full speed as the engine sound and the camera know it\nconst free=()=>!!qv('free'),topOf=()=>free()?C.top:Math.min(C.top,18.5);\nfunction drive(dt){"),
("C.acc*(1-Math.pow(clamp(f/C.top,0,1),1.6))","Math.min(C.acc*(1-Math.pow(clamp(f/C.top,0,1),1.6)),free()?99:(13.97-f)*1.5)"),
("const top=Math.abs(f)/C.top,gear=","const top=Math.abs(f)/topOf(),gear="),
("busy=clamp(ss(av/C.top,","busy=clamp(ss(av/topOf(),"),
("['Full','full']]],['cars',","['Full','full']]],['free','Remove speed limit',[['Off',0],['On',1]]],['cars',"),
("Q={moon:0,","Q={moon:0,free:0,")]
for a,b in E:
    assert s.count(a)==1,a
    s=s.replace(a,b)
open(p,'w',encoding='utf8').write(s);print('30 mph limit in')
