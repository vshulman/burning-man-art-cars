from PIL import Image,ImageFilter,ImageChops
import os,sys
S=288;O=lambda n:Image.open(f'r/b{n}.png').convert('RGBA')
def sh(m,dx=5,dy=7,bl=5,a=.55):
    al=m.getchannel('A').filter(ImageFilter.GaussianBlur(bl)).point(lambda v:int(v*a));o=Image.new('RGBA',m.size,(20,12,6,0));k=Image.new('L',m.size);k.paste(al,(dx,dy));o.putalpha(k);return o
ov=Image.alpha_composite
def under(m,**k):return ov(sh(m,**k),m)
kn=O('lightsknob_0');ks=sh(kn,6,8,7,.6)
def onto(b,s): # a shadow only where the plate is
    s=s.copy();s.putalpha(ImageChops.multiply(s.getchannel('A'),b.getchannel('A')));return ov(b,s)
C={k:[O(k+'_0'),O(k+'_5')] for k in('fire','pellet','face','laser')}
C['lights']=[onto(O('lightsbase_0'),ks),onto(O('lightsbase_5'),ks),kn]
C['ghost']=[onto(O('ghostbase_0'),ks),kn]
C['lever']=[O('leverbase_0'),under(O('leverball_0'))]
C['whistle']=[O('whistlebase_0'),under(O('whistlearm_0'),bl=3,dx=3,dy=6),under(O('whistlepull_0'))]
C['horn']=[O('hornbase_0'),under(O('hornbulb_0'))]
for k,L in C.items():
    o=Image.new('RGBA',(S*len(L),S))
    for i,m in enumerate(L):o.paste(m,(i*S,0))
    o.save(f'{sys.argv[1]}/knob-{k}.webp',quality=84,method=6,alpha_quality=85)
