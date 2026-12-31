# Rhino Redemption: patched steel plates (silver, heat blued, brown rust, worn pale paint) with weld seams and rivets; perforated plate for the horns
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter,distance_transform_edt,maximum_filter
from scipy.spatial import cKDTree
rg=np.random.default_rng(11)
def noise(h,w,sy,sx): n=gaussian_filter(rg.standard_normal((h,w)),(sy,sx),mode='wrap');return n/n.std()
def fr(h,w,s): return noise(h,w,s,s)*.5+noise(h,w,s/2.3,s/2.3)*.3+noise(h,w,s/5,s/5)*.2
lin=lambda c:np.where(np.array(c)/255<=.04045,np.array(c)/255/12.92,((np.array(c)/255+.055)/1.055)**2.4)
def save(c,n,q=88,l=1): c=np.clip(c,0,1); c=np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-6)**(1/2.4)-.055) if l else c; Image.fromarray((c*255+.5).astype('uint8')).save('tex/'+n,quality=q)
KIND=[((180,176,166),.88,.36),((166,170,177),.90,.33),((186,178,160),.78,.40),((140,110,86),.45,.58),((164,148,128),.75,.46),((132,124,116),.88,.40)]
def finish(ID,n,px,name,rv,kd=None,cl=0):
    # ID: plate number per pixel, seams from its edges, px: pixels a metre, rv: rivet points
    e=(ID!=np.roll(ID,1,0))|(ID!=np.roll(ID,1,1)); d=np.minimum(distance_transform_edt(~np.tile(e,(1,1))),60); K=ID.max()+1
    kind=rg.choice(6,K,p=[.36,.18,.22,.06,.12,.06]); kind=kind if kd is None else np.array(kd); tone=np.exp(rg.normal(0,.10,K)*(.7 if cl else 1.4)); C=np.array([lin(k[0]) for k in KIND]); me=np.array([k[1] for k in KIND]); ro=np.array([k[2] for k in KIND])
    c=C[kind][ID]*tone[ID][...,None]*.92; m=me[kind][ID]; r=ro[kind][ID]; S=n/2048
    c*=np.exp(noise(n,n,38*S,38*S)*.09+noise(n,n,3*S,30*S)*.05+noise(n,n,1,1)*.03+noise(n,n,30*S,3*S)*.04)[...,None]
    A=(rg.uniform(.15,1.25,K)*(.45 if cl else 1))[ID]; f=fr(n,n,34*S)*.75+noise(n,n,30*S,5*S)*.3+A-(1.22 if cl else 1.12)+np.exp(-d/9)*.35; k=1/(1+np.exp(-(f-.35)/.09)); rc=np.array([lin((122,82,54)),lin((90,64,50)),lin((150,98,58))]); t=np.clip(noise(n,n,16*S,16*S)*.35+.5,0,1)[...,None]
    R=rc[1]*(1-t)+rc[0]*t+(rc[2]-rc[0])*np.clip(noise(n,n,6*S,6*S)-.8,0,1)[...,None]*.7; k=k*.88; c=c*(1-k[...,None])+R*k[...,None]*np.exp(noise(n,n,2,2)*.08)[...,None]; m=m*(1-k*.85); r=r+(.78-r)*k
    # pale scuffs over the rust
    p=np.clip((fr(n,n,20*S)-.85)*3,0,1)*.55; c=c+(lin((186,180,168))-c)*p[...,None]; r=r+(.5-r)*p
    # weld bead: dark, brown on both sides
    w=np.exp(-(d/2.7)**2); h=np.exp(-(d/7)**2); c=c*(1-.42*h)[...,None]; c=c*(1-w[...,None]*.85)+lin((66,42,28))*w[...,None]*.85; m=m*(1-w*.6); r=r+(.7-r)*w
    H=gaussian_filter(w*(.7+.3*noise(n,n,1.5,1.5)),.7)*2.2+np.minimum(d,14)/14*1.2+noise(n,n,26*S,26*S)*.7
    # rivets
    yy,xx=np.mgrid[0:n,0:n]; T=cKDTree(rv,boxsize=n); q,_=T.query(np.stack([yy.ravel(),xx.ravel()],1),distance_upper_bound=12); q=q.reshape(n,n); R0=.0105*px; b=np.clip(1-(q/R0)**2,0,1)**.5; ring=np.exp(-((q-R0*1.25)/(R0*.45))**2)*np.isfinite(q); ring=np.nan_to_num(ring)
    c=c*(1-ring*.55)[...,None]; c=c+(lin((120,104,92))*.9-c)*(b>0)[...,None]*.55; H=H+b*3.2
    gx=(np.roll(H,-1,1)-np.roll(H,1,1))*.5; gy=(np.roll(H,-1,0)-np.roll(H,1,0))*.5; N=np.stack([-gx,gy,np.ones_like(H)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True)
    save(c,name+'_c.jpg',87); save(N*.5+.5,name+'_n.jpg',86,0); save(np.stack([np.ones_like(m),r,m*.82],-1),name+'_orm.jpg',80,0)
def rivets_on(ID,n,step,off):
    # walk the seams: keep edge pixels at least step apart, pushed to both sides
    e=(ID!=np.roll(ID,1,0))|(ID!=np.roll(ID,1,1)); p=np.argwhere(e); rg.shuffle(p); free=np.ones((n,n),bool); o=[]; s=int(step)
    d=distance_transform_edt(~e)
    for y,x in p:
        if free[y,x]:
            y0,x0=max(0,y-s),max(0,x-s); free[y0:y+s+1,x0:x+s+1]=False
            a=rg.uniform(0,6.28)
            for k in range(12): # step off the bead
                q=((y+int(off*np.sin(a+k)))%n,(x+int(off*np.cos(a+k)))%n)
                if d[q]>off*.75 or off<4: o.append(q); break
    return np.array(o,float)
def columns(n=2048,m=4.0): # hoops about 40 cm wide, broken at random heights; u along the car, v round the body
    px=n/m; ID=np.zeros((n,n),int); k=0; x=0; W=[]
    while x<n-60: w=int(rg.uniform(.44,.62)*px); W.append(w); x+=w
    W=np.array(W)*n/sum(W); X=np.r_[0,np.cumsum(W)]
    yy=np.arange(n); 
    wob=[(noise(1,n,1,170*1.0)[0]*.018*px) for _ in range(len(W))]
    B=[X[i]+wob[i] for i in range(len(W))]+[X[-1]+wob[0]]; xx=np.arange(n)[None,:]
    for i in range(len(W)):
        a,b=B[i][:,None],B[i+1][:,None]; ys=[]; y=rg.uniform(0,.5)*px
        while y<n: ys.append(y); y+=rg.uniform(.55,1.25)*px
        t=rg.normal(0,.10,len(ys))
        for z in(0,-n,n):
            ms=(xx+z>=a)&(xx+z<b); row=np.zeros((n,n),int)
            for y,s in zip(ys,t): row+=(yy[:,None]>y+(xx+z-X[i])*s)
            row%=max(1,len(ys)); ID[ms]=(row+k)[ms]
        k+=len(ys)
    return ID,px
ID,px=columns(); finish(ID,2048,px,'rhihide',rivets_on(ID,2048,.062*px,.017*px))
# the head: plates laid out as in the sharpest photo, long riveted bands round the muzzle, a fan of plates behind the mouth
from headgeo import *
n=1536; px=n/HM; g=(np.arange(n)+.5)/px; rows=list(HU); ru=U; rv_=[UV[i][:,1] for i in range(len(HU))]
def ex(v,V,P): # past the ends go straight on
    o=np.stack([np.interp(v,V,P[:,k]) for k in range(3)],1); a=v<V[0]; o[a]=P[0]+(P[0]-P[1])/(V[1]-V[0]+1e-9)*(V[0]-v[a])[:,None]; return o
S=np.stack([ex(g,v,p) for v,p in zip(rv_,rows)]); P=np.stack([np.stack([np.interp(g,ru,S[:,a,k]) for k in range(3)],1) for a in range(n)]) # P[v,u]
uu,vv=np.meshgrid(g,g); cp=(vv>2.08)&(uu<1.1); P[cp]=np.stack([np.full(cp.sum(),5.15),uu[cp]-.55,.85+2.40-vv[cp]],1); x,y,z=P[...,0],P[...,1],P[...,2]; wb=noise(n,n,60,60)*.004
muz=x>4.36+(z-.80)*.33+wb; gap=x>3.70+.05*(1.7-z); band=np.digitize(z+wb,[.632,.835,.915,1.015,1.12]); spl=[[4.72],[4.62],[4.70,4.95],[4.63,4.88],[4.80],[4.72]]
ID=np.zeros((n,n),int); kd=[]; k=0
def put(m,kind):
    global k
    ID[m]=k; kd.append(kind); k+=1
KB=[2,2,2,1,1,0]
for i in range(6):
    q=np.digitize(x+(z-.9)*.25,spl[i])
    for w in range(len(spl[i])+1): put(muz&(band==i)&(q==w),[KB[i],KB[i],0][w] if not(i==4 and w==0) else 0)
top=z>1.24+(4.5-x)*.28; mid=gap&~muz
put(mid&top&(x>4.2),1); put(mid&top&(x<=4.2),0)
th=np.degrees(np.arctan2(z-.80,x-4.33)); th=np.where(th<-60,th+360,th); F=np.digitize(th+wb*300,[103,122,146,172,215])
for i,kk in enumerate((0,1,4,2,0,1)): put(mid&~top&(F==i),kk)
sd_=np.array([(3.55,1.6),(3.5,1.25),(3.58,.92),(3.2,1.8),(3.15,1.42),(3.22,1.05),(2.85,1.65),(2.9,1.2),(3.3,.78)]); _,vo=cKDTree(sd_).query(np.stack([(x+.25*(z-1.2)+wb).ravel(),z.ravel()],1)); vo=vo.reshape(n,n)
for i in range(9): put((~gap)&(vo==i),[0,2,1,5,0,2,0,1,2][i])
finish(ID,n,px,'rhihead',rivets_on(ID,n,.052*px,.004*px),kd,1)
n=256; yy,xx=np.mgrid[0:n,0:n]; q=16; a=(yy/(q*.875)).astype(int); u=((xx+(a%2)*q/2)%q-q/2); v=(yy%(q*.875))-q*.4375; h=np.hypot(u,v); hole=1/(1+np.exp((h-4.6)/.5)); c=lin((150,146,138))*np.exp(noise(n,n,10,10)*.12)[...,None]; c=c*(1-hole*.93)[...,None]; save(c,'rhimesh_c.jpg',85)

n=512; k=1/(1+np.exp(-(fr(n,n,22)-.75)/.12))[...,None]*.7; g=lin((184,180,168))*np.exp(noise(n,n,1,40)*.05+noise(n,n,30,30)*.10)[...,None]; save(g*(1-k)+lin((112,80,58))*k,'rhisteel_c.jpg',84)
