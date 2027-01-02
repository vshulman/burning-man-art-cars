#!/usr/bin/env python3
"""python3 install.py <site> [undo]: "Learn more about Burning Man" on the first loading screen, and two links in the credits.
Changes index.html and app.js. Writes nothing if a text has moved; undo gives the same files back."""
import sys,os
D=sys.argv[1];undo='undo' in sys.argv[2:]
CITY='https://burningman.org/black-rock-city/'
NEW='https://burningman.org/black-rock-city/preparation/first-timers-guide/'
E={'index.html':[
 ('#load h2{font-size:clamp(40px,6vw,68px)}',
  '#lrn{justify-self:start;display:flex;align-items:center;min-height:44px;margin:6px 0 -14px;font-size:16px;color:#fbf1e2d9;text-underline-offset:3px;text-decoration-color:#fbf1e280}#lrn:hover{color:#fff}@keyframes lrl{0%,99%{pointer-events:auto}}@keyframes lrk{0%,45%{pointer-events:auto}46%,99%{pointer-events:none}}body.ready #load{animation:lrl .9s}body.ready #lrn{animation:lrk .9s}'),
 ('</svg>Better with audio</p></div><script>',None)],
'app.js':[("el('p','','Thank you for building them.'));w.prepend(o)}",None),
 ("h=el('h2','','Who made these cars')","h=el('h2','','Learn about mutant vehicles')")]}
LINK=f'<a id="lrn" href="{CITY}" target="_blank" rel="noopener">Learn more about Burning Man</a>'
CR=("const lm=el('p','','Learn more about Burning Man: ');[['Black Rock City','%s'],['First-Timer’s Guide','%s']].forEach(([n,u],i)=>{const k=el('a','',n);k.href=u;k.target='_blank';k.rel='noopener';lm.append(i?', ':'',k)});o.append(lm);"%(CITY,NEW))
def pairs(f):
  for a,b in E[f]:
    if f=='app.js' and b: yield a,b
    elif f=='app.js': yield a,a.replace('w.prepend(o)}',CR+'w.prepend(o)}')
    elif b: yield a,a+b
    else: yield a,a.replace('</p></div>','</p>'+LINK+'</div>')
out={}
for f in E:
  s=open(os.path.join(D,f),encoding='utf-8',newline='').read()
  for a,b in pairs(f):
    if undo:a,b=b,a
    elif 'id="lrn"' in s and f=='index.html' and LINK not in b: sys.exit('already installed')
    if s.count(a)!=1: sys.exit(f'{f}: found {s.count(a)} times, nothing written: {a[:70]}')
    s=s.replace(a,b)
  out[f]=s
for f,s in out.items(): open(os.path.join(D,f),'w',encoding='utf-8',newline='').write(s)
print('undone' if undo else 'installed')
