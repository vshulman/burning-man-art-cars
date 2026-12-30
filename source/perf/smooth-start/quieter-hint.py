# Quieter "Better with audio". Only for a page that already has the first version: python3 quieter-hint.py <site folder>/ . index.html only
import sys,os
p=os.path.join(sys.argv[1],'index.html');s=open(p,encoding='utf-8').read()
R=[("#hear{position:fixed;left:0;right:0;top:40%;","#hear{position:fixed;left:0;right:0;top:26px;"),
("gap:11px;padding:13px 24px 14px;border-radius:99px;background:#140b07a6;font:700 27px/1.1 'Barlow Condensed',sans-serif;text-shadow:none;","gap:7px;padding:7px 14px 8px;border-radius:99px;background:#140b0752;font:600 17px/1.1 'Barlow Condensed',sans-serif;letter-spacing:.02em;text-shadow:0 1px 6px #140b0799;"),
("#hear.on{opacity:1}","#hear.on{opacity:.82}"),
("#hear svg{width:30px;height:30px;color:#ffb27a}","#hear svg{width:18px;height:18px}"),
("scale:calc(1 + var(--b,0)*.07);box-shadow:0 0 calc(10px + var(--b,0)*34px) #ff6b2c80}","scale:calc(1 + var(--b,0)*.035)}"),
("@media(max-height:560px){#hear{top:30%;font-size:23px}}","@media(max-width:600px) and (min-height:561px){#hear{top:60%}}")]
for a,b in R:
    if s.count(a)!=1:sys.exit('found %d times, nothing written: %s'%(s.count(a),a[:60]))
    s=s.replace(a,b)
open(p,'w',encoding='utf-8').write(s);print('done')
