# burn-switch.py <site>: TRY-OUT ONLY. The burn tour (burn-night/for-try-out): a sign on the start screen right under Art tour, a line in the menu right under Art tour, and a visible button that ends it. Nothing of it loads before it is asked for.
import sys,os,shutil
S=sys.argv[1].rstrip('/')+'/';M=os.path.dirname(os.path.abspath(__file__))+'/burn'
s=open(S+'app.js',encoding='utf8').read();assert 'burn-switch' not in s
shutil.copytree(M,S+'burn')
# sound: phones only allow it when it is made inside the tap itself, so the button makes it and hands it over
t=open(S+'burn/burntour.js',encoding='utf8').read();assert 'this.o.ac||new AudioContext()' in t
def put(f,L):
    p=S+f;q=open(p,encoding='utf8').read()
    for a,b in L:assert q.count(a)==1,(f,q.count(a),a[:60]);q=q.replace(a,b)
    open(p,'w',encoding='utf8').write(q)
# the burns' own calm music, in the game's own music player: calm-pieces.js, and five small changes that only its pieces use
put('music.js',[("// recorded tracks: one file each",open(os.path.dirname(M)+'/calm-pieces.js',encoding='utf8').read()+"// recorded tracks: one file each"),
("this.pads.gain.setTargetAtTime(sec==5?2.3:1.2,t,.05)","this.pads.gain.setTargetAtTime((sec==5?2.3:1.2)*(s.pg??1),t,.05)"),
("if(warm)this.thud(t,k,far)","if(warm)this.thud(t,k*(s.kv??1),far)"),
("set(track){this.track=track;","set(track){this.hs=null;this.track=track;"),
("if(on('S')&&q==0&&(w==0||ch.join()!=s.ch[w-1].join())){","if(on('S')&&(s.lap&&this.hs!=s||q==0&&(w==0||ch.join()!=s.ch[w-1].join()))){this.hs=s;"),
("this.held(t,n*16*six,ch,s.pi,sec==5)","this.held(t,(n*16-(s.lap?q:0))*six*(s.lap??1),ch,s.pi,sec==5)"),
("const play=L?[L,...list.filter(x=>x!==L&&x.d<170)]","const play=L?[L,...list.filter(x=>x!==L&&x.d<170&&!PIECES[track]?.solo)]"),
("hear(list,track){","hear(list,track){if(PIECES[this.M.track]?.solo)list=[];")])
# the line in the menu, and the button it presses
put('phone.js',[("['Art tour',null,'#trb',1,1],","['Art tour',null,'#trb',1,1],['Burn night',null,'#brb',1,1],")])
put('index.html',[('aria-pressed="false">Art tour</button><button id="exit"','aria-pressed="false">Art tour</button><button id="brb" style="display:none!important">Burn night</button><button id="exit"'),
('bottom:calc(92px + 128px*','bottom:calc(92px + 150px*'),('bottom:calc(174px + 128px*','bottom:calc(174px + 150px*'),('min(50%,100% - 408px)','min(50%,100% - 486px)'),
('/* the darkening sits behind the words only','@media(max-height:560px){body.signs:not(.driving):not(.lineup) #tools{top:42%}}\n/* the darkening sits behind the words only')])
# the sign on the start screen
put('signs.js',[
("fab.textContent='Find art';","fab.textContent='Find art';const brn=document.createElement('button');brn.id='brn';brn.textContent='Burn night';brn.disabled=true;"),
("B={go,tour:$('#tour'),","B={go,tour:$('#tour'),burn:brn,"),
("tour:low?[150,46]:ph?[176,58]:","tour:low?[150,36]:ph?[172,44]:"),("px=h*(w>200?.6:.48);route(","px=h*(w>200?.6:.56);route("),
("A=sheet(1024,900)","A=sheet(1024,1110)"),("Z=[1024,900]","Z=[1024,1110]"),
("R={tour:[0,0,tw*Q,th*Q],","R={tour:[0,0,tw*Q,th*Q],burn:[0,904,tw*Q,th*Q],"),
("  board(g,I,0,600,512/Q,296/Q);","  board(g,I,0,904,tw,th,'#a5260b',(g,w,h)=>{const i=h*.62,px=h*(w>200?.56:.54);fire_(g,h*.34,(h-i)/2,i);text(g,'BURN NIGHT',h*.34+i+(w>200?4:2),h/2,px,'#fff3da')},Q,.22);\n  board(g,I,0,600,512/Q,296/Q);"),
("const text=(g,s,x,y,px,c,al='left')","const fire_=(g,x,y,s)=>{g.save();g.translate(x,y);g.scale(s/100,s/100);for(const[c,k]of[['#ffc65c',1],['#a5260b',.5]]){g.save();g.translate(50,96);g.scale(k,k);g.fillStyle=c;g.beginPath();g.moveTo(-4,0);g.bezierCurveTo(-44,-4,-42,-42,-22,-58);g.bezierCurveTo(-20,-48,-16,-44,-10,-42);g.bezierCurveTo(-16,-66,-6,-84,10,-96);g.bezierCurveTo(8,-76,34,-62,34,-34);g.bezierCurveTo(34,-12,18,0,-4,0);g.fill();g.restore()}g.restore()};\nconst text=(g,s,x,y,px,c,al='left')"),
("  if(k=='wide'){const rim=","  const burn=[[slab(arrow(tw-2.6,th-2.6,th*.48),8,R.burn,Z,M()),paint],[dots([[12-tw/2,th*.27,10],[12-tw/2,-th*.3,10]],2.8,1),bolt]];\n  if(k=='wide'){const rim="),
# wide: everything below the art tour arrow moves down by one board
("lower.position.y=-68;hang(lower,[-88,88].flatMap(x=>chain(X+x,-32,-60)));","lower.position.y=-68;hang(lower,[-88,88].flatMap(x=>[...chain(X+x,-32,-45),...chain(X+x,-110,-138)]));lower.add(add('burn',burn,[X,-78,0,0]));"),
("[X,-146,0,0]),add('gar'","[X,-224,0,0]),add('gar'"),("[X-71,-145,12,.02]","[X-71,-223,12,.02]"),("[X+62,-148,12,-.036]","[X+62,-226,12,-.036]"),
("L.k=='wide'?338:L.low?172:91+110*L.fit","L.k=='wide'?416:L.low?202:91+132*L.fit"),
# phones: the prints hang beside the two boards, or (on its side) under them
("const T=ph?[-282,-62]:[-104,-46],G=ph?[-148,-60]:[-146,-112],D=ph?[-58,-61]:[-62,-114];","const T=ph?[-286,-56]:[-104,-42],H=[T[0],T[1]-th-4],G=ph?[-148,-76]:[-146,-143],D=ph?[-58,-77]:[-62,-145];"),
(":[...up(T[0],50,T[1]+y),",":[...up(T[0],50,T[1]+y),...[-50,50].flatMap(a=>chain(T[0]+a,T[1]-th/2+2,H[1]+th/2-2)),"),
("swing.add(add('tour',tour,[...T,0,0]),add('gar',[[stack(R.g,2)","if(ph)hang(swing,[-56,56].flatMap(a=>chain(T[0]+a,T[1]-th/2+2,H[1]+th/2-2)));swing.add(add('tour',tour,[...T,0,0]),add('burn',burn,[...H,0,0]),add('gar',[[stack(R.g,2)"),
("chain(q[0]+a,T[1]-th/2,q[1]+pht/2)","chain(q[0]+a,H[1]-th/2,q[1]+pht/2)"),
("box.append(go,B.tour,B.gar,fab)","box.append(go,B.tour,brn,B.gar,fab)")])
a="import {tempo,punch,";assert s.count(a)==1;s=s.replace(a,"import {mood,tempo,punch,")
a="TRACKS.find(x=>x[0]==trackNow())[1]";assert s.count(a)==1;s=s.replace(a,"TRACKS.find(x=>x[0]==trackNow())?.[1]||''")
s+="""
// burn-switch, try-out only: the burn tour. Nothing of it loads before the button is pressed
(async()=>{while(!document.body.classList.contains('ready'))await new Promise(r=>setTimeout(r,300));
 const st=el('style');st.textContent='#burnx{display:none}body:is(.burns,.burnw)>#burnx#burnx{display:block;opacity:1!important;pointer-events:auto!important}';document.head.append(st);
 const look='position:fixed;height:44px;padding:0 16px;border-radius:22px;background:#1a100bd9;color:#f6ead6;border:0;font-size:14px;font-weight:600;',x=el('button');let busy=false,T=null,ac=null,t0=0,card=null,due=0,trk=null,tn=0;const B3=['trojan-horse','mazu','embrace'],/* the music of the tour: low strings alone while it loads, then on the drives the rest comes in, one part after another. calm() gives back what was there before. A track the visitor picks meanwhile wins */MU=['hush','slow','glow'][(new URLSearchParams(location.search).get('calm')||3)-1]||'glow',UP={hush:['SMB','SMKBH','SMKBHL'],slow:['SB','SKBH','SKBDHPL'],glow:['SB','SKBH','SKBDHPL']}[MU],calm=()=>{if(trk){if(state.track==MU)state.track=trk[0];trk=null}},
 tune=(how,id)=>{if(!trk||how&&state.track!=MU&&state.track!=trk[0]){trk=trk&&null;return}if(how=='wait'){mood(MU,'SM');state.track=MU}else if(id=='embrace')state.track=trk[0];/* this one burns in the morning, with the car's own morning music */else{state.track=MU;const k=++tn;UP.forEach((x,i)=>setTimeout(()=>{if(k==tn)mood(MU,x)},id=='trojan-horse'?i*3000:i*1200))}},ready=k=>{const p=art&&art.list.find(p=>p.id==k);return !p?0:p.has==2?1:.5};
 x.id='burnx';x.style.cssText=look+'right:calc(16px + env(safe-area-inset-right));top:calc(16px + env(safe-area-inset-top));z-index:100001';x.onclick=()=>{if(T){T.over=true;x.textContent='Ending...'}else if(ac)ask()};
 const all=()=>art&&life&&life.folk&&life.folk.mesh.flat().length>20&&['trojan-horse','embrace','mazu'].every(k=>art.list.some(p=>p.id==k));
 const go=async()=>{busy=true;x.textContent='End burn night';const a=ac,k=card;ac=card=null;k?.set(.85);try{const m=await import('./burn/burntour.js');T=window.__burn=new m.BurnTour(window.__app,{ac:a,card:k,tune});document.body.classList.remove('burnw');await T.run()}catch(e){console.error('burn',e);if(a.state!='closed')a.close()}finally{calm();k?.done();document.body.classList.remove('burnw');T=null;busy=false}};
 // asked for before everything is in: it is kept and starts by itself. Asked for again: taken back. From the start screen the car drives off first
 const ask=()=>{if(busy)return;if(!ac&&window.__tg?.room){window.__tg.toast('Burn night is a solo tour. Leave the group first.',6000);return}/* riding with friends shares the car, the hour and the music, and the tour needs all three */if(ac){drop()}else{ac=new AudioContext();ac.resume();t0=performance.now();trk=[state.track];tune('wait');if(state.mode!='drive')$('#go').click();x.textContent='End burn night';document.body.classList.add('burnw');show()}tick()};
 // the map with the burns stays up until the drive begins. Meanwhile the pieces of the tour are fetched before all others
 const drop=()=>{calm();ac?.close();ac=null;card?.done();card=null;document.body.classList.remove('burnw')},show=async()=>{const{Card}=await import('./burn/burnload.js');import('./burn/burntour.js');if(!ac||card)return;const P=B3.map(k=>PIECES.find(p=>p.id==k)).map(p=>({id:p.id,n:p.n,y:p.y,by:p.by,x:p.x,z:p.z}));P.splice(2,0,{id:'man',n:'The Man',x:0,z:0});card=new Card({stops:P,R:CITY_R,me:{x:S.pos.x,z:S.pos.z}})};
 const tick=()=>{const on=state.mode=='drive'&&!tour.on;if(!busy&&ac){if(art&&art.rush&&performance.now()>due){due=performance.now()+2500;for(const k of B3)if(ready(k)==0){const p=PIECES.find(p=>p.id==k);if(p){pace.first=pace.first||new Set();/* on the start screen nobody has made it yet */art.rush(p)}break}}card?.set(.12+.18*(ready(B3[0])+ready(B3[1])+ready(B3[2]))+(life?.06:0)+(life&&life.folk?.1:0));if(!on&&performance.now()-t0>15000)drop();else if(on&&performance.now()-t0>1200&&all())go()}};
 $('#brb').onclick=ask;// the signs can come later than this: keep looking
 const sign=setInterval(()=>{const n=$('#brn');if(!n)return;clearInterval(sign);n.onclick=ask;import('./burn/burnload.js').catch(()=>{});/* 4 KB, so the card is there at once even while much else is on its way */const g=$('#go'),f=()=>n.disabled=g.disabled;new MutationObserver(f).observe(g,{attributes:true,attributeFilter:['disabled']});f()},100);
 document.body.append(x);setInterval(tick,400)})();
"""
open(S+'app.js','w',encoding='utf8').write(s);print('burn tour in')
