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
def cells(n,jit,wx,wy,s,keep=1.,off=None):    # distance (mm) to the two nearest borders between plates, a number for each border, and the plate
    r=np.random.RandomState(s);g=np.stack(np.meshgrid(np.arange(n),np.arange(n)),-1).reshape(-1,2)
    P=(g+.5+np.array([.5,0])*(g[:,1:]%2)+(r.rand(n*n,2)-.5)*jit)/n%1.;P=P[r.rand(n*n)<keep]
    T=np.concatenate([P+[i,j] for i in(-1,0,1) for j in(-1,0,1)]);I=np.tile(np.arange(len(P)),9)
    q=np.stack([X+wx,Y+wy],-1)
    if off is not None:q=q+off
    q=(q%1.).reshape(-1,2);d,i=cKDTree(T).query(q,k=3,workers=-1)
    A,B,C=T[i[:,0]],T[i[:,1]],T[i[:,2]];e=lambda a,b:(((a+b)/2-q)*(b-a)).sum(1)/np.linalg.norm(b-a,axis=1)/mm
    sh=lambda v:v.reshape(N,N);a,b,c=(I[i[:,k]] for k in range(3))
    h=lambda a,b:np.modf(np.abs(np.sin(np.minimum(a,b)*12.9898+np.maximum(a,b)*78.233+s)*43758.5453))[0]
    return sh(e(A,B)),sh(h(a,b)),sh(e(A,C)),sh(h(a,c)),sh(a),sh((q-A)[:,0])/mm,sh((q-A)[:,1])/mm
mm=1/4170.   # a tile is 4.17 m
wx,wy=[(fbm(4,16,s,1.)*16+fbm(16,70,s+5,1.2)*6.5+fbm(70,420,s+9,.8)*2.0)*mm for s in(1,2)]
fine=fbm(120,900,20,.4);mid=fbm(25,160,21);big=fbm(2,9,22);run=fbm(7,45,23,1.);run2=fbm(10,60,24,1.)
# first the mud splits into big plates of very different sizes, then each plate splits again in its own way, so cracks end on older ones
n1=17;d1,h1,d2,h2,id1,lx,ly=cells(n1,1.15,wx,wy,3,.70)
r=np.random.RandomState(5);K=n1*n1;R1=lambda:r.rand(K)[id1]
off=np.stack([R1(),R1()],-1);split=R1()
e1,g1,e2,g2,id2,_,_=cells(36,1.1,wx*1.1,wy*1.1,7,.72,off)
q1,u1,q2,u2,id3,_,_=cells(88,1.1,wx*1.3,wy*1.3,9,.8,off*1.7+np.stack([id2*.137,id2*.731],-1))
# width along a crack: it swells, thins out, and the younger ones stop half way
w1=lambda h:(1.9+5.4*h**1.8)*np.clip(1+.5*run,.3,2.2)
w2=lambda h:(3.0*h**1.3+.5)*np.clip(.55+.75*run2+.9*(split-.45),-.6,1.7)
w3=lambda h:1.15*np.clip(h*1.5-.55+.55*run,-.5,1.)
c1=np.minimum(d1-w1(h1),d2-w1(h2));c2=np.minimum(e1-w2(g1),e2-w2(g2));c3=np.minimum(q1-w3(u1),q2-w3(u2))
# small pieces broken loose where cracks are wide
br=ss(.75,1.5,fbm(5,30,26))*ss(46,20,c1);c3=c3-br*1.3
edge=np.minimum(c1,c2);op1=ss(.9,-1.6,c1);op2=ss(.8,-1.3,c2)*.85;op3=ss(.9,-.6,c3)*.45
deep=np.maximum(np.maximum(op1,op2),op3)
tn=r.randn(K)[id1];t2=np.random.RandomState(8).randn(4000)[id2];tx,ty=r.randn(K)[id1],r.randn(K)[id1]
H=(tx*lx+ty*ly)*.016+1.5*t2*.5+.95*mid+.62*fbm(8,40,27)+.50*fine-1.6*np.exp(-np.maximum(edge,0)/4.5)
H=H-4.2*deep
# flakes and crumbs lying about
def crumbs(n,lo,hi,s,keep):
    r=np.random.RandomState(s);p=r.rand(n,2);R=(lo+(hi-lo)*r.rand(n)**3)*mm;T=np.concatenate([p+[i,j] for i in(-1,0,1) for j in(-1,0,1)]);R9=np.tile(R,9)
    w=fbm(150,700,s+1,.5)*.9*mm;d,i=cKDTree(T).query(np.stack([X+w,Y+w.T],-1).reshape(-1,2),workers=-1);d=d.reshape(N,N);rr=R9[i].reshape(N,N)
    return np.sqrt(np.clip(1-(d/rr)**2,0,1))*rr/mm*.8*keep
cr=crumbs(9000,2.2,11,51,ss(-.4,1.0,fbm(4,30,52)));H+=cr
ao=lambda h,s,k:np.clip(1+(h-gaussian_filter(h,s,mode='wrap'))*k,.0,1.35)
def slope(h,g):             # slope in real units (mm per mm), N px = 4170 mm
    px=4170/N;gx=(np.roll(h,-1,1)-np.roll(h,1,1))/(2*px);gy=(np.roll(h,-1,0)-np.roll(h,1,0))/(2*px);return gx*g,gy*g
st=fbm(6,50,28,1.3);st2=fbm(3,14,29,1.2)   # faint stains, where water stood last
ca=.80+.018*np.clip(tn,-1.6,1.6)+.020*t2+.030*st2-.075*ss(.5,1.7,st)+.030*mid+.040*fine;ca*=np.minimum(ao(H,7,.030),1.03)
ca*=1-.72*op1;ca*=1-.62*op2;ca*=1-.80*op3*(1-np.maximum(op1,op2));ca*=1-.10*np.exp(-np.maximum(edge,0)/7)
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
