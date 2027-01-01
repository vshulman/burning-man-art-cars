# The two layers of the playa, made from scratch (no photo in them), seamless: cracked crust and loose dust.
# python3 tex.py <out folder> -> ground.webp: one grey picture, 3 x 2 panes of 1024: height-shade, slope x, slope y; crust on top, dust below
import sys,numpy as np
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter,map_coordinates
from PIL import Image
N=2048;O=1024;out=sys.argv[1];rs=np.random.RandomState(11)
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def fbm(f0,f1,s,beta=1.):   # seamless noise with waves between f0 and f1 per tile, mean 0, deviation 1
    r=np.random.RandomState(s);f=np.fft.fftfreq(N)*N;k=np.hypot(*np.meshgrid(f,f));a=np.where((k>=f0)&(k<=f1),1/np.maximum(k,1)**(1+beta*.5),0)
    z=np.fft.ifft2(np.fft.fft2(r.randn(N,N))*a).real;return (z-z.mean())/z.std()
Y,X=np.mgrid[0:N,0:N]/N
def cells(n,jit,warp,s):    # distance to the border between the two nearest plates, and who they are
    r=np.random.RandomState(s);g=np.stack(np.meshgrid(np.arange(n),np.arange(n)),-1).reshape(-1,2)
    P=(g+.5+np.array([.5,0])*(g[:,1:]%2)+(r.rand(n*n,2)-.5)*jit)/n%1.;P=P[r.rand(n*n)>.20]
    T=np.concatenate([P+[i,j] for i in(-1,0,1) for j in(-1,0,1)]);I=np.tile(np.arange(len(P)),9)
    q=np.stack([X+warp[0],Y+warp[1]],-1).reshape(-1,2);d,i=cKDTree(T).query(q,k=3,workers=-1)
    A,B,C=T[i[:,0]],T[i[:,1]],T[i[:,2]];e=lambda a,b:(((a+b)/2-q)*(b-a)).sum(1)/np.linalg.norm(b-a,axis=1)
    sh=lambda v:v.reshape(N,N);a,b,c=(I[i[:,k]] for k in range(3))
    h=lambda a,b:np.modf(np.abs(np.sin(np.minimum(a,b)*12.9898+np.maximum(a,b)*78.233)*43758.5453))[0]
    return sh(e(A,B)),sh(h(a,b)),sh(e(A,C)),sh(h(a,c)),sh(a),P,sh((q-A)[:,0]),sh((q-A)[:,1])
mm=1/4170.   # a tile is 4.17 m
wb=[fbm(3,40,s)*9*mm+fbm(40,300,s+5)*1.7*mm for s in(1,2)]
n=36;d1,h1,d2,h2,id1,P,lx,ly=cells(n,.93,wb,3)
fine=fbm(120,900,20,.4);mid=fbm(25,160,21);big=fbm(2,9,22)
# each border has its own width: some gape, some are hairlines, some never opened, so plates stay joined
wid=lambda h:np.where(h<.16,-.5,.8+6.4*h**1.7)*mm*np.clip(1+.55*fbm(8,40,23)+.18*mid,.12,2)
c1=np.minimum(d1-wid(h1),d2-wid(h2))/mm               # mm to the nearest open crack edge, below 0 inside
depth=np.clip(.25+h1*.9,0,1)
# thin cracks inside the plates that run dry half way
e1,g1,e2,g2,_,_,_,_=cells(83,.95,[fbm(6,60,s)*7*mm+fbm(60,400,s+5)*2*mm for s in(31,32)],7)
hair=np.minimum(np.where(g1>.52,e1,9),np.where(g2>.52,e2,9))/mm;hm=ss(-.1,.9,fbm(6,60,41))
r=np.random.RandomState(5);tone=r.randn(n*n)[id1];tx=r.randn(n*n)[id1];ty=r.randn(n*n)[id1];lift=r.rand(n*n)[id1]
# plates: rims curl up a little, edges crumble, every plate sits at its own angle
H=np.where(c1>0,0,0.)+5.*lift+(tx*lx+ty*ly)/mm*.030+1.0*ss(34,6,c1)*lift-4.5*np.exp(-np.maximum(c1,0)/3.2)
H+=.85*mid+.32*fine*(1+.8*ss(20,0,c1))
H-=1.9*ss(2.3,.2,hair)*hm*ss(0,6,c1)
deep=ss(1.5,-2.8,c1)*depth;H=H*(1-deep)+(-15*depth+1.6*fine+1.2*mid)*deep
# flakes and crumbs lying about
def crumbs(n,lo,hi,s,keep):
    r=np.random.RandomState(s);p=r.rand(n,2);R=(lo+(hi-lo)*r.rand(n)**3)*mm;T=np.concatenate([p+[i,j] for i in(-1,0,1) for j in(-1,0,1)]);R9=np.tile(R,9)
    w=fbm(150,700,s+1,.5)*.9*mm;d,i=cKDTree(T).query(np.stack([X+w,Y+w.T],-1).reshape(-1,2),workers=-1);d=d.reshape(N,N);rr=R9[i].reshape(N,N)
    return np.sqrt(np.clip(1-(d/rr)**2,0,1))*rr/mm*.8*keep
