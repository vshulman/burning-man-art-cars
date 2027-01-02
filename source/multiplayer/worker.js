// The meeting point for people who drive together. One Room per link. It only passes small messages on: who is in which car, where the cars are, voice.
// Nobody sees anybody else's address. The hour and the weather are kept while someone is in the room, and wiped after the last one leaves.
import {DurableObject} from 'cloudflare:workers';
const MAX=8,QUIET=75e3,BIG=2048,RATE=70;
const clean=(s,n)=>String(s??'').replace(/[\u0000-\u001f\u007f<>\u200b-\u200f\u202a-\u202e\u2066-\u2069]/g,'').trim().slice(0,n),car=s=>/^[a-z0-9-]{1,40}$/.test(s||'')?s:'';
export class Room extends DurableObject{
 constructor(ctx,env){super(ctx,env);this.rate=new WeakMap();ctx.setWebSocketAutoResponse(new WebSocketRequestResponsePair('p','q'))}
 all(){return this.ctx.getWebSockets().filter(w=>w.readyState==1&&w.deserializeAttachment())}
 get(w){return w.deserializeAttachment()}
 // what the others may know of someone
 show(a){return{id:a.id,c:a.c,o:a.o,n:a.n,car:a.car,ride:a.ride,mic:a.mic}}
 // who picks the music: the one who has been driving here longest
 lead(){let h=null;for(const w of this.all()){const a=this.get(w);if(a.car&&!a.ride&&(!h||a.o<h.o))h=a}return h}
 send(w,o){try{w.send(typeof o=='string'?o:JSON.stringify(o))}catch(e){}}
 tell(o,not){const s=JSON.stringify(o);for(const w of this.all())if(w!=not)this.send(w,s)}
 // gone: a car whose driver left goes to whoever rides in it, first come first served
 left(a){this.tell({t:'bye',id:a.id});const L=this.all();if(!L.some(w=>this.get(w).ride==a.id))return;let heir=null;for(const w of L.sort((x,y)=>this.get(x).o-this.get(y).o)){const b=this.get(w);if(b.ride!=a.id)continue;if(!heir){heir=b;b.ride=0;b.car=a.car}else b.ride=heir.id;w.serializeAttachment(b);this.tell({t:'is',p:this.show(b)})}}
 drop(w,code=1000,why=''){const a=this.get(w);w.serializeAttachment(null);try{w.close(code,why)}catch(e){}if(a)this.left(a)}
 async fetch(req){if(new URL(req.url).pathname=='/name')return new Response(this.lead()?.n||'');const u=new URL(req.url),k=clean(u.searchParams.get('k'),40);if(req.headers.get('Upgrade')!='websocket')return new Response('This address is for the game.',{status:426});
  const pair=new WebSocketPair(),w=pair[1];let old=null;const L=this.all();for(const x of L)if(k&&this.get(x).k==k)old=x;
  if(!old&&L.length>=MAX){w.accept();w.send('{"t":"full"}');w.close(4001,'full');return new Response(null,{status:101,webSocket:pair[0]})}
  this.ctx.acceptWebSocket(w);let a;if(old){a=this.get(old);old.serializeAttachment(null);try{old.close(4002,'again')}catch(e){}}// the same person on a new connection keeps their place
  else{const P=L.map(x=>this.get(x)),free=f=>{let i=0;while(P.some(p=>p[f]==i+1))i++;return i+1};a={id:free('id'),c:free('c'),o:Math.max(Date.now(),...P.map(p=>p.o+1)),n:'',car:'',ride:0,mic:0,k}}
  w.serializeAttachment(a);const K=await this.ctx.storage.get(['world','tune','art']),world=K.get('world')||null;this.send(w,{t:'hi',me:a.id,p:this.all().map(x=>this.show(this.get(x))),w:world,tune:K.get('tune')||null,art:K.get('art')||null});this.tell({t:'is',p:this.show(a)},w);
  if(!await this.ctx.storage.getAlarm())await this.ctx.storage.setAlarm(Date.now()+30e3);return new Response(null,{status:101,webSocket:pair[0]})}
 // words: messages that change something for everybody, and get stored. 4 a second are plenty
 calm(w,words){const n=Date.now(),r=this.rate.get(w)||{t:n,n:RATE*2,w:24},d=(n-r.t)/1e3;r.n=Math.min(RATE*2,r.n+d*RATE);r.w=Math.min(24,r.w+d*4);r.t=n;this.rate.set(w,r);return--r.n>0&&(!words||--r.w>0)}
 async webSocketMessage(w,m){const a=this.get(w);if(!a)return;if((m.byteLength??m.length)>BIG){this.drop(w,1009,'too big');return}if(!this.calm(w,typeof m=='string'))return;
  if(typeof m!='string'){// where a car is, or a piece of voice: passed on with the sender's number in front
   const b=new Uint8Array(m.byteLength+1);b[0]=a.id;b.set(new Uint8Array(m),1);for(const x of this.all())if(x!=w&&!(b[1]==3&&this.get(x).deaf))try{x.send(b)}catch(e){}return}
  let o;try{o=JSON.parse(m)}catch(e){return}if(!o||typeof o!='object')return;
  if(o.t=='me'){const L=this.all().filter(x=>x!=w).map(x=>this.get(x));let no=0;
   if('n'in o)a.n=clean(o.n,18);if('mic'in o)a.mic=o.mic?1:0;if('deaf'in o)a.deaf=o.deaf?1:0;
   if(o.ride){const d=L.find(p=>p.id==o.ride&&p.car&&!p.ride);if(d){const was=a.car;a.ride=d.id;a.car='';for(const x of this.all()){const b=this.get(x);if(b.ride==a.id){b.ride=d.id;x.serializeAttachment(b);this.tell({t:'is',p:this.show(b)})}}}else no=1}
   else if('car'in o){const c=car(o.car);if(c&&L.some(p=>p.car==c))no=1;else{a.car=c;a.ride=0}}
   w.serializeAttachment(a);if(no)this.send(w,{t:'no',car:o.car||'',ride:o.ride||0});this.tell({t:'is',p:this.show(a)})}
  // what time it is here, so that the music can start everywhere at the same moment
  else if(o.t=='time')this.send(w,{t:'time',c:+o.c||0,s:Date.now()});
  else if(o.t=='tune'){if(this.lead()?.id!=a.id||!car(o.k))return;const v={s:car(o.s),k:car(o.k),a:Date.now()};await this.ctx.storage.put('tune',v);this.tell({t:'tune',v})}
  // the art piece the arrows point to. A list, so that a whole tour can follow later; the first one is next
  else if(o.t=='art'&&Array.isArray(o.l)){const l=o.l.slice(0,24).map(car).filter(Boolean);if(l.length){await this.ctx.storage.put('art',{l,by:a.id});this.tell({t:'art',l,by:a.id},w)}else if(car(o.done)){const v=await this.ctx.storage.get('art');if(v&&v.l[0]==o.done){v.l.shift();v.l.length?await this.ctx.storage.put('art',v):await this.ctx.storage.delete('art')}}}
  else if(o.t=='world'&&Number.isFinite(o.h)&&o.h>=5&&o.h<=23&&[0,1,2,3].includes(o.air)){const W={h:Math.round(o.h*1e3)/1e3,air:o.air,...(['none','crescent','half','full'].includes(o.m)?{m:o.m}:{}),...(o.c>=0&&o.c<=1?{c:+o.c}:{})};await this.ctx.storage.put('world',W);this.tell({t:'world',w:W,by:a.id},w)}}
 webSocketClose(w){const a=this.get(w);if(a){w.serializeAttachment(null);this.left(a)}try{w.close()}catch(e){}}
 webSocketError(w){this.webSocketClose(w)}
 // phones that lose their connection never say goodbye: whoever was silent for over a minute is taken out
 async alarm(){const n=Date.now();for(const w of this.all()){const t=this.ctx.getWebSocketAutoResponseTimestamp(w),a=this.get(w),s=Math.max(t?t.getTime():0,a.seen||0);if(!a.seen){a.seen=n;w.serializeAttachment(a)}else if(n-s>QUIET)this.drop(w,4003,'quiet')}
  if(this.all().length)await this.ctx.storage.setAlarm(n+30e3);else await this.ctx.storage.deleteAll()}
}
// what a shared link shows in a message: who invites, if they gave a name. People go straight on to the game
const esc=s=>s.replace(/[&"'<>]/g,c=>'&#'+c.charCodeAt(0)+';'),PIC='/a/preview.a0a7fae6bb.jpg';
const invite=(u,code,n)=>{const t=esc('Ride with '+(n||'me')+' on the playa'),d='Experience the remarkable world of Burning Man mutant vehicles',to='/?with='+code,o=(k,v)=>`<meta property="og:${k}" content="${v}">`;
 return new Response(`<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${t}</title><meta name="description" content="${d}">${o('type','website')}${o('site_name','driveplaya.com')}${o('title',t)}${o('description',d)}${o('url',u.origin+u.pathname)}${o('image',u.origin+PIC)}${o('image:width',1200)}${o('image:height',630)}<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#1a100b"><style>body{background:#1a100b}a{color:#fbf1e2}</style><script>location.replace('${to}')</script></head><body><noscript><a href="${to}">${t}</a></noscript></body></html>`,{headers:{'Content-Type':'text/html; charset=utf-8','Cache-Control':'no-store','X-Robots-Tag':'noindex','X-Content-Type-Options':'nosniff'}})};
export default{async fetch(req,env){const u=new URL(req.url);if(u.pathname.startsWith('/ride/')){const c=/^\/ride\/([a-z0-9]{10,24})\/?$/.exec(u.pathname)?.[1];if(!c)return Response.redirect(u.origin+'/',302);let n='';try{n=await(await env.ROOM.get(env.ROOM.idFromName(c)).fetch('https://room/name')).text()}catch{}return invite(u,c,n)}
 const m=/^\/room\/([a-z0-9]{10,24})$/.exec(u.pathname);if(!m)return new Response('Not found',{status:404});
 const o=req.headers.get('Origin');let h='';try{h=new URL(o).host}catch{}if(h!=u.host)return new Response('No',{status:403});return env.ROOM.get(env.ROOM.idFromName(m[1])).fetch(req)}};
