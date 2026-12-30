# textures of the second eight: art_d2 (pennies, short-plank siding; same packing as art_d), art_cut (laser-cut faces and the light they throw), art_sg (road signs and scrap)
import numpy as np,math,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.ndimage import gaussian_filter as gf
pi=math.pi;random.seed(4);rg=np.random.default_rng(4)
def nrm(h,k):gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;return np.clip(.5-gx/2,0,1),np.clip(.5+gy/2,0,1)
def layer(al,h,k):n=nrm(h,k);return (np.stack([al,n[0],n[1]],-1)*255).clip(0,255).astype(np.uint8)
def noise(s):a=gf(rg.random((512,512)),s,mode='wrap');return (a-a.min())/(a.max()-a.min())
S=512;y,x=np.mgrid[0:S,0:S].astype(float)
# pennies on edge, like scales: narrow rounded lips in staggered rows, each lit on top and dark beneath
H=np.zeros((S,S));A=np.full((S,S),.18);rows=26;cols=20
for r in range(-1,rows+1):
    for c in range(cols):
        cx=(c+.5*(r%2)+random.uniform(-.2,.2))*S/cols;cy=(r+random.uniform(-.25,.25)+.5)*S/rows;w=S/cols*random.uniform(.50,.66);t=S/rows*random.uniform(.40,.60);sl=random.uniform(-.25,.25);sh=random.uniform(.35,1)
        x0,x1=int(cx-w-3),int(cx+w+4);y0,y1=int(cy-t-6),int(cy+t+7);yy,xx=np.mgrid[y0:y1,x0:x1];dx=(xx-cx)/w;dy=(yy-cy-dx*sl*8+dx*dx*5)/t;m=(dx*dx+dy*dy)<1;q=np.where(m,1-(dy*.5+.5)*.7-dx*dx*.25,0);iy,ix=yy%S,xx%S
        up=q>H[iy,ix];H[iy,ix]=np.where(up,q,H[iy,ix]);A[iy,ix]=np.where(up&m,.30+.62*sh*(1-.55*(dy*.5+.5)),A[iy,ix])
pen=layer(np.clip(A,0,1),gf(H,.7,mode='wrap'),2.0)
# siding: courses of short reclaimed planks, every one a different age
H=np.zeros((S,S));A=np.zeros((S,S));n=9;grain=gf(rg.random((S,S)),(.6,14),mode='wrap');grain=(grain-grain.mean())/grain.std()
for r in range(n):
    y0,y1=r*S//n,(r+1)*S//n;xs=[random.uniform(0,40)]
    while xs[-1]<S-150:xs.append(xs[-1]+random.uniform(55,190))
    if xs[-1]>S+xs[0]-40:xs.pop()
    xs.append(S+xs[0])
    for a,b_ in zip(xs,xs[1:]):
        w=np.arange(int(a),int(b_))%S;v=random.uniform(.32,.95);k=random.uniform(.6,1);l=np.linspace(1,.55,y1-y0)[:,None]
        A[y0:y1,w]=v*(1+.10*grain[y0:y1][:,w]);H[y0:y1,w]=k*(.6+.4*l[::-1])+.03*grain[y0:y1][:,w]
        for e in(0,1,-1):A[y0:y1,w[e]]*=.35;H[y0:y1,w[e]]=0
    A[y0:y0+3]*=.4;H[y0:y0+2]=0
sid=layer(np.clip(A*(.8+.4*noise(20)),0,1),gf(H,.8,mode='wrap'),2.2)
Image.fromarray(np.concatenate([pen,sid])).save('out/tex/art_d2.webp',quality=88)
# ---- laser-cut faces, white is steel. Drawn four times too large
K=2048
def P(n,r,a0=0,c=(0,0)):return[(c[0]+r*math.cos(a0+2*pi*i/n),c[1]+r*math.sin(a0+2*pi*i/n)) for i in range(n)]
class D:
    def __init__(s):s.i=Image.new('L',(K,K),0);s.d=ImageDraw.Draw(s.i)
    def q(s,p):return[((a+1)*K/2,(1-b)*K/2) for a,b in p]
    def line(s,a,b,w):s.d.line(s.q([a,b]),fill=255,width=int(w*K/2))
    def poly(s,p,w):
        for a,b in zip(p,p[1:]+p[:1]):s.line(a,b,w)
        for a in p:s.dot(a,w/2)
    def dot(s,a,r,f=255):x,y=s.q([a])[0];r=r*K/2;s.d.ellipse((x-r,y-r,x+r,y+r),fill=f)
    def ring(s,a,r,w):x,y=s.q([a])[0];r=r*K/2;s.d.ellipse((x-r,y-r,x+r,y+r),outline=255,width=int(w*K/2))
    def fill(s,p,f=255):s.d.polygon(s.q(p),fill=f)
    def star(s,n,k,r,a0,w):
        p=P(n,r,a0)
        for i in range(n):s.line(p[i],p[(i+k)%n],w)
