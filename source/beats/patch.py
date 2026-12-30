# Gives every car its own beat. Run: python3 patch.py <site folder>. Stops if the page no longer matches.
import sys,re,os
d=sys.argv[1];A=os.path.join(d,'app.js');K=os.path.join(d,'cars.js');F=os.path.join(d,'fx.js');a=open(A).read();c=open(K).read();f=open(F).read()
def rep(s,o,n):
    assert s.count(o)==1,(s.count(o),o[:90]);return s.replace(o,n)
SONG={'la-contessa':'contessa','neverwas-haul':'haul','golden-mean':'snail','robot-heart':'heart','el-pulpo-mecanico':'pulpo','mayan-warrior':'maya','mister-fusion':'fusion','baaahs':'disco','ghost':'ghost','axolotl':'cumbia','sepia-lux':'sepia','el-pulpo-magnifico':'pans','lucy-escargo':'rainbow','mayan-warrior-galaxyer':'galaxy','retroman':'arcade'}
c=re.sub(r",song:'\w+'",'',c)
for i,s in SONG.items():
    c,n=re.subn(r"(\{id:'%s',w:[\d.]+)"%i,r"\1,song:'%s'"%s,c);assert n==1,i
a=rep(a,"import {CARS} from './cars.js';","import {CARS} from './cars.js';\nimport {tempo,punch} from './music.js';")
a=rep(a,"uWoof:{value:0},","uWoof:{value:0},uBeat:{value:0},")
a=rep(a,"uTime:shared.uTime,uBeat});","uTime:shared.uTime,uBeat:rg.uBeat});")
a=rep(a,"(1+(c.song?uBeat.value*.55:0))","(1+(c.song?r.uBeat.value*.55:0))")
a=rep(a,"let beat=0,kickAt=0,shk=0;","let beat=0,shk=0;")
i=a.index("function music(dt){");j=a.index("function thump(r,d){")
a=a[:i]+"""// Each car keeps its own time: its lights, speakers and dust follow its own song, heard or not. Mornings (before 11) play the gentler version
function music(dt){const M=snd.music,t=shared.uTime.value,dawn=(state.to??state.t)<11,live=M&&snd.on&&M.c.state=='running',L=[];let near=1e9,lead=null;tmp2.set(1,0,0).applyQuaternion(cam.quaternion);
 for(const k in rigs){const r=rigs[k];if(!r.c.song||!r.root.visible&&r!=rig)continue;const d=r.root.position.distanceTo(cam.position);r.cd=d;if(d<near){near=d;lead=r}if(state.mus[k]!==false&&d<420)L.push({key:k,song:r.c.song,d:d*.75,pan:tmp.copy(r.root.position).sub(cam.position).normalize().dot(tmp2)})}
 if(M)M.mix(snd.on?L:[],dawn);
 for(const k in rigs){const r=rigs[k];if(!r.c.song)continue;const p=punch(r.c.song,dawn),x=live&&M.deck(k);let q=9;if(x){q=x.since();const h=x.kicks[0];if(h!==r.kickAt&&q<.12){r.kickAt=h;thump(r,r.cd,p)}r.uBeat.value=calm||q>1.2?0:Math.exp(-q*6)*1.15*(.55+.45*Math.min(1,p))}else{const T=60/tempo(r.c.song,dawn),e=t%T;r.uBeat.value=calm?0:Math.max(0,.5-e*2.6)}
  const on=!calm&&q<.6;r.shk=on?Math.exp(-q*9)*Math.sin(q*95)*p:0;r.uWoof.value=on?.062*Math.exp(-q*8.5)*Math.cos(q*42)*Math.min(1.1,p):0;if(r!=rig&&r.root.visible)r.body.position.y=r.shk*.010}
 const m=live&&rigs[M.lead]||lead;beat=m?m.uBeat.value:0;uBeat.value=beat;shk*=Math.exp(-dt*11);S.bass=live&&rigs[M.lead]?rigs[M.lead].cd:999}
"""+a[j:]
a=rep(a,"function thump(r,d){","function thump(r,d,p){")
a=rep(a,"shk=Math.max(shk,.05*near);","shk=Math.max(shk,.05*near*p);")
a=rep(a,"mud.kick(r.root.position.x,r.root.position.z,near);","mud.kick(r.root.position.x,r.root.position.z,near*p);")
a=rep(a,"kd.thump(tmp,tmp2,dirF,1)}","kd.thump(tmp,tmp2,dirF,p)}")
a=rep(a,"if(touch&&near>.35&&navigator.vibrate","if(touch&&near*p>.35&&navigator.vibrate")
a=rep(a,"try{navigator.vibrate(26+30*near)}","try{navigator.vibrate(26+30*near*p)}")
f=rep(f,"new Music(c,G(1.35,this.m))","new Music(c,G(1.35,this.m),matchMedia('(pointer:coarse)').matches?1:2)")
open(A,'w').write(a);open(K,'w').write(c);open(F,'w').write(f);print('ok')
