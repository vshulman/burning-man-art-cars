# Paints the porto pictures: colour (alpha = how much of the unit's own plastic colour shows) and surface (normal x, y, shade, roughness)
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter as G
rng=np.random.default_rng(4)
W,H=2048,1024;S=2                       # atlas, drawn at twice the size
PX=440.                                 # pixels per metre, up and down, of the finished atlas
h=np.zeros((H*S,W*S),np.float32)        # height in metres
col=np.ones((H*S,W*S,3),np.float32);tint=np.ones((H*S,W*S),np.float32);rough=np.full((H*S,W*S),.46,np.float32)
def mask(draw_,x0,w=512,hh=1024):
    im=Image.new('L',(w*S,hh*S),0);draw_(ImageDraw.Draw(im));return np.asarray(im,np.float32)/255
# u: 0..1 across a unit 1.10 m wide, v: metres from the ground
def P(u,v):return(u*512*S,(1024-v*PX)*S)
def poly(d,pts,f=255):d.polygon([P(*p) for p in pts],fill=f)
def line(d,pts,w,f=255):
    q=[P(*p) for p in pts];d.line(q,fill=f,width=int(w*PX*S),joint='curve')
    r=w*PX*S/2
    for x,y in q:d.ellipse([x-r,y-r,x+r,y+r],fill=f)
def arch(a,b,y0,y1,k=.10,n=40): # upright shape with a curved top
    t=np.linspace(0,1,n);top=[(a+(b-a)*q,y1-k*(2*q-1)**2) for q in t];return[(a,y0)]+top+[(b,y0)]
def gable(a,b,y0,y1,k=.13):return[(a,y0),(a,y1-k),((a+b)/2-.08,y1),((a+b)/2+.08,y1),(b,y1-k),(b,y0)]
def add(x0,m,depth,soft):
    s=slice(x0*S,x0*S+m.shape[1]);h[:m.shape[0],s]+=depth*G(m,soft*PX*S)
def put(x0,m,c=None,t=None,r=None):
    s=slice(x0*S,x0*S+m.shape[1]);n=m.shape[0]
    if c is not None:col[:n,s]=col[:n,s]*(1-m[...,None])+np.array(c,np.float32)*m[...,None]
    if t is not None:tint[:n,s]=tint[:n,s]*(1-m)+t*m
    if r is not None:rough[:n,s]=rough[:n,s]*(1-m)+r*m
def hinge(x0,u,v):
    m=mask(lambda d:poly(d,[(u-.028,v-.05),(u+.028,v-.05),(u+.028,v+.05),(u-.028,v+.05)]),x0);add(x0,m,.006,.0025);put(x0,m,[.46,.46,.45],0,.4)
    m=mask(lambda d:line(d,[(u,v-.05),(u,v+.05)],.013),x0);add(x0,m,.007,.002)
    for a in(-.018,.018):
        for b in(-.03,.03):
            m=mask(lambda d:line(d,[(u+a,v+b),(u+a,v+b)],.009),x0);add(x0,m,.003,.001);put(x0,m,[.25,.25,.24],0)
def latch(x0,u,v):
    m=mask(lambda d:poly(d,[(u-.035,v-.10),(u+.035,v-.10),(u+.035,v+.10),(u-.035,v+.10)]),x0);add(x0,m,-.012,.006)
    m=mask(lambda d:line(d,[(u,v-.065),(u,v+.045)],.026),x0);add(x0,m,.022,.004);put(x0,m,[.035,.036,.036],0,.4)
    m=mask(lambda d:line(d,[(u,v+.082),(u,v+.082)],.032),x0);put(x0,m,[.05,.36,.10],0,.3)
