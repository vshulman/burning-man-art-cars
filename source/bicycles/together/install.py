# python3 install.py <site folder> : run it on a finished folder, after bicycles/with-friends.py and before photo-button/install.py.
# 1. several friends can ride the same kind of bike at once (anything with `bike:` in cars.js). 2. some e-bikes have a basket with two giant googly eyes.
import sys,os,json,shutil
S=sys.argv[1].rstrip('/');H=os.path.dirname(os.path.abspath(__file__));bad=0;T={}
def rd(f):
    if f not in T:T[f]=open(S+'/'+f,encoding='utf8').read()
    return T[f]
def r(f,a,b,n=1):
    global bad
    s=rd(f)
    if s.count(a)!=n: print(f,'found',s.count(a),'times instead of',n,':',a[:90]);bad=1
    else: T[f]=s.replace(a,b)
A,V,G,L='app.js','velo.js','together.js','leds.js'
# ---------------------------------------------------------------- app.js: a friend's bike is a copy of the entry in CARS, put behind the real ones. Lists, arrows and tours count only to N0
# friends' bikes: a few in full detail on top of the limit for cars (they are small), and far away the light model of their kind, for copies as well
r(A,"r.root.visible=i<n&&!far&&!t;","r.root.visible=(i<n||r.bike&&r.bike.net&&i<n+(low?1:3)&&d<(low?150:900))&&!far&&!t;")
r(A,"farCars.add(i,q.x,q.z,q.h,0,","farCars.add(c.of??i,q.x,q.z,q.h,0,")
# a friend's bike shows together with its rider: its shaders are built by warm(), so it needn't wait for its turn at the gate
r(A,"state.sel==i||pend==i?3:1);rigs[i]=r;","state.sel==i||pend==i?3:1);if(c.bike)r.root.traverse(o=>{o.userData.now=true});rigs[i]=r;".replace("pend==i?3","pend==i||c.of!=null?3"))
# a bike next to the camera stays in the picture, only one right in front of the lens is left out (the rule is meant for cars)
r(A,"l=Math.hypot(x,z);if(l<q.c.hit+.9)return true;","l=Math.hypot(x,z);if(q.c.bike)return l<1.1;if(l<q.c.hit+.9)return true;")
r(A,"const ROWZ=150,SLOT=[];","const N0=CARS.length,ROWZ=150,SLOT=[];")
r(A,"0,CARS.length-1)","0,N0-1)",4);r(A,",-.3,CARS.length-.7)",",-.3,N0-.7)");r(A,"j=Math.min(i+1,CARS.length-1)","j=Math.min(i+1,N0-1)")
r(A,"roww:SLOT[SLOT.length-1].x","roww:SLOT[N0-1].x")
r(A,"if(tg.me.ride)return;const q=SLOT[state.sel]","if(tg.me.ride)return;const q=SLOT[C.of??state.sel]")
r(A,"tourD=CARS.map((_,i)=>i).sort(","tourD=[...Array(N0).keys()].sort(");r(A,"fresh=CARS.map((_,i)=>i).filter(","fresh=[...Array(N0).keys()].filter(");r(A,"??(was+7)%CARS.length","??(was+7)%N0")
r(A,"q.backgroundPosition=i*100/(CARS.length-1)+'% 0';q.backgroundSize=CARS.length*100+","q.backgroundPosition=i*100/(N0-1)+'% 0';q.backgroundSize=N0*100+")
r(A,"for(let i=0;i<CARS.length;i++){tmp.set(SLOT[i].x","for(let i=0;i<N0;i++){tmp.set(SLOT[i].x")
r(A,"I=CARS.map((_,i)=>i).filter(i=>i!=state.sel)","I=[...Array(N0).keys()].filter(i=>i!=state.sel)")
r(A,"o=CARS.map((_,i)=>i).filter(i=>!rigs[i]&&!jobs[i]&&","o=CARS.map((_,i)=>i).filter(i=>!rigs[i]&&!jobs[i]&&(CARS[i].of==null||state.mode!='row'&&tg.taken(i))&&")
r(A,"CARS.findIndex((_,i)=>!rigs[i]&&!jobs[i]&&","CARS.findIndex((c,i)=>(c.of==null||tg.taken(i))&&!rigs[i]&&!jobs[i]&&")
r(A,"setAttribute('aria-pressed',k==i));sync()","setAttribute('aria-pressed',k==(c.of??i)));sync()")
r(A,"async function go(i,d=0){i=(i+CARS.length)%CARS.length;","async function go(i,d=0){i=(i+N0)%N0;")
r(A,"for(let n=0;n<CARS.length&&tg.taken(i);n++)i=(i+d+CARS.length)%CARS.length","for(let n=0;n<N0&&tg.taken(i);n++)i=(i+d+N0)%N0")
r(A,"const step=d=>go((pend>=0?pend:state.sel)+d,d)","const own=i=>CARS[i].of??i,step=d=>go(own(pend>=0?pend:state.sel)+d,d)")
r(A,"const n=CARS.length,d=e.shiftKey?n-1:1;for(let i=((pend>=0&&rigs[pend]?pend:state.sel)+d)%n;i!=state.sel;i=(i+d)%n)","const n=N0,d=e.shiftKey?n-1:1,o=own(state.sel);for(let i=(own(pend>=0&&rigs[pend]?pend:state.sel)+d)%n;i!=o;i=(i+d)%n)")
r(A,"cars:CARS.length,pieces:","cars:N0,pieces:")
r(A,"const everyCar=()=>{","""// one more bike for a friend: same shape, its own place, LEDs and dust. less: nobody rides it any more
tg.more=b=>{const i=CARS.length,c={...CARS[b],of:b};CARS.push(c);SLOT.push({x:0,z:9000,h:0});caps[i]={p(){},ready(){},idle(){},fail(){}};gh.push({c,...SLOT[i],wheels:{},root:{visible:false,position:new THREE.Vector3(),rotation:{y:0}}});state.mus[i]=song;return i};
// a friend comes by on a bike that isn't here yet. There is no light version of it, so it doesn't wait in line behind the cars
tg.here=i=>!!rigs[i];tg.need=i=>{if(rigs[i]||jobs[i]||bad[i]>performance.now()||state.mode=='row'||has()>=(low?KEEP:KEEPC+4)||CARS.some((c,k)=>c.of!=null&&jobs[k]&&!rigs[k]))return;ensure(i)};
tg.less=i=>{const r=rigs[i];if(!r||i==state.sel||i==pend)return;delete rigs[i];delete jobs[i];traffic.drop(i);gput(gh[i],SLOT[i]);unload(r)};
const everyCar=()=>{""")
r(A,"{s.uniforms.uLed=LED[rg.c.bike];f=ledF(f)}","{s.uniforms.uLed=rg.uLed||(rg.uLed=rg.c.of==null?LED[rg.c.bike]:{value:0});f=ledF(f)}")
r(A,"rig:()=>rig,rigs:()=>rigs,free,bounds","look:i=>tg.looks(i),eyed:m=>!!tg.eyed?.(m),full:i=>tg.sitting().some(q=>q.i==i&&q.slot>1),rig:()=>rig,rigs:()=>rigs,free,bounds")
r(A,"tg.init({","tg.init({look:i=>VELO.code(rigs[i]),")
# ---------------------------------------------------------------- together.js: a bike goes by <car>--<the rider's number>-<its look>, so nobody is turned away
r(G,"const idx=id=>CARS.findIndex(c=>c.id==id),","""// bikes: everybody may have one of the same kind. On the line it is called <car>--<number of its rider>-<how it looks>
 const base=c=>String(c||'').split('--')[0],num=c=>+(/--(\\d+)-/.exec(c)?.[1]||0),bike=i=>!!CARS[i]?.bike,wire=i=>bike(i)?CARS[i].id+'--'+me.id+'-'+(A?.look?.(i)||'0'):CARS[i]?.id||'',sits=c=>!!A&&!!c&&CARS[A.state.sel]?.id==base(c),spot=c=>sits(c)?A.state.sel:idx(c),
  // here each friend's bike is a copy, the real entry stays yours. mine: whose copy is which. gone: the copies of those who just left, for whoever takes over the bar
  mine=new Map(),gone=new Map(),idle={},free_=k=>k!=null&&!(A&&k==A.state.sel&&!me.ride)&&![...mine.values()].includes(k);
 function place(id,car){const b=idx(car);if(!bike(b)){drop(id);return b}let i=mine.get(id);if(i!=null&&CARS[i].id==CARS[b].id)return i;i=gone.get(num(car));if(!(free_(i)&&CARS[i].id==CARS[b].id)){i=CARS.findIndex((c,k)=>c.of==b&&k!=A?.state.sel&&free_(k)&&![...gone.values()].includes(k));if(i<0)i=tg.more?tg.more(b):b;while(N.length<CARS.length)N.push(new Track(330))}gone.delete(num(car));mine.set(id,i);return i}
 function drop(id){if(mine.has(id)){gone.set(id,mine.get(id));mine.delete(id)}}
 let look_=0;function tidy(t){if(t>look_){look_=t+500;let b=null,d=95;for(const p of P.values()){if(p.ride||!p.pos||!bike(p.i))continue;const q=Math.hypot(p.pos.x-A.S.pos.x,p.pos.z-A.S.pos.z);if(q<d&&!tg.here?.(p.i))d=q,b=p}if(b)tg.need?.(b.i)}
  for(let i=CARS.length;i--&&CARS[i].of!=null;){if(i==A.state.sel||[...mine.values()].includes(i)){idle[i]=0;continue}idle[i]||=t;if(t-idle[i]>3000){for(const[k,v]of gone)if(v==i)gone.delete(k);tg.less?.(i)}}}
 const idx=id=>CARS.findIndex(c=>c.id==base(id)),""")
