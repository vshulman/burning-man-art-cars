# Valyrian Steel, shinier: python3 patch-shine.py <site>. Changes valyrian.js and two spots in app.js. Run once.
import sys,os
d=sys.argv[1]; P={}
def r(f,a,b):
    s=P.get(f) or open(os.path.join(d,f)).read()
    if s.count(a)!=1: sys.exit('COULD NOT PLACE (%d) in %s: %s. Nothing was changed.'%(s.count(a),f,a[:70]))
    P[f]=s.replace(a,b)
v='valyrian.js'; a='app.js'
r(v,"{vsteel:.10,vhose:.20,vplate:.18,vdark:.40,","{vsteel:.03,vhose:.08,vplate:.07,vdark:.25,")
r(v,"export function valMat(m){","// polished stainless: smoother than the model file says\nconst SHINE={vsteel:.09,vhose:.18,vplate:.18};\nexport function valMat(m){const s=SHINE[(m.name||'').split('.')[0]];if(s)m.roughness=s;")
r(v,"pow(max(0.,dot(n,h)),14.)","pow(max(0.,dot(n,h)),${k[2]||'14.'})")
r(v,"vsteel:G(['.30','.75']),vhose:G(['.30','.45']),vplate:G(['.30','.45'])","vsteel:G(['.14','2.4','40.']),vhose:G(['.15','1.5','30.']),vplate:G(['.14','1.6','26.'])")
r(v,"export const VAL_DEFS=`uniform vec3 uVC[${N}];`;","""export const VAL_DEFS=`uniform vec3 uVC[${N}];float gVN=0.;`;
// what the steel mirrors: a little more contrast by day. The night sky lights it evenly, which reads as matte paint, so at night most of that goes and the lamps inside do the work
export const VAL_SHINE='{vec3 w=vec3(.3,.59,.11);float y=dot(reflectedLight.indirectSpecular,w);reflectedLight.indirectSpecular*=mix(mix(.70,1.22,smoothstep(.10,.75,y)),.32,gVN);}';""")
r(v,"float k=max(0.,emissiveK-.03);","float k=max(0.,emissiveK-.03);gVN=min(1.,k);")
r(a,"import {uVC,VAL,VAL_DEFS,","import {uVC,VAL,VAL_SHINE,VAL_DEFS,")
r(a,"reflectedLight.indirectSpecular*=min(1.,5./max(q,.001));}'+`","reflectedLight.indirectSpecular*=min(1.,5./max(q,.001));}'+(VAL.test(nm)?VAL_SHINE:'')+`")
for f in P: open(os.path.join(d,f),'w').write(P[f])
print('done')
