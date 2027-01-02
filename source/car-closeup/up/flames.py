# draws airbrushed flames, eyes and carved wood into one big picture. All shapes are drawn here, nothing is taken from photos
import numpy as np, cv2, math
rng=np.random.default_rng(11)
def cat(P,n=14):
    p=np.array(P,float); p=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); o=[]
    for i in range(1,len(p)-2):
        for t in np.linspace(0,1,n,endpoint=False):
            a,b,c,d=p[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o.append(p[-2]); return np.array(o)
def noise(h,w,fx,fy,seed,oct=4):
    r=np.random.default_rng(seed); o=np.zeros((h,w),np.float32); a=1;s=0
    for k in range(oct):
        gh,gw=max(2,int(fy*2**k)),max(2,int(fx*2**k)); g=r.random((gh+1,gw+1)).astype(np.float32); g[-1]=g[0]; g[:,-1]=g[:,0]
        x=np.linspace(0,gw,w,endpoint=False,dtype=np.float32); y=np.linspace(0,gh,h,endpoint=False,dtype=np.float32); xi=x.astype(int); yi=y.astype(int); u=x-xi; v=(y-yi)[:,None]; u=u*u*(3-2*u); v=v*v*(3-2*v)
        A=g[yi][:,xi]*(1-u)+g[yi][:,xi+1]*u; B=g[yi+1][:,xi]*(1-u)+g[yi+1][:,xi+1]*u; o+=a*(A*(1-v)+B*v); s+=a; a*=.5
    return o/s
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def lerp(a,b,t): return a+(b-a)*t
def ramp(x,stops): # colour stops [(x,(r,g,b))]
    xs=[s[0] for s in stops]; return np.stack([np.interp(x,xs,[s[1][k] for s in stops]) for k in range(3)],-1).astype(np.float32)
class Pic:
    def __init__(s,h,w,sc): s.c=np.zeros((h,w,3),np.float32); s.h=np.zeros((h,w),np.float32); s.m=np.zeros((h,w),np.float32); s.e=np.zeros((h,w),np.float32); s.g=np.zeros((h,w),np.float32); s.hw=np.zeros((h,w),np.float32); s.w=np.zeros((h,w,3),np.float32); s.H,s.W,s.sc=h,w,sc
    def roi(s,P,m):
        x0,y0=np.floor(P.min(0)-m).astype(int); x1,y1=np.ceil(P.max(0)+m).astype(int); return max(0,x0),max(0,y0),min(s.W,x1),min(s.H,y1)
    def over(s,R,a,col): x0,y0,x1,y1=R; q=s.c[y0:y1,x0:x1]; q+=(col-q)*a[...,None]
def poly(mask,P,o,v=255): cv2.fillPoly(mask,[np.round((P-o)*16).astype(np.int32)],v,cv2.LINE_8,4)
def taper(P,w0,pw=1.,bulge=0): # outline of a tapering hook along P
    n=len(P); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; N=np.stack([-T[:,1],T[:,0]],1); t=np.linspace(0,1,n); w=w0*((1-t)**pw)*(1+bulge*np.sin(t*math.pi)); return np.vstack([P+N*w[:,None],(P-N*w[:,None])[::-1]])
def licks(C,W,n,L,ang,sides,t0,t1,r,curl=.55,root=.62):
    T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; N=np.stack([-T[:,1],T[:,0]],1); out=[]; m=len(C)-1
    for sd in sides:
        for k in range(n):
            t=t0+(t1-t0)*(k+.5+r.uniform(-.18,.18))/n; i=int(t*m); w=W[i]; a=ang*.80*r.uniform(.70,1.15); ln=4.3*L*(w*.6+W.max()*.4)*r.uniform(.75,1.25)*(1-.25*t)
            d=T[i]*math.cos(a)+N[i]*sd*math.sin(a); q=C[i]+N[i]*sd*w*.42-T[i]*w*.55; P=[]; aa=0
            for j in range(13): # first bends out, then back along the flow: an S
                f=j/12; b=curl*(-1.55*f+2.15*f*f); cs,sn=math.cos(b*sd),math.sin(b*sd); dd=np.array([d[0]*cs-d[1]*sn,d[0]*sn+d[1]*cs]); P.append(q.copy()); q=q+dd*ln/12
            out.append(taper(np.array(P),max(1.5,root*w*.70),.95,.30))
    return out
Y=[(0,(170,66,26)),(.18,(206,90,24)),(.42,(230,122,24)),(.72,(244,152,28)),(1,(250,182,50))]; OUT=(70,42,28)
R=[(0,(92,18,16)),(.25,(142,26,22)),(.6,(184,44,32)),(1,(206,72,44))]
def flame(pic,P,w,n=5,L=2.,ang=.60,sides=(1,-1),seed=1,tip=.9,stops=Y,edge=1.,t0=.05,t1=.92,root=.62,wp=None,shade=.55,curl=.55,hot=0.,smooth=.10):
    r=np.random.default_rng(seed); C=cat(P); m=len(C); t=np.linspace(0,1,m); W=(w*np.interp(t,*zip(*wp)) if wp else w*(1-t)**tip*(.55+.9*np.sin(np.clip(t*1.25+.12,0,1)*math.pi)**.8*.5)+w*.0)
    T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; N=np.stack([-T[:,1],T[:,0]],1); body=np.vstack([C+N*W[:,None],(C-N*W[:,None])[::-1]]); K=licks(C,W,n,L,ang,sides,t0,t1,r,curl,root) if n else []
    A=np.vstack([body]+K); x0,y0,x1,y1=pic.roi(A,w*.8+8); o=np.array([x0,y0]); M=np.zeros((y1-y0,x1-x0),np.uint8); poly(M,body,o); [poly(M,k,o) for k in K]
    if n: poly(M,cv2.circle(np.zeros((1,1),np.uint8),(0,0),0,0) if False else np.array([C[0]+np.array([math.cos(a),math.sin(a)])*W[0] for a in np.linspace(0,2*math.pi,20)]),o)
    rc=int(round(max(2,w*(.17 if n else .05)))); big=cv2.copyMakeBorder(M,rc,rc,rc,rc,cv2.BORDER_CONSTANT); ke=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*rc+1,)*2); M=cv2.morphologyEx(big,cv2.MORPH_CLOSE,ke)[rc:-rc,rc:-rc]   # the bays between the tongues are round, the tips stay sharp
    sg=max(.8,min(w*smooth*.35,2.2*pic.sc)); F=cv2.GaussianBlur(M.astype(np.float32)/255,(0,0),sg); S=ss(.5-.35/sg,.5+.35/sg,F)
    B=(F>.5).astype(np.uint8); D=cv2.distanceTransform(B,cv2.DIST_L2,5)
    # how far along the flame each point is: nearest point of the spine, worked out small
    f=4; hh,ww=B.shape; gy,gx=np.mgrid[0:hh:f,0:ww:f]; G=np.stack([gx,gy],-1).reshape(-1,2)+o; C2=C[::2]; idx=np.empty(len(G),int)
    for i in range(0,len(G),20000): idx[i:i+20000]=((G[i:i+20000,None]-C2[None])**2).sum(-1).argmin(1)
    tt=cv2.resize((idx/len(C2)).reshape(gx.shape).astype(np.float32),(ww,hh),interpolation=cv2.INTER_LINEAR)
    px=pic.sc; nz=noise(hh,ww,max(2,ww/(70*px)),max(2,hh/(70*px)),seed+50,4); d=D/(w*.50*edge)*(.45+.95*nz); ol=ss(1.1*px,2.6*px,D+1.2*px*(nz-.5))
    col=ramp(np.clip(.16+d-.34*tt+hot,0,1),stops); col=lerp(np.array(OUT if stops is Y else (84,22,18),np.float32),col,ol[...,None])
    br=noise(hh,ww,max(2,ww/(16*px)),max(2,hh/(16*px)),seed+9,3); col*=(.86+.26*br)[...,None]; col=lerp(col,col*np.array([1.02,.84,.62],np.float32),(ss(.55,.80,noise(hh,ww,max(2,ww/(50*px)),max(2,hh/(50*px)),seed+77,3))*.7)[...,None])   # uneven brush and airbrush
    sh=cv2.GaussianBlur(M.astype(np.float32)/255,(0,0),w*.30); q=pic.c[y0:y1,x0:x1]; q*=(1-.30*shade*np.clip(sh*1.6,0,1))[...,None]   # airbrushed shadow around it
    pic.over((x0,y0,x1,y1),S,col); pic.h[y0:y1,x0:x1]+=.55*ss(0,7*pic.sc,D)*S; pic.m[y0:y1,x0:x1]=np.maximum(pic.m[y0:y1,x0:x1],S); return C,W
