# Faint bass from far sound cars under your own song. Run: python3 distant_patch.py <site folder>. Writes nothing if a line it needs has changed.
import sys,os
d=sys.argv[1];T={n:open(os.path.join(d,n)).read() for n in('app.js','music.js')}
def rep(n,o,x):
    assert T[n].count(o)==1,(n,T[n].count(o),o[:90]);T[n]=T[n].replace(o,x)
M='music.js'
rep(M,"export class Music{\n","""// Sound cars far across the playa. All that carries this far is the drum and the bass line, so that is all it makes: a few plain notes a second,
// with no echo and no room. Which cars you catch changes by itself, and the wind makes them come and go. FAR is how loud they are altogether.
const FAR=.26;
class Distance{
 constructor(M,n){const c=this.c=M.c;this.M=M;this.v=[];for(let i=0;i<n;i++){const g=M.G(0,M.out),p=c.createStereoPanner?c.createStereoPanner():M.G(1,g);if(c.createStereoPanner)p.connect(g);this.v.push({g,p,f:M.F('lowpass',200,.6,p),key:null,until:0,w:i*2.1})}}
 // list: [{key,song,d,pan}]. Called a few times a second
 hear(list,track){const now=this.c.currentTime;this.track=track;const ok=x=>SONGS[x.song]&&!this.M.deck(x.key)&&x.d<900;
  this.v.forEach((v,i)=>{let x=v.key!=null&&list.find(x=>x.key===v.key);
   if(v.key!=null&&(!x||!ok(x)||now>v.until)){v.g.gain.setTargetAtTime(0,now,.8);v.key=null;v.until=now+3+Math.random()*(i?14:5);return}
   if(v.key==null){if(now<v.until)return;// the big systems carry furthest, and a near one usually wins
    const P=list.filter(x=>ok(x)&&!this.v.some(o=>o.key===x.key)).map(x=>[x,size(x.song)**3/Math.pow(Math.max(40,x.d),1.4)]);let r=Math.random()*P.reduce((a,p)=>a+p[1],0);x=P.find(p=>(r-=p[1])<=0)?.[0];if(!x)return;
    v.key=x.key;v.name=x.song;v.until=now+16+Math.random()*22;v.step=16*Math.floor(Math.random()*8);v.next=now+.15}
   const near=Math.min(1,Math.max(.34,90/(x.d+30))),wind=.72+.28*Math.sin(now*.31+v.w)*Math.sin(now*.13+v.w*2);
   v.g.gain.setTargetAtTime(FAR*near*wind*Math.sqrt(size(x.song)),now,1.1);v.f.frequency.setTargetAtTime(170+190*near,now,.6);if(v.p.pan)v.p.pan.setTargetAtTime(x.pan*.7,now,.5)})}
 quiet(){const now=this.c.currentTime;for(const v of this.v)if(v.key!=null){v.key=null;v.until=now+2;v.g.gain.setTargetAtTime(0,now,.4)}}
 note(t,len,type,f,a,to,f1){const c=this.c,o=c.createOscillator(),g=c.createGain();o.type=type;o.frequency.setValueAtTime(f,t);if(f1)o.frequency.exponentialRampToValueAtTime(f1,t+.08);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(a,t+.008);g.gain.exponentialRampToValueAtTime(.002,t+len);o.connect(g);g.connect(to);o.start(t);o.stop(t+len+.02)}
 tick(now){for(const v of this.v){if(v.key==null)continue;if(v.next<now-.2)v.next=now+.05;const s=song(v.name,this.track),six=15/tempo(v.name,this.track);
   while(v.next<now+.26){const q=v.step&15,rt=s.root[(v.step>>5)%4],t=v.next;if(hit(s.kick??F4,q)==1)this.note(t,.30,'sine',135,1,v.f,46);
    for(const[p,o]of s.bass)if(p==q){const m=rt+o,f=N(m+(m<30?12:0));this.note(t,six*2.1,'triangle',f,.62,v.f);this.note(t,six*1.8,'sawtooth',f*2,.26,v.f)}v.step++;v.next+=six}}}
}
export class Music{
""")
rep(M,"for(let i=0;i<=max;i++)this.decks.push(new Deck(this))}","for(let i=0;i<=max;i++)this.decks.push(new Deck(this));this.far=new Distance(this,max>1?2:1)}")
rep(M,"for(const x of this.decks)x.tick(now,this.track)}","for(const x of this.decks)x.tick(now,this.track);this.far.tick(now)}")
A='app.js'
rep(A,"function music(dt){","let farT=0;\nfunction music(dt){")
rep(A," if(M)M.mix(snd.on?L:[],track);\n",""" if(M)M.mix(snd.on?L:[],track);
 // every other car on the playa, drawn in full or not, can be heard faintly from afar
 if(live&&(farT-=dt)<0){farT=.3;if(state.mode=='row')M.far.quiet();else{const E=everyCar(),F=[];for(const k in E){const c=CARS[k];if(k==state.sel||!c.song||state.mus[k]===false)continue;const x=E[k].x-cam.position.x,z=E[k].z-cam.position.z,d=Math.hypot(x,z);F.push({key:k,song:c.song,d,pan:d?(x*tmp2.x+z*tmp2.z)/d:0})}M.far.hear(F,track)}}
""")
for n in T:open(os.path.join(d,n),'w').write(T[n])
print('ok')
