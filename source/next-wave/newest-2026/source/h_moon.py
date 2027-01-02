# Mona Moon (Miao He, Ricardo Solar, Bowei Wang, 2026): a melting yellow moon with pleats and a seam, a pink rabbit on it, a puddle below, white floodlights on the ground. Outline measured in one photo, 207 px a metre
from sculpt import *
from sculpt import _run,_me
def mixn(a,b,k):
    k=np.asarray(k)[:,None];return a*(1-k)+b*k
NZ=N3();S=1/207
ax=[(1434,62,11,.0),(1408,72,26,0),(1370,88,42,0),(1316,122,58,0),(1250,172,72,0),(1192,240,92,0),(1157,318,113,0),(1148,392,129,0),(1168,468,145,0),(1212,545,158,0),(1275,606,164,0),(1352,645,150,0),(1440,664,124,0),(1538,652,100,0),(1618,596,76,0),(1664,530,50,0),(1683,478,33,0),(1688,444,18,0),(1688,430,6,0)]
A=np.array([((x-1345)*S,(776-y)*S+.20,r*S) for x,y,r,_ in ax]);from scipy.interpolate import CubicSpline,PchipInterpolator
d=np.r_[0,np.cumsum(np.hypot(*np.diff(A[:,:2],axis=0).T))];LN=d[-1];cs=CubicSpline(d,A[:,:2]);rs=PchipInterpolator(d,A[:,2]);print('length',LN)
R=np.random.default_rng(12)
# pleats: each starts at the inner seam or at the back, runs round the belly and dies out
PLE=[]
for s in np.arange(.25,LN-.15,.118):
    for side in(-1,1):PLE.append((s+R.normal(0,.035),side,R.uniform(.9,2.5),R.normal(0,.10),R.uniform(.45,1.15),R.uniform(.030,.055)))
BUM=[(R.uniform(.5,LN-.6),R.uniform(-2.8,2.8),R.uniform(.10,.22),R.uniform(.35,.9),R.uniform(-1,1)) for _ in range(64)]
# folds like in padded leather: a sharp pinch with a soft roll beside it, most start at the seam and run out over the smooth belly
FO=[];q_=np.random.default_rng(21)
for side in(-1,1):
    t=.10
    while t<LN-.12:
        big=q_.random()<.45;FO.append((side,t,0. if q_.random()<.8 else q_.uniform(.2,.6),q_.uniform(1.0,1.9) if big else q_.uniform(.45,.95),q_.uniform(.060,.100) if big else q_.uniform(.030,.055),q_.normal(0,.16),q_.normal(0,.05),q_.uniform(.070,.115) if big else q_.uniform(.042,.065),q_.choice([-1,1])));t+=q_.uniform(.22,.44)*(1+1.0*np.exp(-((t/LN-.47)/.17)**2))
    for _ in range(15):FO.append((side,q_.uniform(.3,LN-.4),q_.uniform(.9,2.3),q_.uniform(.35,.75),q_.uniform(.030,.060),q_.normal(0,.22),q_.normal(0,.08),q_.uniform(.06,.11),q_.choice([-1,1])))
