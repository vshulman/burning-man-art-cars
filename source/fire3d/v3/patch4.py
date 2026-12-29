# Fire brightness switch. usage: patch4.py <site folder>. Run after patch3 is in (it is live). Edits app.js by exact text.
import sys
p=sys.argv[1]+'/app.js';s=open(p).read()
for a,b in[
 ("['fgrade','Fire grade',[['3',3],['5',5],['6',6],['7',7],['8',8],['9',9],['10',10]]],","['fgrade','Fire grade',[['3',3],['5',5],['6',6],['7',7],['8',8],['9',9],['10',10]]],['fbri','Fire brightness',[['1',.35],['2',.5],['3',.65],['4',.8],['5',1]]],"),
 ("fgrade:low?0:2,","fgrade:low?0:2,fbri:2,"),
 ("setFire(qv('fgrade'));","fl.setBright(qv('fbri'));setFire(qv('fgrade'));")]:
    assert s.count(a)==1,('missing',a[:80]);s=s.replace(a,b)
open(p,'w').write(s)