def face(n,a0,f0,inner):
    """n corners on the unit circle; f0 rim width; a band of small tiles, then a rosette"""
    t=D();ap=math.cos(pi/n);W=.012
    # small tiles over the whole face first
    g=.088
    for i in range(-16,17):
        for j in range(-16,17):
            c=(g*(i+j*.5)*1.732/1.0,g*j*1.5)
            if math.hypot(*c)<1.02:
                h=P(6,g,pi/6,c);t.poly(h,W*1.25)
                for q in h[::2]:t.line(c,q,W)
    # clear the middle and fill it with stars
    rI=inner;t.fill(P(n,rI,a0),0);t.poly(P(n,rI,a0),.036)
    k=n if n>4 else n*2;k=12 if n in(3,6,4) else 10
    for r,st in((rI*ap*.995,5 if k==12 else 3),(rI*ap*.995,4),(rI*ap*.72,5 if k==12 else 3)):t.star(k,st,r,a0+pi/n,W*1.3)
    t.poly(P(n,rI*ap*.99,a0+pi/n),.02);t.poly(P(n,rI*ap*ap,a0),.018)
    c=rI*ap*.42;t.dot((0,0),c,0);t.ring((0,0),c,.022);t.ring((0,0),c*.62,.016)
    for i in range(k):
        a=a0+2*pi*i/k;t.line((0,0),(c*math.cos(a),c*math.sin(a)),W);t.ring((c*.62*math.cos(a),c*.62*math.sin(a)),c*.30,W)
    t.dot((0,0),c*.12)
    # rim
    o=P(n,1,a0);q=P(n,1-f0/ap,a0)
    for i in range(n):t.fill([o[i],o[(i+1)%n],q[(i+1)%n],q[i]])
    im=Image.new('L',(K,K),255);mk=Image.new('L',(K,K),0);ImageDraw.Draw(mk).polygon(t.q(o),fill=255);im.paste(t.i,(0,0),mk);return im
def triface():
    t=D();W=.013;g=.25  # a triangle lattice with a twelve-pointed flower on every knot, as on the real one
    kn=[(g*(i+j*.5),1-g*j*.8660254*1.0-0) for j in range(0,8) for i in range(-9,10)]
    for x,y in kn:
        if abs(x)>1.1 or y<-.8:continue
        for a in range(12):
            r=g if a%2==0 else g*.577;an=a*pi/6+(0);t.line((x,y),(x+r*math.cos(an),y+r*math.sin(an)),W)
        h=P(6,g*.36,0,(x,y));t.poly(h,W);t.star(6,2,g*.577,pi/6,W) if 0 else [t.line(P(6,g*.577,pi/6,(x,y))[i],P(6,g*.577,pi/6,(x,y))[(i+2)%6],W) for i in range(6)]
    o=P(3,1,pi/2);q=P(3,1-.055/.5,pi/2)
    for i in range(3):t.fill([o[i],o[(i+1)%3],q[(i+1)%3],q[i]])
    im=Image.new('L',(K,K),255);mk=Image.new('L',(K,K),0);ImageDraw.Draw(mk).polygon(t.q(o),fill=255);im.paste(t.i,(0,0),mk);return im
F={'hex':face(6,pi/2,.075,.74),'sq':face(4,pi/2,.085,.70),'pent':face(5,pi/2,.085,.72),'tri':triface()}
sm=lambda i:np.array(i.resize((512,512),Image.LANCZOS))
from polys import SH,R9
def cast(name):  # what a lamp in the middle draws on the ground
    fs,h=SH(name);N=1536;e=R9;Y,X=np.mgrid[0:N,0:N];X=(X+.5)/N*2*e-e;Y=e-(Y+.5)/N*2*e;d=np.stack([X,Y,np.full_like(X,-h)],-1);best=np.zeros(X.shape);out=np.zeros(X.shape)
    for c,n,u,v,r,k in fs:
        dn=d@n;t=np.dot(c,n)/np.where(dn>1e-4,dn,1e9);inv=np.where(dn>1e-4,1/np.maximum(t,1e-9),0);m=inv>best;p=d*t[...,None]-c;a=(p@u)/r;b=(p@v)/r;ii=((a+1)*K/2).clip(0,K-1).astype(int);jj=((1-b)*K/2).clip(0,K-1).astype(int);s=255-np.array(F[k])[jj,ii];out=np.where(m,s,out);best=np.where(m,inv,best)
    # the lamp has some size: further out the lines get softer
    a=np.array(Image.fromarray(out.astype(np.uint8)).resize((512,512),Image.BOX),float);r=np.hypot(*(np.mgrid[0:512,0:512]-255.5))/256*e
    b1,b2=gf(a,1.6),gf(a,4);k=np.clip((r-2.5)/3,0,1);a=a*(1-k)+b1*k;k=np.clip((r-5)/4,0,1);return (a*(1-k)+b2*k).clip(0,255).astype(np.uint8)
