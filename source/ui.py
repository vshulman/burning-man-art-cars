import sys,os
D=os.path.expanduser(sys.argv[1]).rstrip('/')+'/'
def ed(f,L):
    s=open(D+f).read()
    for a,b in L: assert s.count(a)==1,(f,s.count(a),a[:110]); s=s.replace(a,b)
    open(D+f,'w').write(s)
def cut(s,a,b):
    i=s.index(a); j=s.index(b,i); return s[:i],s[j:]
s=open(D+'index.html').read()
h,t=cut(s,'#rail{left:0','#hud{inset'); s=h+'''.lineup{--dk:98px}
#rail{left:0;right:0;bottom:0;padding:6px calc(14px + var(--sr)) calc(8px + var(--sb)) calc(14px + var(--sl));display:grid;grid-template-columns:repeat(16,minmax(0,92px));justify-content:center;gap:4px;background:linear-gradient(0deg,#140b07d9 40%,#140b0700)}
#rail button{position:relative;height:calc(var(--dk) - 14px);padding:4px 2px;border-radius:8px;display:grid;align-content:center;justify-items:center}#rail button:hover{background:#fbf1e21f}#rail button[aria-pressed=true]{background:#fbf1e22b;box-shadow:inset 0 -3px var(--hot)}#rail .pic{display:block;width:min(100%,72px);aspect-ratio:4/3;background:url(icons.webp) 0 0/1500% 100%;transition:opacity .4s,filter .4s}
#rail small{display:none;font:700 15px/1 'Barlow Condensed',sans-serif}.lineup #rail small{display:block}#rail #lnb{align-content:center;gap:5px;font:700 16px/1 'Barlow Condensed',sans-serif}#lnb svg{width:26px;height:20px;fill:currentColor}
#rail i{position:absolute;left:50%;top:50%;width:26px;height:26px;margin:-13px;border-radius:50%;background:conic-gradient(var(--hot) calc(var(--p,0)*1%),#fbf1e259 0);-webkit-mask:radial-gradient(circle,#0000 8.5px,#000 9.5px);mask:radial-gradient(circle,#0000 8.5px,#000 9.5px)}.lineup #rail i{margin-top:-20px}#rail .ld .pic,#rail .no .pic{opacity:.6;filter:grayscale(1) brightness(.8)}#rail .in i{animation:sp 1s linear infinite;background:conic-gradient(var(--hot) 72%,#fbf1e259 0)}#rail button:not(.ld) i{display:none}@keyframes sp{to{transform:rotate(1turn)}}#rail .no::after{content:'!';position:absolute;top:50%;left:50%;transform:translate(-50%,-55%);font:700 30px/1 'Barlow Condensed',sans-serif;color:#ffb27a}#rail .want{box-shadow:inset 0 0 0 2px var(--hot)}
@media(hover:hover){#rail button[data-n]:hover::before,#rail button[data-n]:focus-visible::before{content:attr(data-n);position:absolute;bottom:calc(100% + 4px);left:50%;transform:translateX(-50%);white-space:nowrap;background:var(--deep);padding:7px 11px;border-radius:6px;font-weight:600;font-size:15px;text-shadow:none;z-index:2}#rail button:nth-child(-n+3)::before{left:0!important;transform:none!important}#rail button:nth-last-child(-n+2)::before{left:auto!important;right:0;transform:none!important}}
#cred{width:min(720px,calc(100vw - 24px));max-height:min(84vh,900px);padding:0;border:0;border-radius:10px;background:var(--deep);color:var(--ink);overflow:auto}#cred::backdrop{background:#0a0604b8}#cred>div:first-child{padding:26px 28px 4px}#cred h2{font-size:38px}#cred p{max-width:62ch;margin:10px 0 16px;color:var(--dim)}#cred ul{list-style:none;margin:0 0 20px;padding:0}#cred li{display:grid;grid-template-columns:62px 1fr;padding:11px 0;border-top:1px solid #fbf1e226}#cred li b{font-size:22px;color:#ffb27a;line-height:1.15}#cred li strong{font:700 22px/1.15 'Barlow Condensed',sans-serif}#cred li span{display:block;color:var(--dim)}#cred h3{font:700 24px/1 'Barlow Condensed',sans-serif;margin:0}#cx{background:var(--hot);color:#1d0b03;box-shadow:none;text-shadow:none}#cx:hover{background:#ff8248}#crf{position:sticky;bottom:0;padding:12px 28px 16px;background:var(--deep);border-top:1px solid #fbf1e226}
'''+t
for a,b in[(":root{color-scheme:dark;",":root{--dk:84px;color-scheme:dark;"),
 ("#info{left:calc(28px + var(--sl));bottom:calc(118px + var(--sb))","#info{left:calc(28px + var(--sl));bottom:calc(var(--dk) + 30px + var(--sb))"),
 ("#hud{inset:auto calc(28px + var(--sr)) calc(24px + var(--sb))","#hud{inset:auto calc(28px + var(--sr)) calc(var(--dk) + 18px + var(--sb))"),
 ("#row article{position:absolute;left:0;bottom:calc(92px + var(--sb))","#row dl{display:none;justify-content:center;margin:0 0 14px}@media(min-height:800px){#row dl{display:flex}}#row article{position:absolute;left:0;bottom:calc(var(--dk) + 14px + var(--sb))"),
 (".driving .d{",".driving #crb{display:none}.driving .d{"),
 ("bottom:calc(112px + var(--sb))}#nm{font-size:42px}","bottom:calc(var(--dk) + 18px + var(--sb))}#nm{font-size:42px}"),
 ("#rail{padding-left:calc(16px + var(--sl));gap:18px}#rail button{padding-right:0}",""),
 ("#row article{bottom:calc(78px + var(--sb))}",""),("#info{bottom:calc(100px + var(--sb))}","#info{bottom:calc(var(--dk) + 12px + var(--sb))}"),
 ("@media(max-width:1640px){#keys",'''@media(max-width:1100px){:root{--dk:70px}#rail{gap:2px;padding-left:calc(8px + var(--sl));padding-right:calc(8px + var(--sr))}.lineup{--dk:80px}}
@media(max-width:700px){:root{--dk:104px}.lineup{--dk:128px}#rail{grid-template-columns:repeat(8,minmax(0,1fr));gap:2px 0;padding-left:calc(4px + var(--sl));padding-right:calc(4px + var(--sr))}#rail button{height:calc(var(--dk)/2 - 8px);padding:2px 1px}#rail .pic{width:min(100%,50px)}#rail #lnb{font-size:14px;gap:3px}#rail small{font-size:14px}.lineup #rail i{margin-top:-21px}}
@media(max-width:820px),(max-height:560px),(pointer:coarse){.driving:not(.pick) #rail{opacity:0;visibility:hidden}.driving.pick #hud{opacity:0;visibility:hidden}.driving #hud{bottom:calc(24px + var(--sb))}#swn::after{content:'';flex:none;display:inline-block;width:8px;height:8px;margin:0 4px 3px 9px;border:solid;border-width:0 2px 2px 0;transform:rotate(45deg)}#sw #swn{pointer-events:auto}}
@media(max-width:1640px){#keys'''),
 ('<body class="lineup">','<body>'),
 ('<button id="back" class="b">All cars</button>',''),('<button id="dst" aria-pressed="true">Dust</button>',''),('aria-controls="perf">Performance</button>','aria-controls="perf">Settings</button><button id="crb">Credits</button>'),
 ('aria-label="Performance"','aria-label="Settings"'),
 ('<span id="swn" aria-live="polite"></span>','<button id="swn" aria-live="polite" aria-expanded="false" aria-controls="rail"></button>'),
 ("#swn{font:700 21px/1.1 'Barlow Condensed',sans-serif}","#sw #swn{font:700 21px/1.1 'Barlow Condensed',sans-serif;width:auto;text-align:left;pointer-events:none;padding:0 4px}"),
 ('#swn{max-width:40vw;font-size:18px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}','#sw #swn{max-width:44vw;font-size:18px}'),
 ('<nav id="rail" class="ui s" aria-label="Art cars by year"></nav>','<nav id="rail" class="ui" aria-label="Choose an art car"></nav><dialog id="cred" aria-labelledby="crh"></dialog>')]:
    assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
