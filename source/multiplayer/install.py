# Puts "Drive with friends" into a copy of a site folder:  python3 install.py <site>
# Stops if the page has changed in a place it needs. Undo: throw the copy away.
import sys,shutil,pathlib,re
D=pathlib.Path(__file__).parent;S=pathlib.Path(sys.argv[1]);T={}
def rd(f):
    if f not in T:T[f]=(S/f).read_text()
def r(f,a,b,n=1):
    rd(f);c=T[f].count(a)
    if c!=n:sys.exit(f'{f}: expected {n}, found {c}: {a[:110]}')
    T[f]=T[f].replace(a,b)
A='app.js'
r(A,"import {makeTour} from './tour.js';","import {makeTour} from './tour.js';\nimport {makeTogether} from './together.js';const tg=makeTogether({CARS,link});window.__tg=tg;")
# the start waits for the friends
r(A,"window.claude?.hot?.ready?window.claude.hot.ready(start):start(window.claude?.hot?.data);","tg.before().catch(console.error).then(()=>start(window.claude?.hot?.data));")
# cars moved from elsewhere
r(A,"settle,calm,trail};","settle,calm,trail,away:i=>tg.away(i),net:(k,r,dt)=>{const s=tg.where(k);if(!s)return null;let a=traffic.A[k];if(!a||!a.net)a=traffic.A[k]={net:1,v:0,tr:0,q:[],wait:1,rx:0,rz:0};if(s.x==null){a.v=a.tr=0;return a}const m=Math.hypot(s.x-r.x,s.z-r.z);if(m>8)a.w=null;r.x=s.x;r.z=s.z;r.h=s.h;r.tuck=false;a.v=Math.abs(s.v)<.02?0:s.v;a.tr=s.yr||0;const b=calm?0:1,t=shared.uTime.value+k*3,h=a.v*.0026;a.rx=b*(s.ro+h*Math.sin(t*5.3));a.rz=b*(s.pi+h*Math.sin(t*6.7+1));if(r.root.visible){settle(r);r.body.rotation.x=a.rx;r.body.rotation.z=a.rz;r.body.position.y=b*Math.abs(a.v)*.0022*Math.sin(t*7.9);for(const n in r.wheels){const q=r.wheels[n];q.rotation.z-=a.v*dt/q.userData.y;if(n[0]=='F')q.rotation.y=s.st||clamp(a.tr*r.c.wb/Math.max(Math.abs(a.v),1),-.5,.5)}if(r.steer)r.steer.quaternion.copy(r.steer.userData.q).multiply(qq.setFromAxisAngle(r.steer.userData.a,(s.st||0)*5));r.root.updateMatrixWorld(true);r.inv.value.copy(r.root.matrixWorld).invert();if(a.v)trail(r,a,k)}else{r.root.position.set(r.x,0,r.z);r.root.rotation.y=r.h}return a}};")
F='traffic.js'
r(F,"duo=P&&H&&P!=me&&H!=me&&","duo=P&&H&&P!=me&&H!=me&&!c.away?.(du[0])&&!c.away?.(du[1])&&")
r(F,"   if(k==c.skip||c.busy(r)){","   {const a=c.net?.(+k,r,dt);if(a){cars.push({i:+k,id:X.id,x:r.x,z:r.z,h:r.h,v:a.v,moving:Math.abs(a.v)>.5,music:mus,me:false});continue}}\n   if(k==c.skip||c.busy(r)){")
r(F,"let a=this.A[k];if(!a){","let a=this.A[k];if(!a||a.net){")
# RetroMan and the Ghost: no private chase with a car that someone else moves
r(A,"b=rigs[j];if(state.mode!='drive'||!b||","b=rigs[j];if(state.mode!='drive'||!b||tg.away(j)||")
r(A,"function palNear(now){if(!C.pal)return;","function palNear(now){if(!C.pal||tg.live)return;")
# riding along: no steering
r(A,"for(let i=0;i<n&&dt>0&&!tour.hold;i++)drive(dt/n);place();","if(!(dt>0&&!tour.hold&&tg.step(dt)))for(let i=0;i<n&&dt>0&&!tour.hold;i++)drive(dt/n);place();")
r(A,"const qq=new THREE.Quaternion(),yAx=new V3(0,1,0);","""const qq=new THREE.Quaternion(),yAx=new V3(0,1,0);
// riding along: the friend's computer says where the car is, the springs are worked out here
function carried(s,dt){const far=Math.hypot(s.x-S.pos.x,s.z-S.pos.z)>8,c=Math.cos(s.h),q=-Math.sin(s.h);S.pos.x=s.x;S.pos.z=s.z;S.h=s.h;S.v=s.v;S.vx=c*s.v;S.vz=q*s.v;S.st=s.st;S.yaw=s.yr||0;S.slip=0;S.roll=s.ro;S.pitch=s.pi;S.rv=S.pv=0;let m=0;for(const w of rig.wheelList){const h=calm?0:bump(s.x+w.position.x*c-w.position.z*q,s.z+w.position.x*q+w.position.z*c);w.userData.h+=(h-w.userData.h)*Math.min(1,dt*30);w.position.y=w.userData.y+w.userData.h;m+=h}S.y+=(clamp(m/rig.wheelList.length*1.1,-.12,.14)-S.y)*Math.min(1,dt*9);const top=Math.abs(s.v)/C.top;S.rpm+=(clamp(.12+top*.75,0,1)-S.rpm)*Math.min(1,dt*7);S.load=top>.05?.6:0;S.rat=Math.abs(s.v)*.02;
 for(const n in rig.wheels){const w=rig.wheels[n];w.rotation.z-=s.v*dt/w.userData.y;if(n[0]=='F')w.rotation.y=s.st}rig.steer.quaternion.copy(rig.steer.userData.q).multiply(qq.setFromAxisAngle(rig.steer.userData.a,s.st*5));if(far){last=null;kd.lw=null;dug=0;cc.h=s.h}else marks(s.v,0,dt)}""")
