import sys
D=sys.argv[1]+'/'
def ed(f,L):
    s=open(D+f).read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:120]); s=s.replace(a,b)
    open(D+f,'w').write(s)
SUNR='<svg viewBox="0 0 28 22" aria-hidden="true"><path d="M2 18h24M7.500 18a6.500 6.500 0 0 1 13 0M14 9V2.500M11 5l3-3 3 3M4.500 11.500l2 1.300M23.500 11.500l-2 1.300"/></svg>'
SUNS='<svg viewBox="0 0 28 22" aria-hidden="true"><path d="M2 18h24M7.500 18a6.500 6.500 0 0 1 13 0M14 2v6.500M11 6l3 3 3-3M4.500 11.500l2 1.300M23.500 11.500l-2 1.300"/></svg>'
MOON='<svg viewBox="0 0 28 22" aria-hidden="true"><path d="M20.500 13.800A8 8 0 1 1 13 3a6.500 6.500 0 0 0 7.500 10.800z"/></svg>'
ed('index.html',[
('<button data-t="sunrise" id="t1">Sunrise</button><button data-t="sunset" id="t2">Sunset</button><button data-t="night" id="t3">Night</button>',
 f'<button id="hdx" aria-label="HDR" title="HDR" aria-pressed="false" hidden>HDR</button><button data-t="sunrise" id="t1" aria-label="Sunrise" title="Sunrise">{SUNR}</button><button data-t="sunset" id="t2" aria-label="Sunset" title="Sunset">{SUNS}</button><button data-t="night" id="t3" aria-label="Night" title="Night">{MOON}</button>'),
('</b></div><span id="lim">Playa speed limit: 5 mph</span></div>','</b></div><div id="sign" aria-hidden="true"><small>Speed<br>limit</small><b>5</b><small>mph</small></div></div>'),
('<div><div id="spd">','<div id="gau"><div id="spd">'),
('#lim{display:block;color:var(--dim)}#lim.over{color:#ffb27a}','''#gau{position:relative}#sign{position:absolute;left:0;bottom:calc(100% + 14px);width:58px;padding:6px 3px 7px;border-radius:5px;background:#f4efe6;color:#1c1613;box-shadow:inset 0 0 0 2px #f4efe6,inset 0 0 0 3.500px #1c1613,0 2px 14px #1006;text-align:center;text-shadow:none;opacity:0;transform:translateY(6px);transition:opacity .5s,transform .5s}#sign.on{opacity:.86;transform:none}#sign small{display:block;font:700 12px/1.02 'Barlow Condensed',sans-serif;text-transform:uppercase}#sign b{display:block;font-size:32px;line-height:.95}'''),
('#sun{display:grid;gap:2px;width:min(340px,54vw)}#sun div{display:flex}#sun button{flex:1;height:44px;font-weight:600;opacity:.78}#sun button[aria-pressed=true]{opacity:1;color:#fff;box-shadow:inset 0 -3px var(--hot)}',
 '''#sun{display:grid;gap:0;width:190px}#sun div{display:flex;justify-content:flex-end;align-items:center}#sun button{width:44px;height:38px;display:grid;place-items:center;opacity:.72}#sun button:hover{opacity:1}#sun svg{width:28px;height:22px;fill:none;stroke:currentColor;stroke-width:1.900;stroke-linecap:round;stroke-linejoin:round;filter:drop-shadow(0 0 6px #1008)}#sun button[aria-pressed=true]{opacity:1;color:#ffb27a}#sun #hdx{font:700 13px/1 'Barlow Condensed',sans-serif;letter-spacing:.04em;margin-right:auto;opacity:.6}#sun #hdx::before{content:'';position:absolute;width:32px;height:20px;border-radius:4px;box-shadow:inset 0 0 0 1.500px currentColor}#sun #hdx[aria-pressed=true]{opacity:.95}'''),
('#rail i{position:absolute','''#rx{display:grid}#rx svg,#rail #rx svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2.200;stroke-linecap:round;stroke-linejoin:round;transform:rotate(180deg)}#rail #rx{font:700 15px/1 'Barlow Condensed',sans-serif;gap:3px}
@keyframes rin{from{opacity:0}}.slim:not(.pick){--dk:62px}.slim:not(.pick) #rail{animation:rin .45s;right:auto;left:calc(18px + var(--sl));bottom:calc(10px + var(--sb));padding:4px;display:flex;gap:2px;border-radius:10px;background:#140b0773}.slim:not(.pick) #rail button{width:56px;height:46px;padding:2px}.slim:not(.pick) #rail button:not(.near):not(#lnb):not(#rx){display:none}.slim:not(.pick) #rail small{display:none}.slim:not(.pick) #rail i{margin-top:-13px}.slim:not(.pick) #rail .pic{width:52px}.slim:not(.pick) #rail #rx{display:flex;align-items:center;justify-content:center;gap:5px;width:auto;padding:0 12px;white-space:nowrap;font-size:16px}.slim:not(.pick) #rail #rx svg{transform:none}body:not(.slim) #rx span,.pick #rx span{display:none}
#rail i{position:absolute'''),
('repeat(16,minmax(0,92px))','repeat(17,minmax(0,92px))'),
('#rail button:nth-last-child(-n+2)::before{left:auto','body:not(.slim) #rail button:nth-last-child(-n+3)::before{left:auto'),
('#lnb svg{width:26px;height:20px;fill:currentColor}','#lnb svg{width:44px;height:18px;fill:currentColor}'),
('#tools button{height:44px;padding:0 6px;font-weight:600;opacity:.75}','#tools button{height:30px;padding:0 6px;font-size:14px;font-weight:600;opacity:.75}#tools button:hover{opacity:1}'),
('width:9px;height:9px;border-radius:50%;margin-left:9px','width:7px;height:7px;border-radius:50%;margin-left:7px'),
('#tools{top:calc(116px + var(--st));right:calc(22px','#tools{top:calc(94px + var(--st));right:calc(22px'),
('#perf{top:calc(116px + var(--st));right:calc(176px + var(--sr))','#perf{font-size:14px;top:calc(94px + var(--st));right:calc(150px + var(--sr))'),
('width:100%;min-height:40px;align-items:center','width:100%;min-height:36px;align-items:center'),
('#pr b,#pa b{font:700 19px/1','#pr b,#pa b{font:700 17px/1'),
('#sun{width:min(300px,64vw)}#info{',"#sun{width:176px}#tools button{height:38px;font-size:15px}#info{"),
('#rail #lnb{font-size:14px;gap:3px}','#rail #lnb{gap:3px}#lnb svg{width:38px}body:not(.slim) #rx,.pick #rx{display:none}.slim:not(.pick) #rail{left:calc(8px + var(--sl))}'),
('#mph{font-size:54px}#lim{font-size:14px}','#mph{font-size:54px}'),
(".lineup .i,.lineup .b","@keyframes kf{to{opacity:0;visibility:hidden}}.driving #keys{animation:kf .8s 14s forwards}\n.lineup .i,.lineup .b"),
])
ed('app.js',[
# lineup icon, expand button
("""lnb.innerHTML='<svg viewBox="0 0 26 20" aria-hidden="true"><path d="M0 12h7v5H0zM9.500 12h7v5h-7zM19 12h7v5h-7zM1.500 8h4v3h-4zM11 8h4v3h-4zM20.500 8h4v3h-4z"/></svg><span>Lineup</span>';""",
 """lnb.innerHTML='<svg viewBox="0 0 48 18" aria-hidden="true">'+[0,17,34].map(x=>`<path transform="translate(${x} 0)" fill-rule="evenodd" d="M1 7.500 3.300 2.600Q3.800 1.500 5 1.500h4Q10.200 1.500 10.700 2.600L13 7.500q1 .6 1 1.800V13H0V9.300Q0 8.100 1 7.500zM3.400 7h7.200L9.200 3.600H4.800zM1.200 14h2.600v2.500H1.200zM10.200 14h2.600v2.500h-2.600z"/>`).join('')+'</svg>';lnb.dataset.n='Lineup';lnb.setAttribute('aria-label','Lineup');"""),
("const pick=v=>{","""// after a few quiet seconds the dock shrinks into the corner: the lineup button, three cars and a button that opens it again
const rx=el('button');rx.id='rx';rx.innerHTML='<svg viewBox="0 0 18 18" aria-hidden="true"><path d="M6.500 3.500 12 9l-5.500 5.500"/></svg>';rx.prepend(el('span','','All '+CARS.length));rail.append(rx);let railT=0;
const slim=v=>{document.body.classList.toggle('slim',v);rx.setAttribute('aria-expanded',!v);rx.setAttribute('aria-label',v?'Show all '+CARS.length+' cars':'Shrink the car list');railT=performance.now()};slim(false);rx.onclick=()=>slim(!document.body.classList.contains('slim'));
for(const x of['pointermove','pointerdown','focusin','scroll'])rail.addEventListener(x,()=>railT=performance.now());let railN=0;
setInterval(()=>{const B=document.body.classList;if(!B.contains('ready')||B.contains('slim')||B.contains('pick')||document.hidden)return;if(!railN)railN=railT=performance.now();const t=performance.now();if(rail.matches(':has(:focus-visible)')||matchMedia('(hover:hover)').matches&&rail.matches(':hover')){railT=t;return}if(t-railT>6000&&(Object.keys(rigs).length>2||t-railN>20000))slim(true)},500);
const near=()=>{const a=Math.max(0,Math.min(CARS.length-3,state.sel-1));dock.forEach((d,k)=>d.near=k>=a&&k<a+3);dock.forEach(d=>d.b.classList.toggle('near',d.near))};
const pick=v=>{"""),
# class names on the dock buttons must keep 'near'
("dock.push({b,p(x){b.className=x>=99?'ld in':'ld';","const cl=x=>b.className=x+(dock[i].near?' near':'');dock.push({b,p(x){cl(x>=99?'ld in':'ld');"),
("ready(){b.className='';b.setAttribute","ready(){cl('');b.setAttribute"),
("idle(){b.className='ld';","idle(){cl('ld');"),("fail(){b.className='no';","fail(){cl('no');"),
("sync();syncTools();\n","sync();syncTools();near();\n"),
("canvas.addEventListener('pointerdown',()=>pick(false));","canvas.addEventListener('pointerdown',()=>{pick(false);if(railN&&performance.now()-railT>400&&Object.keys(rigs).length>2)slim(true)});"),
# speed sign
(",lim=$('#lim');",",sign=$('#sign');"),
("mph.textContent=m;lim.classList.toggle('over',m>6)}","mph.textContent=m;if(m>10)sign.classList.add('on');else if(m<9)sign.classList.remove('on')}"),
# HDR: on is Max, off is off, in both places
("const v=+(kept('artcars-hdr')??2);if(!v)return;","const v=kept('artcars-hdr')=='0'?0:2;if(!v)return;"),
("b.hidden=true;v=0}hlv=v;b.lastChild.textContent=['Off','On','Max'][v];","b.hidden=$('#hdx').hidden=true;v=0}hlv=v;b.lastChild.textContent=v?'On':'Off';$('#hdx').setAttribute('aria-pressed',!!v);"),
("$('#hdrb').hidden=!canHDR();","$('#hdrb').hidden=$('#hdx').hidden=!canHDR();"),
("$('#hdrb').hidden=!h;","$('#hdrb').hidden=$('#hdx').hidden=!h;"),
("$('#hdrb').onclick=()=>{const v=(hlv+1)%3;keep('artcars-hdr',v);setHdr(v)};","$('#hdrb').onclick=$('#hdx').onclick=()=>{const v=hlv?0:2;keep('artcars-hdr',v);setHdr(v)};"),
# sound and music: wanted from the start, begun by the first click, tap or key (browsers allow it no earlier)
("snd.start();$('#snd').setAttribute('aria-pressed',true);cc.h","sound();cc.h"),
("const syncTools=()=>{const c=CARS[state.sel],b=$('#mus');b.hidden=!c.song;b.setAttribute('aria-pressed',snd.on&&state.mus[state.sel]!==false);",
 """let want=kept('artcars-sound')!='0',song=kept('artcars-music')!='0';const mute=()=>CARS.forEach((c,i)=>state.mus[i]=song);mute();
const sound=()=>{if(want&&(!snd.c||!snd.on||snd.c.state!='running'))snd.start();$('#snd').setAttribute('aria-pressed',want)};
const wake=e=>{if(e.target.closest?.('#snd,#mus')||!want)return;if(e.type=='keydown'&&['Tab','Escape','ShiftLeft','ShiftRight'].includes(e.code))return;sound();if(snd.c?.state=='running')unwake()},WK=['pointerup','touchend','click','keydown'],unwake=()=>WK.forEach(x=>removeEventListener(x,wake,true));WK.forEach(x=>addEventListener(x,wake,true));
const syncTools=()=>{$('#mus').setAttribute('aria-pressed',want&&song);"""),
("function toggleMusic(){const i=state.sel;if(!CARS[i].song)return;if(!snd.on){snd.start();state.mus[i]=true;$('#snd').setAttribute('aria-pressed',true)}else state.mus[i]=state.mus[i]===false;syncTools()}",
 "function toggleMusic(){if(!want){want=song=true;keep('artcars-sound')}else song=!song;keep('artcars-music',song?null:0);mute();sound();syncTools()}"),
("$('#snd').onclick=e=>{if(!snd.c)snd.start();else snd.set(!snd.on);e.currentTarget.setAttribute('aria-pressed',snd.on);syncTools()};",
 "$('#snd').onclick=()=>{want=!want;keep('artcars-sound',want?null:0);if(!want)snd.set(false);sound();syncTools()};$('#snd').setAttribute('aria-pressed',want);"),
("inp.fire=true;if(!snd.c)snd.start()});","inp.fire=true;sound()});"),
# a click or tap leaves no button holding the keyboard
("document.querySelectorAll('.las').forEach(b=>b.onclick=toggleLas);","""const letGo=()=>setTimeout(()=>{const a=document.activeElement;if(a&&a!=document.body&&a.matches('button,summary,input,a'))a.blur()},0);addEventListener('pointerup',letGo,true);addEventListener('click',e=>e.detail&&letGo(),true);$('#cred').addEventListener('close',letGo);
document.querySelectorAll('.las').forEach(b=>b.onclick=toggleLas);"""),
])
