# python3 install.py <copy of the site>: moon phases. Checks every spot first, changes nothing if one is missing. Run once
import sys,os,shutil
d=sys.argv[1];F={};here=os.path.dirname(os.path.abspath(__file__))
def rd(n):
    if n not in F:F[n]=open(d+'/'+n,encoding='utf8').read()
    return F[n]
def put(n,a,b):
    s=rd(n);assert s.count(a)==1,(n,s.count(a),a[:90]);F[n]=s.replace(a,b)
if 'moon.js' in rd('sky.js'):sys.exit('already installed')
# sky.js: six small spots, none of them in the clouds
put('sky.js',"import * as THREE from 'three';","import * as THREE from 'three';\nimport {moonU,moonGLSL,uMoonA} from './moon.js';")
put('sky.js',"uniform float uDust,uNight,uStorm;","uniform float uDust,uNight,uStorm,uMoonA;")
put('sky.js',"(.25+uNight*1.6)","(.25+uNight*1.6*uMoonA)")
put('sky.js',"this.u={uStorm:shared.uStorm,","this.u={uMoonA,uStorm:shared.uStorm,")
put('sky.js',"uMoon:{value:this.moon},","uMoon:{value:this.moon},...moonU,")
put('sky.js',"+SKYLOOK+NOISE+`\n   void main(){","+SKYLOOK+NOISE+moonGLSL+`\n   void main(){")
put('sky.js',"c+=sc*s*n*2.6;","c+=sc*s*n*2.6*uStars.x;")
put('sky.js',"*2.4*mw*n;","*2.4*mw*n*uStars.y;")
s=rd('sky.js');a=s.index("     float mm=dot(d,uMoon);");b=s.index("pow(max(mm,0.),700.));}",a);assert b-a<700
# with the sunset sky package (install that one first) thick cloud passes in front of the moon
moon_="c=mix(c,moonOn(c,skyAt(d),d,uMoon),thru);" if 'float thru' in s[:a] else "c=moonOn(c,skyAt(d),d,uMoon);"
F['sky.js']=s[:a]+"     "+moon_+"}"+s[b+len("pow(max(mm,0.),700.));}"):]
# app.js
put('app.js',"import {wear,wearFn,","import {moon,PHASES} from './moon.js';\nimport {wear,wearFn,")
put('app.js',"const night=1-ss(el,-13,-3.5);shared.uNight.value=night;","const night=1-ss(el,-13,-3.5);moon.set(sky,el,state.t<12);shared.uNight.value=night;")
put('app.js',"key.color.set(.58,.72,1);key.intensity=.30*ss(el,-1.2,-9)","key.color.setRGB(...moon.p.lc);key.intensity=moon.p.lt*ss(el,-1.2,-9)")
put('app.js',"1-state.dust:.35,gl:GL_","1-state.dust:.6*moon.k,gl:GL_")
# no moon, no moon shadow to draw
put('app.js',"key.shadow.autoUpdate=!key.shadow.map||shOn&&(","key.shadow.autoUpdate=!key.shadow.map||shOn&&key.intensity>.001&&(")
put('app.js',"const PF=[['cars',","const PF=[['moon','Moon',[['Random',null],['None','none'],['Crescent','crescent'],['Half','half'],['Full','full']]],['cars',")
put('app.js',",Q={up:1,cars:1,",",Q={moon:0,up:1,cars:1,")
put('app.js',"function applyQ(){","function moonQ(){const f=qv('moon');if(moon.fixed!=f){moon.fixed=f;dirty=1}}\nfunction applyQ(){moonQ();")
put('app.js',"const start=d=>{","moon.begin(link.moon);if(link.moon){Q.moon=0;delete mine.moon;rowText()}moonQ();const start=d=>{")
put('app.js',"h:S.h,t:state.t,air,","h:S.h,t:state.t,moon:moon.phase,air,")
put('app.js',"t:state.to??state.t,air})","t:state.to??state.t,moon:moon.phase,air})")
put('app.js',"window.__app.wear=wear;","window.__app.wear=wear;window.__app.moon=moon;")
# link.js: ?moon=none|crescent|half|full, and the same word in links made at night
put('link.js',"export const link={car,","const moon=['none','crescent','half','full'].find(k=>k==flat(get('moon')))||null;\nexport const link={car,moon,")
put('link.js',"+'&weather='+AIRS[s.air][0]","+'&weather='+AIRS[s.air][0]+(s.moon&&(s.t>20||s.t<6.2)?'&moon='+s.moon:'')")
for n,s in F.items():open(d+'/'+n,'w',encoding='utf8').write(s)
shutil.copy(here+'/moon.js',d+'/moon.js');print('moon: installed')
