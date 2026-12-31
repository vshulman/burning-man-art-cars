# Gon KiRin's pictures, all generated: hammered rusty sheet, enamel leaves with torn rusty rims, tyre treads, painted panels
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import gaussian_filter
rg=np.random.default_rng(77)
lin=lambda c:np.where(np.array(c)/255<=.04045,np.array(c)/255/12.92,((np.array(c)/255+.055)/1.055)**2.4); enc=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-6)**(1/2.4)-.055)
sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def noise(sy,sx=None,h=1024,w=None): m=gaussian_filter(rg.standard_normal((h,w or h)).astype('f4'),(sy,sx or sy),mode='wrap');return m/m.std()
def mix(c,col,k): return c+(np.array(col)-c)*np.clip(k,0,1)[...,None]
def save(c,f,q=86): Image.fromarray((enc(np.clip(c,0,1))*255+.5).clip(0,255).astype('uint8')).save(f'tex/{f}.jpg',quality=q)
def nor(h,g,f,q=88): gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*g); gy=(np.roll(h,-1,0)-np.roll(h,1,0))/(2*g); nz=1/np.sqrt(gx**2+gy**2+1); Image.fromarray(((np.stack([-gx*nz,gy*nz,nz],-1)*.5+.5)*255+.5).clip(0,255).astype('uint8')).save(f'tex/{f}.jpg',quality=q)
def flat(w,h): return np.zeros((h,w))
F=lambda s,b=True:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
# ---- rusted sheet steel, one tile 1.5 m. Neutral middle brown; the model's tint turns it orange or umber
N=1024; yy,xx=np.mgrid[0:N,0:N]; big=noise(80,60); mid=noise(26,20); sml=noise(7); fine=noise(1.1); br=noise(.8,16)
c=np.broadcast_to(lin((133,106,95)),(N,N,3))*np.exp(big*.05+mid*.045+sml*.05+fine*.07+br*.03)[...,None]
c=mix(c,lin((168,112,74)),sm(big*.6+noise(34)*.8+sml*.3,.6,2.6)*.26)          # orange bloom
c=mix(c,lin((84,52,46)),sm(-big*.5+noise(30,42)*.9+sml*.35,.6,2.4)*.30)       # dark mill scale left
c=mix(c,lin((58,40,38)),sm(noise(60,3)+noise(3)*.3,1.3,2.8)*.42)              # runs
c=mix(c,lin((205,150,98)),sm(noise(2.4)*.6+noise(14)*.7,1.5,2.8)*.38)         # bright powder
c=mix(c,lin((52,34,30)),sm(noise(1.6)+sml*.3,2.3,3.0)*.65)                    # pits
sc=Image.new('L',(2*N,2*N)); dr=ImageDraw.Draw(sc)
def stroke(x,y,an,L,br_,wd=2,bend=0.):
    P=[(x+np.cos(an+bend*k)*L*k,y+np.sin(an+bend*k)*L*k) for k in np.linspace(0,1,7)]
    for ox in(-2*N,0,2*N):
        for oy in(-2*N,0,2*N): dr.line([(p[0]+ox,p[1]+oy) for p in P],fill=int(br_),width=wd)
for _ in range(230): stroke(rg.uniform(0,2*N),rg.uniform(0,2*N),rg.uniform(0,6.28),rg.uniform(20,260)*rg.uniform(.3,1),rg.uniform(40,150),int(rg.integers(1,3)),rg.uniform(-.3,.3))
c=mix(c,lin((196,160,128)),np.asarray(sc.resize((N,N),Image.LANCZOS)).astype(float)/255*.8)
dent=np.zeros((N,N)) # hammer blows
for _ in range(420):
    X0,Y0,R0=rg.uniform(0,N),rg.uniform(0,N),rg.uniform(8,26); d=np.hypot((xx-X0+N/2)%N-N/2,(yy-Y0+N/2)%N-N/2); dent-=np.exp(-(d/R0)**2)*rg.uniform(.3,1)*R0/30
