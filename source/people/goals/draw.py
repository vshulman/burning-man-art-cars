import json,math
from PIL import Image,ImageDraw,ImageFont
A=[json.load(open(f)) for f in('p8.json','p9.json')];S=2;W=640;R=24;Z=W*S/2/R
fn=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',22*S);f2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14*S)
def pt(p):return(W*S/2+p[0]*Z,W*S/2+p[1]*Z)
C=['#ff5d73','#ffb03a','#4bd39a','#48b4ff','#b58cff','#ff8adf','#c9e265','#6fe0e0']
n=375;ti=['Before','After']
for k in range(0,n,2):
    im=Image.new('RGB',(W*S*2+8*S,W*S+46*S),'#17140f');
    for q,d in enumerate(A):
        t=Image.new('RGB',(W*S,W*S),'#3a3227');g=ImageDraw.Draw(t)
        for s in d['spots']:
            x,y=pt(s);r=s[2]*Z;g.ellipse([x-r,y-r,x+r,y+r],fill='#544a3b')
        bx,hl,hw=d['box'];c,s=math.cos(d['h']),math.sin(d['h']);g.polygon([pt(((bx+u)*c+v*s,-(bx+u)*s+v*c)) for u,v in((-hl,-hw),(hl,-hw),(hl,hw),(-hl,hw))],fill='#8d2f52')
        F=d['F']
        for i in range(len(F[0])):
            pr=None
            for j in range(max(0,k-150),k+1):
                a=F[j][i]
                if a and pr and math.hypot(a[0]-pr[0],a[1]-pr[1])<1:g.line([pt(pr),pt(a)],fill=C[i%8],width=2*S)
                pr=a or None
            a=F[k][i]
            if a:x,y=pt(a);r=5*S;g.ellipse([x-r,y-r,x+r,y+r],fill=C[i%8],outline='white',width=S)
        im.paste(t,(q*(W*S+8*S),46*S));ImageDraw.Draw(im).text((q*(W*S+8*S)+12*S,10*S),ti[q],font=fn,fill='white')
    ImageDraw.Draw(im).text((130*S,17*S),'people on foot around parked Robot Heart, from above, 4x speed',font=f2,fill='#cfc6b8')
    im.resize((W*2+8,W+46),Image.LANCZOS).save(f'/tmp/pa/{k//2:04d}.png')
