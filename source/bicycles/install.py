# python3 install.py <site folder> : adds the two bicycles (Beater Bike, E-Bike). Run it on a copy, once. Nothing is written unless every line it changes is found exactly once.
import sys,os,re,shutil,json
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); S=sys.argv[1].rstrip('/')+'/'; F={}; bad=[]; IDS=['beater-bike','e-bike']; C={i:json.load(open(f'{H}/cars/{i}.json')) for i in IDS}
rd=lambda f:F.setdefault(f,open(S+f,encoding='utf8').read())
def R(f,a,b,n=1):
    s=rd(f)
    if s.count(a)!=n: bad.append((f,s.count(a),a[:90])); return
    F[f]=s.replace(a,b)
A='app.js'
if 'velo.js' in rd(A): sys.exit('already there')
have=re.findall(r"^ \{id:'([\w-]+)'",rd('cars.js'),re.M)
# --- materials, as for the other cars
R(A,"import {n2Fan,","import {BK,BK_EMIT,BK_DUST,BK_GLOW,bkMat,fitBike,makeVelo} from './velo.js';\nimport {n2Fan,")
R(A,"Object.assign(EMIT,","Object.assign(EMIT,BK_EMIT,"); R(A,"Object.assign(GLOW,","Object.assign(GLOW,BK_GLOW,"); R(A,"...LUCY_DUST,","...LUCY_DUST,...BK_DUST,")
R(A,"  if(VAL.test(nm))valMat(m);","  if(BK.test(nm)){bkMat(m,nm);if(m.userData.noCast)o.castShadow=false}\n  if(VAL.test(nm))valMat(m);")
# --- the rig and the ride
R(A,"r.lasers.push(m)}\n return r}","r.lasers.push(m)}\n if(c.bike)fitBike(r);return r}")
R(A,"let ta=null;\n fw.set(","let ta=null;\n if(rig.bike){if(tour.on&&state.mode=='drive'){const w=tour.wheel(S.v);g=w.a>.15?clamp(w.a,.3,1):w.a<-.4?-.5:0;st=clamp(w.st*1.6,-1,1)}velo.ride(dt,g,st);return}\n fw.set(")
R(A," const me_=body(C);for(const[x,z,r]of solids())"," bounds();\n//@1\n const me_=body(C);for(const[x,z,r]of solids())")
R(A," S.v=f;S.slip=s;const ax=(f-f0)/dt,ay=yr*f;\n","//@2\n S.v=f;S.slip=s;const ax=(f-f0)/dt,ay=yr*f;\n")
if not bad: # what you can't drive through moves into a function of its own, so that the bikes use it too
    s=F[A]; i=s.index('//@1\n'); j=s.index('//@2\n'); mid=s[i+5:j]; s=s[:i]+s[j+5:]; F[A]=s.replace("\nfunction drive(dt){","\n// keeps your car out of what is solid, and on the playa\nfunction bounds(){"+mid.strip()+"}\nfunction drive(dt){",1)
