# Slow devices keep the chosen fire grade's look and get it from fewer rays and steps (fl.ease), instead of dropping to grade 6. usage: patch7.py <site folder>
import sys
p=sys.argv[1]+'/app.js';s=open(p).read()
for a,b in[
 ("setQ('cars',0);setQ('fgrade',2)}","setQ('cars',0);fease=mine.fgrade==null?1:0}"),
 ("function setFire(g){","let fease=0;function setFire(g){fl.ease=fease;")]:
    assert s.count(a)==1,('missing',a[:80]);s=s.replace(a,b)
open(p,'w').write(s)
