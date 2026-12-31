# Keeps the Mac stutter fix (install.py) off on phones and tablets, where it is untested: they draw as in version 8.
# python3 computers-only.py <site> [undo], after install.py. Undo this one before install.py's undo.
import sys,os
T="matchMedia('(pointer:coarse)').matches||/iPhone|iPad|iPod|Android/.test(navigator.userAgent)||navigator.maxTouchPoints>1&&/Mac/.test(navigator.platform)||new URLSearchParams(location.search).has('phone')"
E=[('glow.js',"export const same=!/[?&]same=0\\b/.test(location.search);"),('load.js',"export const gate={on:!/[?&](gate|same)=0\\b/.test(location.search),"),('sky.js',"const keepA2C=!/[?&]same=0\\b/.test(location.search);")]
undo='undo' in sys.argv;S={}
for f,a in E:
    e=a[-1];b=a[:-1]+'&&!('+T+')'+e;x,y=(b,a) if undo else (a,b)
    p=os.path.join(sys.argv[1],f);s=open(p,encoding='utf8',newline='').read()
    if s.count(x)!=1:sys.exit('nothing written: '+f)
    S[p]=s.replace(x,y)
for p,s in S.items():open(p,'w',encoding='utf8',newline='').write(s)
print('undone' if undo else 'done')
