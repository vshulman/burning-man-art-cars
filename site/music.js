// Two house grooves, written here and played live by the browser. Everything passes through one "speaker stack" that is
// placed in the world: near it is loud and full, far away only the bass carries.
const N=m=>440*Math.pow(2,(m-69)/12);
const SONGS={
 // warm, rolling deep house in A minor: Am9 / Fmaj9 / Dm9 / Em7
 heart:{bpm:122,ch:[[57,60,64,67,71],[53,57,60,64,67],[50,57,60,65,64],[52,59,62,67,71]],root:[33,29,26,28],bass:[[0,0],[3,0],[6,12],[8,0],[11,0],[14,7]],stab:[2,7,10],lead:[76,0,79,0,0,74,0,72,0,0,71,0,72,0,0,0],cut:900},
 // darker, slower desert groove in D phrygian colours
 maya:{bpm:118,ch:[[50,57,62,65],[51,58,63,67],[50,57,62,65],[48,55,60,63]],root:[26,27,26,24],bass:[[0,0],[2,0],[3,12],[6,0],[8,0],[10,0],[11,1],[14,0]],stab:[4,12],lead:[62,0,0,63,0,0,65,0,63,0,62,0,58,0,57,0],cut:700},
 // deep and hypnotic, in D minor
 galaxy:{bpm:118,ch:[[62,65,69,72],[62,65,69,74],[58,62,65,69],[60,64,67,70]],root:[38,38,34,36],bass:[[2,0],[3,0],[6,12],[8,0],[10,0],[11,7],[14,12]],stab:[2,7,10],lead:[74,0,0,77,0,72,0,0,69,0,0,72,0,70,0,0],cut:820},
 // bright, bubbly and slower, in C major
 sepia:{bpm:112,ch:[[60,64,67,71],[57,60,64,67],[53,57,60,64],[55,59,62,65]],root:[36,33,29,31],bass:[[0,0],[3,0],[4,12],[7,0],[10,0],[11,12],[14,7]],stab:[3,6,11],lead:[79,0,76,0,72,0,76,0,71,0,74,0,79,0,0,0],cut:1250}};
