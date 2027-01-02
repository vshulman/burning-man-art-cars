# round3.py <site> : third round on a site that has the bicycles already: riders up close, other LED patterns, rusty bell and string of lights, flag. Called by install.py.
import sys,os,shutil,subprocess
H=os.path.dirname(os.path.abspath(__file__));S=sys.argv[1].rstrip('/')+'/';f=S+'app.js';s=open(f,encoding='utf8').read()
IMP="import {BK,BK_EMIT,BK_DUST,BK_GLOW,bkMat,fitBike,makeVelo} from './velo.js';\n"
if 'rider.js' not in s:
    E=[(IMP,"import {BK,BK_EMIT,BK_DUST,BK_GLOW,bkMat,fitBike,makeVelo,VELO} from './velo.js';\nimport {riders} from './rider.js';import {isLed,ledF,LED} from './leds.js';\n"),
     ("  if(nm=='sail'||nm=='skin')f=f.replace(","  if(!rg.far&&isLed(nm,rg.c?.bike)){s.uniforms.uLed=LED[rg.c.bike];f=ledF(f)}\n  if(nm=='sail'||nm=='skin')f=f.replace("),
     ("traffic.A[i]:null});\nfunction place(){","traffic.A[i]:null});\n// who sits on your own bike: two people in full detail, one of them at random\n{const h=VELO.hero=riders({R,low,env:m=>{if(carEnv&&m.envMap!=carEnv.texture)m.envMap=carEnv.texture;m.envMapIntensity=scene.environmentIntensity*(1+.7*L.night)},prebuild:m=>Promise.all(views().map(v=>prebuild(R,scene,v,m)))});scene.add(h.group);VELO.lights={neck,a:jarA,b:jarB,c:inside,d:cowl}}\nfunction place(){"),
     ("const c=CARS[i],k='c'+i;got[k]=0;return jobs[i]=","const c=CARS[i],k='c'+i;got[k]=0;if(c.bike)VELO.hero.pick(0,1);return jobs[i]="),
     ("await Promise.race([early_,nap(20000)])","await Promise.race([Promise.all([early_,VELO.hero.pick(0,1)]),nap(20000)])")]
    bad=[(s.count(a),a[:80]) for a,b in E if s.count(a)!=1]
    if bad:print('ROUND 3: NOTHING WRITTEN',bad);sys.exit(1)
    for a,b in E:s=s.replace(a,b)
    open(f,'w',encoding='utf8').write(s)
for x in('velo.js','rider.js','leds.js'):shutil.copy(f'{H}/new/{x}',S)
for x in os.listdir(H+'/models'):
    if x.startswith(('rider-','beater-bike','bikes-far')):shutil.copy(f'{H}/models/{x}',S+'models/')
sys.exit(subprocess.call([sys.executable,H+'/knobs/patch.py',S]))
