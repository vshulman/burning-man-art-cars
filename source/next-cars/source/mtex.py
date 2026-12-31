# Maria del Camino: one flat picture for the whole skin (5.5 m square, metres = pixels/PX). The drilled holes are not in the picture: the page draws them (nextcars.js, marO).
# marface: the hood panel; its alpha channel holds the portrait, brighter = bigger holes
import numpy as np
from PIL import Image,ImageDraw,ImageOps
from scipy.ndimage import gaussian_filter,map_coordinates
rg=np.random.default_rng(4); N=2048; HM=5.5; PX=N/HM
lin=lambda c:np.where(np.array(c)/255<=.04045,np.array(c)/255/12.92,((np.array(c)/255+.055)/1.055)**2.4)
def noise(sy,sx=None,n=N): m=gaussian_filter(rg.standard_normal((n,n)),(sy,sx or sy),mode='wrap');return m/m.std()
fr=lambda s:noise(s)*.5+noise(s/2.3)*.3+noise(s/5)*.25+noise(s/11)*.15
sm=lambda x,a,b:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
v,u=np.mgrid[0:N,0:N]/PX
SL=(0,5.42,.02,1.12); SR=(0,5.42,1.17,2.27); HO=(0,2.0,2.32,4.52); TG=(2.15,4.35,2.32,3.02); RO=(2.15,3.35,3.10,4.80); AL=(4.40,5.5,2.32,3.02); DK=(3.4,5.5,3.10,5.5)
inn=lambda R:(u>=R[0])&(u<R[1])&(v>=R[2])&(v<R[3])
def mixc(c,col,k): return c+(np.array(col)-c)*np.clip(k,0,1)[...,None]
flat=lambda col,*n:np.broadcast_to(lin(col),(N,N,3))*np.exp(sum(n))[...,None]
f1=fr(60); f2=fr(24); f3=noise(3,22)*.6+noise(2,9)*.5; f4=fr(9); f5=noise(1.2)*.6+noise(3)*.5; drip=noise(26,3)*.7+noise(9,2)*.5; f6=fr(40); scr=noise(.8,14); f7=fr(14)
steel=(138,132,127); rust=(104,70,52); dkr=(66,50,46); dk=(56,54,56); dust=(176,166,148); mar=(88,52,52)
def ff(s0,ax=1,ay=1,p=.72): # ragged at every size, as worn paint is
    r=0; k=s0; w=1
    while k>.55: r=r+noise(k*ay,k*ax)*w; w*=p; k/=2.1
    return r/r.std()
CH=ff(46); GR=ff(30); CK=ff(12,3.4,.6)*.8+ff(5,3.,.7)*.6; CV=ff(12,.55,3.2); RB=ff(22,.6,2.6); zone=noise(90)*.7+noise(45)*.5; fine=noise(.8)*.6+noise(1.7)*.5
def grit(t,chalk=1.,grime=1.,rst=1.,down=1.): # what makes the real skin rough: ragged grime, rust that bleeds down, chalky scuffs along and down the body
    t=mixc(t,lin((46,40,38)),sm(GR+zone*.35,.95,1.55)*.70*grime); t=mixc(t,lin((112,68,44)),sm(RB+zone*.25-GR*.2,1.05,2.0)*.60*rst*down); t=mixc(t,lin((92,52,37)),sm(GR*.55-CH*.7+fine*.25,1.45,1.75)*.8*rst)
    t=mixc(t,lin((206,200,188)),sm(CK-zone*.55,1.15,2.3)*.50*chalk); t=mixc(t,lin((198,192,180)),sm(CV+zone*.45,1.5,2.5)*.42*chalk); return t*np.exp(fine*.13+GR*.05)[...,None]
# chipped paint: base colour, worn to steel on edges, rust in the chips, dust on top
def paint(col,col2,wear):
    t=flat(col,f1*.10,f4*.05); t=mixc(t,lin(col2),sm(f2+f3*.3,-.2,1.6)*.75); K=CH+f5*.15+wear
    t=mixc(t,lin(col)*1.5+.05,sm(K,.80,1.05)*.35); t=mixc(t,lin(dust),sm(f6+drip*.6,.5,1.9)*.42); t=mixc(t,lin(steel)*.75,sm(K,1.12,1.20)); t=mixc(t,lin(rust),sm(K+fine*.2,1.35,1.75)*.85); t=mixc(t,lin(dkr),sm(scr+f2*.4,2.2,2.9)*.55); return t
