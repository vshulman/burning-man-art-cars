# textures of the two bicycles, all drawn by numbers. 1024 px = 0.5 m on paint and metal, so chips are a few mm
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
rg=np.random.default_rng(11);N=1024
lin=lambda c:np.where(np.array(c)/255<=.04045,np.array(c)/255/12.92,((np.array(c)/255+.055)/1.055)**2.4)
def noise(sy,sx=None): m=gaussian_filter(rg.standard_normal((N,N)),(sy,sx or sy),mode='wrap');return m/m.std()
sm=lambda x,a,b:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
def ff(s,p=.72,ay=1,ax=1):
    r=0;w=1
    while s>.6:r=r+noise(s*ay,s*ax)*w;w*=p;s/=2.1
    return r/r.std()
mix=lambda c,col,k:c+(np.array(col)-c)*np.clip(k,0,1)[...,None]
flat=lambda c,n=0:np.broadcast_to(lin(c),(N,N,3))*np.exp(np.asarray(n)*np.ones((N,N)))[...,None]
def nrm(h,k):
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;n=np.stack([-gx,gy,np.ones_like(h)],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True);return n*.5+.5
def save(name,c,r,m,h,k):
    e=np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-6)**(1/2.4)-.055)
    f=lambda a,n,q=90:Image.fromarray((np.clip(a,0,1)*255+.5).astype('uint8')).save('tex/'+n+'.jpg',quality=q)
    f(e,name+'_c');f(np.stack([np.ones((N,N)),r,m],-1),name+'_orm');f(nrm(h,k),name+'_n',92)
fine=noise(.8)*.6+noise(1.8)*.5;big=ff(120);dustc=lin((188,172,148))
def enamel(name,col,deep,wear,dust,scr,metal=0.):
    chip=ff(34);edge=ff(9);fade=ff(90);s1=ff(7,.7,.35,9);s2=ff(7,.7,9,.35)
    c=flat(col,fade*.07+fine*.025);c=mix(c,lin(deep),sm(fade-big*.4,.2,1.8)*.35)
    c=mix(c,lin(col)*1.25+.03,sm(ff(50),.9,2.0)*.35)                     # chalky, sunburnt
    K=chip+edge*.33+fine*.10+wear;h=np.zeros((N,N))
    halo=sm(K,1.0,1.55);c=mix(c,lin((138,84,48)),halo*.50*(1-sm(-wear,.25,.6)))         # rust creeping under the edge
    prim=sm(K,1.50,1.56);c=mix(c,lin((96,92,88)),prim);rust=sm(K+fine*.12,1.60,1.82);c=mix(c,lin((98,52,30))*np.exp(ff(6)*.25)[...,None],rust);c=mix(c,lin((58,34,24)),sm(K,2.1,2.9)*.7)
    sc=np.maximum(sm(s1,2.45,2.85),sm(s2,2.6,3.0))*scr;c=mix(c,lin((170,160,150)),sc*.55)
    d=sm(noise(40)*.45+ff(26)*.28+fine*.35+big*.5,-1.1,2.1)*dust;c=mix(c,dustc,d)
    h=-prim*.5-rust*.1+rust*ff(3)*.35-sc*.3+fine*.03+d*.12
    r=.33+.10*sm(fade,-1,1.5)+.05*fine*.3;r=r+(.88-r)*np.maximum(rust,d*.95)+prim*(1-rust)*.15;m=metal*(1-rust)*(1-d)+.35*prim*(1-rust);save(name,c,np.clip(r,.2,1),np.clip(m,0,1),h,3.2)
