# patch.py <site> : the rusty bell and the string of lights among the real controls of knobs.js. Does nothing where knobs.js isn't there.
import sys,os,shutil,base64
S=sys.argv[1].rstrip('/')+'/';H=os.path.dirname(os.path.abspath(__file__));f=S+'knobs.js'
if not os.path.exists(f):print('no knobs.js, plain buttons');sys.exit()
s=open(f,encoding='utf8').read();h=open(S+'index.html',encoding='utf8').read()
if "'bell'" in s:print('already there');sys.exit()
inl='data:image/webp' in s;u=lambda k:"data:image/webp;base64,"+base64.b64encode(open(f'{H}/out/knob-{k}.webp','rb').read()).decode() if inl else f'tex/knob-{k}.webp'
E=[("const KIND=[[/fire/i,'fire'],","const KIND=[[/fire/i,'fire'],[/^bell$/i,'bell'],"),("const FILES={",f"const FILES={{bell:'{u('bell')}',leds:'{u('leds')}',"),("const LAYERS={","const LAYERS={bell:'base arm',leds:'base one two shine',"),
 ("export function knobs(","// the string of lights: two of its layers are stencils, and the colours of the moment shine through them\nexport const own=(b,...a)=>{dress(b,...a);load('leds').then(f=>{for(const e of b.querySelectorAll('.kone,.ktwo'))e.style.webkitMaskImage=e.style.maskImage=`url(${f})`}).catch(()=>{})};window.__dress=own;\nexport function knobs("),
 ("pic.querySelectorAll('b').forEach(e=>e.style.backgroundImage=`url(${f})`)","pic.querySelectorAll('b:not(.kone,.ktwo)').forEach(e=>e.style.backgroundImage=`url(${f})`)"),
 ("L.forEach((n,i)=>{const e=document.createElement('b');e.className='k'+n;","L.forEach((n,i)=>{const e=document.createElement('b');e.className='k'+n;if(n=='one'||n=='two'){pic.append(e);return}")]
C='<style id="bikeknobs">@media(pointer:coarse) and (min-height:481px) and (max-height:800px){#hud .acts:has(.leds:not([hidden])){margin-right:20px}}.knob[data-knob=bell]::after,.knob[data-knob=leds]::after{display:none}.knob[data-knob=bell] .karm{transform-origin:27% 66%}.knob[data-knob=bell].down .karm{transform:rotate(17deg)}.knob[data-knob=bell].down .kbase{animation:bellring .3s linear}@keyframes bellring{0%,100%{transform:none}15%{transform:translate(1.2%,-.6%) rotate(1.2deg)}35%{transform:translate(-1%,.5%) rotate(-1deg)}55%{transform:translate(.7%,0) rotate(.7deg)}75%{transform:translate(-.4%,0) rotate(-.4deg)}}.knob[data-knob=leds] .kone,.knob[data-knob=leds] .ktwo{background:var(--l1,#ff3a5c);opacity:.86;-webkit-mask:0 0/400% 100% no-repeat;mask:0 0/400% 100% no-repeat;-webkit-mask-position:33.333% 0;mask-position:33.333% 0;transition:none}.knob[data-knob=leds] .ktwo{background:var(--l2,#3f9bff);-webkit-mask-position:66.667% 0;mask-position:66.667% 0}.knob[data-knob=leds] i{z-index:0;filter:none}.knob[data-knob=leds] .kbase{filter:brightness(var(--day,1));transition:filter .3s}.knob[data-knob=leds] i::before{content:"";position:absolute;inset:-22%;background:radial-gradient(circle at 32.2% 58.4%,color-mix(in srgb,var(--l1,#ff3a5c) 62%,#0000) 4%,#0000 23%),radial-gradient(circle at 69.5% 61%,color-mix(in srgb,var(--l2,#3f9bff) 62%,#0000) 4%,#0000 23%);z-index:-1;opacity:.95;transition:opacity .25s}.knob[data-knob=leds].down i::before{opacity:0;transition:none}.knob[data-knob=leds].down .kshine{opacity:.15}@media(prefers-reduced-motion:reduce){.knob[data-knob=bell].down .kbase{animation:none}}</style>'
bad=[(s.count(a),a[:70]) for a,b in E if s.count(a)!=1]
if bad or h.count('</head>')!=1:print('NOTHING WRITTEN',bad,h.count('</head>'));sys.exit(1)
for a,b in E:s=s.replace(a,b)
open(f,'w',encoding='utf8').write(s);open(S+'index.html','w',encoding='utf8').write(h.replace('</head>',C+'</head>'))
if not inl:
    for k in('bell','leds'):shutil.copy(f'{H}/out/knob-{k}.webp',S+'tex/')
print('bell and string of lights in, pictures',('inside knobs.js' if inl else 'as files'))