def disp(s,ph,r):  # height over the smooth shape, part of the radius. ph 0: inner seam, pi: outer back
    o=np.zeros_like(s);a=np.abs(ph);sd=np.where(ph>=0,1.,-1.);ends=np.clip(s/.35,0,1)*np.clip((LN-s)/.25,0,1);k_=np.clip(r/.55,.25,1.15)
    o+=.050*NZ((s*1.0,a*r*.55,sd*3.),.55)+.011*NZ((s*1.4,a*r*.8,sd*3.+7),.24)   # soft padding
    for side,s0,a0,ln,am,tilt,cur,w,dr in FO:
        w=w*(1+1.1*np.exp(-((s0/LN-.47)/.17)**2)*(a0<.65))
        m=sd==side;y=(a-a0)/ln;x=(s-s0-tilt*(a-a0)-cur*np.sin((a-a0)*3.1+s0*5)+(.02*NZ((s,a,side*2.+s0),.3) if LOD<2 else 0))/(w*(1+.9*np.clip(y,0,1)))*dr
        v_=np.clip((y+.12)/.12,0,1)*np.clip(1-y,0,1)**.85
        o+=m*v_*am*k_/np.maximum(r,.12)*1.25*(-1.5*np.exp(-np.abs(x)/.34)+1.0*np.exp(-((x-1.15)/.75)**2)+.42*np.exp(-((x+1.3)/1.0)**2))
    o*=.35+.65*ends
    lw=.042/np.maximum(r,.10);g=np.exp(-(a/lw)**2);o+=(-.085*g+.040*np.exp(-((a-2.6*lw)/(1.5*lw))**2)+.014*np.exp(-(a/(.25*lw))**2))*k_/np.maximum(r,.12)   # the seam: a groove with two lips and a welt in it
    e=pi-a;g=np.exp(-(e/lw)**2);o+=(-.075*g+.036*np.exp(-((e-2.6*lw)/(1.5*lw))**2)+.012*np.exp(-(e/(.25*lw))**2))*k_/np.maximum(r,.12)
    return o
nu,nv=(430,170) if LOD==0 else (200,84) if LOD==1 else (60,22)
us=np.linspace(0,1,nu)**1.0*LN;vs=np.linspace(-pi,pi,nv,endpoint=False)
def surfpt(s,ph,dd=0):
    c=cs(s);t=cs(s,1);t/=np.linalg.norm(t,axis=-1,keepdims=True);n=np.stack([-t[...,1],t[...,0]],-1);r=rs(s)
    # the inner side points towards the middle of the crescent
    q=r*(1+disp(s,ph,r))+dd;tw=np.interp(s/LN,[0,.3,.5,.62,.75,1],[.45,.66,.50,.12,-.40,-.62]);p2=ph+tw;x=c[...,0]+n[...,0]*np.cos(p2)*q;z=c[...,1]+n[...,1]*np.cos(p2)*q;y=-np.sin(p2)*q*1.02;return np.stack([x,y,z],-1)
t0=cs(LN*.5,1);sg_=1 if (-t0[1]*0+t0[0]*1)>0 else -1  # n must look up at the bottom of the crescent
U_,V_=np.meshgrid(us,vs*sg_ if 0 else vs,indexing='ij')
G=surfpt(U_,V_)
b=K()
def colmoon(P,n):  # sunny yellow, orange to the tips, pale where it melts
    x,y,z=P[:,0],P[:,1],P[:,2];c=np.tile([.92,.52,.006],(len(P),1));up=np.clip((z-2.0)/1.7,0,1);rt=np.clip((x-1.05)/.6,0,1)*np.clip((z-.95)/.7,0,1);k=np.maximum(up**1.3,rt);c=mixn(c,np.array([.88,.34,.006]),np.clip(k+.10*NZ([x,y,z],.5),0,1)*.92)
    lo=np.clip((1.25-z)/.85,0,1);c=mixn(c,np.array([.92,.60,.018]),lo*.8);c=mixn(c,np.array([.86,.72,.26]),np.clip((.62-z)/.30,0,1)**1.5*.9);return c
