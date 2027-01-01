# python3 churn.py <out folder>: the new close-up picture, by code only (no photo in it). Pale torn crust skin above, churned dust with tyre and shoe prints below. Same six grey panes as ground.webp.
import numpy as np,sys,os
from PIL import Image
from scipy.ndimage import gaussian_filter
out=sys.argv[1];O=2;S=1024;N=S*O;rs=np.random.RandomState(4)
Y,X=np.meshgrid((np.arange(N)+.5)/N,(np.arange(N)+.5)/N,indexing='ij');X=X.astype('f4');Y=Y.astype('f4')
fx=np.fft.fftfreq(N,1/N)[None,:];fy=np.fft.fftfreq(N,1/N)[:,None];fr=np.sqrt(fx*fx+fy*fy);fr[0,0]=1
def fbm(lo,hi,seed,b=1.,ax=1.,ay=1.):
    r=np.random.RandomState(seed);q=np.sqrt((fx*ax)**2+(fy*ay)**2);q[0,0]=1
    g=np.fft.fft2(r.randn(N,N))*np.where((q>=lo)&(q<=hi),q**(-1-b/1.),0);a=np.real(np.fft.ifft2(g));return ((a-a.mean())/a.std()).astype('f4')
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
mm=1/5000.
# ---- dust: a soft bed, then every wheel and shoe presses over what was there
D=7*fbm(2,9,1,1.2)+3.2*fbm(9,45,2,.9)+1.6*fbm(45,190,3,.5)+.7*fbm(190,800,4,.0)
calm=.12+.88*ss(-.55,.45,fbm(1.5,6,9,.8))
lump=np.clip(fbm(60,300,5,.3)-.6,0,3)*1.9;D+=lump*ss(-.6,.9,fbm(3,18,6))+5.5*np.clip(fbm(9,34,10,.6)-.1,0,3)*calm   # soft mounds
brk=np.clip(.74+.34*fbm(8,70,7,.6),.12,1);wear=fbm(25,220,8,.5)*1.8   # prints crumble unevenly
def stamp(x,y,a,L,w,pit,dep,bend,kind,k0=1.):
    global D
    c,s=np.cos(a),np.sin(a);dx=((X-x+.5)%1-.5)/mm;dy=((Y-y+.5)%1-.5)/mm;u=dx*c+dy*s;v=-dx*s+dy*c+bend*(u/1000)**2+14*np.sin(u/230+x*9)+bend*.5*np.sin(u/420+y*7);m=(np.abs(u)<L)&(np.abs(v)<w*2.2);u=u[m];v=v[m]
    e=ss(L,L*.62,np.abs(u))*(.72+.28*np.sin(u/270+y*40))*k0*brk[m]*calm[m];v=v+wear[m];av=np.abs(v);ins=ss(w*1.02,w*.84,av)
    if kind=='bike':kn=np.cos(2*np.pi*(u/pit+.9*av/w))*ss(w,w*.3,np.abs(av-w*.45)*1.6)+.7*np.cos(2*np.pi*u/(pit*.5))*(av<w*.2)
    else:kn=np.sign(np.cos(2*np.pi*(u/pit+.5*np.floor(v/(w*.42)))+v*.02))*.5*(np.abs((v/(w*.42))%1-.5)<.40)
    q=D[m];D[m]=q*(1-e*ins*.80)+e*(-dep*ins*(1-.42*kn)+dep*.95*np.exp(-((av-w*1.28)/(w*.26))**2)*(.65+.35*np.sin(u/47+x*30)))
def shoe(x,y,a,dep):
    global D
    x%=1;y%=1;dep*=.35+.65*calm[int(y*N)%N,int(x*N)%N]
    c,s=np.cos(a),np.sin(a);dx=((X-x+.5)%1-.5)/mm;dy=((Y-y+.5)%1-.5)/mm;u=dx*c+dy*s;v=-dx*s+dy*c;m=(np.abs(u)<230)&(np.abs(v)<120);u=u[m];v=v[m];w=45-5*ss(30,-60,u)+5*np.sin(u/50);q=(np.abs(u)/145)**4+(np.abs(v)/w)**4;i=ss(1.3,.5,q)*brk[m]
    D[m]=D[m]*(1-.85*i)-dep*i*(1+.12*np.sin(u/5.))+dep*.45*np.exp(-((q-2.6)/2.)**2)*(q>.9)