r(A,"function reset(){","function reset(){if(tg.me.ride)return;")
r(A,"const wheel=async()=>{" if False else "wheel=async()=>{","wheel=async()=>{if(tg.me.ride){tg.toast('You’re riding along. Drive your own car first.');return false}")
r(A,"function setTour(v,leave,seen){if(v==tour.on)return;","function setTour(v,leave,seen){if(v==tour.on)return;if(v&&tg.me.ride){tg.toast('You’re riding along. Drive your own car first.');return}")
r(A,"let intro=0;async function startTour(){","let intro=0;async function startTour(){if(tg.me.ride){tg.toast('You’re riding along. Drive your own car first.');return}")
r(A,"else if(state.view==3){tmp.set(...C.seat)","else if(state.view==3){const sp_=tg.me.ride?spotOf(rig,tg.seatNo()):null;tmp.set(...(sp_?sp_.at:C.seat))")
r(A,"applyMatrix4(rig.body.matrixWorld);P.p.copy(tmp);const h=S.h+cc.yaw+S.st*.35;","applyMatrix4((sp_?.on||rig.body).matrixWorld);P.p.copy(tmp);const h=S.h+(sp_?.on?sp_.on.rotation.y:0)+cc.yaw+S.st*.35;")
# cars somebody else sits in can't be taken
r(A,"let pend=-1;async function go(i){i=(i+CARS.length)%CARS.length;","let pend=-1;async function go(i,d=0){i=(i+CARS.length)%CARS.length;if(tg.me.ride&&!boardN){tg.toast('You’re riding along. Drive your own car first.');return}if(tg.taken(i)){if(d){for(let n=0;n<CARS.length&&tg.taken(i);n++)i=(i+d+CARS.length)%CARS.length}else{const p=tg.driver(i);tg.toast((p.n||'Your friend')+' is driving '+CARS[i].n+'. Pick another car, or ride along.');return}}")
r(A,"const step=d=>go((pend>=0?pend:state.sel)+d)","const step=d=>go((pend>=0?pend:state.sel)+d,d)")
r(A,"i=(i+d)%n)if(rigs[i]){","i=(i+d)%n)if(rigs[i]&&!tg.taken(i)){")
r(A,"function setMode(m){if(m!='row'&&(!rigs[state.sel]||rig!=rigs[state.sel]))return;","function setMode(m){if(m!='row'&&(!rigs[state.sel]||rig!=rigs[state.sel]))return;if(tg.me.ride&&m!='drive'){tg.leave();return}if(m!='row'&&!tg.me.ride&&tg.taken(state.sel)){const p=tg.driver(state.sel);tg.toast((p.n||'Your friend')+' is driving '+CARS[state.sel].n+'. Pick another car.');return}")
# fire: friends' cars, and riders may press the button
r(A,"on=fireOk&&(keys.fire||inp.fire)&&document.activeElement?.type!='range',nF=","on=fireOk&&(keys.fire||inp.fire||tg.fire())&&document.activeElement?.type!='range',nF=")
r(A," setFat(fl,C.jetf,"," netFire(dt);\n setFat(fl,C.jetf,")
r(A,"function fire(dt){","""// the fire of cars that friends drive
const nzN={};function netFire(dt){if(!fireOk)return;const B=tg.burning();for(const k in nzN)if(!B.includes(+k.split('_')[0]))delete nzN[k];for(const i of B){const r=rigs[i];if(!r||!r.root.visible)continue;const c=r.c,many=r.fire.length>3,a=traffic.A[i],v=a?.v||0,ch=Math.cos(r.h),sh=-Math.sin(r.h);r.fire.forEach((e,j)=>{const z=nzN[i+'_'+j]||(nzN[i+'_'+j]={o:0,s:many?Math.random()*.3:0});if(z.o<=0&&(z.s-=dt)<=0){z.o=many?.55+Math.random()*1.3:.25;z.s=many?.12+Math.random()*.6:0}if(z.o<=0)return;z.o-=dt;e.getWorldPosition(tmp);let tx,tz,ax;if(many){dirF.set(tmp.x-r.x,0,tmp.z-r.z);dirF.setLength(Math.min(.16,dirF.length()*.1));tx=dirF.x;tz=dirF.z}else{const q=.42*(c.jet||.9);tx=ch*q;tz=sh*q}if(c.throw!=null&&e.name!='fire_T'){const g=c.throw*Math.PI/180,q=Math.cos(g);ax=[ch*q,Math.sin(g),sh*q];tx=-ax[0]*.13;tz=-ax[2]*.13}fl.hold(c.id+j,{x:tmp.x,y:tmp.y,z:tmp.z,s:(many?.98:.52)*c.fk,tx,tz,ax,vx:ch*v,vz:sh*v})})}}
function fire(dt){""")
r(A,"if(e.code=='KeyH')snd.horn();","if(e.code=='KeyH'){snd.horn();tg.honk()}")
# the map, the tick
r(A,"const mapCars=()=>traffic.cars.filter(c=>!c.me);","const mapCars=()=>{const L=traffic.cars.filter(c=>!c.me);for(const c of L)c.col=tg.color(c.i);return L};")
r(A,"map.tick(dt,{x:S.pos.x,z:S.pos.z,h:S.h},","map.tick(dt,{x:S.pos.x,z:S.pos.z,h:S.h,col:tg.mine()},")
M='map.js'
r(M,"for(const c of cars)dot(","for(const c of cars)if(!c.col)dot(")
r(M,"  const X=me.x*k,Y=me.z*k;","  for(const c of cars)if(c.col){const r=(W<90?3:3.8)*s;dot(c.x*k,c.z*k,r+1.3,'#140b07');dot(c.x*k,c.z*k,r,c.col)}\n  const X=me.x*k,Y=me.z*k;")
r(M,"g.stroke();g.fillStyle=HOT;g.fill();g.restore()}","g.stroke();g.fillStyle=me.col||HOT;g.fill();g.restore()}")
r(A,"camera(dt,t);extra_(signTick,dt);","camera(dt,t);if(tg.room)extra_(netTick,dt);extra_(signTick,dt);")
r(A,"const abs_=Math.abs,dinoE={cars:[]};","""const abs_=Math.abs,dinoE={cars:[]};
// ---- driving together (together.js). Where someone who rides along sits: across from the driver, the next ones behind and beside
const BESIDE={'la-contessa':[-4.72,5.6,.75],'burnstream-lighthouse':[1.35,2.58,-.62],'sepia-lux':[1.4,2.2,.42],'cupcake-cars':[-.5,1.75,0],'serpent-twins':[-.85,1.42,0]};// eyes of the first one who rides along, next to the driver. The next ones go to the deck. Cars with a closed cab are left out: from in there you see nothing and nobody sees you, so there everybody rides on the deck
 const seatOf=(c,n)=>{if(!n)return c.seat;if(BESIDE[c.id]){if(n==1)return BESIDE[c.id];n--}const s=c.ride||[c.seat[0]+(c.id=='golden-mean'?.32:-.1),c.seat[1],Math.abs(c.seat[2])<.2?.55:-c.seat[2]],q=[[0,0],[-.9,-.5],[-.9,.5],[-1.8,0],[-1.8,-.6],[-1.8,.6],[-2.7,0]][(n-1)%7];return[s[0]+q[0],s[1],s[2]+q[1]]};
const netTick=dt=>{cam.updateMatrixWorld();tg.tick(dt,!!(keys.fire||inp.fire))};let boardN=0;
const quietly=async fn=>{const b=$('#dip');b.classList.add('on');await new Promise(r=>setTimeout(r,380));try{await fn()}finally{requestAnimationFrame(()=>requestAnimationFrame(()=>b.classList.remove('on')))}};
tg.init({state,S,cam,v3:new V3(),setAir:i=>{if(mud)setAir(i);else link.air=i},go,air:()=>air,tour:()=>tour.on,has:()=>!!rig&&rig==rigs[state.sel],cars:()=>traffic.cars,carried,hour:h=>{state.from=state.t;state.to=h},
 want:()=>({k:ownTrack(),s:C.song||''}),track:k=>TRACKS.find(x=>x[0]==k)?.[1],tracks:()=>TRACKS,pick:k=>{state.track=k==byHour(state.to??state.t)?null:k;syncTools()},playing:()=>want&&song,mute:()=>toggleMusic(),piece:id=>PIECES.find(p=>p.id==id&&p.n),guide:p=>guide.start(p),at:p=>PIECES.find(q=>q.n==p.n&&Math.hypot(q.x-p.x,q.z-p.z)<60),
 audio:()=>snd.c,duck:v=>{if(snd.c&&snd.on)snd.m.gain.setTargetAtTime(v?.24:.55,snd.c.currentTime,v?.12:.5)},horn:p=>{if(Math.hypot(p.x-S.pos.x,p.z-S.pos.z)<130)snd.horn()},
 // into car i, here(): at the moment of changing over. Gives true when it worked
 async enter(i,here){boardN++;try{pend=i;if(!rigs[i])await ensure(i);if(!rigs[i]||pend!=i){if(pend==i)pend=-1;sync();return false}if(tour.on)setTour(false);let ok=false;await quietly(()=>{pend=-1;const o=state.sel;if(o!=i){if(rigs[o]&&rig==rigs[o]){rigs[o].x=S.pos.x;rigs[o].z=S.pos.z;rigs[o].h=S.h;gput(gh[o],rigs[o])}here();select(i);rigs[i].tuck=false;if(rigs[o])rigs[o].tuck=true;traffic.drop(o)}else here();if(state.mode!='drive')setMode('drive');traffic.drop(i);shot.t=0;cc.yaw=0;cc.h=S.h;if(C.sf)cc.side=C.sf;last=null;kd.lw=null;dug=0;bl=1;glT=csT=0;reflectDue=.1;artOff();swName();syncTools();ok=rig==rigs[i]});return ok}finally{boardN--}},
 // your car, next to a friend's
 async beside(p){const s=tg.riding?null:p==tg.me?S.pos:p.tr.at(performance.now());if(!s)return;if(!await wheel())return;guide.stop();await quietly(()=>{const h=s.h??S.h,q=CARS[p.i]||C,A=everyCar(),art=PIECES.map(a=>[a.x,a.z,a.rad]),B=Object.values(A).filter(r=>r!=rig);let b=null;const d0=body(q).r+body(C).r+2.5;
   for(const[u,v]of[[-3,1],[-3,-1],[-14,.9],[-14,-.9],[-20,0],[5,1.3],[5,-1.3],[-26,1.5],[-26,-1.5],[14,2],[14,-2],[-38,0]]){const w=v*d0,x=s.x+Math.cos(h)*u+Math.sin(h)*w,z=s.z-Math.sin(h)*u+Math.cos(h)*w;if(traffic.free(x,z,C.hit+1,world.solid)&&traffic.free(x,z,C.hit+1,art)&&B.every(r=>room(C,{x,z,h},r.c,r)>.8)){b={x,z};break}}
   b=b||{x:s.x-Math.cos(h)*30,z:s.z+Math.sin(h)*30};S.pos.set(b.x,0,b.z);S.h=h;S.v=S.vx=S.vz=S.st=S.y=S.vy=S.roll=S.pitch=S.rv=S.pv=0;last=null;kd.lw=null;dug=0;cc.h=h;cc.yaw=0;shot.t=0;bl=1;glT=csT=0;reflectDue=.1;if(art_())art_().stale=true;artOff()})}});
const art_=()=>art;(async()=>{while(!document.body.classList.contains('ready'))await new Promise(r=>setTimeout(r,200));tg.started();
 // the cars of friends close by come before everything else
 if(tg.room)for(const p of[...tg.peers.values()].filter(p=>p.pos&&!p.ride&&p.i>=0).map(p=>[Math.hypot(p.pos.x-S.pos.x,p.pos.z-S.pos.z),p.i]).sort((a,b)=>a[0]-b[0]).slice(0,low?1:2))if(p[0]<150&&!rigs[p[1]]){await nap(300);try{await ensure(p[1])}catch(e){console.error(e)}}})();""")