def frame(x0,shape,k):
    # jambs stand proud, the door sits back between them with a dark gap all round
    door=mask(lambda d:poly(d,shape(.135,.865,.115,2.05,k)),x0);inn=mask(lambda d:poly(d,shape(.150,.850,.125,2.036,k)),x0)
    add(x0,1-door,.024,.004);gap=np.clip(door-inn,0,1);add(x0,gap,-.016,.0015)
    put(x0,gap*.8,[.02,.02,.02],0)
    for u in(.045,.095,.905,.955):add(x0,mask(lambda d:line(d,[(u,.10),(u,1.93)],.016),x0),.010,.0045)
    m=mask(lambda d:poly(d,[(0,0),(1,0),(1,.10),(0,.10)]),x0);add(x0,m,.02,.004)
    return inn
# --- A: broad curved door, smooth, one long arched moulding
inn=frame(0,arch,.085)
for a,dp in((.030,.007),):
    o=mask(lambda d:poly(d,arch(.20,.80,.19,1.965,.075)),0);i=mask(lambda d:poly(d,arch(.20+a,.80-a,.19+a,1.965-a,.075)),0);add(0,np.clip(o-i,0,1),dp,.004)
sh=mask(lambda d:poly(d,arch(.23,.77,.24,.66,.10)),0);add(0,sh,-.007,.006)
for v in(.42,1.08,1.76):hinge(0,.145,v)
latch(0,.79,1.08)
# --- B: peaked, with the ribs that run in from the corners and down the middle
inn=frame(512,gable,.11)
for sg in(-1,1):
    c=.5
    for off,w in((0,.026),(.075,.016)):
        q=[(c+sg*(.30-off*.6),1.90-off),(c+sg*(.24-off*.5),1.66-off),(c+sg*(.075+off*.35),1.40-off),(c+sg*(.075+off*.35),.86+off),(c+sg*(.27-off*.4),.50+off),(c+sg*(.27-off*.4),.20+off)]
        add(512,mask(lambda d:line(d,q,w),512),.016,.005)
add(512,mask(lambda d:line(d,[(.5,.88),(.5,1.38)],.014),512),.012,.004)
for v in(.42,1.08,1.76):hinge(512,.145,v)
latch(512,.80,1.06)
# --- C: narrow arched door in a pale metal edge, three sunk panels
inn=frame(1024,arch,.10)
o=mask(lambda d:poly(d,arch(.165,.835,.14,2.02,.095)),1024);i=mask(lambda d:poly(d,arch(.192,.808,.162,1.994,.09)),1024);e=np.clip(o-i,0,1);add(1024,e,.008,.002);put(1024,e,[.52,.53,.54],0,.35)
for y0,y1,k in((.24,.70,.0),(.78,1.27,.0),(1.35,1.90,.07)):
    add(1024,mask(lambda d:poly(d,arch(.26,.74,y0,y1,k)),1024),-.015,.007)
    for t in(.3,.7):add(1024,mask(lambda d:line(d,[(.34,y0+(y1-y0)*t),(.66,y0+(y1-y0)*t)],.03),1024),.005,.010)
for v in(.36,1.05,1.80):hinge(1024,.158,v)
latch(1024,.785,1.02)
# --- side and back wall: ribs, two diagonal braces, a vent grille near the top
X=1536
for u in np.linspace(.08,.92,6):add(X,mask(lambda d:line(d,[(u,.12),(u,1.92)],.030),X),.012,.008)
for v in(.10,.74,1.38,1.98):add(X,mask(lambda d:line(d,[(.02,v),(.98,v)],.045),X),.017,.008)
for v0 in(.12,.76):add(X,mask(lambda d:line(d,[(.10,v0+.04),(.90,v0+.58)],.032),X),.011,.007)
for i in range(6):
    m=mask(lambda d:line(d,[(.20,1.82+i*.022),(.80,1.82+i*.022)],.010),X);add(X,m,-.014,.002);put(X,m*.75,[.03,.03,.03],0)
# --- the last strip (under the walls' feet) is plain roof plastic
# wear: broad dents, scratches where the pigment has gone white, fine grain
big=G(rng.standard_normal(h.shape),40*S)*40*S*3.5;h+=big*.0011
grain=G(rng.standard_normal(h.shape),.9)*1.8;h+=grain*.00010
scr=Image.new('L',(W*S,H*S),0);d=ImageDraw.Draw(scr)
for _ in range(2600):
    x,y=rng.uniform(0,W*S),H*S*rng.beta(2.2,1.6);a=rng.normal(1.1,.5)*rng.choice([-1,1]);l=rng.gamma(1.6,28)*S;d.line([x,y,x+np.cos(a)*l,y+np.sin(a)*l],fill=int(rng.uniform(40,190)),width=int(rng.choice([1,1,2])))
