# Final fire defaults: brightness 5, grade 8 everywhere, easing to 6 and then 3 when the page lightens itself. usage: patch6.py <site folder>
import sys
p=sys.argv[1]+'/app.js';s=open(p).read()
for a,b in[
 ("fgrade:low?0:2,fbri:2,","fgrade:4,fbri:4,"),
 ("if(!lite){setQ('cars',0);setQ('fgrade',0)}else setQ('refl',0);","if(!lite){setQ('cars',0);setQ('fgrade',2)}else{setQ('refl',0);setQ('fgrade',0)}")]:
    assert s.count(a)==1,('missing',a[:80]);s=s.replace(a,b)
open(p,'w').write(s)
