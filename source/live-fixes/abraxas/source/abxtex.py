# Abraxas's pictures, all drawn from noise and the car's own shape: satin copper cloth with ribs, seams, gathers, scuffs and playa dust.
# Needs out/abx_uv.pkl (abraxas.py writes it): where every spot of the picture sits on the car.
import numpy as np,pickle,math
from PIL import Image,ImageDraw,ImageFilter
from scipy.ndimage import gaussian_filter as G,distance_transform_edt as EDT,map_coordinates as MC,zoom
rg=np.random.default_rng(11); W,H=2048,1664; D=pickle.load(open('out/abx_uv.pkl','rb')); S5=D['SS']; pi=math.pi
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def raster(vs,fs,uv):   # position and direction of the cloth for each picture spot
    P=np.zeros((H,W,3),np.float32); N=np.zeros((H,W,3),np.float32); ok=np.zeros((H,W),bool); T=[(f[0],f[i],f[i+1]) for f in fs for i in range(1,len(f)-1)]; T=np.array(T)
    a,b,c=vs[T[:,0]],vs[T[:,1]],vs[T[:,2]]; n=np.cross(b-a,c-a); l=np.linalg.norm(n,axis=1); g=l>1e-9; T,n=T[g],n[g]/l[g,None]
    vn=np.zeros_like(vs); [np.add.at(vn,T[:,k],n*l[g,None]) for k in range(3)]; vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9
    px=np.stack([uv[:,0]*W,(1-uv[:,1])*H],1); e1,e2=px[T[:,1]]-px[T[:,0]],px[T[:,2]]-px[T[:,0]]; A=np.abs(e1[:,0]*e2[:,1]-e1[:,1]*e2[:,0])/2; k=np.clip((A*3+6).astype(int),6,4000); i=np.repeat(np.arange(len(T)),k); r=rg.random((len(i),2)); q=r.sum(1)>1; r[q]=1-r[q]; w=np.stack([1-r.sum(1),r[:,0],r[:,1]],1)
    f=lambda X:(X[T[i]]*w[...,None]).sum(1); p,m,u=f(vs),f(vn),f(px); o=np.argsort(np.abs(p[:,1])); x,y=np.clip(u[:,0].astype(int),0,W-1)[o],np.clip(u[:,1].astype(int),0,H-1)[o]; P[y,x]=p[o]; N[y,x]=m[o]; ok[y,x]=1; return P,N,ok
Pm=np.zeros((H,W,3),np.float32); Nm=np.zeros((H,W,3),np.float32); Z=np.zeros((H,W),np.uint8)
for k,(nm,vs,fs,uv) in enumerate(D['T']):
    P,N,ok=raster(vs,fs,uv); d,(iy,ix)=EDT(~ok,return_indices=True); m=(d<9)&(Z==0); Pm[m]=P[iy,ix][m]; Nm[m]=N[iy,ix][m]; Z[m]=k+1