if LOD<2:
    V3=G.reshape(-1,3);F=[]
    for i in range(nu-1):
        for j in range(nv):a,b_,c,d_=i*nv+j,(i+1)*nv+j,(i+1)*nv+(j+1)%nv,i*nv+(j+1)%nv;F+=[(a,b_,c),(a,c,d_)]
    F+=[((nu-1)*nv+j,(nu-1)*nv+(j+1)%nv,(nu-1)*nv+nv//2) for j in range(nv)]+[(j,nv//2,(j+1)%nv) for j in range(nv)]
else:
    V3=G.reshape(-1,3);F=[]
    for i in range(nu-1):
        for j in range(nv):a,b_,c,d_=i*nv+j,(i+1)*nv+j,(i+1)*nv+(j+1)%nv,i*nv+(j+1)%nv;F+=[(a,b_,c),(a,c,d_)]
F=np.array(F);nn=vnorm(V3,F);ce=np.stack([*cs(U_.ravel()).T],1);out=np.stack([V3[:,0]-ce[:,0],V3[:,1],V3[:,2]-ce[:,1]],1)
if (nn*out).sum()<0:F=F[:,::-1]
# puddle, neck and drips as a distance shape; the puddle has soft lobes
LB=[(-1.08,.05,.66),(-1.45,-.38,.26),(-.50,-.58,.62),(.38,-.86,.52),(1.18,-.34,.42),(1.02,.40,.40),(.25,.78,.60),(-.80,.70,.42),(.15,0,1.0),(-.4,0,.85)]
def pud(P):
    x,y,z=P;d=None
    for cx,cy,r in LB:
        q=L2(x-cx,y-cy)-r;d=q if d is None else smin(d,q,.24)
    t=np.clip(-d/.24,0,1);h=.19*np.sqrt(np.clip(1-(1-t)**2.2,0,1))+.012*NZ(P,.55);f=np.maximum(z-h,-z-.06);f=smax(f*.75,d*.9,.05)
    nk=L2((x-.06)/1.55,y)-(.30+.16*np.exp(-np.maximum(z-.16,0)/.06)+.45*np.clip((z-.34)/.5,0,1)**1.6);nk=np.maximum(nk*.8,np.maximum(z-.62,-z));return smin(f,nk,.10)
DRP=[]
for fs,ph,l,r in((.640,2.15,.13,.055),(.700,2.45,.15,.05),(.800,2.35,.22,.046),(.69,-2.3,.15,.05),(.775,-2.5,.18,.045)):
    p=surfpt(np.array([fs*LN]),np.array([ph]))[0];q=surfpt(np.array([fs*LN]),np.array([-ph]))[0];p=p if p[1]<0 or ph<0 else q;DRP.append((p[0],p[1]*.97,p[2]+.01,l,r))
print('drips',[[round(float(t),2) for t in d] for d in DRP])
def drips(P):
    o=None
    for x,y,z,l,r in DRP:
        q=cap(P,(x,y*.9,z+.07),(x,y-.012,z-l*.5),r*1.9,r*.50);q=smin(q,ell(P,(x,y-.01,z-l*.75),(r*1.05,r*1.05,r*1.55)),.05);o=q if o is None else np.minimum(o,q)
    return o
base=lambda P:smin(pud(P),drips(P),.02)
v2,f2=mc(base,(-2.1,-1.5,-.07),(1.95,1.55,1.35),(.028,.045,.10)[LOD])
if LOD<2:  # all melted into one skin
    vx=(.0135,.030)[LOD];v,f,n=_run(_me(np.vstack([V3,v2]),np.vstack([F,f2+len(V3)])),[('REMESH',dict(mode='VOXEL',voxel_size=vx,use_smooth_shade=True)),('SMOOTH',dict(factor=.5,iterations=(3,2)[LOD]))]);v,f=deci(v,f,(128000,15000)[LOD]);n=vnorm(v,f)
else:v,f=deci(np.vstack([V3,v2]),np.vstack([F,f2+len(V3)]),2300);n=vnorm(v,f)
f=f[(v[f][:,:,2]>-.055).any(1)];c=colmoon(v,n);x,y,z=v.T
pz=np.clip((.33-z)/.10,0,1)*np.clip((L2(x/1.5,y)-.42)/.25,0,1);pc=mixn(np.tile([.82,.46,.055],(len(v),1)),np.array([.80,.245,.012]),np.clip((.15-z)/.14,0,1)*np.clip(1.1-n[:,2],0,1)+.0);pc=mixn(pc,np.array([.62,.47,.28]),np.clip(n[:,2],0,1)**3*np.clip(.30+.3*NZ([x,y,z],.45),0,.6));c=mixn(c,pc,pz)
# the joint where the top half was set on
ang=np.arctan2(y,x+.9);j=np.abs(z-(2.11+.012*np.sin(ang*3)));jm=np.exp(-(j/.006)**2)*(x<.3);c*=(1-.55*jm)[:,None]
M_=np.array([.78,.78,.78]);put(b,'gold',v,f,n,c/M_,np.stack([x*.9+y*.5,z+y*.3],1))
# thin dark line of the joint itself
if LOD==0:
    from mathutils.bvhtree import BVHTree
    bt=BVHTree.FromPolygons([V(p) for p in v],[tuple(int(i) for i in t) for t in f]);P=[]
    for i in range(150):
        a=2*pi*i/150;o=V((-.93,0,2.11+.012*math.sin(a*3)));dr=V((math.cos(a),math.sin(a),0));h=bt.ray_cast(o+dr*3,-dr)
        if h[0]:P.append(h[0]+dr*.0005)
    b.tint=(.30,.17,.03);b.tube('gold',P,.0022,4,closed=True)
# ---- the rabbit, sewn like a soft toy
BX,BY,BZ=(1508+32-1345)*S,-.335,(776-560)*S+.18   # where it sits
def rab(P):
    x,y,z=P[0]-BX,P[1]-BY,P[2]-BZ
    Q=(x,y,z);bd=ell(Q,(0,0,.17),(.175,.150,.20));bd=smin(bd,ell(Q,(0,.01,.38),(.098,.085,.16)),.10)
    bd=bd+.004*NZ(Q,.09);sm_=np.exp(-(x/.006)**2)*.006*(y<0);bd=bd+sm_
    for s in(-1,1):
        a=cap(Q,(s*.115,.01,.44),(s*.205,-.005,.20),.042,.066);a=smin(a,cap(Q,(s*.205,-.005,.20),(s*.185,-.06,.05),.068,.058),.05);a=a+.003*NZ(Q,.06)+.004*np.exp(-((y+.0)/.006)**2);bd=smin(bd,a,.012)
        k=(s*.085,-.20,.045);ft=(s*.10+.03,-.285,-.385);l=cap(Q,(s*.08,-.06,.06),k,.072,.060);l=smin(l,cap(Q,k,ft,.060,.050),.03);l=l+.003*NZ(Q,.05)+.0035*np.exp(-((x-s*.09-.03*np.clip(-z/.38,0,1))/.006)**2)*(y<-.2);bd=smin(bd,l,.015)
        bd=smin(bd,ell(Q,(ft[0],ft[1]-.03,ft[2]-.03),(.066,.092,.062)),.014)
    return bd
RH=Matrix.Rotation(R2(6),3,'Y')@Matrix.Rotation(R2(-4),3,'X')
def head(P):
    x,y,z=P[0]-BX,P[1]-BY,P[2]-BZ-.50;Q=(x,y,z);h=ell(Q,(0,.012,.19),(.108,.112,.135));h=smin(h,ell(Q,(0,-.030,.105),(.150,.158,.118)),.10)   # a big soft muzzle
    h=h+.0045*np.exp(-(x/.006)**2)*(y<.1)+.007*np.exp(-((z-.125-.35*x*x/.15)/.010)**2)*(y<-.07)*np.exp(-(x/.115)**6)+.002*NZ(Q,.08)
    for s,tx,tz in((-1,-.385,.44),(1,.165,.62)):
        a=np.array([s*.055,.01,.27]);e=np.array([tx,.03,tz]);dv=(e-a);L=np.linalg.norm(dv);dv/=L;t=np.clip(sum((Q[i]-a[i])*dv[i] for i in range(3))/L,0,1);w=np.interp(t,[0,.15,.5,.8,.95,1],[.020,.036,.058,.054,.036,.022]);pr=[Q[i]-a[i]-dv[i]*t*L for i in range(3)];sd=np.array([-dv[2],0,dv[0]]);u=sum(pr[i]*sd[i] for i in range(3));al=sum(pr[i]*dv[i] for i in range(3));q=(L2(u/w,pr[1]/(w*.52),al/.012*.0+al/w)-1)*w*.55;q=q-.004*np.exp(-((np.abs(u)-w*.55)/.012)**2)*(pr[1]<0);h=smin(h,q,.018)
    return h
def crab(v,o):
    z=v[:,2]-BZ;h=np.array([.62,.011,.18]);hd=h;c=np.tile(h,(len(v),1))
    if o:return mixn(np.tile([.59,.011,.157],(len(v),1)),np.array([.34,.011,.085]),np.clip((z-.78)/.22,0,1))
    k=np.clip((.12-z)/.44,0,1);c=mixn(c,np.array([.82,.13,.30]),np.clip(k*2.0,0,1));c=mixn(c,np.array([.84,.46,.26]),np.clip((k-.42)*3.0,0,1));return mixn(c,np.array([.86,.81,.72]),np.clip((k-.80)*9,0,1))
for fn,o,lo,hi,nt in((rab,0,(BX-.33,BY-.45,BZ-.52),(BX+.33,BY+.22,BZ+.58),(26000,5200,420)[LOD]),(head,1,(BX-.48,BY-.25,BZ+.44),(BX+.28,BY+.20,BZ+1.18),(22000,3600,330)[LOD])):
    va,fa=mc(fn,lo,hi,(.0098,.011,.02)[LOD]);va,fa=deci(va,fa,nt);na=grad(fn,va,.003);put(b,'rabt',va,fa,na,crab(va,o)/M_,np.stack([va[:,0]+va[:,1],va[:,2]],1))
# ---- four white floodlights
NL=[]
for x,y,a in((-.55,-2.75,8),(2.35,-1.75,-48),(3.9,-1.2,-72),(-2.9,1.3,120)):
    p=V((x,y,0));d_=V((-.1-x,0-y,0)).normalized();t=Z.cross(d_);f_=(d_*.64+Z*.77).normalized();u=t.cross(f_)*-1;u=u if u.z>0 else -u;c=p+Z*.20;RO=Matrix((t,u,t.cross(u))).transposed()
    b.rbox('flod',c-f_*.02,(.30,.23,.045),RO,(1,1,1));b.rbox('lens',c+f_*.006,(.27,.20,.006),RO,(.95,.95,.92))
    for s in(-1,1):b.rbar('flod',p+t*s*.19+Z*.015+d_*.10,c+t*s*.19,.02,.006,(.8,.8,.8));b.rbar('flod',p+t*s*.19+Z*.015-d_*.10,c+t*s*.19,.02,.006,(.8,.8,.8))
    b.rbar('flod',p+t*-.19+Z*.012+d_*.10,p+t*.19+Z*.012+d_*.10,.03,.006);b.rbar('flod',p+t*-.19+Z*.012-d_*.10,p+t*.19+Z*.012-d_*.10,.03,.006)
    if LOD==0:
        for i in range(7):b.rbox('flod',c-f_*.055+t*(i-3)*.045,(.006,.24,.03),RO,(.7,.7,.7))
        for i in range(6):
            for j in range(4):b.rbox('lens',c+f_*.011+t*(i-2.5)*.048+u*(j-1.5)*.052,(.03,.03,.004),RO,(.9,.85,.5))
    if 0:pass
    NL.append(dict(p=list(c+f_*.10),d=list(f_),a=130,b=.8,e=260,c=[1,.93,.82],r=.10))
__import__('json').dump(NL,open('moon_night.json','w'));hdone(b,'moon')
