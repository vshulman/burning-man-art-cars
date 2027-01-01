# milky-way.py <site>: the Milky Way's pattern follows its band instead of the compass, so its dark lanes are no longer pulled into long stripes near the horizon. No cost. NOT approved for live yet
import sys
f=sys.argv[1].rstrip('/')+'/sky.js';s=open(f,encoding='utf8').read();a='vec2 mu=vec2(atan(d.z,d.x)*2.,band*3.4);';assert s.count(a)==1
open(f,'w',encoding='utf8').write(s.replace(a,'vec3 mt_=normalize(vec3(0.,1.,0.)-ax*ax.y),mo_=cross(ax,mt_);vec2 mu=vec2(atan(dot(d,mo_),dot(d,mt_))*2.,band*3.4);'));print('milky way in')
