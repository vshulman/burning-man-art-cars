# python3 low-sun.py <site folder>, once, on a copy that has the new ground. Only world.js.
# With the sun on the horizon only the steepest grains of the loose dust caught it: orange flecks on blue grey. The dust's bumps now flatten as the sun goes down.
import sys
f=sys.argv[1]+'/world.js';s=open(f,encoding='utf8').read()
def r(a,b):
    global s
    n=s.count(a);assert n==1,(n,a[:80]);s=s.replace(a,b)
r(" {float nf=1.-smoothstep(15.,130.,dist),nb=1.-smoothstep(60.,300.,dist);gSl="," {float nf=1.-smoothstep(15.,130.,dist),nb=1.-smoothstep(60.,300.,dist),ls=1.;\n#if NUM_DIR_LIGHTS > 0\n ls=clamp(dot(directionalLights[0].direction,(viewMatrix*vec4(0.,1.,0.,0.)).xyz)*3.2,.14,1.);\n#endif\n gSl=")
r("(d1.gb*2.-1.)*.85,du)","(d1.gb*2.-1.)*.85*ls,du)")
r("*(.05+.17*du)*nb)","*(.05+.17*du)*mix(1.,ls,du)*nb)")
open(f,'w',encoding='utf8').write(s);print('ok')