scr=np.asarray(scr,np.float32)/255;scr=G(scr,.7)
cloudy=np.clip(G(rng.standard_normal(h.shape),26*S)*26*S*1.6+.5,0,1)
# relief to normals and shade
gy,gx=np.gradient(h,1/(PX*S));gx*=PX/(512/1.10)  # a little wider than high
nx,ny=-gx,gy;l=np.sqrt(nx*nx+ny*ny+1);nx/=l;ny/=l
ao=1-np.clip((G(h,.012*PX*S)-h)*55,0,.65)-np.clip((G(h,.05*PX*S)-h)*22,0,.35);edge=np.clip((h-G(h,.006*PX*S))*160,0,1)
white=np.clip(scr*.55+edge*.40*(.4+cloudy)+.03*cloudy,0,1)
tone=(1+.05*(cloudy-.5)*2)
# plastic: grey level round 1 in the tint area. Worn spots go pale through a lower alpha
a=tint*(1-.24*white)
c=col*tone[...,None];c=np.where((tint>.5)[...,None],np.clip(c*.90,0,1),c)
rough=np.clip(rough+.22*white+.12*(cloudy-.5),.2,.95)
def down(x):return x.reshape(H,S,W,S,*x.shape[2:]).mean((1,3))
c,a,nx,ny,ao,rough=[down(x) for x in(c,a,nx,ny,ao,rough)]
# --- stickers, signs and scribbles: the walls' column is squeezed to half, the free half holds 2 x 8 squares of 128.
# Whatever is left see-through here shows the unit's own plastic, so torn edges and paint strokes need no transparency
sq=lambda x:x[:,1536:].reshape(H,256,2,*x.shape[2:]).mean(2)
for x in(c,a,nx,ny,ao):x[:,1536:1792]=sq(x)
Y0=1792;c[:,Y0:]=.90;a[:,Y0:]=1;nx[:,Y0:]=0;ny[:,Y0:]=0;ao[:,Y0:]=1
lin=lambda q:np.where(q<=.04045,q/12.92,((q+.055)/1.055)**2.4)
import math
r2=np.random.default_rng(11)
def cell(n,paint,tall=1,soft=0):
    k=4;im=Image.new('RGBA',(128*k,128*tall*k),(0,0,0,0));paint(ImageDraw.Draw(im),128*k,128*tall*k,im)
    A4=np.asarray(im,np.float32)/255;al=A4[...,3];al=G(al,soft) if soft else al;cc=lin(A4[...,:3])
    f=lambda x:x.reshape(128*tall,k,128,k,*x.shape[2:]).mean((1,3));m=f(al);q=f(cc*A4[...,3:])/np.maximum(f(A4[...,3]),1e-4)[...,None]
    y,x=n//2*128,Y0+n%2*128;S_=(slice(y,y+128*tall),slice(x,x+128));mm=m[...,None];c[S_]=c[S_]*(1-mm)+q*mm;a[S_]=1-m
def rag(d,x0,y0,x1,y1,amp,f): # paper with an uneven edge
    P=[];N=26
    for(ax,ay,bx,by)in((x0,y0,x1,y0),(x1,y0,x1,y1),(x1,y1,x0,y1),(x0,y1,x0,y0)):
        for t in range(N):P.append((ax+(bx-ax)*t/N+r2.normal()*amp,ay+(by-ay)*t/N+r2.normal()*amp))
    d.polygon(P,fill=f)