# the same music for everyone (together.js says what and since when, music.js keeps to it)
U='music.js'
r(U,"clock(name,track,p,t){if(PIECES[track])name=track;","clock(name,track,p,t){if(PIECES[track])name=track;if(this.same(name,track)){const t=this.c.currentTime,bpm=tempo(name,track);return this.clocks[name]={p:this.sync.p(t,bpm)-(PIECES[track]?.file?384:0),t,bpm,track}}")
r(U," // where a song is: at audio time t"," // sync: {name,track,p(t,bpm)}, what the whole group hears. Songs that are not it keep their own time\n same(name,track){const s=this.sync;return!!s&&s.track==track&&(!!PIECES[track]||s.name==name)}\n // where a song is: at audio time t")
r(U,"this.step=this.s.file?0:384;this.next=t;this.C=this.M.clock(this.name,track,this.step,t);this.tune();this.kicks=this.kicks.filter(k=>k<t);if(this.s.file)this.roll(t,0)}","let at=0;if(this.M.same(this.name,track)){const C=this.C=this.M.clock(this.name,track),r=C.bpm*4/60,q=C.p+(t-C.t)*r;at=q/r;this.step=Math.max(0,Math.ceil(q));this.next=this.s.file?t:C.t+(this.step-C.p)/r}else{this.step=this.s.file?0:384;this.next=t;this.C=this.M.clock(this.name,track,this.step,t)}this.tune();this.kicks=this.kicks.filter(k=>k<t);if(this.s.file)this.roll(t,at)}")
# a recorded song can't be eased along: once a second it is compared with the others, and set right if it is off by more than 50 ms
r(U,"if(this.reel){const r=this.reel,s=r.s;if(this.track==track){","if(this.reel){const r=this.reel,s=r.s;if(this.track==track){if(!(now<this.fix)&&this.M.same(this.name,track)){this.fix=now+1;const C=this.M.clock(this.name,track),e=(C.p/(C.bpm*4/60)+now-C.t-(now-r.t0))%s.len,m=Math.abs(e);if(Math.min(m,s.len-m)>.05){this.play(this.key,this.name,track);return}}")
r(U,"if(this.next<now-.2)this.play(this.key,this.name,this.track);","if(this.next<now-.2)this.play(this.key,this.name,this.track);\n  // in a group: once a second, back in step with the others. Small differences are eased away, large ones jump\n  if(!(now<this.fix)&&this.M.same(this.name,this.track)){this.fix=now+1;const C=this.M.clock(this.name,this.track),e=C.t+(this.step-C.p)/(C.bpm*4/60)-this.next;if(Math.abs(e)>.09)this.play(this.key,this.name,this.track);else{this.C=C;this.next+=Math.max(-.02,Math.min(.02,e))}}")
r(U,"x.play(p.key,p.song,p===L?track:rest)}","x.play(p.key,p.song,p===L?track:rest)}else if(x.name!=p.song&&x.s){x.pads.gain.setTargetAtTime(0,now,.06);x.pads=this.G(1,x.duck);x.play(p.key,p.song,p===L?track:rest)}")
r(A,"const trackNow=()=>state.track||byHour(state.to??state.t);","const ownTrack=()=>state.track||byHour(state.to??state.t),trackNow=()=>tg.tune()?.k||ownTrack(),songOf=k=>tg.same(+k)&&tg.song()||CARS[k].song;")
r(A,"let near=1e9,lead=null;tmp2.set(1,0,0)","let near=1e9,lead=null;if(M)M.sync=tg.sync(M.c);tmp2.set(1,0,0)")
r(A,"if(!r.c.song||!r.lit&&r!=rig)continue;","if(!songOf(k)||!r.lit&&r!=rig)continue;")
r(A,"if(state.mus[k]!==false&&d<420)L.push({key:k,own:r==rig&&state.mode!='row',song:r.c.song,","if(state.mus[k]!==false&&d<420&&(r==rig||!tg.same(+k)))L.push({key:k,own:r==rig&&state.mode!='row',song:songOf(k),")
r(A,"if(k==state.sel||!c.song||state.mus[k]===false)continue;","if(k==state.sel||!c.song||state.mus[k]===false||tg.same(+k))continue;")
r(A,"for(const k in rigs){const r=rigs[k];if(!r.c.song)continue;const x=live&&M.deck(k),own=x&&x.track||(r==rig?track:rest),p=punch(r.c.song,own);","for(const k in rigs){const r=rigs[k],sg=songOf(k);if(!sg)continue;const x=live&&(M.deck(k)||tg.same(+k)&&M.deck(''+state.sel)),own=x&&x.track||(r==rig||tg.same(+k)?track:rest),p=punch(sg,own);")
r(A,"const T=60/tempo(r.c.song,own),","const T=60/tempo(sg,own),")
r(A,"songAt(M,k,r.c.song,typeof tempo=='function'?tempo(r.c.song,r==rig?trackNow():","songAt(M,tg.same(+k)?''+state.sel:k,songOf(k),typeof tempo=='function'?tempo(songOf(k),r==rig||tg.same(+k)?trackNow():")
r(A,"function nextTrack(){","function nextTrack(){if(!tg.dj()){tg.toast('The one who drives longest picks the music.');return}")
# the arrow to an art piece
r(A," async lead(p){if(await wheel())guide.start(p)},"," async lead(p){if(tg.me.ride||await wheel()){guide.start(p);tg.point(p)}},there:p=>tg.there(p),")
DI='directory.js'
r(DI,"export function makeDirectory({PIECES,me,driving,take,lead}){","export function makeDirectory({PIECES,me,driving,take,lead,there}){")
r(DI,"if(d<9){this.to=null;","if(d<9){this.to=null;there?.(p);")
r(M,"export function makeMap(root,places){","export function makeMap(root,places,tap){let hit=[];")
r(M,"root.onclick=()=>set(!big);","root.onclick=e=>{if(big&&tap&&e.detail){const r=cv.getBoundingClientRect(),m=W/2,x=(e.clientX-r.left)*W/r.width-m,y=(e.clientY-r.top)*W/r.height-m+mid*(m-2)/view,k=(m-2)/view;let b=hit.find(h=>x>h.q[0]-3&&x<h.q[2]+3&&y>h.q[1]-3&&y<h.q[3]+3)?.p,d=18;if(!b)for(const p of places){if(!p.n)continue;const q=Math.hypot(p.x*k-x,p.z*k-y);if(q<d){d=q;b=p}}if(b&&tap(b)){set(false);return}}set(!big);if(big)tap?.(null)};")
r(M,"if(big){g.font='600 15px '+F;","if(big){hit=[];g.font='600 15px '+F;")
r(M,"used.push(q);g.textAlign='left';","used.push(q);hit.push({p,q});g.textAlign='left';")
r(A,"makeMap($('#map'),world.places)","makeMap($('#map'),world.places,p=>tg.tap(p))")
# the page
I='index.html'
r(I,"if(!/[?&]car=/.test(location.search)","if(!/[?&](car|with)=/.test(location.search)")
r(I,'<button id="dirb"','<button id="tgb">Drive with friends</button><button id="dirb"')
r(I,":not(#dirb):not(#share):not(#shl){display:none}",":not(#dirb):not(#share):not(#shl):not(#tgb){display:none}")
r('phone.js',"['Share',null,'#share',1],","['Drive with friends',null,'#tgb',1],['Share',null,'#share',1],")
# a guest sees the loading screen until they ride or drive, and the friend's car comes before the art
r('app.js',"window.__load?.(100);caps[first]","window.__load?.(tg.joining?94:100);caps[first]")
r('app.js',"if(!link.drive||!tour.on)hearHint();","if((!link.drive||!tour.on)&&!tg.joining)hearHint();")
r('app.js',"ahead('models/crowd.json');","{const i=tg.next();if(i>=0&&i!=first)ahead(CARS[i].file)}ahead('models/crowd.json');")
r('app.js',"tg.init({state,S,cam,","tg.init({drive:()=>setMode('drive'),hint:()=>hearHint(),state,S,cam,")
r('app.js',"open:()=>state.mode=='show'&&!tour.on,screen","open:()=>state.mode=='show'&&!tour.on&&!tg.joining,screen")
r('index.html',".ready #load{opacity:0;pointer-events:none}",".ready:not(.joining) #load{opacity:0;pointer-events:none}")
r('index.html',"if(B.contains('ready')||B.contains('failed'))return clearInterval(h);m.textContent=L[i=","if(B.contains('ready')&&!B.contains('joining')||B.contains('failed'))return clearInterval(h);m.textContent=L[i=")
r('app.js',"far=(async()=>{const s=fire0()","far=(async()=>{while(tg.busy())await nap(100);const s=fire0()")
# everyone in a group has the same clock for the cars' lights, the same clouds and moon, and a rider sees the driver's switches
r('app.js',"uNz:gr.u.uNz,uTime:shared.uTime,uBeat:rg.uBeat}","uNz:gr.u.uNz,uTime:uShow,uBeat:rg.uBeat}")
r('app.js',"const uPac=[0,1,2]","// the clock of the cars' light programs. Alone it is the page's own, in a group everyone has the same\nconst uShow={value:0};\nconst uPac=[0,1,2]")
r('app.js',"function tick(dt){const t=shared.uTime.value+=dt;cloudDrift(dt);","function tick(dt){const t=shared.uTime.value+=dt,gc=tg.clock();uShow.value=gc??t;if(gc!=null&&tg.cloud!=null)shared.uCld.value=tg.cloud+gc/3600;cloudDrift(dt);")
t=T['app.js'] if 'app.js' in T else (S/'app.js').read_text()
i=t.index("function chase(dt){");j=t.index("function animate(dt){",i);c=t[i:j];n=c.count("shared.uTime.value");m=c.count("keys.fire||inp.fire")
k=t.index("function tick(dt){",j);a=t[j:k];q=a.count("keys.fire||inp.fire")
c=c.replace("shared.uTime.value","uShow.value").replace("keys.fire||inp.fire","keys.fire||inp.fire||tg.fire()")
t=t[:i]+c+a.replace("want=me&&(keys.fire||inp.fire)","want=me&&(keys.fire||inp.fire||tg.fire())")+t[k:]
T['app.js']=t
r('app.js',"function music(dt){const M=snd.music,t=shared.uTime.value,","function music(dt){const M=snd.music,t=uShow.value,")
r('app.js',"n2Tick(shared.uTime.value,A.map","n2Tick(uShow.value,A.map")
r('app.js',"tg.init({drive:()","""tg.init({sky:()=>({m:moon.phase,c:(((shared.uCld.value-(tg.clock()??0)/3600)%1)+1)%1}),moon:m=>{if(!PHASES[m]||moon.phase==m)return;moon.group=m;dirty=1},alone:()=>{moon.group=null;dirty=1},lamps:(l,s)=>{if(state.lights!=l)toggleLights();if(!!state.las!=s&&C.lasers)toggleLas()},drive:()""")
r('app.js',"if(moon.fixed!=f){moon.fixed=f;dirty=1}","if(moon.fixed!=f){moon.fixed=f;moon.group=null;dirty=1}")
r('moon.js',"get phase(){return this.fixed||this.now}","group:null,\n get phase(){return this.group||this.fixed||this.now}")
# people in the cars
r('night.js',"  if(F){(this.lie||","  if(F&&e.more)try{e.more(F)}catch(x){console.error(x)}\n  if(F){(this.lie||")
r('people.js',"const LIVE=6;","const LIVE=17;")
r('people.js'," hand(pi,row,side){",""" // sitting in a car. slot: 6 to 16, hands: on the wheel, or loose. Gives the row and how high the eyes are above the seat's floor
 sit(slot,pi,wheel,t,turn,up,stand){const p=this.H.people[pi],RE=p._r||(p._r=p.rest.map(a=>new V(...a))),qs=this._q3||(this._q3=Array.from({length:NB},()=>new Q())),jp=this._j3||(this._j3=Array.from({length:NB},()=>new V())),y=new V(0,1,0),ax=new V(0,0,1),tw=(a,b=0)=>new Q().setFromAxisAngle(ax,-a).multiply(new Q().setFromAxisAngle(y,b)),at=stand?RE[0].clone():new V(0,.46,0),b=Math.sin(t*1.9+slot*2)*.018;let eye=null;const G=wheel&&wheel.g;
  // k: how far forward. With a wheel, the back bends just so far that both hands reach it, and the seat slides a little for the rest
  const trunk=k=>{for(const q of qs)q.identity();qs[0].copy(tw((stand?0:-.10)+k*.3));qs[1].copy(tw((stand?.02+b:-.12+b)+k*.8));qs[2].copy(tw((stand?.02+b:-.08+b)+k));qs[3].copy(tw(-.03+b+k,turn*.2));qs[4].copy(tw(.02+k*.5,turn*.6));qs[5].copy(tw(0,turn));for(const s of[L_,R_])qs[s.cla].copy(qs[3]);this.fk(RE,qs,at,jp)};trunk(0);eye={x:jp[5].x+.05,y:jp[5].y+.10};
  let W=null;if(G){const need=()=>{let m=-9;W=[L_,R_].map((s,i)=>{const g=G[i],p=new V(g.x+eye.x,wheel.fl!=null?g.y-wheel.fl:g.y+eye.y,g.z),S=jp[s.up],d=new V().subVectors(p,S),n=d.length();m=Math.max(m,n-.08-(RE[s.up].distanceTo(RE[s.lo])+RE[s.lo].distanceTo(RE[s.ha]))*.96);return p.addScaledVector(d,-.08/n)});return m};
   let m=need(),k=0;while(m>0&&k<.42){k+=.07;trunk(k);m=need()}if(m>0){at.x+=Math.min(.3,m*1.25);trunk(k);m=need()}if(m>.06)W=null,wheel=false,at.x=0,trunk(0)}
  for(const s of[L_,R_]){const m=s===L_?-1:1,w=up&&m>0;this.limb(RE,qs,jp,s,s.up,s.lo,s.ha,w?new V(.16,1.42+(stand?at.y-.46:0)+.03*Math.sin(t*5),.42+.07*Math.sin(t*7)):W?W[m<0?0:1]:wheel?new V(.44,.86+(stand?at.y-.5:0),.19*m):stand?new V(.10,at.y-.02,.30*m):new V(.30,.56,.17*m),w?new V(-.2,-.6,1):W?new V(-.2,-1,.5*m):new V(-.5,-.8,.55*m));qs[s.ha].copy(qs[s.lo]);this.limb(RE,qs,jp,s,s.th,s.ca,s.fo,stand?new V(RE[s.fo].x+.03,RE[s.fo].y,.13*m):new V(at.x+.50,.10,.13*m),new V(.6,1,.12*m));qs[s.fo].identity()}
  this.write(this.base+slot,RE,qs,jp);this.touched=1;return{r:this.base+slot,eye:eye.y,x:eye.x,held:!!W}}
 hand(pi,row,side){""")