def eye(pic,P,w,seed=3,at=.33,pup=.30,ribs=7,fr=1.5,n=6,iris=None): # a red-fringed leaf with a ribbed iris around a pupil
    flame(pic,P,w*fr,n=n,L=.95,ang=.62,seed=seed,stops=R,edge=.75,root=.55,wp=[(0,.10),(.12,.55),(.35,.95),(.6,.80),(.85,.36),(1,.05)],shade=.3,smooth=.05)
    C=cat(P); m=len(C); t=np.linspace(0,1,m); W=w*np.interp(t,[0,.15,.38,.62,.86,1],[.02,.62,1,.80,.26,.0]); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; N=np.stack([-T[:,1],T[:,0]],1); B=np.vstack([C+N*W[:,None],(C-N*W[:,None])[::-1]])
    R0=pic.roi(B,6); x0,y0,x1,y1=R0; o=np.array([x0,y0]); M=np.zeros((y1-y0,x1-x0),np.uint8); poly(M,B,o); S=cv2.GaussianBlur(M.astype(np.float32)/255,(0,0),1.1); D=cv2.distanceTransform(M,cv2.DIST_L2,5)
    c=C[int(at*(m-1))]; ax=T[int(at*(m-1))]; yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); dx,dy=xx-c[0],yy-c[1]; al=dx*ax[0]+dy*ax[1]; ac=-dx*ax[1]+dy*ax[0]; r=np.sqrt((al*np.where(al>0,.62,1.))**2+ac**2)/w
    p=r/pup; k=(r-pup)/(3.4/ribs); fk=k-np.floor(k); band=ss(0,.75,fk)*ss(1.,.80,fk); band=lerp(band,.52,np.clip(.25+.16*r,0,.62))
    col=ramp(band,[(0,(122,62,30)),(.5,(206,136,66)),(1,(244,200,122))]) if iris is None else ramp(band,iris); col=lerp(col,col*np.array([.80,.58,.45],np.float32),ss(.9,2.2,r)[...,None])
    col=lerp(col,np.array([232,120,40],np.float32),(ss(1.35,1.0,p)*.8)[...,None]); col=lerp(col,np.array([120,38,20],np.float32),ss(1.12,1.0,p)[...,None]); col=lerp(col,np.array([214,104,44],np.float32),(ss(.82,.76,p)*ss(.50,.60,p))[...,None]); col=lerp(col,np.array([38,14,12],np.float32),ss(.58,.50,p)[...,None])
    hl=np.exp(-(((al+.10*w)/(w*.085))**2+((ac+.10*w)/(w*.06))**2)); col=lerp(col,np.array([255,246,226],np.float32),np.clip(hl*1.3,0,1)[...,None]); col*=(1-.50*ss(w*.20,0,D))[...,None]
    pic.over(R0,S,col); pic.e[y0:y1,x0:x1]=np.maximum(pic.e[y0:y1,x0:x1],S*ss(2.4,1.2,r))
