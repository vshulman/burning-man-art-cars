# spray paint on the bus: drips and scrawl, our own marks
from PIL import Image,ImageDraw,ImageFilter,ImageFont
import random,math
random.seed(4); N=1024; im=Image.new('RGB',(N,N),(198,182,148)); d=ImageDraw.Draw(im)
def scr(x0,y0,x1,y1,cols,n,w):
    for _ in range(n):
        c=random.choice(cols); x,y=random.uniform(x0,x1),random.uniform(y0,y1); a=random.uniform(0,6.3); p=[(x,y)]
        for k in range(26): a+=random.uniform(-.7,.7); x=min(x1,max(x0,x+math.cos(a)*16)); y=min(y1,max(y0,y+math.sin(a)*16)); p.append((x,y))
        d.line(p,fill=c,width=random.randint(w//2,w),joint='curve')
        for _ in range(3): q=random.choice(p); d.line([q,(q[0],min(y1,q[1]+random.uniform(20,110)))],fill=c,width=4)
# UV v=0 is image bottom
d.rectangle((0,512,512,1024),fill=(206,196,176)); scr(20,540,490,1000,[(168,22,34),(190,40,48),(235,228,220),(120,12,26)],34,26)
d.rectangle((512,690,1024,1024),fill=(48,20,16))
for i in range(60):
    x=random.uniform(512,1024); h=random.uniform(60,250); d.polygon([(x-22,1024),(x+22,1024),(x+random.uniform(-26,26),1024-h)],fill=random.choice([(196,84,24),(214,130,40),(150,40,18),(100,26,16)]))
d.rectangle((0,0,640,500),fill=(196,168,130)); scr(20,30,600,470,[(24,20,20),(40,30,30)],7,30)
im.filter(ImageFilter.GaussianBlur(1.1)).save('/root/work/tex/graf_c.jpg',quality=88)