def bare(base,r,m_,tealk,tealc):
    t=flat(base,f2*.14,f4*.08,f5*.05); t=mixc(t,lin(rust),sm(f1*.8+f4*.35+drip*.25,.25-r,1.25-r)*.70); t=mixc(t,lin(mar),sm(f6*.9+f7*.4,.7-m_,1.2-m_)*.75)
    t=mixc(t,lin(dk),sm(f2*.8-f1*.5+f5*.3,.75,1.7)*.65); t=mixc(t,lin(tealc),sm(-f1*.5+f7*.6+f3*.55+tealk,1.15,1.40)*.85); t=mixc(t,lin((186,182,176)),sm(scr*.7+f7*.6,1.7,2.3)*.45); t=mixc(t,lin(dust),sm(f6*.6+drip*.5,.9,2.2)*.35); return t
c=bare(steel,0,0,-.4,(94,176,162))
# left: pale turquoise fender, then a bare grey body, a brown panel behind the seam, brighter rust low down
m=inn(SL); w=v-SL[2]; e1=1.62+.004*f5; 
tl=paint((118,170,156),(80,146,134),-.50); br=bare((146,138,132),.05+.25*np.exp(-((u-2.0)/.22)**2),-.5,-.25+.5*np.exp(-((w-.33)/.05)**2),(104,176,160)); tl=grit(tl,.75,.35,.8); br=grit(br,1.2,.8,1.); c[m&(u<e1)]=tl[m&(u<e1)]; c[m&(u>=e1)]=br[m&(u>=e1)]
# right: blue as far as the back of the door, then dark rust, maroon, blue scraps
m=inn(SR); w=v-SR[2]; e2=2.76+.004*f5; bl=paint((46,104,122),(34,82,102),-.25); lo=sm(w,.60,.80); bl=mixc(bl,lin((72,54,48)),lo*sm(f7+f5*.4+(w-.7)*6,.2,1.0)*.8); bl=mixc(bl,lin((46,86,98)),sm(-(u-1.15)*4,-.5,.6)*.45)
bk=bare((60,57,62),-.05,.30,.25*np.exp(-((w-.32)/.10)**2)*2-.15,(56,124,150)); bk=mixc(bk,lin((40,56,80)),sm(-CH*.8+f2*.5,.55,.80)*.8); bk=mixc(bk,lin((84,40,44)),sm(GR*.7-f2*.7,.55,.80)*.8); bk=mixc(bk,lin((58,134,146)),sm(-GR*.9+f1*.4+fine*.1,1.35,1.55)*.85); bk=grit(bk*np.array([.62,.72,.84]),.75,1.1,.12,.4); bl=grit(bl,.40,1.1,.45); c[m&(u<e2)]=bl[m&(u<e2)]; c[m&(u>=e2)]=bk[m&(u>=e2)]; k=m&(np.abs(u-2.66)<.10)&(u<e2+.2); c[k]=mixc(c,lin(mar),sm(f7+f5*.4,-.6,.6)*np.where(u>=e2,.8,0))[k]
# hood: blue at the nose, bare and dusty towards the windscreen, bands running back
m=inn(HO); y=v-3.42; h=paint((46,128,144),(38,104,120),.1); gr=bare((156,146,136),-.1,-.6,-.3,(94,170,160)); band=np.sin(y*21+f1*.4)*.5+.5; k=sm(u-.42+f1*.10+(band-.5)*.55,-.05,.75); h=mixc(h,lin((58,62,64)),sm(band,.15,.75)*.6*(1-sm(u,1.1,1.45)*0)); h=gr+(h-gr)*k[...,None]
gn=paint((70,158,140),(120,182,168),0); ed=.60+.30*sm(.75-u,0,.75); fe=sm(y,ed-.008,ed+.008); h=h+(gn-h)*fe[...,None]; lb=paint((52,130,148),(70,140,150),.1); fe2=sm(-y,.74,.77); h=h+(lb-h)*fe2[...,None]; h=mixc(h,lin(dust),sm(u*-1+.55+f6*.12,0,.5)*.35); h=mixc(h,lin((40,112,126)),sm(u,1.44,1.50)*(1-sm(f7+f5*.4,1.0,1.4)*.6)*(1-fe)); h=grit(h,.9,.8,.8); c[m]=h[m]
m=inn(TG); t=bare((128,126,128),-.35,-.8,-.5,(70,150,150)); sp=sm(f5*1.0+noise(.9)*.7,1.0,1.8); t=mixc(t,lin((196,194,190)),sp*.55); t=mixc(t,lin((56,54,56)),sm(-f5-noise(1.5)*.6,.9,1.8)*.55); t=grit(t,1.2,1.1,.4); c[m]=t[m]
m=inn(RO); t=flat((128,98,78),f2*.16,f5*.08); t=mixc(t,lin(dkr),sm(f1+f4*.5,.3,1.5)*.7); t=mixc(t,lin(steel),sm(scr+f7*.4,1.5,2.3)*.4); c[m]=t[m]
m=inn(AL); t=flat((198,197,194),f2*.05,scr*.05,noise(1,40)*.05); t=mixc(t,lin((120,112,104)),sm(f7+f5*.5,.8,1.8)*.55); t=mixc(t,lin((92,72,58)),sm(f4+f5*.4,1.6,2.2)*.6); c[m]=t[m]
m=inn(DK); t=flat((74,64,58),f2*.2,f5*.1); t=mixc(t,lin(rust),sm(f1+f4*.6,.4,1.4)*.6); t=mixc(t,lin(dust),sm(f6+drip*.3,1.0,2.4)*.35); c[m]=t[m]
# panel seams
def line(k,a=.5): global c; c=c*(1-a*np.clip(k,0,1))[...,None]
LN=lambda x,wd:np.exp(-(x/wd)**2)
line(inn(SL)*LN(u-1.62,.005),.7); line(inn(SR)*LN(u-2.76,.005),.7); line(inn(SR)*LN(u-1.40,.004),.7); line((inn(SL))*LN(u-2.80,.004),.6)
for R in(SL,SR): line(inn(R)*(u<4.9)*LN(v-R[2]-.405,.006),.25)
c=np.clip(c*1.06+.004,0,1); enc=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-6)**(1/2.4)-.055); s0=enc(c)
Image.fromarray((s0*255+.5).clip(0,255).astype('uint8')).save('tex/marhide_c.jpg',quality=90)
# curved gap between hood and left fender
s0=enc(np.clip(c,0,1)); s0[inn(HO)&(np.abs(y-ed)<.006)&(u<1.46)]*=.25; s0[inn(HO)&(np.abs(-y-.755)<.005)&(u<1.46)]*=.3; Image.fromarray((s0*255+.5).clip(0,255).astype('uint8')).save('tex/marhide_c.jpg',quality=90)
# ---- portrait
from marport import portrait # drawn by hand, no photo is read
FW,FH=768,1024; vv,uu=np.mgrid[0:FH,0:FW]; fu=.12+(uu+.5)/FW*1.10; fy=-.76+(vv+.5)/FH*1.52
T=gaussian_filter(np.where(np.abs(fy)>.76*.93,.12,portrait()),2)
col=np.stack([map_coordinates(s0[...,k],[(3.42+fy)*PX,fu*PX],order=1) for k in range(3)],-1); Image.fromarray(np.dstack([col*255+.5,(.1+.9*T)*255]).clip(0,255).astype('uint8'),'RGBA').save('tex/marface_c.png')
# ---- small tiles
n=512
def small(base,amt,nm,k2=None,k3=None):
    q=np.broadcast_to(lin(base),(n,n,3))*np.exp(noise(30,n=n)*amt+noise(5,n=n)*amt*.6+noise(1,n=n)*.05)[...,None]
    if k2: q=mixc(q,lin(k2),sm(noise(22,n=n)*.7+noise(7,n=n)*.5,.5,1.3)*.7)
    if k3: q=mixc(q,lin(k3),sm(noise(.8,9,n=n)*.7+noise(6,n=n)*.6,1.2,1.9)*.6)
    Image.fromarray((enc(np.clip(q,0,1))*255+.5).astype('uint8')).save(nm,quality=88)
small((196,172,126),.10,'tex/marfib_c.jpg',(166,134,88),(150,124,86)); small((76,54,45),.26,'tex/marrust_c.jpg',(40,33,32),(158,118,88)); small((104,96,86),.12,'tex/mardust_c.jpg',(146,132,114),(56,50,46))
# scuffed paint, white so that each part keeps its own colour: pale scratches, dust, dark grime
q=np.ones((n,n,3))*.86; q*=np.exp(noise(26,n=n)*.08+noise(3,n=n)*.05)[...,None]; q=mixc(q,(1.0,.97,.90),sm(noise(1.6,14,n=n)*.8+noise(14,n=n)*.6,1.0,1.4)*.9); q=mixc(q,(.42,.36,.28),sm(noise(16,n=n)*.7+noise(4,n=n)*.6,.75,1.1)*.8); q=mixc(q,(.10,.09,.08),sm(noise(.8,6,n=n)+noise(9,n=n)*.5,2.1,2.7)*.6)
Image.fromarray((enc(np.clip(q,0,1))*255+.5).astype('uint8')).save('tex/marpod_c.jpg',quality=88)
