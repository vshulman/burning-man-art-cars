import sys
p=sys.argv[1]+'/app.js';s=open(p).read()
def r(a,b):
    global s
    assert a in s,('missing',a[:80]);s=s.replace(a,b)
r("fl.scale=qv('fireq')>20?.6:qv('fireq')>14?.5:.36;","{const q=Q.fireq;fl.scale=[.45,.6,.9][q];fl.floor=[400,600,900][q];fl.thin=[.6,.67,1][q]}")
r("[['Low',12],['Medium',18],['High',26]]","[['Low',11],['Medium',16],['High',26]]")
r("float a=textureLod(uFT,vec2((mod(f,12.)+u)/12.,(floor(f/12.)+v)/8.),0.).r","float a=textureLod(uFT,vec2((mod(f,10.)+u)/10.,(floor(f/10.)+v)/8.),0.).r")
open(p,'w').write(s)