save(c,'gonrust_c'); h=dent*.0042+mid*.0011+sml*.00035+fine*.00006-sm(noise(1.6),2.0,3)*.0003; nor(h[::2,::2],3./1024,'gonrust_n')
# ---- leaves cut from car roofs and drums: four across (teal, sky blue, chalky green, bare copper rust); v runs from the root (0) to the tip (1)
W,Hh=1024,512; c=np.zeros((Hh,W,3)); hh=np.zeros((Hh,W)); y,x=np.mgrid[0:Hh,0:W]; u=(x%256)/256*2-1; v=y/Hh; k=x//256
cols=[(104,146,140),(110,146,158),(136,162,146),(120,82,68)]; n1=noise(16,h=Hh,w=W); n2=noise(4,h=Hh,w=W); n3=noise(1.2,h=Hh,w=W); n4=noise(40,h=Hh,w=W)
for i,col in enumerate(cols): c[k==i]=lin(col)
c*=np.exp(n4*.10+n1*.07+n2*.05+n3*.04)[...,None]; c=mix(c,lin((70,104,112)),sm(n4+n1*.4,.5,2.)*.35*(k<3))
ed=np.maximum(np.abs(u),np.maximum((v-.5)*2,(.12-v)*8+.0)); rim=sm(np.abs(u)+n2*.05+n3*.02,.86,.98); tip=sm(v+n2*.02,.93,.99); root=sm(.10-v+n2*.02,0,.08)
r=np.clip(rim+tip+root*.6+sm(n1+n2*.5,1.7,2.6)*.8,0,1); c=mix(c,lin((116,68,46))*np.exp(n2*.18+n3*.1)[...,None],r); c=mix(c,lin((214,206,186)),sm(n2*.5+n3*.8,1.9,2.6)*.4*(k<3))
for q in(0.,): g=np.exp(-((u-q-.03*np.sin(v*5))/.03)**2); hh+=g*.004*(k!=3); c=mix(c,lin((92,74,62)),sm(g,.55,.98)*.22*(k<3))
save(c,'gonleaf_c'); nor(hh+n1*.0012+n2*.0004,.30/256,'gonleaf_n')
# ---- treads: four strips above each other, each 0.2 m across; one tile is 0.8 m long
W,Hh=1024,1024; h=np.zeros((Hh,W)); x=np.arange(W)/W*32.; s=np.arange(256)/255
for i in range(4):
    X,S=np.meshgrid(x,s); a=np.ones((256,W)); w=S*5.5
    if i==0: g=np.abs(((w+.30*np.abs(((X*1.)%2)-1)*2-.3)%1)-.5)*2; a=sm(g,.10,.24)                 # zigzag ribs
    if i==1: g=np.minimum(np.abs(((w)%1)-.5)*2,1); t=np.abs((((X*.75+(np.floor(w)%2)*.5)%1)-.5))*2; a=sm(g,.08,.2)*sm(t,.10,.24)  # blocks
    if i==2: # honeycomb
        q=X*1.0; r_=w*.62; a1=np.stack([(q%1)-.5,(r_%1.732)-.866]); a2=np.stack([((q-.5)%1)-.5,((r_-.866)%1.732)-.866]); hx=lambda p:np.maximum(np.abs(p[0]),np.abs(p[0])*.5+np.abs(p[1])*.866); a=sm(.5-np.minimum(hx(a1),hx(a2)),.02,.10)
    if i==3: g=np.abs((w*.8%1)-.5)*2; t=np.abs(((X*2)%1)-.5)*2; a=sm(g,.12,.22)*np.where(np.abs(S-.5)>.36,sm(t,.2,.45),1)            # straight ribs, notched shoulders
    a*=sm(S,.0,.03)*sm(1-S,.0,.03); h[i*256:i*256+256]=a