def sign(d,w,h,ink=(38,62,150),pap=(236,236,232)): # a hire company's sign without a name: swoosh, bar, small print
    d.rectangle([w*.04,h*.04,w*.96,h*.96],fill=pap)
    q=[(w*(.12+.76*t),h*(.46-.32*math.sin(t*2.2+.35))) for t in np.linspace(0,1,30)];d.line(q,fill=ink,width=int(w*.055),joint='curve')
    d.rectangle([w*.17,h*.46,w*.83,h*.58],fill=ink)
    for y,e in((.68,.80),(.77,.72),(.86,.76)):d.line([(w*(1-e),h*y),(w*e,h*y)],fill=(120,125,145),width=int(h*.028))
def c0(d,w,h,im):sign(d,w,h)
def c1(d,w,h,im): # one corner and a strip torn away
    sign(d,w,h);q=[(w*1.1,h*.30)]+[(w*(1.0-.085*i)+r2.normal()*9,h*(.34+.075*i)+r2.normal()*12) for i in range(9)]+[(w*.30,h*1.1),(w*1.1,h*1.1)];d.polygon(q,fill=(0,0,0,0))
    d.line(q[1:-2],fill=(250,250,246,255),width=10)
def c2(d,w,h,im): # bleached, with tape over it
    sign(d,w,h,(128,142,180),(222,219,208));d.polygon([(0,h*.62),(w,h*.44),(w,h*.60),(0,h*.78)],fill=(176,178,178))
def lines(d,x0,y0,x1,y1,f,wd,n):
    for i in range(n):
        y=y0+(y1-y0)*(i+.5)/n;d.line([(x0,y),(x0+(x1-x0)*r2.uniform(.55,1),y)],fill=f,width=wd)
def c3(d,w,h,im):rag(d,w*.14,h*.05,w*.86,h*.95,2,(238,236,228));lines(d,w*.24,h*.14,w*.78,h*.88,(110,108,112),9,9);[d.rectangle(b,fill=(64,176,190)) for b in([w*.06,h*.02,w*.30,h*.14],[w*.70,h*.02,w*.94,h*.14])]
def c4(d,w,h,im): # a photocopied notice: dark shapes on white
    rag(d,w*.12,h*.05,w*.88,h*.95,2,(226,226,222));d.rectangle([w*.19,h*.12,w*.81,h*.60],fill=(38,38,42));d.ellipse([w*.34,h*.18,w*.66,h*.54],fill=(205,205,200));d.polygon([(w*.40,h*.50),(w*.5,h*.24),(w*.60,h*.50)],fill=(38,38,42));lines(d,w*.20,h*.66,w*.80,h*.90,(70,70,74),12,3)
def c5(d,w,h,im): # a loud poster
    d.rectangle([w*.03,h*.14,w*.97,h*.86],fill=(24,12,24));d.polygon([(w*.03,h*.86),(w*.03,h*.40),(w*.55,h*.86)],fill=(214,34,98));d.ellipse([w*.48,h*.22,w*.86,h*.60],fill=(240,122,40));d.rectangle([w*.12,h*.22,w*.42,h*.32],fill=(240,70,140));d.rectangle([w*.60,h*.68,w*.90,h*.76],fill=(236,200,90))
def c6(d,w,h,im):d.ellipse([w*.10,h*.10,w*.90,h*.90],fill=(236,190,52));d.ellipse([w*.20,h*.20,w*.80,h*.80],fill=(28,60,92));d.polygon([(w*(.5+.27*(1 if i%2 else .45)*math.sin(i*math.pi/5)),h*(.5-.27*(1 if i%2 else .45)*math.cos(i*math.pi/5))) for i in range(10)],fill=(238,236,224))
def c7(d,w,h,im): # a pale pink sheet with a border
    rag(d,w*.10,h*.16,w*.90,h*.84,2,(226,168,166));d.rectangle([w*.17,h*.23,w*.83,h*.77],outline=(150,50,54),width=8);lines(d,w*.24,h*.32,w*.78,h*.70,(150,60,64),9,4)
