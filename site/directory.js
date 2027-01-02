// Find art: a page with every piece on the playa, and the guide that leads you to one while you drive.
// A new piece in PIECES (art.js) joins by itself as soon as it has a name. Its picture is art-cards/<id>.webp, 400x300 (test/cards.sh draws it); without one the card shows only words.
const $=q=>document.querySelector(q),el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
export const feet=m=>{const f=Math.max(0,m)*3.281;return f<95?Math.max(10,Math.round(f/10)*10)+' ft':f<1000?Math.round(f/50)*50+' ft':(Math.round(f/100)*100).toLocaleString('en-US')+' ft'};
// from where you are to the edge of a piece, in metres
const gap=(p,me)=>Math.hypot(p.x-me.x,p.z-me.z)-p.rad;
// me(): {x,z}, driving(): true while you drive, take(p): put the car beside p, lead(p): start driving towards p
export function makeDirectory({PIECES,me,driving,take,lead,there}){const L=PIECES.filter(p=>p.n&&!p.lone).sort((a,b)=>a.y-b.y||a.n.localeCompare(b.n));
 const dir=el('dialog');dir.id='dir';dir.setAttribute('aria-labelledby','dirh');const hd=el('header'),h=el('h2','','Art on the playa'),x=el('button','alt','Close'),list=el('ul');
 h.id='dirh';x.onclick=()=>open(false);hd.append(h,el('p','',L.length+' pieces'),x);dir.append(hd,list);document.body.append(dir);
 const cards=L.map(p=>{const li=el('li'),pic=el('img'),t=el('div','at'),n=el('h3'),far=el('small'),r=el('div','ab'),a=el('button','go','Take me there'),b=el('button','alt','Guide me');
  pic.alt='';pic.width=400;pic.height=300;pic.loading='lazy';pic.decoding='async';pic.onerror=()=>pic.remove();
  n.append(el('b','',p.y||''),' '+p.n);t.append(n);if(p.by)t.append(el('p','',p.by));t.append(far);a.setAttribute('aria-label','Take me to '+p.n);b.setAttribute('aria-label','Guide me to '+p.n);
  a.onclick=pic.onclick=()=>{open(false);take(p)};b.onclick=()=>{open(false);guide.to==p?guide.stop():lead(p)};r.append(a,b);li.append(pic,t,r);list.append(li);return{p,li,pic,far,b}});
 function open(v){if(v==dir.open)return;if(!v)return dir.close();const m=driving()?me():null;for(const c of cards){if(!c.pic.src)c.pic.src='art-cards/'+c.p.id+'.webp';c.far.textContent=m?feet(gap(c.p,m))+' away':'';const on=guide.to==c.p;c.li.classList.toggle('on',on);c.b.textContent=on?'Stop guiding':'Guide me'}
  // lets go of the keys that drive
  dispatchEvent(new Event('blur'));dir.showModal();dir.focus({preventScroll:true})}
 dir.tabIndex=-1;dir.addEventListener('close',()=>{if(driving())$('#c').focus({preventScroll:true})});
 addEventListener('keydown',e=>{if(dir.open)e.stopImmediatePropagation()},true);
 $('#dirb').onclick=()=>open(true);
 // ---- the guide: an arrow that lies flat like the ground and turns with the camera, so it points where the piece is in the picture
 const g=$('#guide'),ar=g.querySelector('svg'),nm=g.querySelector('b'),ds=g.querySelector('span'),say=g.querySelector('[role=status]');let T=0,ang=0,last='',due=0;
 const guide={to:null,open,
  start(p){clearTimeout(T);this.to=p;last='';ds.textContent='';due=0;nm.textContent=p.n;say.textContent='Guiding you to '+p.n;g.classList.remove('here');g.classList.add('on')},
  stop(){clearTimeout(T);this.to=null;g.classList.remove('on')},
  // f: which way the camera looks. hit: how far out your car reaches
  tick(dt,at,f,hit){const p=this.to;if(!p)return;const d=gap(p,at)-hit,dx=p.x-at.x,dz=p.z-at.z,w=Math.atan2(-dx*f.z+dz*f.x,dx*f.x+dz*f.z);
   ang+=Math.atan2(Math.sin(w-ang),Math.cos(w-ang))*Math.min(1,dt*9);ar.style.transform='perspective(120px) rotateX(48deg) rotate('+(ang*180/Math.PI).toFixed(1)+'deg)';
   if((due-=dt)<=0){due=.2;const s=feet(d);if(s!=last)ds.textContent=last=s}
   if(d<9){this.to=null;there?.(p);ds.textContent=say.textContent='You’re here';g.classList.add('here');T=setTimeout(()=>g.classList.remove('on'),4000)}}};
 g.querySelector('button').onclick=()=>{guide.stop();$('#c').focus({preventScroll:true})};
 return guide}
