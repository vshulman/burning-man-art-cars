# hammered aluminium (raised pebbles) for El Pulpo Magnifico, tiles seamlessly
import numpy as np; from PIL import Image
N=1024; rs=np.random.default_rng(5); C=26
gx,gy=np.meshgrid(np.arange(C),np.arange(C)); pts=np.stack([gx+rs.random((C,C))*.8+.1,gy+rs.random((C,C))*.8+.1],-1); rad=.42+.30*rs.random((C,C)); hh=.5+.5*rs.random((C,C))
Y,X=np.mgrid[0:N,0:N]/N*C; ix,iy=X.astype(int),Y.astype(int); H=np.zeros((N,N))
for dx in(-1,0,1):
    for dy in(-1,0,1):
        a,b=(ix+dx)%C,(iy+dy)%C; p=pts[b,a]; ox=X-(p[...,0]-a+ix+dx); oy=Y-(p[...,1]-b+iy+dy); d=np.clip(1-(ox**2+oy**2)/rad[b,a]**2,0,1); H=np.maximum(H,hh[b,a]*np.sqrt(d+1e-6)*np.minimum(1,d*3))
def lo(k,s):
    r=np.random.default_rng(s); f=np.fft.fftfreq(N)*N; q=np.hypot(*np.meshgrid(f,f)); w=np.fft.fft2(r.standard_normal((N,N)))*(q>0)*(q<k)/np.maximum(q,1)**1.2; o=np.fft.ifft2(w).real; return o/o.std()
m,f,g=lo(14,1),lo(160,2),np.random.default_rng(9).standard_normal((N,N))
gxn=(np.roll(H,-1,1)-np.roll(H,1,1))*9; gyn=(np.roll(H,-1,0)-np.roll(H,1,0))*9; n=np.stack([-gxn,gyn,np.ones_like(H)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True)
sv=lambda n_,a,q=86:Image.fromarray(np.uint8(np.clip(a,0,1)*255+.5)).save('tex/'+n_,quality=q)
sv('aluham_n.jpg',n*.5+.5,90); v=.60+.20*H+.025*m+.012*g; sv('aluham_c.jpg',v[...,None]*np.array([1.03,1.02,.99])); sv('aluham_orm.jpg',np.stack([np.ones_like(H),np.clip(.40-.10*H+.04*m+.02*f,.2,.7),np.full_like(H,.94)],-1))
# paler, dustier sheet aluminium and galvanised tube for this car only (photo 01 reads almost white in sun)
b=lo(8,3); sp=lo(300,4); st=lo(40,6)
v=.90+.03*b+.035*m+.02*f+.012*g; c=v[...,None]*np.array([1.0,.99,.965]); k=np.clip((st-1.1)*.5,0,1)[...,None]; c=c*(1-k)+k*np.array([.60,.57,.52])
sv('alumag_c.jpg',c); sv('alumag_orm.jpg',np.stack([np.ones_like(H),np.clip(.42+.05*m+.05*f+.12*k[...,0],.25,.8),np.clip(.74-.35*k[...,0],0,1)],-1))
h=lo(60,7)*.6+sp*.12; nx=(np.roll(h,-1,1)-np.roll(h,1,1))*.55; ny=(np.roll(h,-1,0)-np.roll(h,1,0))*.55; n=np.stack([-nx,ny,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); sv('alumag_n.jpg',n*.5+.5,88)
v=.80+.16*H+.025*m+.012*g; sv('aluham_c.jpg',v[...,None]*np.array([1.0,.99,.965])); sv('aluham_orm.jpg',np.stack([np.ones_like(H),np.clip(.46-.12*H+.04*m+.02*f,.2,.7),np.full_like(H,.76)],-1))
