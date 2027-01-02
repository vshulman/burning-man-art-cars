// Talking while driving. Off until somebody presses Voice; only then does the browser ask for the microphone.
// End call lets go of everything: the microphone, the sound of the others, and the phone's call mode.
// The sound goes the same way as the cars' places, in pieces of 40 ms, and only while someone speaks. Nothing is recorded.
const RATE=16000,LEN=640;
// u-law: 16 bits of sound in 8
const enc=v=>{let s=Math.max(-32635,Math.min(32635,Math.round(v*32767))),g=s<0?128:0;if(s<0)s=-s;s+=132;let e=7;for(let m=0x4000;e>0&&!(s&m);m>>=1)e--;return~(g|e<<4|s>>e+3&15)&255};
const DEC=new Float32Array(256);for(let i=0;i<256;i++){const u=~i&255,e=u>>4&7,s=((u&15)<<3)+132<<e;DEC[i]=(u&128?132-s:s-132)/32768}
export const mu={enc,DEC};
const WORK=`
class In extends AudioWorkletProcessor{constructor(){super();this.p=0;this.b=new Float32Array(${LEN});this.n=0;this.s=0;this.c=0}
 process(I){const x=I[0][0];if(!x)return true;const k=sampleRate/${RATE};for(let i=0;i<x.length;i++){this.s+=x[i];this.c++;this.p++;if(this.p>=k){this.p-=k;this.b[this.n++]=this.s/this.c;this.s=0;this.c=0;if(this.n==${LEN}){this.port.postMessage(this.b);this.b=new Float32Array(${LEN});this.n=0}}}return true}}
class Out extends AudioWorkletProcessor{constructor(){super();this.q=[];this.have=0;this.on=false;this.i=0;this.l=0;this.g=0;this.port.onmessage=e=>{this.q.push(e.data);this.have+=e.data.length;while(this.have>${RATE*.5}){this.have-=this.q.shift().length;this.i=0}}}
 process(I,O){const o=O[0][0],k=${RATE}/sampleRate;if(!this.on&&this.have>=${LEN*3})this.on=true;for(let i=0;i<o.length;i++){let v=0;if(this.on&&this.q.length){const a=this.q[0],j=Math.floor(this.i),f=this.i-j,n=j+1<a.length?a[j+1]:this.q[1]?this.q[1][0]:a[j];v=a[j]+(n-a[j])*f;this.l=v;this.g=1;this.i+=k;if(this.i>=a.length){this.i-=a.length;this.have-=a.length;this.q.shift();if(!this.q.length)this.on=false}}else{this.g*=.995;v=this.l*this.g}o[i]=v}return true}}
registerProcessor('tg-in',In);registerProcessor('tg-out',Out);`;
export class Voice{
 // send(buffer), ctx(): the page's sound, duck(on): the music steps back while someone talks
 constructor(o){this.o=o;this.who=new Map();this.on=false;this.lvl=0;this.fl=.004;this.hold=0;this.sq=0;this.dk=false;this.deaf=false}
 // iPhones switch the whole page to call sound while a microphone is open. This switches it back
 mode(t){try{if(navigator.audioSession)navigator.audioSession.type=t}catch(e){}}
 async ready(){const c=this.o.ctx();if(!c)return null;if(this.c!=c){this.c=c;this.w=(async()=>{const u=URL.createObjectURL(new Blob([WORK],{type:'text/javascript'}));try{await c.audioWorklet.addModule(u)}finally{URL.revokeObjectURL(u)}const g=this.g=c.createGain(),k=c.createDynamicsCompressor();g.gain.value=1.7;g.connect(k);k.connect(c.destination)})()}await this.w;if(c.state!='running')c.resume();return c}
 // gives back what went wrong, in words, or nothing
 async start(){if(this.on)return'';this.deaf=false;const mine=this.turn=(this.turn||0)+1;if(!navigator.mediaDevices?.getUserMedia)return'This browser can’t use the microphone here.';let s;this.mode('play-and-record');try{s=await navigator.mediaDevices.getUserMedia({audio:{echoCancellation:true,noiseSuppression:true,autoGainControl:true}})}catch(e){this.mode('playback');return e.name=='NotFoundError'?'No microphone found.':'The microphone is blocked. Allow it for this page in the browser’s settings.'}
  try{const c=await this.ready();if(!c)throw Error('no sound');if(mine!=this.turn){for(const t of s.getTracks())t.stop();return'off'}this.s=s;this.src=c.createMediaStreamSource(s);this.n=new AudioWorkletNode(c,'tg-in',{numberOfOutputs:0});this.n.port.onmessage=e=>this.take(e.data);this.src.connect(this.n);s.getTracks()[0].onended=()=>{if(this.s==s)this.o.ended?.()};this.on=true;try{navigator.mediaSession?.setActionHandler('hangup',()=>this.o.ended?.())}catch(e){}return''}catch(e){console.error(e);for(const t of s.getTracks())t.stop();this.mode('playback');return'Voice could not start in this browser.'}}
 stop(){this.turn=(this.turn||0)+1;this.on=false;this.deaf=true;this.lvl=this.hold=0;this.pre=null;this.q=0;try{this.src.disconnect();this.n.disconnect();this.n.port.onmessage=null;this.n.port.close()}catch(e){}for(const t of this.s?.getTracks()||[])t.stop();this.s=this.n=this.src=null;for(const k of[...this.who.keys()])this.gone(k);try{navigator.mediaSession?.setActionHandler('hangup',null)}catch(e){}this.mode('playback')}
 // a piece from the microphone. Quiet ones stay here, apart from a short tail after speech
 take(b){if(!this.on)return;let q=0;for(const v of b)q+=v*v;const r=Math.sqrt(q/b.length);this.fl+=(Math.min(r,.03)-this.fl)*(r<this.fl?.2:.004);const on=r>Math.max(.008,this.fl*2.6);if(on)this.hold=12;else this.hold--;this.lvl=on?1:this.hold>6?1:0;const p=this.pre;this.pre=b;if(this.hold<=0)return;if(on&&this.q!==1&&p)this.out(p);this.q=1;this.out(b);if(this.hold==1)this.q=0}
 out(b){const u=new Uint8Array(b.length+1);u[0]=3;for(let i=0;i<b.length;i++)u[i+1]=enc(b[i]);this.o.send(u.buffer)}
 async hear(id,d){if(d.length!=LEN||this.deaf)return;let w=this.who.get(id);if(!w)this.who.set(id,w={t:0});w.t=performance.now();const c=await this.ready().catch(()=>null);if(!c||this.deaf||this.who.get(id)!=w)return;if(!w.n||w.c!=c){w.c=c;w.n=new AudioWorkletNode(c,'tg-out',{numberOfInputs:0,outputChannelCount:[1]});w.n.connect(this.g)}const f=new Float32Array(LEN);for(let i=0;i<LEN;i++)f[i]=DEC[d[i]];w.n.port.postMessage(f,[f.buffer]);if(!this.dk){this.dk=true;this.o.duck(true);const iv=setInterval(()=>{if([...this.who.keys()].some(k=>this.talks(k,900)))return;clearInterval(iv);this.dk=false;this.o.duck(false)},300)}}
 talks(id,ms=260){const w=this.who.get(id);return!!w&&performance.now()-w.t<ms}mine(){return this.on&&this.lvl>0}
 gone(id){const w=this.who.get(id);if(w?.n)w.n.disconnect();this.who.delete(id)}}