def scrib(f,wd,n,seed): # loops and hooks that read as a quick tag, but are no letters
    def g(d,w,h,im):
        q=np.random.default_rng(seed)
        for s in range(n):
            x,y=w*q.uniform(.22,.45),h*(.10+.78*(s+.3)/n);th=q.uniform(-.6,.6);P=[];cur=q.normal()*.12
            for i in range(70):
                P.append((x,y));th+=cur;cur=np.clip(cur+q.normal()*.085,-.28,.28);x+=math.cos(th)*w*.022;y+=math.sin(th)*w*.022
                if x<w*.14 or x>w*.86:th=math.pi-th
                if y<h*.06 or y>h*.94:th=-th
            d.line(P,fill=f,width=wd,joint='curve')
            for p in(P[0],P[-1]):d.ellipse([p[0]-wd/2,p[1]-wd/2,p[0]+wd/2,p[1]+wd/2],fill=f)
            if q.random()<.6:z=P[int(q.integers(10,60))];d.line([z,(z[0],min(h*.97,z[1]+h*q.uniform(.06,.18)))],fill=f[:3]+(150,),width=max(4,wd//3))
    return g
def c14(d,w,h,im): # what is left of a sticker someone scraped off
    for _ in range(26):
        x,y=w*r2.uniform(.12,.80),h*r2.uniform(.16,.80);e=w*r2.uniform(.02,.11);d.polygon([(x+r2.uniform(-e,e),y+r2.uniform(-e*.6,e*.6)) for _ in range(5)],fill=(214,212,204,int(r2.uniform(120,240))))
def c15(d,w,h,im): # several small ones
    for x,y,e,f in((.26,.28,.17,(222,70,40)),(.68,.24,.15,(240,238,230)),(.34,.70,.19,(70,40,120)),(.74,.68,.18,(60,160,120))):
        d.rectangle([w*(x-e),h*(y-e*.8),w*(x+e),h*(y+e*.8)],fill=f);d.ellipse([w*(x-e*.5),h*(y-e*.5),w*(x+e*.5),h*(y+e*.5)],fill=tuple(255-v for v in f))
for n,f in enumerate((c0,c1,c2,c3,c4,c5,c6,c7)):cell(n,f)
cell(8,scrib((96,206,214,225),26,2,5),2,2);cell(9,scrib((232,230,222,215),17,3,8),2,1);cell(12,scrib((14,14,16,235),13,3,21),1);cell(13,scrib((206,140,60,220),15,2,33),1);cell(14,c14);cell(15,c15)
sr=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.clip(x,1e-6,1)**(1/2.4)-.055)
q=lambda x:(np.clip(x,0,1)*255+.5).astype(np.uint8)
A=Image.fromarray(np.dstack([q(sr(c)),q(a)]),'RGBA')
N=Image.fromarray(np.dstack([q(nx*.5+.5),q(ny*.5+.5),q(ao)]),'RGB')
import os;o='../site/tex/'
# alpha as its own picture beside the colour would cost a file: the colour is stored whole (exact), so alpha never bleeds
A.save(o+'portos_a.webp',quality=86,method=6,exact=True,alpha_quality=80);N.save(o+'portos_b.webp',quality=88,method=6)
Image.merge('RGBA',[*A.convert('RGB').resize((1024,512),Image.LANCZOS).split(),A.getchannel('A').resize((1024,512),Image.LANCZOS)]).save(o+'portos_a_s.webp',quality=86,method=6,exact=True,alpha_quality=80);N.resize((1024,512),Image.LANCZOS).save(o+'portos_b_s.webp',quality=88,method=6)
for f in sorted(os.listdir(o)):print(f,os.path.getsize(o+f)//1024,'KB')
# a look at it, lit from the upper left, in green
L=np.array([-.45,.55,.70]);nz=np.sqrt(np.clip(1-nx*nx-ny*ny,0,1));sh=np.clip(nx*L[0]+ny*L[1]+nz*L[2],0,1)*1.1*ao+.25*ao
g=np.array([.015,.15,.115]);k=a[...,None];p=(c*(1-k)*np.where((k>.05),.75,1)+c*g*k)*sh[...,None]*1.6
Image.fromarray(q(sr(p))).save('/root/w/tex.png')