s=s.replace("body:not(.driving) #tools{left","body:not(.driving) #tools{left") 
open(D+'index.html','w').write(s)
ed('app.js',[
("const rail=$('#rail');CARS.forEach((c,i)=>{const b=el('button');b.id='car'+i;b.append(el('b','',c.y),el('span','',c.n));b.onclick=()=>go(i);rail.append(b)});",
"""// the dock: the lineup, then one small picture per car. A ring fills while a car loads, and the picture gets its colour when the car can be driven
const rail=$('#rail'),lnb=el('button'),dock=[];lnb.id='lnb';lnb.innerHTML='<svg viewBox="0 0 26 20" aria-hidden="true"><path d="M0 12h7v5H0zM9.500 12h7v5h-7zM19 12h7v5h-7zM1.500 8h4v3h-4zM11 8h4v3h-4zM20.500 8h4v3h-4z"/></svg><span>Lineup</span>';lnb.onclick=()=>setMode(state.mode=='row'?'show':'row');rail.append(lnb);
CARS.forEach((c,i)=>{const b=el('button','ld'),p=el('span','pic'),n=c.y+' '+c.n;b.id='car'+i;b.dataset.n=n;b.setAttribute('aria-label',n+', not loaded yet');p.style.backgroundPosition=i*100/(CARS.length-1)+'% 0';b.append(p,el('small','',c.y),el('i'));b.onclick=()=>{pick(false);go(i)};rail.append(b);dock.push({b,p(x){b.className=x>=99?'ld in':'ld';b.style.setProperty('--p',Math.max(4,x));if(!b.dataset.l){b.dataset.l=1;b.setAttribute('aria-label',n+', loading')}},ready(){b.className='';b.setAttribute('aria-label',n)},fail(){b.className='no';delete b.dataset.l;b.setAttribute('aria-label',n+', could not load. Try again')}})});
const pick=v=>{document.body.classList.toggle('pick',v);$('#swn').setAttribute('aria-expanded',v)};$('#swn').onclick=()=>pick(!document.body.classList.contains('pick'));canvas.addEventListener('pointerdown',()=>pick(false));"""),
("a.append(el('b','',c.y),el('h2','',c.n),el('p','',c.b),r);","const fx=el('dl');fx.append(...facts(c));a.append(el('b','',c.y),el('h2','',c.n),el('p','',c.b),fx,r);"),
("const row=$('#row'),caps=[]","const facts=c=>c.f.map(([a,b])=>{const d=el('div');d.append(el('dt','',a),el('dd','',b));return d});\nconst row=$('#row'),caps=[]"),
("p:x=>go.textContent='Loading '+x+'%',ready(){","p(x){go.textContent='Loading '+x+'%';dock[i].p(x)},ready(){dock[i].ready();"),
("fail(){go.disabled=false;","fail(){dock[i].fail();go.disabled=false;"),
("const c=CARS[i],rb=$('#car'+i);if(rb)rail.scrollTo({left:rb.offsetLeft-rail.clientWidth/2+rb.offsetWidth/2,behavior:'smooth'});","const c=CARS[i];"),
("$('#fx').replaceChildren(...c.f.flatMap(([a,b])=>{const d=el('div');d.append(el('dt','',a),el('dd','',b));return d}));","$('#fx').replaceChildren(...facts(c));"),
("[...rail.children].forEach((b,k)=>b.setAttribute('aria-pressed',k==i));","dock.forEach((d,k)=>d.b.setAttribute('aria-pressed',k==i));"),
("swName=t=>{","swName=t=>{dock.forEach((d,k)=>d.b.classList.toggle('want',k==pend&&k!=state.sel));"),
("blend(1.1);swName();syncTools()}","blend(1.1);if(!calm){S.vy=-1.3;S.pv=.22}swName();syncTools()}"),
("document.body.classList.toggle('lineup',m=='row');","document.body.classList.toggle('lineup',m=='row');lnb.setAttribute('aria-pressed',m=='row');pick(false);"),
("caps[first].ready();sync();","caps[first].ready();sync();setMode('show');bl=1;"),
(",['dst','Dust',[['Off',0],['On',1]]],['dsty','Dust style',[['Cloud',1],['Skim',2],['Grit',3],['Both',4]]]",""),
("dst:1,dsty:3,fps:1,","fps:0,"),
("drift.off=dustP.off=!qv('dst');kd.q=qv('dst');if(kd.st!=qv('dsty'))kd.set(qv('dsty'));$('#dst').setAttribute('aria-pressed',!!qv('dst'));","if(kd.st!=4)kd.set(4);"),
("$('#dst').onclick=()=>$('#pr [data-q=dst]').click();",""),
("$('#hdrb').hidden=!canHDR();","$('#hdrb').hidden=!canHDR();matchMedia('(dynamic-range: high)').addEventListener?.('change',()=>{const h=canHDR();$('#hdrb').hidden=!h;if(!h&&hlv)setHdr(0)});"),
("$('#back').onclick=()=>setMode('row');","""
{const d=$('#cred'),w=el('div'),h=el('h2','','Who made these cars'),u=el('ul');h.id='crh';for(const c of CARS){const l=el('li'),t=el('div'),a=el('a','',c.src[0]);a.href=c.src[1];a.target='_blank';a.rel='noopener';t.append(el('strong','',c.n),el('span','',c.by),a);l.append(el('b','',c.y),t);u.append(l)}
 const x=el('button','alt','Close');x.id='cx';x.onclick=()=>d.close();w.append(h,el('p','','Every car here is the work of real people, who built it, hauled it to the desert and kept it running. These 3D versions are a fan’s tribute, modeled from photos and descriptions, so details may differ from the real cars.'),u,el('h3','','Also'),el('p','','The panel shapes of BAAAHS come from the crew’s own open model, used under the MIT License. The music is made in your browser and is not from any artist. The cars were modeled in Blender and drawn with three.js. This page is not affiliated with Burning Man Project or the car crews.'));const cf=el('div');cf.id='crf';cf.append(x);d.append(w,cf);d.onclick=e=>{if(e.target==d)d.close()};$('#crb').onclick=()=>{d.showModal();d.scrollTop=0}}
"""),
("addEventListener('keydown',e=>{if(e.target.matches('input,button')&&e.code=='Space')return;","addEventListener('keydown',e=>{if($('#cred').open||e.target.matches('input,button')&&e.code=='Space')return;"),
])