r=rs
def walk():   # a few steps in a row, slightly turning, left and right
    x,y=r.rand(2);a=r.rand()*6.283;t=r.randn()*.22;dp=7+5*r.rand()
    for i in range(r.randint(2,7)):
        o=(95 if i%2 else -95)+r.randn()*18;shoe(x-np.sin(a)*o*mm,y+np.cos(a)*o*mm,a+(.16 if i%2 else -.16)+r.randn()*.12,dp*(.75+.5*r.rand()));st=(520+r.randn()*70)*mm;x+=np.cos(a)*st;y+=np.sin(a)*st;a+=t
n=92
for i in range(n):
    a=r.rand()*6.283;k=.55 if i<n*.6 else 1
    if r.rand()<.10:stamp(r.rand(),r.rand(),a,1300+r.rand()*900,92,54,7*k,r.randn()*160,'car')
    else:stamp(r.rand(),r.rand(),a,800+r.rand()*1250,22+r.rand()*9,20+r.rand()*10,(7.5+5*r.rand())*k,(1 if r.rand()<.5 else -1)*(60+abs(r.randn())*300),'bike')
    if i%5<2:walk()
    if i%26==13:D=gaussian_filter(D,1.5,mode='wrap')+.35*fbm(200,800,90+i,0.)   # dust settles over older prints
D+=.55*fbm(260,900,60,0.)
# ---- crust skin: nearly flat, mottled, with flakes torn off and a few hair cracks
mot=fbm(5,60,20,.9);mot2=fbm(30,240,21,.6);fine=fbm(200,900,22,.1)
T=.25*mot+.62*mot2+.45*fbm(90,700,27,.5);fl=ss(.62,.95,T)                     # where the skin is gone
ck=np.abs(fbm(3,26,23,1.));hair=ss(.035,.0,ck)*ss(.3,1.1,fbm(2,8,24))
C=1.6*fbm(3,20,25,1.1)+.9*mot2+.55*fine-2.3*fl-1.0*hair
ao=lambda h,s,k:np.clip(1+(h-gaussian_filter(h,s,mode='wrap'))*k,.0,1.35)
def slope(h):
    px=5000/N;return (np.roll(h,-1,1)-np.roll(h,1,1))/(2*px),(np.roll(h,-1,0)-np.roll(h,1,0))/(2*px)
ca=(.80+.030*mot2+.022*fine+.030*fbm(4,30,26)-.095*fl-.05*hair)*ao(C,5,.03)
da=(.80+.018*fbm(4,40,30)+.012*fbm(200,800,31,0.))*ao(D,10,.018)*ao(D,2.5,.035)
half=lambda a:a.reshape(S,O,S,O).mean((1,3));enc=lambda g:127.5+127.5*np.tanh(g)
pan=[]
for a,h in((ca,C),(da,D)):
    a=a*(.80/a.mean());gx,gy=slope(gaussian_filter(h,.8,mode='wrap'));print('shade',a.min(),a.max(),'slope',np.abs(gx).mean(),np.percentile(np.abs(gx),99));pan.append([half(a)/1.15*255,half(enc(gx)),half(enc(gy))])
im=Image.fromarray(np.clip(np.vstack([np.hstack(p) for p in pan]),0,255).round().astype('uint8'));im.save(out+'/torn.png');im.convert('RGB').save(out+'/torn.webp',quality=32,method=6)
old=Image.open(os.path.dirname(os.path.abspath(__file__))+'/../ground.webp').convert('L');mix=im.copy();mix.paste(old.crop((0,0,3072,1024)),(0,0));mix.convert('RGB').save(out+'/cracks.webp',quality=32,method=6)
def lit(p,L,t):
    i=lambda z:np.arctanh(np.clip((z-127.5)/127.5,-.99,.99));gx,gy=i(p[1]),i(p[2]);L=np.array(L);L=L/np.linalg.norm(L);s=np.clip((-gx*L[0]-gy*L[1]+L[2])/np.sqrt(1+gx*gx+gy*gy),0,None)/L[2];return np.clip((p[0]/255*1.15)[...,None]*(s*.75+.25)[...,None]*np.array(t),0,1)
v=[lit(p,l,(.84,.79,.70)) for l in((-.6,-.4,.9),(-.8,-.5,.33)) for p in pan]
Image.fromarray((np.vstack([np.hstack(v[:2]),np.hstack(v[2:])])*255).astype('uint8')).save(out+'/look.jpg',quality=90)
