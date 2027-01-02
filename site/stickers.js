// Stickers: stay a few seconds close to a piece or a car that has a real sticker, patch or pin, and its foil sticker comes loose and goes into your album.
// The pictures are our own drawings after the real ones. Nothing is loaded until you come near, and the drawing stops when nothing shows.
const $=q=>document.querySelector(q),el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
// id: of the piece or car, k: the drawing, s: what it is drawn after, r: how it is stuck in, f: the shape of its empty place.
// The order is the code in links that hold an album: only add at the end
const LIST=[{id:'mariposa',k:'mariposa',s:'after a sticker from 2023',r:-.06},{id:'airpusher',k:'airpusher',car:1,s:'after the car’s own sticker',r:.05},{id:'raygun-gothic-rocketship',k:'raygun',s:'after the crew’s sticker, 2009',r:.06},
{id:'mayan-warrior',k:'mayan',car:1,and:['mayan-warrior-galaxyer'],n:'Mayan Warrior',s:'after the car’s silver sticker',r:-.05},{id:'naga',k:'naga',s:'after a sticker from 2024',r:-.04},{id:'el-pulpo-magnifico',k:'pulpo',car:1,s:'after a sticker by its builder, 2025',r:.05,f:'sq'},
{id:'paraluna',k:'paraluna',s:'after the artist’s sticker',r:.08},{id:'serpent-mother',k:'serpent',s:'after its makers’ sticker, 2006',r:-.05,f:'hi'},{id:'ghost',k:'ghost',car:1,s:'after the crew’s sticker',r:.05},
{id:'burnstream-lighthouse',k:'burnstream',car:1,s:'after a sticker from 2026',r:-.03,f:'hi'},{id:'baba-yaga',k:'babayaga',s:'after a sticker from 2018',r:.04,f:'arch'},{id:'believe',k:'believe',s:'after a photo sticker, 2022',r:-.05,f:'wi'},
{id:'robot-heart',k:'robotheart',car:1,s:'after a joke sticker, 2018',r:.05,f:'sq'},{id:'el-pulpo-mecanico',k:'mecanico',car:1,s:'after a patch from 2023',r:-.07},{id:'black-rock-lighthouse',k:'lighthouse',s:'after a photo sticker, 2016',r:.04,f:'sq'},
{id:'shrumen-lumen',k:'shrumen',s:'after a temporary tattoo',r:-.05},{id:'big-imagination-747',k:'plane',s:'after its pilot wings pin, 2018',r:.06,f:'wi'}];
const url=(k,m)=>'stickers/'+k+'_'+m+'.webp',maker=()=>import('./foil.js').then(m=>m.makeFoil);
const KEY='artcars-stickers',NEAR=12,STAY=5,OWN=60,still=matchMedia('(prefers-reduced-motion:reduce)').matches,small=matchMedia('(pointer:coarse)').matches;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,t)=>a+(b-a)*t,ease=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const pack=h=>LIST.reduce((n,s,i)=>n+(h.has(s.id)?2**i:0),0).toString(36),unpack=c=>{const n=/^[0-9a-z]{1,8}$/.test(c||'')?parseInt(c,36):0;return LIST.filter((s,i)=>Math.floor(n/2**i)%2).map(s=>s.id)};
// me(): your car {x,z,h,v,hit,id}, cars(): the others {id,x,z,hit}, driving(): at the wheel and not in the tour, seen(x,y,z): where that is on the screen or null,
// lead(p): show the way to a piece, drive(id): take that car
export function makeStickers({PIECES,CARS,me,cars,driving,seen,lead,drive}){
 const L=LIST.map(s=>{const p=(s.car?CARS:PIECES).find(q=>q.id==s.id);return p&&{...s,p,n:s.n||p.n}}).filter(Boolean);
 const have=new Set();let ok=true;try{for(const i of JSON.parse(localStorage.getItem(KEY)||'[]'))have.add(i)}catch(e){ok=false}
 const keep=()=>{try{localStorage.setItem(KEY,JSON.stringify([...have]))}catch(e){ok=false}},count=()=>L.filter(s=>have.has(s.id)).length;
 {const b=unpack(new URLSearchParams(location.search).get('stickers'));if(b.length){for(const i of b)have.add(i);keep()}}
 // ---- the moment: a small canvas that the browser moves, so the game draws nothing more
 const box=el('div'),cv0=()=>{const c=el('canvas');c.setAttribute('aria-hidden','true');return c},fly=el('div','f'),say=el('p');box.id='stm';say.setAttribute('role','status');box.append(fly,say);document.body.append(box);
 let foil=null,cv=null,mk=null,idle=0,due=0,own=0,hush=0,ownId='',show=null;const queue=[],ready={};
 const warm=s=>ready[s.k]||(idle=0,ready[s.k]=(async()=>{const m=await(mk=mk||maker());if(!foil){cv=cv0();foil=m(cv);if(foil)fly.replaceChildren(cv)}if(foil)await foil.add(s.k,url(s.k,'c'),url(s.k,'d'),512)})().catch(e=>{delete ready[s.k];console.error(e)}));
 // the card's memory is given back a while after the last sticker
 const cool=()=>{if(foil)foil.free();foil=cv=null;fly.replaceChildren();for(const k in ready)delete ready[k]};
 // the album's tab beside the cog: there from the first sticker on, a number says how many are new
 const tab=el('button'),nu=el('b');tab.id='stt';tab.title='Sticker album';tab.innerHTML='<svg viewBox="0 0 28 26" aria-hidden="true"><path d="M7 3h14.500A1.500 1.500 0 0 1 23 4.500v17a1.500 1.500 0 0 1-1.500 1.500H7a2.500 2.500 0 0 1-2.500-2.500v-15A2.500 2.500 0 0 1 7 3zM8.700 3v20M3 8h3M3 13h3M3 18h3"/><path class="f" d="M15.900 7.300l1.700 3.600 3.900.5-2.900 2.700.8 3.900-3.500-1.900-3.500 1.900.8-3.900-2.900-2.700 3.900-.5z"/></svg>';tab.append(nu);$('#tools').append(tab);
 const mark=()=>{tab.hidden=!count();const n=L.filter(s=>s.fresh).length;nu.textContent=n||'';tab.setAttribute('aria-label','Sticker album'+(n?', '+n+' new':''))};mark();
 const got=s=>{if(have.has(s.id))return;have.add(s.id);keep();s.fresh=1;const A=me();let at=null;if(s.car){const c=s.id==A.id||(s.and||[]).includes(A.id)?A:cars().find(c=>c.id==s.id||(s.and||[]).includes(c.id));if(c)at=[c.x,2.5,c.z]}else at=[s.p.x,Math.min(s.p.h*.45,7),s.p.z];queue.push({s,at,n:count()});if(!show)next()};
 async function next(){const q=show=queue.shift();if(!q)return;await warm(q.s);idle=0;/* the tab slides in with the first sticker, its number comes when the sticker lands on it */tab.hidden=false;if(!foil||!foil.has(q.s.k)){words(q);mark();box.classList.add('on','bare');setTimeout(()=>{box.classList.remove('on','bare');show=null;next()},3200);return}
  words(q);const r=fly.getBoundingClientRect(),p=q.at&&seen(...q.at),X=r.left+r.width/2,Y=r.top+r.height/2;
  if(p&&!still){cv.style.transition='none';cv.style.transform='translate('+(p[0]-X)+'px,'+(p[1]-Y)+'px) scale(.3)';cv.offsetWidth;cv.style.transition='';}
  let t=0,last=0;const size=r.width*1.7,out=still?3.6:4.4;const go=now=>{const dt=Math.min(.05,(now-last)/1000||.016);last=now;t+=dt;
   if(!foil)return end();foil.begin(size,size,Math.min(devicePixelRatio||1,2));const pe=still?0:1-ease(cl((t-.25)/1.2)),w=still?0:Math.sin(cl((t-1)/2.4)*6.28);
   foil.draw(q.s.k,{x:size/2,y:size/2,size:size*.56,rot:q.s.r*.6,rx:-.1-.12*Math.cos(t*2),ry:w*.6,lx:w*.9,ly:.35,peel:pe*.47,lift:.05,a:still?1:cl(t/.15)});
   if(t>out&&!q.off){q.off=1;box.classList.remove('say');const m=(tab.offsetWidth?tab:$('#tm')).getBoundingClientRect();if(!still&&m.width)cv.style.transform='translate('+(m.left+m.width/2-X)+'px,'+(m.top+m.height/2-Y)+'px) scale(.06)';else box.classList.remove('on')}
   if(t>out+.75)return end();requestAnimationFrame(go)},end=()=>{mark();tab.classList.remove('pop');tab.offsetWidth;tab.classList.add('pop');box.classList.remove('on','say');if(cv)cv.style.transform='';show=null;next()};
  box.classList.add('on','say');cv.style.transform='none';requestAnimationFrame(go)}
 const words=q=>say.replaceChildren(el('b','',q.s.n),el('span','','Sticker '+q.n+' of '+L.length));
 // ---- the album
 const dlg=el('dialog');dlg.id='sta';dlg.tabIndex=-1;dlg.setAttribute('aria-labelledby','stah');const hd=el('header'),h=el('h2','','Sticker album'),num=el('p'),x=el('button','alt','Close'),pg=el('div','pg'),ul=el('ul'),dim=el('div','dim'),tell=el('p','tell'),ft=el('footer'),fp=el('p'),lk=el('button','alt','Copy my album link'),url_=el('input');
 h.id='stah';tell.setAttribute('role','status');url_.readOnly=true;url_.hidden=true;url_.setAttribute('aria-label','Link');hd.append(h,num,x);ft.append(fp,lk,url_);pg.append(ul,dim);dlg.append(hd,pg,ft,tell);document.body.append(dlg);
 const slots=L.map(s=>{const li=el('li',s.f||''),b=el('button','s'),n=el('b','',s.n),t=el('small','',s.s),g=el('button','gd',s.car?'Drive it':'Guide me');b.append(el('i'));b.setAttribute('aria-label',s.n);b.onclick=()=>look(s);g.setAttribute('aria-label',(s.car?'Drive ':'Guide me to ')+s.n);g.onclick=()=>{close();s.car?drive(s.id):lead(s.p)};li.append(b,n,t,g);ul.append(li);return{s,li,b,t,g}});
 let af=null,ac=null,open_=false,T=0,raf=0,mx=0,my=0,lx=0,ly=0,out=null,drag=null;
 const sync=()=>{num.textContent=count()+' of '+L.length;for(const c of slots){const on=have.has(c.s.id);c.li.classList.toggle('in',on);c.b.disabled=!on;c.t.hidden=!on;c.g.hidden=on}fp.textContent=(count()?'':'Spend a few seconds close to these pieces and cars to get their stickers. ')+(ok?'Your album is saved in this browser. The link brings it back on any other.':'This browser keeps nothing, so copy the link to get your album back.');lk.hidden=!count()};
 async function open(){if(open_)return;open_=true;if(!$('#stf')){const f=el('link');f.id='stf';f.rel='stylesheet';f.href='https://fonts.googleapis.com/css2?family=Caveat:wght@500;700&display=swap';document.head.append(f)}
  dispatchEvent(new Event('blur'));sync();url_.hidden=true;lk.textContent='Copy my album link';dlg.showModal();dlg.scrollTop=0;dlg.focus({preventScroll:true});out=null;T=0;
  const my_=ac=cv0();pg.append(ac);let m;try{m=await(mk=mk||maker())}catch(e){mk=null;console.error(e);return}if(ac!=my_)return;af=m(ac);if(!af)return dlg.classList.add('flat');raf=requestAnimationFrame(loop);
  // one after the other, newest first, so that the page stays smooth
  for(const c of[...slots].sort((a,b)=>(b.s.fresh||0)-(a.s.fresh||0)))if(have.has(c.s.id)){if(ac!=my_)return;try{await af.add(c.s.k,url(c.s.k,'c'),url(c.s.k,'d'),ul.querySelector('.s').offsetWidth<140?256:512);c.at=T}catch(e){console.error(e)}}}
 function close(){if(dlg.open)dlg.close()}
 dlg.addEventListener('close',()=>{open_=false;cancelAnimationFrame(raf);if(af)af.free();af=null;if(ac)ac.remove();ac=null;for(const s of L)delete s.fresh;mark();out=drag=null;dim.style.opacity=ul.style.opacity=tell.style.opacity='';dlg.classList.remove('big');if(driving())$('#c').focus({preventScroll:true})});
 const look=async s=>{if(out||!af||!af.has(s.k))return;out={s,t:0,back:0,rx:0,ry:0};tell.replaceChildren(s.n,el('small','',s.s));dlg.classList.add('big');const f=af;f.add(s.k+'+',url(s.k,'c'),url(s.k,'d'),1024).catch(()=>{})},put=()=>{if(out&&!out.back)out.back=.0001};
 dlg.addEventListener('cancel',e=>{if(out){e.preventDefault();put()}});addEventListener('keydown',e=>{if(dlg.open)e.stopImmediatePropagation()},true);x.onclick=close;
 dlg.addEventListener('pointermove',e=>{mx=e.clientX/innerWidth*2-1;my=1-e.clientY/innerHeight*2;if(drag&&out){const a=e.clientX-drag.x,b=e.clientY-drag.y;out.ry+=a*.008;out.rx+=b*.008;drag.m+=Math.abs(a)+Math.abs(b);drag.x=e.clientX;drag.y=e.clientY}});
 dlg.addEventListener('pointerdown',e=>{if(out&&out.t>.3&&!hd.contains(e.target)){drag={x:e.clientX,y:e.clientY,m:0};try{dlg.setPointerCapture(e.pointerId)}catch(_){}e.preventDefault()}});for(const k of['pointerup','pointercancel'])dlg.addEventListener(k,()=>{if(drag&&drag.m<6)put();drag=null});
 lk.onclick=async()=>{const o=/(^|\.)driveplaya\.com$/.test(location.hostname)?location.origin+location.pathname:'https://driveplaya.com/';url_.value=o+'?stickers='+pack(have);try{await navigator.clipboard.writeText(url_.value);lk.textContent='Link copied'}catch(e){url_.hidden=false;url_.focus({preventScroll:true});url_.select();let y=false;try{y=document.execCommand('copy')}catch(_){}if(y){url_.hidden=true;lk.textContent='Link copied'}}};
 let pn=0;function loop(now){if(!af)return;raf=requestAnimationFrame(loop);if(document.hidden)return;const dt=Math.min(.05,(now-pn)/1000||.016);pn=now;frame(dt)}
 function frame(dt){T+=dt;const W=pg.clientWidth,H=pg.clientHeight,P=pg.getBoundingClientRect(),vh=innerHeight,dr=still?0:1;lx+=(mx-lx)*Math.min(1,dt*5);ly+=(my-ly)*Math.min(1,dt*5);af.begin(W,H,Math.min(devicePixelRatio||1,2));
  const ax=lx*(small?0:1)+dr*(small?.7:.35)*Math.sin(T*.6),ay=ly*(small?0:1)+dr*.3*Math.sin(T*.43+1),flat=c=>{const r=c.b.getBoundingClientRect(),s=c.s,a=c.at==null?9:T-c.at,i=cl(a/.3);const x=r.left-P.left+r.width/2,y=r.top-P.top+r.height/2;return{x,y,size:r.width*(1+(1-i)*.12),rot:s.r,rx:-(ay*.22),ry:ax*.26+(x/W-.5)*.12,lx:ax*.8+(y/H-.5)*.3,ly:ay*.8,a:i}};
  const A=out?(still?(out.back?0:1):ease(cl(out.t/.55))*(1-ease(cl(out.back/.5)))):0;
  for(const c of slots)if(have.has(c.s.id)&&!(out&&out.s==c.s)){const r=c.b.getBoundingClientRect();if(r.bottom>-40&&r.top<vh+40){const f=flat(c);f.a*=1-A*.92;af.draw(c.s.k,f)}}
  if(out){out.t+=dt;if(out.back)out.back+=dt;const c=slots.find(c=>c.s==out.s),f=flat(c),a=still?(out.back?0:1):ease(cl(out.t/.55))*(1-ease(cl(out.back/.5))),l=dr*.12;if(!drag){out.rx*=1-dt*.6;out.ry*=1-dt*.6}out.rx=cl(out.rx,-.9,.9);out.ry=cl(out.ry,-.9,.9);
   const top=hd.offsetHeight,big=Math.min(W*.84,(vh-top)*(vh<560?.6:.72)),bx=W/2,by=top+(vh-top)*.44-P.top,k=out.s.k;
   af.draw(af.has(k+'+')?k+'+':k,{x:mix(f.x,bx,a),y:mix(f.y,by,a),size:mix(f.size,big,a),rot:mix(f.rot,0,a),rx:mix(f.rx,out.rx-ly*.3+l*Math.sin(T*.9),a),ry:mix(f.ry,out.ry+lx*.4+l*1.6*Math.sin(T*.7),a),lx:mix(f.lx,lx*.8+out.ry*.6+.5*l*Math.sin(T*.7)*8,a),ly:mix(f.ly,ly*.7+.2-out.rx*.5,a),peel:Math.sin(a*3.14)*.14,lift:.06*a});
   dim.style.opacity=a*.8;ul.style.opacity=1-a*.85;tell.style.opacity=cl(a*1.6-.6);if(out.back>.5){af.drop(k+'+');out=null;dlg.classList.remove('big');dim.style.opacity=ul.style.opacity=tell.style.opacity=''}}}
 $('#stkb').onclick=tab.onclick=open;
 return{get open(){return open_},have,album:open,close,frame,
  // called in every frame, looks around four times a second
  tick(dt){if(!driving()){own=hush=0;return}const A=me();if(A.id!=ownId){ownId=A.id;own=0}own+=Math.abs(A.v)*dt;hush+=dt;if((due-=dt)>0)return;due=.25;if(foil&&!show&&(idle+=.25)>12)cool();if(hush<3||$('#lpl')?.classList.contains('on')||have.size>=L.length)return;
   let C=null;// slow: how much a moment counts. Rushing past a piece takes longer than stopping there
   const slow=Math.abs(A.v)<4.5?1:.35;for(const s of L){if(have.has(s.id))continue;let d=1e9,own_=false;if(s.car){const ids=[s.id,...(s.and||[])];if(ids.includes(A.id)){own_=own>OWN;d=own>8?NEAR+1:99}else{C=C||cars();for(const c of C)if(ids.includes(c.id))d=Math.min(d,Math.hypot(c.x-A.x,c.z-A.z)-c.hit-A.hit)}}else d=Math.hypot(s.p.x-A.x,s.p.z-A.z)-s.p.rad-A.hit;
    if(d<45)warm(s);s.stay=d<NEAR?(s.stay||0)+.25*(s.car?1:slow):Math.max(0,(s.stay||0)-.25);if(own_||s.stay>=STAY)got(s)}}}}