n1=noise(20,60); n2=noise(5,9); n3=noise(1.1); wear=np.clip(1-sm(n1+n2*.3,1.1,2.4)*.8,0,1); h0=h; h=h*wear
c=np.broadcast_to(lin((58,56,54)),(Hh,W,3))*np.exp(n1*.12+n2*.09+n3*.10)[...,None]; c=mix(c,lin((132,120,104)),(1-h0)*.42+sm(n2+n1*.5,1.2,2.6)*.20); c=mix(c,lin((28,27,27)),sm(h0,.7,1)*.35)
c=mix(c,lin((20,19,19)),sm(noise(1.4,14),2.2,2.9)*.8)
save(c,'gontyre_c'); nor(gaussian_filter(h*.0075+n2*.0006,1.)[::2,::2],.4/256,'gontyre_n')
# ---- painted panels, 1024: SERVICE panel, GO BIG OR GO HOME, plain vinyl, safety sign, painted boat side
im=Image.new('RGB',(1024,1024),(120,110,100)); d=ImageDraw.Draw(im)
def A(x0,y0,x1,y1,col): d.rectangle([x0,y0,x1,y1],fill=col)
A(0,0,383,511,(84,58,50)); d.polygon([(40,330),(40,215),(66,205),(130,205),(140,268),(160,262),(170,300),(340,320),(340,508),(40,508)],fill=(164,150,138)); A(40,420,340,424,(96,84,76)); d.text((190,466),'SERVICE',font=F(62),fill=(70,56,52),anchor='mm')
for _ in range(16): X,Y,R=rg.uniform(190,360),rg.uniform(20,150),rg.uniform(5,14); d.ellipse([X-R,Y-R*1.3,X+R,Y+R*1.3],fill=(38,27,25))
A(384,0,895,511,(150,143,140)); T=Image.new('L',(420,420)); t=ImageDraw.Draw(T); [t.text((210,60+i*98),w,font=F(92),fill=255,anchor='mm') for i,w in enumerate(('GO BIG','OR','GO','HOME'))]; T=T.rotate(11,resample=Image.BICUBIC); im.paste((78,68,70),(430,44),T.point(lambda v:v*200//255)); d=ImageDraw.Draw(im)
A(896,0,1023,511,(150,143,140))
A(0,512,511,895,(22,56,44)); [d.text((256,q),w,font=F(z),fill=(236,232,214),anchor='mm') for w,q,z in(('THE BEST',566,66),('SAFETY DEVICE',640,58),('IS',704,52),('FEAR',800,96))]
for X in(62,450):
    d.ellipse([X-44,790-44+30,X+44,790+44+30],fill=(226,192,40)); [d.pieslice([X-34,786,X+34,854],a,a+60,fill=(24,26,24)) for a in(0,120,240)]; d.ellipse([X-8,812,X+8,828],fill=(226,192,40))
for X,Y,q in((120,740,1),(150,730,1),(360,735,1),(392,722,1)): d.polygon([(X-26,Y+40),(X-10,Y-30),(X+2,Y+6),(X+14,Y-44),(X+30,Y+40)],fill=(206,88,30)); 
B=[(196,164,56),(158,44,36),(58,48,44),(214,204,186),(176,122,44)] # the boat's side: worn posters, only colours and rough shapes are known
A(512,512,1023,767,(190,160,70)); 
for _ in range(170): X,Y,R=rg.uniform(512,1023),rg.uniform(512,767),rg.uniform(8,34); q=B[int(np.clip((X-512)/512*4+rg.normal(0,1),0,4))]; P=[(np.clip(X+R*rg.uniform(.5,1)*np.cos(a),512,1023),np.clip(Y+R*rg.uniform(.4,.9)*np.sin(a),512,767)) for a in np.linspace(0,6.28,9)[:-1]]; d.polygon(P,fill=q)
A(512,768,1023,895,(176,168,158)); A(0,896,1023,1023,(120,112,104))
c=lin(np.asarray(im).astype(float)); n1=noise(26); n2=noise(5); n3=noise(1.1); c=c*np.exp(n1*.10+n2*.07+n3*.05)[...,None]; c=mix(c,lin((168,140,112)),sm(n1+n2*.5,.6,2.4)*.35); c=mix(c,lin((104,66,48)),sm(n2+n3*.4+n1*.3,1.9,2.8)*.6)
save(c,'gonpan_c')