r(A," e.wet=mud.wet;{const y="," e.more=tg.room?sitters:null;e.wet=mud.wet;{const y=")
r(A,"let boardN=0;","""let boardN=0;
// the people in the cars: whoever drives, and whoever rides along, each with lights in their own colour
const sitP=new V3(),sitC=tg.COL.map(h=>new THREE.Color(h)),sitK={};// what is under someone's eyes in car r: a seat close by, or a deck to stand on
const spotRay=new THREE.Raycaster(),spotM=new THREE.Matrix4(),spotIn=new THREE.Matrix4();function floorAt(r,s){let y=null;r.body.updateWorldMatrix(true,true);spotIn.copy(r.body.matrixWorld).invert();sitP.set(...s).applyMatrix4(r.body.matrixWorld);spotRay.set(sitP,new V3(0,-1,0));spotRay.far=3.2;spotRay.layers.mask=-1;const L=[];r.body.traverseVisible(o=>{if(o.isMesh&&!o.isSkinnedMesh)L.push(o)});for(const h of spotRay.intersectObjects(L,false)){if(h.distance<.28||!h.face)continue;const n=h.face.normal.y;y=sitP.copy(h.point).applyMatrix4(spotIn).y;break}return y}
// 0: the driver, 1 and up: the ones who ride along, each on a free piece of the same floor
// cars made of several pieces: the next ones sit on the pieces that follow, each behind the hat there, in the white serpent, or astride a barrel
const ONPIECE={'cupcake-cars':(r,n)=>[r.loose[(n-2)%5],[-.5,1.75,0]],'serpent-twins':(r,n)=>n<4?[r.loose[r.loose.length-1],[n==2?-.12:-.85,1.42,0]]:[r.loose[n-3],[0,1.95,0]]};
function spotOf(r,n){const K=r.tgSpot||(r.tgSpot=[]),now=shared.uTime.value;if(K[n]&&!(now>K[n].re))return K[n];const tries=(K[n]?.n||0)+1;if(n>1&&ONPIECE[r.c.id]&&!r.loose)return spotOf(r,1);const q=n>1&&ONPIECE[r.c.id]?.(r,n);if(q&&q[0])return K[n]={at:q[1],up:false,fl:null,on:q[0]};const s=seatOf(r.c,0),b1=BESIDE[r.c.id],m=b1&&n>1?n-1:n,O=n?seatOf(r.c,b1&&n>1?2:1):s,f=floorAt(r,O);let at=O,fl=f;if(m>1){const T=[[0,.8],[0,-.8],[-.9,0],[-.9,.8],[-.9,-.8],[.9,0],[.9,.8],[.9,-.8],[0,.5],[0,-.5],[0,1.2],[0,-1.2],[-1.6,0],[-1.6,.6],[-1.6,-.6]];let k=1;for(const[x,z]of T){const p=[O[0]+x,O[1],O[2]+z];if(Math.hypot(p[0]-s[0],p[2]-s[2])<.5&&Math.abs(p[1]-s[1])<1.5)continue;const g=floorAt(r,p);if(g==null||f!=null&&Math.abs(g-f)>.35)continue;if(++k==m){at=p;fl=g;break}}if(at==O)at=[O[0]-.5*(m-1),O[1],O[2]+(m%2?.2:-.2)]}const up=fl!=null&&O[1]-fl>1.32;return K[n]={at,up,fl,n:tries,re:fl==null&&tries<12?now+1:1/0}}// no floor yet: the car may still be coming in, so look again in a second
// where both hands hold the wheel of car r, seen from the driver's eyes. Read from the wheel itself: its middle, its rim and the line it turns around. The hands go along a little, then let it slide
function gripOf(r){if(r.tgGrip!==undefined)return r.tgGrip;r.root.updateMatrixWorld(true);const inv=r.body.matrixWorld.clone().invert(),m=new THREE.Matrix4(),P=[],c=r.steer.getWorldPosition(new V3()).applyMatrix4(inv),a=r.steer.userData.a.clone().transformDirection(m.multiplyMatrices(inv,r.steer.matrixWorld));r.steer.traverse(o=>{const g=o.isMesh&&o.geometry.attributes.position;if(!g)return;m.multiplyMatrices(inv,o.matrixWorld);const ix=o.geometry.index;for(const k of new Set(ix?ix.array:Array(g.count).keys())){const d=new V3().fromBufferAttribute(g,k).applyMatrix4(m).sub(c),h=d.dot(a);P.push(Math.sqrt(Math.max(0,d.lengthSq()-h*h)))}});P.sort((x,y)=>x-y);const R=P.length?P[P.length-1]:0;if(P.length<20||R<.08||R>.9)return r.tgGrip=null;
 const u=new V3(0,1,0).addScaledVector(a,-a.y);if(u.length()<.3)u.set(1,0,0).addScaledVector(a,-a.x);u.normalize();const z=new V3(0,0,1).addScaledVector(a,-a.z).normalize(),g=R*(R>.36?.76:.95),t=R>.36?.72:1.2;return r.tgGrip={c,a,R,g:[-1,1].map(s=>u.clone().multiplyScalar(Math.cos(t)*g).addScaledVector(z,s*Math.sin(t)*g))}}
const gripQ=new THREE.Quaternion();function gripNow(r,s,fl){const G=gripOf(r);if(!G)return null;gripQ.copy(r.steer.userData.q).invert().multiply(r.steer.quaternion);const a=r.steer.userData.a;let w=2*Math.atan2(gripQ.x*a.x+gripQ.y*a.y+gripQ.z*a.z,gripQ.w);w=Math.atan2(Math.sin(w),Math.cos(w));{const q=G.R>.36?.3:.7;w=q*Math.tanh(w/q)}return{fl,g:G.g.map(v=>v.clone().applyAxisAngle(G.a,w).add(G.c).sub(tmpS.set(s[0],fl!=null?0:s[1],s[2])))}}
const tmpS=new V3();
function sitters(F){let n=6;const t=shared.uTime.value,ok=F.sitOk||(F.sitOk=F.H.people.map((p,i)=>i).filter(i=>!['skirt','robe'].includes(F.H.people[i].id)));for(const q of tg.sitting()){const r=rigs[q.i];if(n>16)break;if(!r||!r.root.visible||r.c.id=='mayan-warrior-galaxyer'&&!q.slot)continue;if(q.me&&state.mode=='drive'&&state.view==3)continue;
  const pi=ok[(q.c*3+1)%ok.length],sp=spotOf(r,q.slot),s=sp.at,k=sitK[q.id]||(sitK[q.id]={a:0,v:0});k.v=(traffic.A[q.i]?.tr||0)||(r==rig?S.yaw:0);k.a+=((q.slot?Math.sin(t*.5+q.c*2)*.7:clamp(k.v*1.4,-.6,.6))-k.a)*.05;const close=!q.slot&&sitP.set(...s).applyMatrix4((sp.on||r.body).matrixWorld).distanceTo(cam.position)<40,o=F.sit(n++,pi,!q.slot&&(close&&gripNow(r,s,sp.up?sp.fl:null)||gripOf(r)!==null),t,k.a,q.slot&&(t+q.c*3)%11<2.2,sp.up);sitP.set(s[0]-o.x,sp.up?sp.fl:s[1]-o.eye,s[2]).applyMatrix4((sp.on||r.body).matrixWorld);const g=sitC[(q.c-1)%8];const d=sitP.distanceTo(cam.position);if(d>170)continue;
  F.add({pi,x:sitP.x,y:sitP.y,z:sitP.z,h:r.root.rotation.y+(sp.on?sp.on.rotation.y:0),lean:r.body.rotation.x,s:1,seed:q.c*.113,r0:o.r,r1:o.r,w:0,fade:1,lit:1,g:[g.r,g.g,g.b],m1:0,g2:[g.r,g.g,g.b],m2:0,tint:[1,1,1],glow:.16},d)}}""")
for f,t in T.items():(S/f).write_text(t)
for f in['together.js','voice.js']:shutil.copy(D/f,S/f)
print('installed in',S)