def line(pic,P,w,col=(44,28,20),a=.85,dep=-1.,closed=False):
    P=np.array(P,float); x0,y0,x1,y1=pic.roi(P,w*3+4); M=np.zeros((y1-y0,x1-x0),np.uint8); cv2.polylines(M,[np.round((P-[x0,y0])*16).astype(np.int32)],closed,255,max(1,int(round(w))),cv2.LINE_AA,4); S=cv2.GaussianBlur(M.astype(np.float32)/255,(0,0),max(.6,w*.18)); pic.over((x0,y0,x1,y1),S*a,np.array(col,np.float32)); pic.h[y0:y1,x0:x1]+=S*dep
def lic(img,dx,dy,k,bd=cv2.BORDER_REFLECT_101): # smears a picture along a flow, 2**k steps, by doubling
    h,w=img.shape; X,Y2=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); dx,dy=dx.copy(),dy.copy(); o=img
    for _ in range(k):
        mx,my=X+dx,Y2+dy; g=lambda a:cv2.remap(a,mx,my,cv2.INTER_LINEAR,borderMode=bd); o=.5*(o+g(o)); dx,dy=dx+g(dx),dy+g(dy)
    return o
def unit(x): x=x-x.mean(); return x/(x.std()+1e-6)
def wood(h,w,dx,dy,sc,seed,ring=5.,bd=cv2.BORDER_WRAP): # fibres, pores, growth rings and dry cracks that follow the flow. Returns tone (about -1..1), ochre share, pores, cracks
    r=np.random.default_rng(seed); wh=lambda s: cv2.GaussianBlur(r.random((h,w)).astype(np.float32),(0,0),s*sc)
    f1=unit(lic(wh(.55),dx,dy,7,bd)); f2=unit(lic(wh(1.8),dx,dy,8,bd)); f3=unit(lic(wh(7),dx,dy,8,bd))
    q=cv2.resize(unit(lic(unit(cv2.GaussianBlur(r.random((h//4,w//4)).astype(np.float32),(0,0),11*sc)),dx[::4,::4],dy[::4,::4],8,bd)),(w,h),interpolation=cv2.INTER_CUBIC)
    ph=q*ring*.55+.10*f3+.05*f2; fr=ph-np.floor(ph); rg=ss(0,.82,fr)*ss(1.,.90,fr)            # slow to light, quick to dark, like growth rings
    po=lic((r.random((h,w))>.9955).astype(np.float32),dx,dy,5,bd); po=ss(.02,.06,cv2.GaussianBlur(po,(0,0),.55*sc))*ss(-.2,1.,f3)
    ck=ss(.030,.006,np.abs(f3*.22+f2*.05-.30))*ss(.4,1.3,unit(cv2.resize(wh(1)[::8,::8],(w,h))*0+noise(h,w,6,9,seed+3,3)))
    fig=noise(h,w,7*w/2048/sc,2.5*h/2048/sc+1,seed+5,3)                                       # bands across the grain that catch the light
    return .34*f1+.30*f2+.22*f3+1.25*(rg-.55)+.9*(fig-.5),np.clip(.5+.35*q+.25*f3,0,1),po,ck
def carved(pic,R,col=(124,90,64),seed=5,an=(.35,5),amt=1.,warm=.0,flow=None): # brown carved wood, stained by hand: warm ochre streaks, grey brown between them
    x0,y0,x1,y1=R; h,w=y1-y0,x1-x0
    if flow is None: a=(noise(h,w,2+w/pic.sc/500,2+h/pic.sc/500,seed+40,2)-.5)*.55; dx,dy=np.cos(a),np.sin(a)
    else: dx,dy=flow
    t,oc,po,ck=wood(h,w,dx.astype(np.float32),dy.astype(np.float32),pic.sc,seed,bd=cv2.BORDER_WRAP if flow is None else cv2.BORDER_REFLECT_101); c=np.array(col,np.float32); big=noise(h,w,1+w/pic.sc/400,1+h/pic.sc/400,seed+3,3)
    k=np.clip(.90+.17*t+.45*(big-.5),.35,1.5)[...,None]; cool=c*np.array([.86,.88,.92],np.float32); wm=c*np.array([1.12,1.00,.80],np.float32)
    o=lerp(cool,wm,ss(.25,.85,oc*.7+big*.5-.1+warm)[...,None])*k; o=lerp(o,c*.34,(po*.62)[...,None]); o=lerp(o,c*.20,(ck*.85)[...,None]); pic.c[y0:y1,x0:x1]=o; pic.h[y0:y1,x0:x1]=pic.hw[y0:y1,x0:x1]=.17*t-.35*po-1.1*ck; pic.g[y0:y1,x0:x1]=t; pic.w[y0:y1,x0:x1]=o
def spiral(c,s,turns=5,rot=0,mir=1): # square spiral (Greek fret)
    P=[(-1,1),(-1,-1),(1,-1),(1,1),(-.45,1),(-.45,-.42),(.42,-.42),(.42,.42),(-.02,.42)]; a=math.cos(rot),math.sin(rot); return np.array([(c[0]+(x*mir*a[0]-y*a[1])*s,c[1]+(x*mir*a[1]+y*a[0])*s) for x,y in P])
def flower(pic,c,r,base,lin,seed,wd=.011): # flower of life carved into a round of wood
    R0=(int(c[0]-r),int(c[1]-r),int(c[0]+r),int(c[1]+r)); x0,y0,x1,y1=R0; yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); X=(xx-c[0])/r; Y_=(yy-c[1])/r; q=np.sqrt(X*X+Y_*Y_); a=.305; L=np.zeros_like(X); pet=np.zeros_like(X)
    for i in range(-5,6):
        for j in range(-5,6):
            cx=a*(i+.5*j); cy=a*j*math.sqrt(3)/2
            if math.hypot(cx,cy)>1.35: continue
            d=np.sqrt((X-cx)**2+(Y_-cy)**2)-a; L=np.maximum(L,ss(wd*1.3,wd*.5,np.abs(d))); pet+=(d<0)
    L*=ss(.955,.935,q); petal=((pet%3)==2)*ss(.95,.93,q); gr=noise(y1-y0,x1-x0,3,26,seed,4); dust=noise(y1-y0,x1-x0,7,7,seed+1,4)
    c0=np.array(base,np.float32)*(.80+.40*gr)[...,None]; c0=lerp(c0,c0*.80,(petal*.5)[...,None]); c0=lerp(c0,np.array(lin,np.float32),(L*(.55+.45*dust))[...,None]); rim=ss(.945,.965,q); c0=lerp(c0,np.array(base,np.float32)*.62*(.8+.4*gr)[...,None],rim[...,None]); pic.c[y0:y1,x0:x1]=c0; pic.h[y0:y1,x0:x1]=-L*.55-petal*.25+(gr-.5)*.2
def normal(h,sc,k=6.):
    gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8*k*sc; gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8*k*sc; n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); return ((n*.5+.5)*255).round().astype(np.uint8)