export class Music{
 constructor(c,out){this.c=c;const G=(v,to)=>{const g=c.createGain();g.gain.value=v;g.connect(to);return g},F=(t,f,q,to)=>{const b=c.createBiquadFilter();b.type=t;b.frequency.value=f;b.Q.value=q;b.connect(to);return b};this.G=G;this.F=F;
  this.vol=G(0,out);this.pan=c.createStereoPanner?c.createStereoPanner():G(1,this.vol);if(c.createStereoPanner)this.pan.connect(this.vol);this.far=F('lowpass',18000,.3,this.pan);
  const comp=c.createDynamicsCompressor();comp.threshold.value=-14;comp.ratio.value=4;comp.attack.value=.004;comp.release.value=.12;comp.connect(this.far);this.bus=G(.62,comp);
  this.low=F('lowshelf',90,0,this.bus);this.low.gain.value=3.5;this.duck=G(1,this.bus);
  // tempo echo and a short room
  this.dl=c.createDelay(2);const fb=G(.42,this.dl);const dh=F('highpass',500,.5,F('lowpass',3600,.5,fb));this.dl.connect(dh);this.dl.connect(G(.5,this.duck));this.send=G(1,this.dl);
  const n=c.sampleRate*1.7|0,ir=c.createBuffer(2,n,c.sampleRate);for(let k=0;k<2;k++){const d=ir.getChannelData(k);for(let i=0;i<n;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/n,3.2)}this.rv=c.createConvolver();this.rv.buffer=ir;this.rv.connect(G(.32,this.duck));
  const nb=this.nb=c.createBuffer(1,c.sampleRate,c.sampleRate),d=nb.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;
  this.kicks=[];this.step=0;this.next=0;this.name=null}
 play(name){if(this.name==name)return;this.name=name;this.s=SONGS[name];if(name){this.step=0;this.next=this.c.currentTime+.08;this.dl.delayTime.value=60/this.s.bpm*.75}}
 noise(t,len,type,f,q,v,to){const s=this.c.createBufferSource();s.buffer=this.nb;const g=this.G(0,to);s.connect(this.F(type,f,q,g));g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0008,t+len);s.start(t,Math.random()*.8);s.stop(t+len+.02)}
 osc(t,len,type,f,v,to,a=.004){const o=this.c.createOscillator(),g=this.G(0,to);o.type=type;o.frequency.value=f;o.connect(g);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+a);g.gain.setValueAtTime(v,t+Math.max(a,len*.6));g.gain.linearRampToValueAtTime(.0001,t+len);o.start(t);o.stop(t+len+.02);return o}
 one(t,st){const s=this.s,b=st>>4,q=st&15,sec=(b>>3)%8,ch=s.ch[(b>>1)%4],rt=s.root[(b>>1)%4],six=60/s.bpm/4;
  // eight-bar sections: groove, bass in, chords, full, full, break, build, drop
  const kick=sec!=5&&!(sec==6&&(b&7)==7&&q>=8),bass=sec!=5&&(sec>0||b>3||b<64),chords=sec>=2||b>=64,full=sec==3||sec==4||sec==7,hats=sec!=5||(b&7)>3;
  if(kick&&q%4==0){const o=this.c.createOscillator(),g=this.G(0,this.low);o.frequency.setValueAtTime(165,t);o.frequency.exponentialRampToValueAtTime(52,t+.075);o.frequency.exponentialRampToValueAtTime(43,t+.32);g.gain.setValueAtTime(1.05,t);g.gain.setValueAtTime(1.0,t+.06);g.gain.exponentialRampToValueAtTime(.001,t+.40);o.connect(g);o.start(t);o.stop(t+.42);this.noise(t,.018,'highpass',2500,.6,.28,this.bus);
   this.kicks.push(t);const k=this.duck.gain;k.cancelScheduledValues(t);k.setValueAtTime(.34,t);k.linearRampToValueAtTime(1,t+six*3.1)}
  if(kick&&q%8==4&&(sec>0||b>3)){for(const d of[0,.011,.021])this.noise(t+d,d>.02?.17:.03,'bandpass',1500,.9,.42,this.bus);this.noise(t,.2,'highpass',3500,.6,.10,this.rv)}
  const sw=q%2?six*.17:0;
  if(hats&&q%4==2)this.noise(t,.15+.05*(b&1),'highpass',7600,.8,.21,this.bus);if(hats)this.noise(t+sw,.032,'highpass',9200,.7,(q%4==0?.05:.095)*(.8+.4*Math.random()),this.bus);
  if((full||sec==1)&&[3,6,10,13].includes(q))this.noise(t+sw,.06,'bandpass',q==6?620:880,9,.55,this.bus);
  if(bass)for(const[p,o]of s.bass)if(p==q){const f=this.F('lowpass',240,5,this.duck),e=full?760:460;f.frequency.setValueAtTime(e,t+sw);f.frequency.exponentialRampToValueAtTime(130,t+sw+.2);this.osc(t+sw,six*1.7,'sawtooth',N(rt+o+(rt<30?12:0)),.36,f);this.osc(t+sw,six*1.8,'sine',N(rt+o+(rt<30?12:0)),.44,this.low)}
  if(chords&&s.stab.includes(q)){const f=this.F('lowpass',s.cut,1.6,this.duck),e=s.cut*(1.4+1.4*Math.min(1,(b%16)/14))*(sec==6?1+.25*(b&7):1);f.frequency.setValueAtTime(e*1.8,t+sw);f.frequency.exponentialRampToValueAtTime(e*.5,t+sw+.26);f.connect(this.send);f.connect(this.rv);for(const m of ch)for(const d of[-.07,.07])this.osc(t+sw,.21,'sawtooth',N(m+d),.055,f,.006)}
  if(q==0&&(b&1)==0&&sec!=0){const f=this.F('lowpass',sec==5?1500:520,.5,this.duck);f.connect(this.rv);for(const m of ch)this.osc(t,six*31.5,'triangle',N(m+(sec==5?0:0)),sec==5?.085:.05,f,.5)}
  const l=s.lead[q];if(l&&(sec==4||sec==5||sec==7)&&(b&3)<(sec==5?4:2)){const f=this.F('lowpass',2300,2,this.duck);f.connect(this.send);f.connect(this.rv);this.osc(t+sw,six*1.5,'square',N(l),.055,f,.008)}
  if(sec==6&&q%2==0)this.noise(t,.05,'bandpass',900+((b&7)*16+q)*22,1.2,.05+.16*((b&7)*16+q)/128,this.bus);if(sec==7&&(b&7)==0&&q==0)this.noise(t,1.6,'highpass',4200,.4,.2,this.rv)}
 tick(){if(!this.s||this.c.state!='running')return;const now=this.c.currentTime;if(this.next<now-.2)this.next=now+.05;while(this.next<now+.26){this.one(this.next,this.step++);this.next+=60/this.s.bpm/4}while(this.kicks.length>1&&this.kicks[1]<=now-(this.c.outputLatency||0))this.kicks.shift()}
 // seconds since the last kick that has actually sounded
 since(){const k=this.kicks[0],t=this.c.currentTime-(this.c.outputLatency||0);return k!=null&&k<=t?t-k:9}
 place(d,pan,on){const t=this.c.currentTime,g=on?Math.min(1,Math.pow(16/Math.max(16,d),1.15)):0;this.vol.gain.setTargetAtTime(g*(this.name=='sepia'?.70:.82),t,.12);this.far.frequency.setTargetAtTime(Math.max(130,17000*Math.pow(Math.min(1,22/Math.max(d,1)),1.75)),t,.12);if(this.pan.pan)this.pan.pan.setTargetAtTime(pan*Math.min(.65,d/60),t,.1)}
}
