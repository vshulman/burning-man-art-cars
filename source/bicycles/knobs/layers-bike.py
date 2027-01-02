# layers-bike.py : puts the renders of the bikes' own buttons into strips. python3 layers-bike.py leds
from PIL import Image,ImageFilter,ImageChops
import numpy as np
S=288;O=lambda n:Image.open(f'r/b{n}.png').convert('RGBA');ov=Image.alpha_composite
def sh(m,dx=6,dy=9,bl=7,a=.55):
    al=m.getchannel('A').filter(ImageFilter.GaussianBlur(bl)).point(lambda v:int(v*a));o=Image.new('RGBA',m.size,(20,12,6,0));k=Image.new('L',m.size);k.paste(al,(dx,dy));o.putalpha(k);return o
b=O('leds_0');base=ov(sh(b),b);one,two=O('ledsone_0'),O('ledstwo_0');Y,X=np.mgrid[0:S,0:S];sh_=np.zeros((S,S));C=[]
L=np.asarray(b.convert('RGB')).astype(float).mean(-1)/255
for q in(one,two):
    a=np.asarray(q.getchannel('A'))/255.;cx,cy=(a*X).sum()/a.sum(),(a*Y).sum()/a.sum();C.append((round(cx/S*100,1),round(cy/S*100,1)));d=np.hypot((X-cx)/1.0,(Y-cy+5)/1.25);sh_=np.maximum(sh_,a*(.92*np.exp(-(d/11)**2)+.42*np.exp(-(d/23)**2)));sh_=np.maximum(sh_,a*np.clip((L-.80)*5,0,.8))
# no blend modes on the page: the shade of the glass and the hot core lie over the plain color
al=np.maximum(np.asarray(one.getchannel('A')),np.asarray(two.getchannel('A')))/255.
dark=al*np.clip((.86-L)*1.25,0,.62)*(1-sh_);A=sh_+dark*(1-sh_);w=np.where(A>1e-4,sh_/np.maximum(A,1e-4),0)[...,None]
s=Image.fromarray(np.dstack([w*np.array([255,255,255])+(1-w)*np.array([38,20,10]),A*255]).clip(0,255).astype('uint8'),'RGBA')
o=Image.new('RGBA',(S*4,S))
for i,m in enumerate((base,one,two,s)):o.paste(m,(i*S,0))
o.save('out/knob-leds.webp',quality=86,method=6,alpha_quality=88);print('lamps at',C)