cr=crumbs(5200,2.5,8,51,ss(-.2,1.2,fbm(4,30,52)));H+=cr
ao=lambda h,s,k:np.clip(1+(h-gaussian_filter(h,s,mode='wrap'))*k,.0,1.35)
def slope(h,g):             # slope in real units (mm per mm), N px = 4170 mm
    px=4170/N;gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*px);gy=(np.roll(h,-1,0)-np.roll(h,1,0))/(2*px);return gx*g,gy*g
ca=(.80+.042*tone+.028*big+.026*mid+.020*fine)*ao(H,7,.030)*ao(H,2.5,.040);ca*=1-.58*deep;ca*=1-.30*ss(2.2,.2,hair)*hm
# dust: soft heaps, old scuffs half blown over, crumbs, and fine ripples only here and there
D=11*fbm(2,10,60,2.)+2.6*fbm(10,60,61,1.2)+.55*fbm(60,300,62)+.20*fbm(300,800,63,0.)
wv=fbm(2,14,64,1.6);rp=np.sin(2*np.pi*(44*Y+9*X+1.1*wv+.10*fbm(14,50,65)));D+=1.15*(rp-.35*rp**2)*ss(.5,1.5,fbm(2,8,66,1.5))
def tread(x,y,a,L,w,pit,dp,s):   # a faded tyre print: soft trough, knobs, ridge of dust on both sides
    c,sn=np.cos(a),np.sin(a);dx=(X-x+.5)%1-.5;dy=(Y-y+.5)%1-.5;u=(dx*c+dy*sn)/mm;v=(-dx*sn+dy*c)/mm+14*np.sin(u/420+s);k=ss(L,L*.55,np.abs(u))
    return k*(-dp*ss(w,w*.72,np.abs(v))*(1+.45*np.sin(u*2*np.pi/pit)*np.sign(np.sin(v*2*np.pi/(w*.8)+.4)))+dp*.55*np.exp(-((np.abs(v)-w*1.12)/(w*.20))**2))
fr=ss(-.7,.7,fbm(5,40,70))
for i in range(15):r=rs;bike=i<11;D+=fr*tread(r.rand(),r.rand(),r.rand()*6.3,500+r.rand()*900,24 if bike else 85,21 if bike else 46,(2.1 if bike else 3.0)*(.45+.55*r.rand()),r.rand()*6)
for i in range(13):         # shoes
    x,y,a=rs.rand(),rs.rand(),rs.rand()*6.3;c,sn=np.cos(a),np.sin(a);dx=(X-x+.5)%1-.5;dy=(Y-y+.5)%1-.5;u=(dx*c+dy*sn)/mm;v=(-dx*sn+dy*c)/mm
    w=44-9*ss(30,-60,u)+5*np.sin(u/50);q=np.maximum(np.abs(u)/142,0)**3+(np.abs(v)/w)**3;D+=fr*(.5+.5*rs.rand())*(-2.6*ss(1.25,.45,q)*(1+.3*np.sin(u/4.2))+1.2*np.exp(-((q-1.55)/.6)**2))
dc=crumbs(9000,1.8,7,81,ss(-.6,1.1,fbm(3,26,82)));D+=dc
da=(.80+.020*fbm(2,12,90)+.010*fbm(200,800,91,0.))*ao(D,9,.022)*ao(D,2.5,.045)
half=lambda a:a.reshape(O,2,O,2).mean((1,3))
enc=lambda g:np.clip(127.5+127.5*np.tanh(g)*1.,0,255)   # slope -> half..half
pan=[]
for a,h,sc in((ca,H,.95),(da,D,1.)):
    a=a*(.80/a.mean());gx,gy=slope(gaussian_filter(h,.8,mode='wrap'),sc);print('shade',a.min(),a.max(),'slope',np.abs(gx).mean(),np.percentile(np.abs(gx),99));pan.append([half(a)/1.15*255,half(enc(gx)),half(enc(gy))])
im=Image.fromarray(np.clip(np.vstack([np.hstack(p) for p in pan]),0,255).round().astype('uint8'));im.save(out+'/ground.png');im.convert('RGB').save(out+'/ground.webp',quality=int(sys.argv[2]) if len(sys.argv)>2 else 60,method=6)
# what it looks like with a low sun, for a look by eye
def lit(a,gx,gy,t):
    n=1/np.sqrt(1+gx*gx+gy*gy);L=np.array([-.72,-.45,.52]);s=np.clip((-gx*L[0]-gy*L[1]+L[2])*n,0,None)/.52;return np.clip(a[...,None]*(s*.8+.3)[...,None]*np.array(t),0,1)
v=[]
for p,t in zip(pan,([.80,.78,.74],[.84,.79,.71])):
    i=lambda z:np.arctanh(np.clip((z-127.5)/127.5,-.99,.99));v.append(lit(p[0]/255*1.15,i(p[1]),i(p[2]),t))
Image.fromarray((np.hstack(v)*255).astype('uint8')).save(out+'/look.jpg',quality=92)
