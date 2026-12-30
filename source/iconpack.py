from PIL import Image
import os,json,re
S=os.path.expanduser('~/site/cars.js'); ids=re.findall(r"\{id:'([\w-]+)'",open(S).read()); W,H=144,108
o=Image.new('RGBA',(W*len(ids),H)); t=Image.new('RGB',(5*300,3*225),(40,26,18))
for i,n in enumerate(ids):
    im=Image.open(f'out/icons/{n}.png').convert('RGBA'); a=im.resize((W,H),Image.LANCZOS); o.paste(a,(i*W,0)); q=im.resize((300,225),Image.LANCZOS); t.paste(q,(i%5*300,i//5*225),q)
o.save('out/icons.webp',quality=88,method=6,exact=False); t.save('out/icons.jpg'); print(len(ids),os.path.getsize('out/icons.webp'))