L0=np.stack([sm(F['hex']),sm(F['sq']),sm(F['pent'])],-1);Z=np.zeros((512,512),np.uint8);L1=np.stack([sm(F['tri']),Z,Z],-1);L2=np.stack([cast('trunc'),cast('dodeca'),cast('icosa')],-1)
CC=np.concatenate([L0,L1,L2]);CC=(np.round(CC/255*9)*(255/9)).round().astype(np.uint8);Image.fromarray(CC).save('out/tex/art_cut.webp',lossless=True,quality=100)
# ---- signs
fo=lambda s,b=True:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',s)
T=1024;im=Image.new('RGB',(T,T),(60,60,60));d=ImageDraw.Draw(im);BL=(24,72,160);WH=(226,226,218);RD=(186,28,30);BK=(24,24,26);YE=(236,176,30);A_={}
def tile(k,x,y,w,h,c):A_[k]=(x,y,w,h);d.rectangle((x,y,x+w-1,y+h-1),fill=c);return x,y,w,h
def town(k,x,y,t,fg,bg,sub=None,strike=False,w=384,h=96):
    tile(k,x,y,w,h,bg);d.rectangle((x+5,y+5,x+w-6,y+h-6),outline=fg,width=3);s=58 if not sub else 44
    while fo(s).getlength(t)>w-34:s-=2
    d.text((x+w/2,y+h/2-(12 if sub else 0)),t,font=fo(s),fill=fg,anchor='mm')
    if sub:
        q=24
        while fo(q).getlength(sub)>w-34:q-=2
        d.text((x+w/2,y+h-22),sub,font=fo(q),fill=fg,anchor='mm')
    if strike:d.line((x+8,y+h-12,x+w-8,y+12),fill=RD,width=9)
town('kherson',0,0,'ХЕРСОН',BK,WH);town('blago',0,96,'БЛАГОДАТІВКА',WH,BL);town('kostr',0,192,'КОСТРОМКА',WH,BL);town('kostr2',0,288,'КОСТРОМКА',BK,WH);town('khark',384,0,'ХАРКІВ',BK,WH);town('khark2',384,96,'ХАРКІВ',BK,WH,strike=True);town('chern',384,192,'ЧЕРНІГІВ',BK,WH,'CHERNIHIV');town('posad',384,288,'Посад-Покровське',BK,WH,'Posad-Pokrovske')
x,y,w,h=tile('chev',0,384,384,96,RD)
for i in range(4):
    c=x+20+i*96;d.polygon([(c,y+8),(c+34,y+8),(c+70,y+48),(c+34,y+88),(c,y+88),(c+36,y+48)],fill=WH)
def arrow(a,b,w=12,c=WH,hd=20):
    d.line((*a,*b),fill=c,width=w);v=np.array(b,float)-a;v/=np.linalg.norm(v);n=np.array((-v[1],v[0]));b=np.array(b,float);d.polygon([tuple(b+v*hd),tuple(b+n*hd),tuple(b-n*hd)],fill=c)
