 // one sixteenth of a whole piece
 part(t,st){const s=this.s,b=st>>4,q=st&15,sec=(b>>3)%8,w=b&7,on=x=>s.form[sec].includes(x),six=60/this.C.bpm/4,B=this.bus,D=this.duck,far=this.cut<650,u=t+(q%2?six*s.sw:0),ch=s.ch[w],big=on('Q'),fill=on('F')&&w==7&&q>=8,rise=on('R')?(w*16+q)/128:0,pos=((b>>0)%64+q/16)/64,go=(L,k)=>{const x=L&&L.at[st%L.n];return x&&k&&!fill?x:null},r=()=>.88+.24*Math.random();
  const k=on('K')&&!fill&&w<(on('F')?6:8)?at(big&&s.kick2||s.kick,st):0;
  if(k){const hard=s.kt=='hard',warm=s.kt=='warm';if(warm)this.thud(t,k,far);else this.drum(t,hard?.36:.42,hard?240:165,hard?47:44,(hard?1.12:1)*k,this.low);if(!far&&!warm)this.noise(t,hard?.03:.018,'highpass',hard?1500:2500,.6,(hard?.45:.26)*k,B);
   if(k==1){this.kicks.push(t);const g=D.gain;g.cancelScheduledValues(t);g.setValueAtTime(s.dip,t);g.linearRampToValueAtTime(1,t+six*3.1)}}
  {const x=go(s.bass,on('B'));if(x)this.low1(u,x.n*six,x.c[0],s.bi,x.hard)}
  if(far)return;
  // the quiet part in the middle has no drums, so its tunes come forward
  if(q==0){this.fx.gain.setTargetAtTime((sec==5?s.mid??2.7:1.6)*(s.mid2??1)*(sec==5&&s.mid2?.7:1),t,.05);this.pads.gain.setTargetAtTime(sec==5?2.3:1.2,t,.05)}
  if(on('D')&&!fill||fill&&s.snr!=null){let v=at(s.clap,st);if(v){for(const d of[0,.011,.021])this.noise(t+d,d>.02?.17:.03,'bandpass',1500,.9,.40*v,B);this.noise(t,.22,'highpass',3500,.6,.10*v,this.rv)}
   v=at(s.snr,st);if(v){v*=r();this.noise(u,.05+.10*v,'highpass',1500,.6,.30*v,B);this.drum(u,.12,235,172,.34*v,B);this.noise(u,.16,'highpass',3000,.6,.07*v,this.rv)}
   v=at(s.rim,st);if(v){this.ring(u,.055,'triangle',s.piece=='bikes'?2350:1650,.20*v,B,1.5,.6)}
   v=at(s.tom,st);if(v)this.drum(u,.24,[150,128,190,112][q%4],[92,80,118,70][q%4],.32*v,this.low)}
  if(on('H')){let v=at(s.open,st);if(v)this.noise(t,.16+.05*(b&1),'highpass',7600,.8,.20*v,B);v=at(s.hat,st);if(v)this.noise(u,v==1?.040:.028,'highpass',9000,.7,.10*v*r(),B);v=at(s.shk,st);if(v)this.noise(u,.05,'bandpass',6200,1.2,.11*v*r(),B);if(big&&s.kt=='hard'&&q%4==2)this.noise(t,.3,'bandpass',8800,2,.10,B)}
  if(on('P')){let v=at(s.cga,st);if(v){const p=[1,1.33,.84][(q*7)%3];this.ring(u,.18,'sine',230*p,.30*v*r(),B,1.5,.25,.2);this.noise(u,.012,'bandpass',1700,1,.14*v,B)}
   v=at(s.bell,st);if(v&&sec>2)for(const f of[562,845])this.ring(u,.11,'square',f,.022*v,B);v=at(s.tam,st);if(v){this.noise(u,.09,'highpass',8200,2,.14*v*r(),B);this.noise(u,.03,'bandpass',5200,4,.16*v,B)}}
  if(on('C')&&at(s.comp,st)&&!fill)this.comp(u,six*s.cl,ch,s.ci,rise);
  if(on('A')){for(const[p,d]of[[s.fig,0],[s.fig2,-12]]){const c=p&&p[q];if(c!=null&&c!='.'){const i=+c;this.fig(u,six,ch[i%ch.length]+12*Math.floor(i/ch.length)+d,s.fi,d?-.3:.3,pos,sec==5?w/8:rise,q)}}
   const x=go(s.acid,1);if(x)this.acid(t,x.n*six,x,sec,w,q,rise)}
  if(on('S')&&q==0&&(w==0||ch.join()!=s.ch[w-1].join())){let n=1;while(w+n<8&&s.ch[w+n].join()==ch.join())n++;this.held(t,n*16*six,ch,s.pi,sec==5)}
  let x=go(s.lead,on('L'));if(x)for(const m of x.c)this.tune1(u,x.n*six,m,s.li,x,st);x=go(s.lead2,on('M'));if(x)for(const m of x.c)this.tune1(u,x.n*six,m,s.l2i,x,st);
  if(rise&&q%2==0)this.noise(t,.055,'bandpass',700+rise*4200,1.2,.04+.16*rise,B);if(on('F')&&w>5&&(w==6?q%4==0:q%(q<8?2:1)==0)){const v=.10+.22*((w-6)*16+q)/32;this.noise(t,.08,'highpass',1500,.6,v,B);this.drum(t,.08,240,180,v,B)}
  if((sec==7||sec==3)&&w==0&&q==0)this.noise(t,1.8,'highpass',4200,.4,.17,this.rv);
  if(sec==5&&w==7&&q==0)this.noise(t,six*16,'bandpass',2600,.7,.03,this.rv)}
 // a plucked string, worked out once every four notes and then tuned by playing it faster or slower
 string(t,len,m,kind,v,to,pan=0){const M=this.M,c=this.c,z=Math.round(m/4)*4,id=kind+z;let b=M.str[id];if(!b){const sr=c.sampleRate,n=Math.round(sr/N(z)-.5),T=kind=='oud'?1.1:1.9,L=sr*1.7|0,bf=c.createBuffer(1,L,sr),d=bf.getChannelData(0),dark=kind=='oud'?.55:.25,g=Math.pow(10,-3/(N(z)*T)),e=new Float32Array(n);let p=0;for(let i=0;i<n;i++)e[i]=p=p*dark+(Math.random()*2-1)*(1-dark);const pk=Math.max(1,n*(kind=='oud'?.21:.13)|0);let mx=0;for(let i=0;i<L;i++){d[i]=i<n?e[i]-e[(i-pk+n)%n]:g*.5*(d[i-n]+(i>n?d[i-n-1]:0));mx=Math.max(mx,Math.abs(d[i]))}for(let i=0;i<L;i++)d[i]*=.9/mx*Math.min(1,(L-i)/2000);b=M.str[id]={bf,f:sr/(n+.5)}}
  const o=c.createBufferSource(),g=this.G(v,to);o.buffer=b.bf;o.playbackRate.value=N(m)/b.f;if(pan&&c.createStereoPanner){g.disconnect();const p=c.createStereoPanner();p.pan.value=pan;g.connect(p);p.connect(to)}o.connect(g);g.gain.setValueAtTime(v,t+Math.max(.02,len*.85));g.gain.exponentialRampToValueAtTime(.001,t+len+.12);o.start(t);o.stop(t+len+.14);return o}
 low1(t,len,m,type,hard){if(m<28)m+=12;const f=N(m),d=this.duck,n=len*.92;
  if(type=='warm'){this.deep(t,n,m);return}
  if(type=='dub'){this.osc(t,n,'sine',f,.40,this.low,.012);this.osc(t,n,'triangle',f*2,.24,this.F('lowpass',700,.7,d),.012);this.noise(t,.02,'lowpass',500,1,.14,d)}
  else if(type=='round'){this.ring(t,n*1.5,'triangle',f,.50,this.low,2,.35,.12);this.osc(t,n,'sine',f,.26,this.low,.006);this.ring(t,n,'sawtooth',f*2,.07,this.F('lowpass',1100,1,d))}
  else if(type=='roll'){const b=this.F('lowpass',300,5,d);b.frequency.setValueAtTime(900,t);b.frequency.exponentialRampToValueAtTime(190,t+.17);this.osc(t,n,'sawtooth',f,.30,b,.004);this.osc(t,n,'sine',f,.46,this.low,.006)}
  else if(type=='fuzz'){const b=this.F('lowpass',700,1.4,d);b.frequency.setValueAtTime(1300,t);b.frequency.exponentialRampToValueAtTime(420,t+.2);this.osc(t,n,'square',f,.15,b,.006);this.string(t,n,m+12,'gtr',.16,b);this.osc(t,n,'sine',f,.50,this.low,.008)}
  else if(type=='rumble'){this.osc(t,n,'sine',f<48?f*2:f,.30,this.low,.015);this.osc(t,n,'sawtooth',f*2,.07,this.F('lowpass',210,2,d),.015)}
  else{const b=this.F('lowpass',420,1.5,d);b.frequency.setValueAtTime(330,t);b.frequency.linearRampToValueAtTime(820,t+n*.6);b.frequency.linearRampToValueAtTime(300,t+n);for(const x of[-17,15]){const o=this.osc(t,n,'sawtooth',f*(f<70?2:1),.17,b,.01);o.detune.value=x}this.osc(t,n,'sine',f,.48,this.low,.01)}}
 // a soft, heavy kick with a knock that small speakers can play
 thud(t,k,far){this.drum(t,.44,150,47,1.10*k,this.low);if(!far){this.drum(t,.13,330,120,.50*k,this.warm);this.noise(t,.014,'highpass',1800,.6,.15*k,this.bus)}}
 // a round bass: the deep note, and the same note driven warm so that it can be heard without a big speaker
 deep(t,n,m){const f=N(m),b=this.F('lowpass',520,1.2,this.warm);b.frequency.setValueAtTime(1000,t);b.frequency.exponentialRampToValueAtTime(380,t+Math.min(n,.22));const v=this.s.bg??1;this.osc(t,n,'sine',f,.42,this.low,.01);this.osc(t,n,'sawtooth',f,.42*v,b,.008);this.osc(t,n,'triangle',f*2,.30*v,b,.008)}
 comp(t,len,ch,type,rise){const X=this.fx;
  if(type=='skank'){const f=this.F('highpass',380,.6,this.F('lowpass',2900,.7,X));for(const m of ch){this.string(t,len,m+12,'gtr',.16,f);this.ring(t,len*1.1,'triangle',N(m+12),.075,f,2,.5,.3)}}
  else if(type=='chop'){const f=this.F('highpass',500,.6,X);for(const m of ch.slice(1))this.string(t,len,m,'gtr',.10,f)}
  else if(type=='twang'){const f=this.F('lowpass',2400,1.2,X);ch.slice(0,3).forEach((m,i)=>this.string(t+i*.018,len*1.6,m,'gtr',.17,f,-.35))}
  else if(type=='rave'){const f=this.F('lowpass',2600,2.5,X);f.frequency.setValueAtTime(3800,t);f.frequency.exponentialRampToValueAtTime(700,t+.22);for(const m of ch)for(const d of[-.11,.1])this.osc(t,len,'sawtooth',N(m+d),.050,f,.003)}
  else{ch=ch.slice(-4);const f=this.F('lowpass',1500+rise*2500,.6,X),n=3.6/ch.length;for(const m of ch)this.ring(t,len*1.9,'sine',N(m),.085*n,f,1,1.6,.35)}}
 fig(t,six,m,type,pan,pos,up,q){
  if(type=='bubble'){const f=this.F('lowpass',1500,.6,this.duck);for(const[k,v]of[[0,.055],[12,.035],[19,.018]])this.osc(t,six*.75,'sine',N(m+k),v,f,.004)}
  else if(type=='gtr')this.string(t,six*3,m+(pan>0?0:0),'gtr',pan>0?.20:.24,this.fx,pan*1.6);
  else{const c=600+2600*Math.pow(.5-.5*Math.cos(pos*Math.PI*2),1.2)+up*2600,f=this.F('lowpass',c,3.5,this.fx);f.frequency.setValueAtTime(c*(q%4?1.2:1.9),t);f.frequency.exponentialRampToValueAtTime(260,t+.20);for(const x of[-8,8]){const o=this.osc(t,.20,'sawtooth',N(m+12),.050*(q%4?.8:1),f,.003);o.detune.value=x}}}
 acid(t,len,x,sec,w,q,rise){const g=(sec*8+w+q/16)/64,c=260+1500*Math.pow(.5-.5*Math.cos(g*Math.PI*4+.6),1.4)+rise*2200,f=N(x.c[0]),a=this.F('lowpass',c,13,this.F('lowpass',c*1.7,2,this.drive)),n=len*(x.from!=null?1.15:.8),o=this.osc(t,n,sec%4==1?'square':'sawtooth',f,x.hard?.30:.20,a,.003);
  if(x.from!=null){o.frequency.setValueAtTime(N(x.from),t);o.frequency.exponentialRampToValueAtTime(f,t+.055)}const top=Math.min(9000,c*(x.hard?4.2:2.4));a.frequency.setValueAtTime(top,t);a.frequency.exponentialRampToValueAtTime(c*.7,t+(x.hard?.16:.11))}
 held(t,len,ch,type,brk){const p=this.pads,v=4/ch.length;
  if(type=='drone'){const f=this.F('lowpass',brk?1100:620,2.5,p);f.connect(this.rv);f.frequency.linearRampToValueAtTime(brk?1900:900,t+len*.5);f.frequency.linearRampToValueAtTime(500,t+len);for(const m of ch.slice(0,3)){const o=this.osc(t,len,'sawtooth',N(m),.034*v,f,.5);this.vib(o,t,len,.3,14)}return}
  const hi=type=='wide'?brk?2600:1300:type=='dark'?brk?1300:650:brk?1700:1000,f=this.F('lowpass',hi*.6,.6,p);f.connect(this.rv);f.frequency.setValueAtTime(hi*.6,t);f.frequency.linearRampToValueAtTime(hi,t+len*.7);for(const m of ch)for(const d of type=='wide'?[-9,10]:[-6]){const o=this.osc(t,len,'sawtooth',N(m),(brk?.040:.026)*v*(type=='wide'?.8:1.2),f,.45);o.detune.value=d}}
 tune1(t,len,m,type,x,st){const X=this.fx,f=N(m),n=len*.95,glide=o=>{if(x.from!=null){o.frequency.setValueAtTime(N(x.from),t);o.frequency.exponentialRampToValueAtTime(f,t+.07)}};
  if(type=='melodica'){const b=this.F('lowpass',2300,1.5,X),h=this.F('highpass',330,.5,b);for(const[w,d,v]of[['square',-4,.050],['sawtooth',5,.040]]){const o=this.osc(t,n,w,f,v,h,.035);o.detune.value=d;if(len>.3)this.vib(o,t,n,5.1,16)}}
  else if(type=='brass'){const b=this.F('lowpass',600,1,X);b.frequency.setValueAtTime(500,t);b.frequency.linearRampToValueAtTime(2300,t+.06);b.frequency.linearRampToValueAtTime(1300,t+n);for(const d of[-7,7]){const o=this.osc(t,n,'sawtooth',f,.045,b,.025);o.detune.value=d}}
  else if(type=='marimba'){const b=this.F('lowpass',5200,.4,X);this.ring(t,.55,'sine',f,.21,b,3.93,.45,.12);this.ring(t,.28,'sine',f*2,.05,b);this.noise(t,.012,'bandpass',1300,1,.12,b)}
  else if(type=='whistle'){const o=this.osc(t,n,'sine',f,.085,X,.05);glide(o);this.vib(o,t,n,5.4,20);this.noise(t,n*.9,'bandpass',f*1.02,9,.030,X)}
  else if(type=='soar'){const b=this.F('lowpass',2300,1.1,X);b.frequency.setValueAtTime(1500,t);b.frequency.linearRampToValueAtTime(3400,t+Math.min(n,.5));for(const d of[-13,0,12]){const o=this.osc(t,n,'sawtooth',f,.046,b,x.from!=null?.008:.03);o.detune.value=d;glide(o);if(!d&&len>.4)this.vib(o,t,n,5.3,15)}}
  else if(type=='glass')this.ring(t,1.2,'sine',f,.060,X,3.5,.6,.4);
  else if(type=='oud'){const b=this.F('lowpass',3600,.8,this.F('peaking',420,1,X)),v=x.hard?.50:.38,six=15/this.C.bpm;if(x.hard&&st%8==0)this.string(t-.045,.045,m-1,'oud',v*.5,b);if(len>six*5.5){for(let i=0;i*six*.5<n-.05;i++)this.string(t+i*six*.5,six*(i?.55:1),m,'oud',v*(i?.42+.25*Math.sin(Math.PI*i*six*.5/n):1),b)}else{this.string(t,n*1.2,m,'oud',v,b);this.string(t+.012,n*1.2,m,'oud',v*.5,b)}}
  else if(type=='reedy'){const b=this.F('bandpass',1150,.9,X);for(const d of[-3,4]){const o=this.osc(t,n,'sawtooth',f,.10,b,.07);o.detune.value=d;glide(o);this.vib(o,t,n,5.7,26)}this.noise(t,n*.8,'bandpass',f*2,4,.02,X)}
  else if(type=='vox'){const V=[[800,1180,2800],[460,860,2700],[560,1750,2500]][(st>>2)*5%3],g=this.G(1,X);const src=this.G(1,g);src.disconnect();V.forEach((h,i)=>{const b=this.F('bandpass',h,[7,9,10][i],this.G([1,.62,.3][i],g));src.connect(b)});for(const d of[-6,7]){const o=this.osc(t,n,'sawtooth',f,.15,src,.022);o.detune.value=d;if(x.from!=null)glide(o);else{o.frequency.setValueAtTime(f*.945,t);o.frequency.exponentialRampToValueAtTime(f,t+.05)}if(len>.3)this.vib(o,t,n,5.6,24)}this.noise(t,.03,'bandpass',3200,1,.05,g)}}