R(A,"function place(){","const velo=makeVelo({S,keys,state,calm,snd,head,night:()=>L.night,get mud(){return mud},get kd(){return kd},tracks:()=>tracks,rides:()=>rides,rig:()=>rig,rigs:()=>rigs,free,bounds,tour:()=>tour.on,along:()=>!!window.__tg?.me.ride,net:i=>window.__tg?.away?.(+i)&&(rigs[i].root.visible||rigs[i].lit)?traffic.A[i]:null});\nfunction place(){")
R(A,"place();roll(dt);","place();velo.frame(dt);roll(dt);")
R(A,"function wheelDust(dt){if(state.mode!='drive'||C.walk||","function wheelDust(dt){if(state.mode!='drive'||C.walk||C.bike||")
R(A,"b.hidden=!C.fire.length&&!C.whistle&&!C.arms&&!C.pal","b.hidden=!C.fire.length&&!C.whistle&&!C.arms&&!C.pal&&!C.bell")
R(A,"many=nF>3;","many=nF>3;if(C.bell){if((keys.fire||inp.fire)&&document.activeElement?.type!='range'){if(!velo.held)velo.act();velo.held=1}else velo.held=0}")
R(A,"P.fov=66+n*10;P.t.set(tmp.x+Math.cos(h)*10,","if(C.bike&&!window.__tg?.me.ride){velo.eye(tmp);P.p.copy(tmp)}P.fov=(C.bike?84:66)+n*10;P.t.set(tmp.x+Math.cos(h)*10,")
R(A,"P.roll=-S.roll*.7}","P.roll=-S.roll*(C.bike?.5:.7)}")
R(A,"tmp.y-1.0-(cc.pitch-.17)*9","tmp.y-(C.bike?10*velo.look():1)-(cc.pitch-.17)*9")
R(A,"SLOT.forEach((q,i)=>{const c=CARS[i];if(c.walk){","SLOT.forEach((q,i)=>{const c=CARS[i];if(c.bike)return;if(c.walk){")
R(A,"scene.add(l.group);GL_.s.add(l.pool);life=l;","scene.add(l.group);GL_.s.add(l.pool);l.o.ride=(F,e,dt)=>velo.rider(F,e,dt);life=l;")
R(A,"const PACK={","const PACK={"+''.join(f"'models/{i}.json':{C[i]['bytes']}," for i in IDS))
# a bike that isn't loaded is nowhere: no light version, no spot on the map, no shade. A loaded one has a light version for the distance, in a small file of its own
R(A,"else if(i!=state.sel&&i!=pend)o[i]=gh[i]","else if(!c.bike&&i!=state.sel&&i!=pend)o[i]=gh[i]")
R(A,"d>(NEAR*(r.root.visible?1.12:1))**2","d>(NEAR*(r.c.bike?1.4:1)*(r.root.visible?1.12:1))**2")
R(A,"CARS.forEach((c,i)=>{const r=rigs[i],q=r||gh[i];if(!q||","CARS.forEach((c,i)=>{const r=rigs[i],q=r||gh[i];if(c.bike&&!r||!q||",2)
R(A,"for(const c of CARS){const l=el('li'),t=el('div')","for(const c of CARS){if(c.bike)continue;const l=el('li'),t=el('div')")
R(A,"const r=rigs[i];if(r?r.root.visible||","const r=rigs[i];if(c.bike&&!r)return;if(r?r.root.visible||")
# version 47 and later write this line a little differently
far_="const g=await parse(await model('models/crowd.json'));try{g.scene.add(...(await parse(await model('models/bikes-far.json'))).scene.children)}catch(e){console.error(e)}"
if "model('models/crowd.json'));if(EASE)" in rd(A): R(A,"const g=await parse(await model('models/crowd.json'));",far_)
else: R(A,"const g=await parse(await model('models/crowd.json')),c=new Crowd(",far_+"const c=new Crowd(")
# a page that opens on a bike waits for the rider: the people come before the curtain opens instead of after it
R(A,"mark('rehearsed');await nap(0);","mark('rehearsed');await nap(0);if(C.bike){let on=true;const go=()=>{if(on){tick(1/30);requestAnimationFrame(go)}};requestAnimationFrame(go);early_=people().then(()=>life&&folk(life)).catch(e=>console.error(e));await Promise.race([early_,nap(20000)]);on=false;mark('rider')}")
R(A,"loadFar,people,","loadFar,()=>early_||people(),"); R(A,"()=>life&&!/[?&]old","()=>!early_&&life&&!/[?&]old")
R(A,"prepare=(g,fade)=>aheadOn&&early&&!document.hidden?","prepare=(g,fade)=>aheadOn&&early&&!document.hidden&&document.body.classList.contains('ready')?")
R(A,"async function people(){","let early_=null;async function people(){")
# the e-bike's headlight: one light for all cars, so it must know how bright the car alone would have it. The colour of the cone becomes a number, so that no new shader is needed when it is switched on
R(A,"head.intensity=g(r.head[1],.22);","head.userData.n=head.intensity=g(r.head[1],.22);")
R(A,"uniforms:{k:{value:0}},vertexShader:'varying float vX;varying vec3 vN,vP;","uniforms:{k:{value:0},kc:{value:new THREE.Color(1,.78,.46)}},vertexShader:'varying float vX;varying vec3 vN,vP;")
R(A,"uniform float k;void main(){float e=clamp(abs(dot(vN,vP))","uniform float k;uniform vec3 kc;void main(){float e=clamp(abs(dot(vN,vP))")
R(A,"gl_FragColor=vec4(vec3(1.,.78,.46)*k*pow(e,2.2)","gl_FragColor=vec4(kc*k*pow(e,2.2)")
# --- the other files
R('load.js',"export const PICS={","export const PICS={"+''.join(f"'{i}':[{','.join(repr(x) for x in C[i]['pics'])}]," for i in IDS))
F['bounce.js']=rd('bounce.js').rstrip()+"\nexport{high,KIND,N as noiseAt};\n"
# a rider's hands: a fist that fits a handlebar (second row -1), and from the saddle only arms and legs are drawn (-2)
R('people.js',"<${this.mv.fist.at+this.mv.fist.n};if(vFn<0&&!fist)return;","<${this.mv.fist.at+this.mv.fist.n},bar=i1.y<-.5;fist=fist||bar;if(vFn<0&&!fist)return;")
R('people.js',"float x=dot(d,uHf[k])-uHk[k].x,y=dot(d,uHn[k])-uHk[k].y,R=uHk[k].x/2.9;","float kx=uHk[k].x*(bar?.96:1.),x=dot(d,uHf[k])-kx,y=dot(d,uHn[k])-uHk[k].y,R=bar?.0265:kx/2.9;")
R('people.js',"float a=min(x/R,3.1)","float a=min(x/R,bar?3.7:3.1)")
R('people.js',"vFd=i1.w;","vFd=i1.y<-1.5&&dot(aW,vec4(lessThan(aI,vec4(5.6))))>.55?0.:i1.w;")
R('fx.js',"s(this.eg.gain,drive&&!walk?","s(this.eg.gain,drive&&!walk&&!car?.bike?"); R('fx.js',"if(drive&&!walk&&this.r1>this.r0","if(drive&&!walk&&!car?.bike&&this.r1>this.r0")
R(A,"busy:r=>inl.some(","busy:r=>r.c.bike||inl.some("); R('traffic.js',"const HULL={","const HULL={'beater-bike':[-.9,.9,.33,.35],'e-bike':[-.95,.9,.35,.35],")
n0=len(have); im=Image.open(S+'garage.webp').convert('RGBA')
if im.size!=(400*n0,300): bad.append(('garage.webp',im.size,n0))
m=re.search(r"const CELL=\[8,(\d+)\]",rd('root.js'))
if not m: bad.append(('root.js',0,'CELL'))
else: F['root.js']=rd('root.js').replace(m[0],f"const CELL=[8,{max(int(m[1]),6+-(-(n0+2-20)//8))}]")
c=rd('cars.js'); at=c.find("}];",c.rfind("{id:'"))
if at<0: bad.append(('cars.js',0,'end of list'))
F['cars.js']=c[:at]+"},\n"+open(H+'/cars/entries.js',encoding='utf8').read().rstrip()+c[at+1:]
if bad: print('NOTHING WRITTEN. Could not place:'); [print(' ',*b) for b in bad]; sys.exit(1)
for f,s in F.items(): open(S+f,'w',encoding='utf8').write(s)
o=Image.new('RGBA',(im.width+800,300)); o.paste(im,(0,0))
for k,i in enumerate(IDS):
    p=f'{H}/cars/{i}.garage.png'
    if os.path.exists(p): o.paste(Image.open(p).convert('RGBA').resize((400,300),Image.LANCZOS),((n0+k)*400,0))
    else: print('no garage picture yet for',i)
o.save(S+'garage.webp',quality=88,method=6); shutil.copy(H+'/new/velo.js',S)
for i in IDS+['bikes-far']: shutil.copy(f'{H}/models/{i}.json',S+'models/')
for p in sorted({p for i in IDS for p in C[i]['pics']}): shutil.copy(f'{H}/tex/cars/{p}.webp',S+'tex/cars/')
print('installed,',n0+2,'cars')

# third round: the riders up close, LED colors, rusty bell, string of lights
import subprocess,sys as _s
_s.exit(subprocess.call([_s.executable,H+'/round3.py',S]))