enamel('bkred',(150,44,38),(104,30,30),-.02,.52,1.)
enamel('bkcream',(214,206,188),(188,176,152),-.95,.42,.5)
# old chrome: bright, clouded, peppered with rust pits
def metalt(name,base,pit,cloud,rough,dust,m0):
    p=ff(5,.8);b=ff(40);c=flat(base,fine*.03+b*.05);k=p+b*.55+pit;pi_=sm(k,1.55,1.95);c=mix(c,lin((126,76,44)),sm(k,1.0,1.9)*.55);c=mix(c,lin((84,46,28)),pi_)
    cl=sm(ff(60)+fine*.2,0,1.8)*cloud;c=mix(c,lin((120,116,110)),cl*.5);d=sm(ff(24)*.6+fine*.5,-.2,1.9)*dust;c=mix(c,dustc,d)
    r=rough+cl*.25;r=r+(.9-r)*np.maximum(pi_,d);m=m0*(1-pi_*.85)*(1-d*.95);save(name,c,np.clip(r,.08,1),m,-pi_*.5+pi_*ff(3)*.4+fine*.02,3.)
metalt('bkchrome',(214,212,208),.32,.7,.16,.34,1.)
metalt('bkrust',(122,92,70),1.35,.6,.5,.45,.8)
metalt('bkalu',(150,150,150),-1.2,.5,.36,.36,.9)
def blackp(name,col,rough,dust,gr):
    c=flat(col,fine*.06);d=sm(noise(30)*.5+ff(22)*.25+fine*.35+big*.35,-1.2,2.3)*dust;c=mix(c,dustc,d);g=ff(3)*gr;save(name,c,np.clip(rough+.3*d+.05*fine,.2,1),np.zeros((N,N)),g*.25+d*.1,2.4)
blackp('bkblack',(25,25,26),.44,.20,.25)
# tyre: u runs around the wheel (1 = 16 blocks), v across the tread from wall to wall. Dust sits in the grooves and on the walls
def tyre(name,rows,wall):
    v,u=np.mgrid[0:N,0:N]/N;h=np.zeros((N,N));t=(v-.5)*2
    tr=sm(-np.abs(t),-.66,-.60)
    a=u*16
    ce=np.maximum(0,1)*(sm(np.abs(((a+.25*np.sign(t))%1)-.5),.05,.10)*sm(np.abs(t),.03,.06)*sm(-np.abs(t),-.22,-.19))
    md=sm(np.abs(((a+.5+t*1.6*np.sign(t))%1)-.5),.07,.12)*sm(np.abs(t),.25,.28)*sm(-np.abs(t),-.43,-.40)
    sh=sm(np.abs(((a+t*.8*np.sign(t))%1)-.5),.08,.13)*sm(np.abs(t),.46,.49)*sm(-np.abs(t),-.65,-.62)
    kn=np.maximum(np.maximum(ce,md),sh);h=kn*1.;rib=sm(np.abs(t),.70,.74)*(.5+.5*np.sin(np.abs(t)*150))*.12;h=h+rib
    c=flat((36,34,33),fine*.08);d=.30+.45*sm(ff(20)*.5+fine*.4,-.8,1.6);dd=np.where(np.abs(t)<.66,(1-kn)*.90+kn*d*.55,.25+d*.7);c=mix(c,dustc*.95,dd)
    save(name,c,np.clip(.82+.15*dd,0,1),np.zeros((N,N)),gaussian_filter(h,1.6,mode='wrap')*.9+fine*.02,6.)
tyre('bktyre',1,1)
# faux leather seat and the grips: fine grain with rubbed, dusty spots
def hide(name,col,worn,dust,g):
    cell=ff(4,.5);c=flat(col,ff(70)*.05+cell*.025);c=mix(c,lin(worn),sm(ff(50)+fine*.3,.5,1.9)*.5);d=sm(noise(34)*.5+ff(26)*.25+fine*.35-cell*.2,-1.,2.2)*dust;c=mix(c,dustc,d);save(name,c,np.clip(.5+.35*d+.05*cell,.3,1),np.zeros((N,N)),cell*g,2.2)
hide('bktan',(124,70,38),(158,104,64),.26,.10)
# milk crate plastic, sun-bleached
hide('bkcrate',(186,44,78),(214,112,128),.44,.06)
# hub motor and plastic covers use bkblack. Woven strap / bungee

metalt('bkrim',(190,184,176),.95,.9,.26,.5,.95)
