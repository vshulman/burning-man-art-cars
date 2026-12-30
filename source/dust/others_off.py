# others_off.py <site folder>: turns the dust behind the other cars off. One edit in app.js
import sys
p=sys.argv[1]+'/app.js';s=open(p).read();a="wheelDust(dt);othersDust(dt);kd.update(";assert s.count(a)==1
open(p,'w').write(s.replace(a,"wheelDust(dt);kd.update("))