X,Y,Q=Pm[...,0],np.abs(Pm[...,1]),Pm[...,2]; names=[t[0] for t in D['T']]; BD,HD,HP=[Z==names.index(n)+1 for n in('body','head','hump')]
def noi(sx,sy=None,seed=0):  # smooth noise over the sheet, in picture spots, mean 0, spread 1
    r=np.random.default_rng(seed); sy=sy or sx; f=max(1,int(min(sx,sy)/3)); a=G(r.standard_normal((H//f+2,W//f+2)),(sy/f,sx/f),mode='wrap'); a=zoom(a,f,order=1)[:H,:W] if f>1 else a[:H,:W]; return ((a-a.mean())/a.std()).astype(np.float32)
def n1(x,seed):   # noise along a line
    t=np.random.default_rng(seed).standard_normal(4096); i=np.floor(x).astype(int); u=x-i; u=u*u*(3-2*u); return t[i%4096]*(1-u)+t[(i+1)%4096]*u
ridge=lambda a:np.exp(-(a*1.5)**2)   # sharp folds with soft valleys
def folds(a,seed): return ridge(n1(a,seed))+.5*ridge(n1(a*2.1+9,seed+1))-.75
h=np.zeros((H,W),np.float32); dust=np.zeros((H,W),np.float32); dark=np.ones((H,W),np.float32); lite=np.zeros((H,W),np.float32)
# ------------------------------------------------ body
top,bot=S5[:,[0,1]],S5[:,[2,3]]; d=bot-top; L=np.linalg.norm(d,axis=1); nx,nz=-d[:,1]/L,d[:,0]/L   # side of every rib line
dist=np.stack([(X-top[i,0])*nx[i]+(Q-top[i,1])*nz[i] for i in range(len(L))],-1); i=np.clip((dist>0).sum(-1)-1,0,len(L)-2); da=np.take_along_axis(dist,i[...,None],-1)[...,0]; db=np.take_along_axis(dist,i[...,None]+1,-1)[...,0]; rib=i+np.clip(da/(da-db+1e-6),0,1); near=np.where(np.abs(da)<np.abs(db),da,db); ri=np.where(np.abs(da)<np.abs(db),i,i+1)
along=(X-top[i,0])*d[i,0]/L[i]+(Q-top[i,1])*d[i,1]/L[i]
zt=np.where(BD,Q,-9).max(0); zt=G(np.where(zt<0,3,zt),4)[None]; e=np.clip(zt-Q,0,9)       # how far below the upper edge
hem=np.clip(Q-.25,0,9); rear=sm(.8,-5.5,X)
B=np.zeros((H,W),np.float32)
fr0,ri0=rib-np.floor(rib),np.floor(rib)
sw=lambda a,b:.35+.65*sm(a,b,n1(along*2.3+ri*31,7))
B+=.0035*np.exp(-(near/.010)**2)+.0016*np.exp(-(near/.03)**2)                                                       # the ribs and their sewn seams
B+=.0042*np.exp(-np.abs(near)/.085)*folds(along/.045+ri*77,20)*sw(-.6,.9)                                            # puckers across every seam
gate=.12+.88*sm(.0,.9,n1(X/.48+5,3)); B+=.030*np.exp(-e/(.22+.5*sm(-.8,1.2,n1(X/.21,4))))*sm(0,.05,e)*folds((X+(.10+.22*n1(X/.9,8))*e)/.115,30)*gate*sm(2.2,1.2,X)  # cloth hung from the rail
B+=.018*np.exp(-e/.40)*folds((X*.75-Q*.5)/.07,34)*sm(1.2,2.2,X)*sm(-.4,.8,n1(X/.4,35))
B+=.006*np.exp(-hem/.22)*folds(X/.075,40)
a=np.arctan2(Q-4.75,5.3-X); r=np.hypot(Q-4.75,5.3-X); B+=.019*folds(a*15+.25*n1(r*3,51),50)*sm(.7,1.1,r)*sm(3.3,1.5,r)*sm(.0,.9,n1(a*6,52))       # pull lines fanning out from under the cheek
B+=.007*folds((Y+.12*(3-Q))/.075,60)*sm(3.2,3.9,X)*sm(1.35,.9,Y)*sm(3.9,2.8,Q)                                      # flaps beside the windscreen
B+=.0016*noi(26,60,61)+.0007*noi(11,20,62)+.0008*noi(4,6,63)+.0045*noi(150,14,64)*sm(.2,1.2,noi(180,90,65))
B+=.011*folds(along*.10+fr0*5.5+ri0*3.7,56)*sm(-.2,1.1,noi(40,120,57))*sm(-7,-5.5,X)*sm(3.2,2.2,X)
seamz=1.9+.10*np.sin(X*1.1)+.03*np.sin(X*4.3); q=(Q-seamz)*sm(2.6,2.2,X)+9*(X>2.6); B+=.0022*np.exp(-(q/.009)**2)+.0028*np.exp(-np.abs(q)/.06)*folds(X/.05,70)*sm(-.3,.8,n1(X*1.7,71)); flat=sm(.88,.55,G(np.abs(Nm[...,0]),5))*sm(.93,.72,np.abs(Nm[...,2])); B*=1.7*G(flat,9); h[BD]=B[BD]
dark-=np.where(BD,.20*np.exp(-(near/.007)**2)+.15*np.exp(-(q/.006)**2),0)
# dust on the body: pale shells beside each rib towards the tail, broad wiped patches, dry streaks, scratches
fr=rib-np.floor(rib); shell=(1-sm(0,.55,fr))*(.6+.4*n1(rib//1*1.0+np.floor(rib),80)); w1=noi(120,70,81); w2=noi(34,22,82); w3=noi(9,30,83); sp=noi(1.6,1.6,84)
db_=.04+.46*rear*(.45+.55*shell)+.20*sm(.2,1.6,w1+.5*w2)+.16*sm(.3,1.8,w2+.7*w3)+.22*sm(1.1,.25,Q)+.10*rear*w2
db_=np.where(flat<.5,G(db_,14),db_); db_=db_*(1+flat*(.16*sp+.15*w3)); dust=np.where(BD,db_,dust); dark-=np.where(BD,.16*sm(.7,2.0,noi(60,38,85)+.4*w2)*(1-.5*rear),0)
def strokes(n,box,len_,seed,wd=(1,2),curve=.4,direc=None):   # hand and rope scuffs
    r=np.random.default_rng(seed); im=Image.new('L',(W,H)); d_=ImageDraw.Draw(im)
    for _ in range(n):
        x,y=r.uniform(box[0],box[2]),r.uniform(box[1],box[3]); a=r.uniform(0,2*pi) if direc is None else direc+r.normal(0,.35); l=r.uniform(.25,1)*len_; c=r.normal(0,curve); pts=[]
        for k in range(14): pts.append((x,y)); x+=math.cos(a)*l/14; y+=math.sin(a)*l/14; a+=c/14
        d_.line(pts,fill=int(r.uniform(50,235)),width=int(r.integers(wd[0],wd[1]+1)))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(.8)),np.float32)/255
sb=(0,0,2048,835); brk=sm(-.6,.8,noi(10,10,90)); lite+=np.where(BD,strokes(420,sb,130,91)*.42*brk*sm(-.6,.8,noi(130,80,92))+G(strokes(120,sb,330,93,(3,9),.5,.25),2)*.30*brk,0)
# ------------------------------------------------ hump: loose cloth over hoops
hx=(X-1.3)/3.9; Hh=.012*folds((X*.8+Y*.55)/.11,100)*sm(-.4,.9,noi(60,60,101))+.002*noi(18,34,102)+.0015*noi(6,8,103)
for x0 in(2.15,3.1,4.0): Hh+=.004*np.exp(-((X-x0)/.012)**2)+.007*np.exp(-np.abs(X-x0)/.10)*folds(Y/.05+x0*9,int(110+x0))
h[HP]=1.5*Hh[HP]; dust=np.where(HP,.03+.20*sm(0,1.6,w1+w2)+.15*sm(.4,1,Nm[...,2])*(1+.4*sp),dust)
# ------------------------------------------------ head
Hd=.0018*noi(24,20,120)+.0006*noi(9,9,121)+.0006*noi(3.5,3.5,122)
web=sm(6.42,6.1,X-.12*(5.0-Q))*sm(.80,.95,Y); a=np.arctan2(Q-5.05,6.55-X); r=np.hypot(Q-5.05,6.55-X)
Hd+=web*(.010*folds((X*.96+.18*Q)/.060,130)*sm(-.1,1.0,noi(44,60,131))+.007*folds(a*9,132)*sm(.5,1.1,r)+.004*noi(12,40,133))       # upright gathers on the cheek web, pulls towards its points
for x0,z0 in((5.40,5.88),(4.93,6.22),(4.96,5.74),(4.46,5.56),(4.80,5.16),(4.26,4.70),(5.0,4.76),(5.55,4.62)): rr_=np.hypot(X-x0,Q-z0); aa=np.arctan2(Q-z0,X-x0); Hd+=web*.006*folds(aa*5+x0*20,int(x0*100))*np.exp(-rr_/.16)
jaw=sm(5.05,4.75,Q)*(1-web)*sm(6.2,6.8,X); zl=np.interp(X,[6.6,7.0,7.5,8.0,8.5,8.72],[5.05,4.80,4.56,4.47,4.44,4.40]); up=np.clip(zl-Q,0,1)
Hd+=jaw*(.011*np.exp(-up/.10)*folds((X+.25*Y)/.050,140)*sm(-.6,.6,n1(X/.2,141))+.004*folds((X*.5+Q)/.09,142)*sm(.0,1.2,noi(50,30,143)))            # the cloth gathered over the lower lip
ex=np.hypot(X-6.55,(Q-5.86)); ea=np.arctan2(Q-5.86,X-6.55); Hd+=(1-web)*(.0065*folds(ea*6,150)*np.exp(-np.abs(ex-.30)/.13)*sm(.2,.3,ex))
nr=np.hypot(X-8.68,Q-5.64); na=np.arctan2(Q-5.64,X-8.68); Hd+=.005*folds(na*7,160)*np.exp(-np.abs(nr-.27)/.12)*sm(.2,.25,nr)*(X>7.6)
snout=sm(6.9,7.3,X)*(1-jaw); Hd+=snout*(.0060*folds((Q+.32*X)/.075,170)*sm(.3,1.4,noi(70,40,171))+.0050*folds((X+.5*Q)/.06,172)*sm(5.45,5.15,Q)*sm(.2,1.2,noi(40,30,173)))
def sew(q,s,wd=.006):  # a stitched seam: q metres from it, s metres along it
    global Hd,dark
    Hd+=.0028*np.exp(-(q/.009)**2)+.0036*np.exp(-np.abs(q)/.05)*folds(s/.04,int(180+abs(s.flat[0])*9)); dark-=np.where(HD,.26*np.exp(-(q/wd)**2),0)
sew(np.where((X>6.9)&(jaw<.3),X-7.72-.10*np.sin(Q*3),9),Q); sew(np.where((X>7.0)&(jaw<.3)&(Nm[...,2]<.75),Q-5.50-.22*sm(8.2,7.0,X),9),X); sew(np.where(jaw>.4,X-7.55-.12*(Q-4.2),9),Q)
fl2=G(sm(.90,.66,G(np.abs(Nm[...,0]),4))*(1-sm(-.6,-.85,Nm[...,2])*(Q>4.75)),4); Hd*=1.35*fl2; h[HD]=Hd[HD]
nz=Nm[...,2]; spk=sm(.1,1.5,noi(1.5,1.5,190)+.8*noi(4,4,191)); patch=sm(-.2,1.3,noi(46,34,192)+.5*noi(13,16,193))
dh=.03+.36*sm(.15,.75,nz)*(.35+.65*spk)+.24*patch*(.6+.4*spk)+.10*sm(.4,1.6,noi(8,40,194))+.16*web*sm(5.5,6.1,Q); dh=np.where(fl2<.5,G(dh,16),dh); dust=np.where(HD,dh,dust); dark-=np.where(HD,.22*sm(.5,1.8,noi(30,24,195))*sm(.1,-.5,nz)+.10*sm(.9,2.,noi(16,16,196)),0)
hb=(0,850,1230,1664); lite+=np.where(HD,strokes(160,hb,70,197)*.32*brk,0)
# the picture is taken from the side: where the cloth turns away, folds and stains would stretch into stripes, so they fade out there
ny=np.abs(Nm[...,1]); face=np.where(HD,np.maximum(ny,.75*np.clip(Nm[...,2],0,1)),np.where(HP,1,ny)); face=sm(.18,.62,G(np.where(Z>0,face,1),3)); wide=lambda a:G(a,18)
dust=dust*face+wide(dust)*(1-face); dark=dark*face+(1-face); lite=lite*face
# ------------------------------------------------ write
c2=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.clip(x,1e-6,1)**(1/2.4)-.055); C=lambda r,g,b:np.array((r,g,b),np.float32)
def out(name,h,dust,dark,lite,ppm,crop=None):
    h=h*ppm; gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2*face; gy=(np.roll(h,-1,0)-np.roll(h,1,0))/2*face; g=np.hypot(gx,gy); k=np.minimum(1,1.1/(g+1e-6)); v=np.dstack([-gx*k,gy*k,np.ones_like(h)]); v/=np.linalg.norm(v,axis=2,keepdims=True); Image.fromarray(((v*.5+.5)*255).round().astype('uint8')).save(f'tex/{name}_n.jpg',quality=93)
    u=np.clip(dust+lite,0,1); u=u*.85; hol=np.clip(1-.5*np.clip((G(h,5)-h)/3,0,1),.6,1)   # a little darker down in the folds
    c=C(.90,.275,.008)*(1-u[...,None])+C(.90,.42,.13)*u[...,None]; c=c*np.clip(dark*hol,.25,1)[...,None]; Image.fromarray((c2(np.clip(c,0,1))*255).astype('uint8')).save(f'tex/{name}_c.jpg',quality=91); return u
seam=(Z!=np.roll(Z,1,0))|(Z!=np.roll(Z,1,1)); _,(iy,ix)=EDT(G((Z>0).astype(np.float32),2)<.93,return_indices=True); h=h[iy,ix]; dust=dust[iy,ix]; dark=dark[iy,ix]; h[1390:1660,1400:2040]=0; dust[1390:1660,1400:2040]=.1; dark[1390:1660,1400:2040]=1; u=out('abxa',h,dust,dark,lite,185); r=np.clip(.37+.42*u,.3,.9); m=np.clip(.55-.55*u,.05,1); lip=np.where(HD,sm(.05,-.05,Q-(4.84+.42*sm(8.12,8.72,X)))*sm(8.08,8.2,X)*(Q>4.7),0); lip[1390:1660,1400:2040]=1; r=r*(1-lip)+.86*lip; m=m*(1-lip); o=np.stack([np.ones_like(r),r,m],-1); Image.fromarray((o*255).astype('uint8')).resize((1024,832),3).save('tex/abxa_orm.jpg',quality=88)
# crumpled satin that repeats, for the hands, tabs, cushions and wings
n=512; r=np.random.default_rng(4); w=lambda sx,sy:(lambda a:((a-a.mean())/a.std()))(G(r.standard_normal((n,n)),(sy,sx),mode='wrap')); q=ridge(w(44,30))*1.1+ridge(w(16,24))*.35+w(26,26)*.3+w(5,7)*.06
gx=(np.roll(q,-1,1)-np.roll(q,1,1))*5.5; gy=(np.roll(q,-1,0)-np.roll(q,1,0))*5.5; v=np.dstack([-gx,gy,np.ones_like(q)]); v/=np.linalg.norm(v,axis=2,keepdims=True); Image.fromarray(((v*.5+.5)*255).astype('uint8')).save('tex/abxt_n.jpg',quality=90)