x,y,w,h=tile('lanes',384,384,256,96,BL);d.rectangle((x+4,y+4,x+w-5,y+h-5),outline=WH,width=3)
for i in range(3):arrow((x+50+i*78,y+82),(x+50+i*78+(i-1)*14,y+34))
Q=160
def sq(k,i,j,c):return tile(k,i*Q,480+j*Q,Q,Q,c)
x,y,w,h=sq('walk',0,0,BL);d.polygon([(x+80,y+18),(x+144,y+134),(x+16,y+134)],fill=WH);d.ellipse((x+72,y+44,x+88,y+60),fill=BK);d.line((x+80,y+60,x+78,y+92),fill=BK,width=12);d.line((x+78,y+92,x+62,y+124),fill=BK,width=9);d.line((x+78,y+92,x+98,y+122),fill=BK,width=9);d.line((x+80,y+68,x+100,y+84),fill=BK,width=7)
[d.rectangle((x+34+i*24,y+126,x+46+i*24,y+133),fill=BK) for i in range(4)]
x,y,w,h=sq('noent',1,0,RD);d.ellipse((x+3,y+3,x+157,y+157),outline=WH,width=5);d.rectangle((x+26,y+64,x+134,y+96),fill=WH)
x,y,w,h=sq('warn',2,0,RD);d.polygon([(x+80,y+38),(x+130,y+128),(x+30,y+128)],fill=WH);d.line((x+80,y+66,x+80,y+98),fill=BK,width=11);d.ellipse((x+73,y+106,x+87,y+120),fill=BK)
x,y,w,h=sq('warn2',3,0,RD);d.polygon([(x+80,y+38),(x+130,y+128),(x+30,y+128)],fill=WH);d.arc((x+58,y+66,x+110,y+140),180,300,fill=BK,width=11)
x,y,w,h=sq('main',4,0,WH);d.polygon([(x+80,y+24),(x+136,y+80),(x+80,y+136),(x+24,y+80)],fill=YE)
x,y,w,h=sq('uturn',0,1,BL);d.rectangle((x+4,y+4,x+155,y+155),outline=WH,width=3);d.arc((x+44,y+34,x+112,y+102),180,360,fill=WH,width=14);d.line((x+51,y+66,x+51,y+128),fill=WH,width=14);arrow((x+105,y+66),(x+105,y+104),14)
x,y,w,h=sq('fork',1,1,BL);d.rectangle((x+4,y+4,x+155,y+155),outline=WH,width=3);arrow((x+56,y+138),(x+44,y+48),13);arrow((x+100,y+138),(x+112,y+48),13)
x,y,w,h=sq('right',2,1,BL);d.ellipse((x+3,y+3,x+157,y+157),outline=WH,width=5);arrow((x+42,y+112),(x+102,y+56),14)
x,y,w,h=sq('stop',3,1,RD);d.text((x+80,y+80),'STOP',font=fo(48),fill=WH,anchor='mm')
x,y,w,h=sq('speed',4,1,RD);d.ellipse((x+22,y+22,x+138,y+138),fill=WH);d.text((x+80,y+80),'50',font=fo(62),fill=BK,anchor='mm')
def scrap(k,x,y,w,h,c,rust=.4,cor=0,camo=None):
    A_[k]=(x,y,w,h);n=gf(rg.random((h,w)),9);n=(n-n.min())/(n.max()-n.min());n2=gf(rg.random((h,w)),2.2);n2=(n2-n2.min())/(n2.max()-n2.min());a=np.array(c,float)[None,None]*(.72+.5*n[...,None])
    if camo:m=n>.55;a[m]=np.array(camo)*(.8+.4*n2[m][:,None])
    r=(n*.6+n2*.4)>1-rust;a[r]=np.array((104,54,28))*(.6+.8*n2[r][:,None])
    if cor:a*=(.72+.36*np.sin(np.arange(w)/w*2*pi*cor))[None,:,None]
    im.paste(Image.fromarray(a.clip(0,255).astype(np.uint8)),(x,y))
scrap('teal',800,480,224,160,(52,132,118),.36);scrap('tin',800,640,224,160,(150,152,152),.22,11);scrap('blue',640,384,128,96,(30,66,140),.25,6);scrap('camo',768,0,256,160,(88,96,66),.3,0,(46,58,38));scrap('orange',768,160,256,160,(170,70,24),.6);scrap('crim',768,320,256,160,(110,20,26),.3);scrap('blue2',0,800,256,224,(38,88,150),.3);scrap('rusty',256,800,256,224,(96,56,38),.8);scrap('grey',512,800,256,224,(120,118,112),.35);scrap('green',768,800,256,224,(44,96,74),.42)
a=np.array(im,float);d2=gf(rg.random((T,T)),24);d2=(d2-d2.min())/(d2.max()-d2.min());a=a*(.82+.18*d2[...,None])+np.array((150,128,98))*.10*(1-d2[...,None]);yy,xx=np.mgrid[0:T,0:T]
for _ in range(620):  # shrapnel: a dark hole, bare metal round it, then rust
    cx,cy=random.uniform(0,T),random.uniform(0,T);r=random.choice([2,2.5,3,3,4,5,7]);R=int(r*4+3);x0,x1,y0,y1=max(0,int(cx)-R),min(T,int(cx)+R),max(0,int(cy)-R),min(T,int(cy)+R);qx,qy=xx[y0:y1,x0:x1]-cx,yy[y0:y1,x0:x1]-cy;an=np.arctan2(qy,qx);dd=np.hypot(qx,qy)/(r*(1+.25*np.sin(an*3+cx)+.15*np.sin(an*5+cy)));s=a[y0:y1,x0:x1]
    s[:]=np.where((dd<2.3)[...,None],s*.45+np.array((92,50,28))*.55,s);s[:]=np.where((dd<1.5)[...,None],np.array((150,146,138))*.8,s);s[:]=np.where((dd<1)[...,None],np.array((10,10,12)),s)
Image.fromarray(a.clip(0,255).astype(np.uint8)).save('out/tex/art_sg.webp',quality=86)
import json;json.dump(A_,open('out/tex/signs.json','w'))
from os.path import getsize
print({f:getsize('out/tex/'+f) for f in('art_d2.webp','art_cut.webp','art_sg.webp')})