r(G,"s=Math.floor(Math.random()*FIRST.length);if(ok(near))","s=Math.floor(Math.random()*FIRST.length);near=CARS[near]?.of??near;if(ok(near))")
r(G,"const kept=()=>{const p=seatWas&&others().find(p=>!p.ride&&p.car==seatWas.car);if(!p||A?.state.sel!=p.i)return false;","const kept=()=>{const w=seatWas,D=w?others().filter(p=>!p.ride&&p.car&&base(p.car)==base(w.car)):[],p=D.find(p=>p.car==w.car)||D.find(p=>num(w.car)&&(num(p.car)==num(w.car)||w.n&&p.n==w.n));if(!p||!A)return false;if(A.state.sel!=p.i){if(!sits(p.car)||!bike(p.i))return false;mine.set(p.id,p.i=A.state.sel)}")
r(G,"if(d?.car)seatWas={car:d.car};me.ride=0;me.car=CARS[A?.state.sel??0]?.id||''}","if(d?.car)seatWas={car:d.car,n:d.n};me.ride=0;me.car=wire(A?.state.sel??0)}")
r(G,"voice.on)return","voice.on)return") if 0 else None
r(G,"endVoice();P.clear();tune=null","endVoice();P.clear();mine.clear();gone.clear();tune=null")
r(G,"if(idx(q.car)==A?.state.sel)toast(","if(sits(q.car))toast(")
r(G,"const i=q.ride?idx(P.get(q.ride)?.car||(q.ride==me.id?me.car:'')):idx(q.car)","const i=q.ride?(drop(q.id),q.ride==me.id?spot(me.car):P.get(q.ride)?.i??-1):place(q.id,q.car)")
r(G,"r.i=r.ride==me.id?idx(me.car):","r.i=r.ride==me.id?spot(me.car):")
r(G,"if(d0&&d0.car)seatWas={car:d0.car};","if(d0&&d0.car)seatWas={car:d0.car,n:d0.n};")
r(G,"for(const q of m.p||[])know(q,true);N.forEach(","for(const q of m.p||[])know(q,true);for(const id of[...mine.keys()])if(!P.has(id))drop(id);N.forEach(")
r(G,"if(A?.state.sel==idx(seatWas.car)&&!tg.taken(A.state.sel))","if(sits(seatWas.car)&&!tg.taken(A.state.sel))")
r(G,"!p.ride&&p.car==had&&crew","!p.ride&&p.car&&base(p.car)==base(had)&&crew")
r(G,"{car:had||me.car}","{car:me.car=wire(spot(had||me.car))}")
r(G,"P.delete(m.id);voice.gone(m.id);","P.delete(m.id);drop(m.id);voice.gone(m.id);")
r(G,"if(i>=CARS.length)continue;","if(i>=CARS.length||bike(i))continue;")
r(G,"const c=CARS[link.car].id,a=new Promise","const c=wire(link.car),a=new Promise")
r(G,"me.car=A&&A.state.mode!='row'?CARS[A.state.sel].id:''","me.car=A&&A.state.mode!='row'?wire(A.state.sel):''")
r(G,"me.ride=0;me.car=CARS[i].id;say(","me.ride=0;me.car=wire(i);say(")
r(G,"CARS[st.sel].id!=seatWas?.car)","!sits(seatWas?.car))")
r(G,"const id=CARS[st.sel].id;if(me.car!=id)","const id=wire(st.sel);if(me.car!=id)")
r(G,"c=>!c.me&&!tg.taken(c.i))","c=>!c.me&&!bike(c.i)&&!tg.taken(c.i))")
r(G,"syncWorld();syncTune();const h=host()","tidy(t);syncWorld();syncTune();const h=host()")
r(G," tg.color=i=>"," // how the bike of a friend looks. null: it is yours, or nobody's\n // one e-bike per playa wears the googly eyes: of two who got them at the same moment, the one who came first keeps them\n const eyed=()=>{let n=0;for(const p of P.values())if(!p.ride&&/--\\d+-\\d+g/.test(p.car)){const k=num(p.car);if(!n||k<n)n=k}return n};tg.eyed=mine=>{const n=eyed();return !!n&&(!mine||n<me.id)};\n tg.looks=i=>{const p=tg.driver(i);if(!p)return null;const q=/--\\d+-(.*)$/.exec(p.car)?.[1]||'0',n=q.includes('g')?eyed():0;return n&&(n!=num(p.car)||!me.ride&&me.id<n&&/g$/.test(me.car))?q.replace('g',''):q};\n tg.color=i=>")
# ---------------------------------------------------------------- velo.js: LEDs per bike, and the eyes
r(V,"|refl|lcd)$/;","|refl|lcd|eye|ball)$/;")
r(V,"bkrefl:.3,bklcd:.1};","bkrefl:.3,bklcd:.1,bkeye:.05,bkball:.10};")
r(V,"if(nm=='bklamp')m.roughness=.2}","if(nm=='bklamp')m.roughness=.2;\n // the clear dome over a googly eye: only what it mirrors\n if(nm=='bkball')m.color.setScalar(1.08);// thin white plastic: light comes through it as well\n if(nm=='bkeye'){m.color.setScalar(0);m.roughness=.07;m.transparent=true;m.depthWrite=false;m.blending=THREE.AdditiveBlending;m.userData.noCast=true}}")
r(V,"function leds(n){const b=E.rig()?.bike&&E.rig().c.bike;if(!b)return;","function leds(n){const b=E.rig()?.bike&&E.rig().c.bike;if(!LED[b])return;")
r(V,"const m=LED[b].value;if(!m){","const m=r.led||0;if(!m){")
r(V,"frame(dt){frame(dt);aria();","frame(dt){frame(dt);looks(dt);aria();")
r(V," let but=null,butOf='';",open(H+'/looks.js',encoding='utf8').read().rstrip('\n')+"\n let but=null,butOf='';")
C=json.load(open(H+'/e-bike.json'))
import re
s=rd(A);m=re.search(r"'models/e-bike\.(json|bin)':(\d+)",s)
if m:T[A]=s.replace(m[0],f"'models/e-bike.{m[1]}':{C['bytes']}",1)
else:print('no size of the e-bike in app.js');bad=1
if bad: sys.exit(1)
for f,s in T.items(): open(S+'/'+f,'w',encoding='utf8').write(s)
shutil.copy(H+'/models/e-bike.json',S+'/models/e-bike.json');print('bikes for everyone, and googly eyes')
