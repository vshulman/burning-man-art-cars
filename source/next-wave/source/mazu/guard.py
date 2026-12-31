# The green guardian, Thousand Mile Eye: soft shapes melted together, coloured by the shape they come from. Front -y, z up, feet at 0. python mz/guard.py [preview]
import numpy as np,mcubes,sys,bpy,math
from scipy.spatial import cKDTree
rng=np.random.default_rng(7);A=np.array
STEP=float(sys.argv[2]) if len(sys.argv)>2 else .0105
lo,hi=A([-.80,-.62,-.03]),A([.80,.50,2.52]);n=((hi-lo)/STEP).astype(int)+1
g=np.stack(np.meshgrid(*[lo[i]+STEP*np.arange(n[i]) for i in range(3)],indexing='ij'),-1).astype(np.float32)
D=np.full(n,9.,np.float32);C=np.zeros((*n,3),np.float32)
def region(c,r):
    a=np.clip(((c-r-lo)/STEP).astype(int),0,n-1);b=np.clip(((c+r-lo)/STEP).astype(int)+2,1,n);return tuple(slice(i,j) for i,j in zip(a,b))
def put(f,c,r,col,k=.02,fold=None,sub=False):  # f(p)->distance, in a box round c
    s=region(A(c,float),np.array(r,float)+.05);p=g[s]
    if p.size==0:return
    d=f(p).astype(np.float32);cc=col(p) if callable(col) else np.broadcast_to(A(col,np.float32),p.shape)
    if fold is not None:d=d+fold(p).astype(np.float32)
    o=D[s]
    if sub:h=np.clip(.5-.5*(o+d)/k,0,1);D[s]=o*(1-h)-d*h+k*h*(1-h);w=np.clip((h-.3)*4,0,1)[...,None];C[s]=C[s]*(1-w)+cc*w;return
    h=np.clip(.5+.5*(o-d)/k,0,1);D[s]=o*(1-h)+d*h-k*h*(1-h);w=np.clip((h-.5)*7+.5,0,1)[...,None];C[s]=C[s]*(1-w)+cc*w
def cap(a,b,ra,rb,col,k=.02,fold=None,sq=(1,1)):
    a,b=A(a,float),A(b,float);ba=b-a;L=ba@ba
    def f(p):t=np.clip((p-a)@ba/L,0,1);return np.linalg.norm(p-a-t[...,None]*ba,axis=-1)-(ra+(rb-ra)*t)
    put(f,(a+b)/2,np.abs(ba)/2+max(ra,rb),col,k,fold)
def rotm(e):
    x,y,z=np.radians(e);X=A([[1,0,0],[0,math.cos(x),-math.sin(x)],[0,math.sin(x),math.cos(x)]]);Y=A([[math.cos(y),0,math.sin(y)],[0,1,0],[-math.sin(y),0,math.cos(y)]]);Zm=A([[math.cos(z),-math.sin(z),0],[math.sin(z),math.cos(z),0],[0,0,1]]);return Zm@Y@X
def ell(c,r,col,k=.02,e=(0,0,0),fold=None,sub=False):
    c,r=A(c,float),A(r,float);R=rotm(e)
    def f(p):q=(p-c)@R;a=np.linalg.norm(q/r,axis=-1);b=np.linalg.norm(q/r**2,axis=-1)+1e-6;return a*(a-1)/b
    put(f,c,r.max()+0*r,col,k,fold,sub)
def tube(P,R,col,k=.012,fold=None):
    P=[A(p,float) for p in P];R=R if hasattr(R,'__len__') else [R]*len(P)
    for a,b,x,y in zip(P,P[1:],R,R[1:]):cap(a,b,x,y,col,k,fold)
def crv(P,m=6):
    P=[A(p,float) for p in P];P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]];o=[]
    for i in range(1,len(P)-2):
        for j in range(m):t=j/m;a,b,c,d=P[i-1:i+3];o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[P[-2]]
GR=(.018,.185,.058);GL=(.10,.33,.12);YE=(.36,.215,.030);YD=(.30,.20,.085);BR=(.20,.105,.040);OR=(.42,.085,.022);VI=(.27,.225,.33);GY=(.24,.245,.30);BK=(.02,.02,.018);SK=A
def green(p):  # brighter where the light catches, chalky with dust on top
    t=np.clip(.5+.5*np.sin(p[...,0]*23+p[...,2]*17)*np.sin(p[...,1]*19+p[...,2]*11),0,1)[...,None];return A(GR)*(1-.35*t)+A(GL)*.35*t
def stripes(c1,c2,f,s=.5):
    return lambda p:A(c1)+(A(c2)-A(c1))*np.clip(.5+.5*np.sin(f(p))+s-.5,0,1)[...,None]
# legs in wide trousers, wound with orange ribbons below the knee, grey blue boots
for s,fx,kx,dz in((-1,-.32,-.25,0),(1,.36,.31,0)):
    knee=(kx,-.10,.62);hip=(s*.13,0,.98);an=(fx,-.02,.20)
    fo=lambda p,s=s:.0075*np.sin(p[...,0]*95+np.sin(p[...,2]*11+s)*2.2+p[...,1]*50)*np.clip((p[...,2]-.45)*4,0,1)
    pan=stripes(BR,YE,lambda p:p[...,0]*95+np.sin(p[...,2]*11)*2.2+p[...,1]*50)
    cap(hip,knee,.175,.135,pan,.05,fo);cap(knee,an,.125,.085,pan,.04)
    P=[]
    for i in range(46):
        t=i/45;a=t*2*math.pi*4.3+s;q=A(knee)*(1-t)+A(an)*t;q=q+A([0,0,-.07*(1-t)]);r=(.128*(1-t)+.088*t);tl=.035*math.sin(a*1+1);P.append(q+A([r*math.cos(a),r*math.sin(a),tl]))
    tube(P,.0135,(.47,.13,.045),.006)
    cap((fx,-.0,.17),(fx,.03,.07),.092,.085,GY,.02);cap((fx,.02,.055),(fx+s*.04,-.20,.050),.080,.066,stripes(GY,(.36,.37,.42),lambda p:p[...,1]*60),.03);ell((fx+s*.025,-.10,.018),(.088,.155,.020),(.33,.33,.35),.008,(0,0,s*10))
# trunk
ell((0,.01,1.04),(.24,.185,.17),stripes(BR,YE,lambda p:p[...,0]*80+p[...,2]*20),.05,fold=lambda p:.006*np.sin(p[...,0]*80+p[...,2]*20))
ell((0,.02,1.20),(.215,.175,.20),stripes((.17,.10,.05),YE,lambda p:p[...,2]*75+3*np.abs(p[...,0])*6),.05,fold=lambda p:.006*np.sin(p[...,2]*75+3*np.abs(p[...,0])*6))
ell((0,.02,1.47),(.275,.20,.24),YE,.06,fold=lambda p:.004*np.sin(p[...,2]*60+p[...,0]*20))
# skirt of the coat: two wings swinging out from the belt, orange tails between them
ys=stripes((.17,.13,.07),YE,lambda p:np.arctan2(p[...,0],-p[...,1]+.05)*30,.75)
def flap(P,w,t,col,k=.012,fo=None):
    P=crv(P,4)
    for i,(a,b) in enumerate(zip(P,P[1:])):
        f=(i+.5)/len(P);d=b-a;L=np.linalg.norm(d);d=d/L;x=np.cross(d,A([0,1,0])*1.0);x/=np.linalg.norm(x);y=np.cross(d,x);ww=w[0]+(w[1]-w[0])*f;c=(a+b)/2
        def F(p,c=c,d=d,x=x,y=y,ww=ww,L=L):
            q=p-c;u=np.abs(q@x)-ww+t;v=np.abs(q@y+.022*np.sin((q@x)/ww*5)*f)-t*.25;z=np.abs(q@d)-L*.6;m=np.maximum(np.stack([u,v,z],-1),0);return np.linalg.norm(m,axis=-1)+np.minimum(np.maximum(np.maximum(u,v),z),0)-t*.55
        put(F,c,(ww+L,)*3,col,k)
fd=lambda c1,c2,f=70:stripes(c1,c2,lambda p:p[...,0]*f+p[...,2]*22,.7)
flap([(-.03,-.20,1.19),(-.12,-.25,.98),(-.21,-.27,.80),(-.235,-.25,.64)],(.055,.115),.030,fd((.20,.15,.09),YE));flap([(.03,-.20,1.19),(.15,-.24,1.02),(.29,-.25,.87),(.36,-.22,.74)],(.055,.135),.030,fd((.20,.16,.10),YE))
flap([(-.23,-.29,.66),(-.215,-.27,.60),(-.20,-.25,.55)],(.05,.065),.030,VI);flap([(.33,-.25,.79),(.36,-.24,.74),(.385,-.22,.69)],(.10,.115),.028,VI)
flap([(-.03,-.185,1.13),(-.09,-.225,.94),(-.115,-.23,.76)],(.025,.052),.022,fd((.24,.05,.02),OR,90));flap([(.03,-.185,1.13),(.10,-.215,.95),(.165,-.21,.82)],(.025,.055),.022,fd((.24,.05,.02),OR,90))
for s in(-1,1):flap([(s*.19,-.06,1.12),(s*.30,-.05,.94),(s*.355,-.02,.74)],(.13,.19),.030,fd((.24,.17,.07),YE,60));flap([(s*.10,.17,1.12),(s*.13,.25,.92),(s*.15,.29,.68)],(.13,.17),.030,fd((.24,.17,.07),YE,60))
ell((0,-.205,1.185),(.05,.035,.04),VI,.01)
# sleeves, wide, open at the elbow
sl=lambda p:.0085*np.sin(np.linalg.norm(p-A([0,0,1.62]),axis=-1)*88+p[...,1]*14)
slc=stripes((.17,.12,.05),YE,lambda p:np.linalg.norm(p-A([0,0,1.62]),axis=-1)*88+p[...,1]*14,.75)
cap((-.20,.02,1.62),(-.36,-.02,1.42),.125,.155,slc,.05,sl);cap((-.36,-.02,1.42),(-.33,-.10,1.31),.150,.135,slc,.03,sl)
cap((.20,.02,1.62),(.42,-.01,1.60),.120,.155,slc,.05,sl);cap((.40,-.0,1.58),(.45,.03,1.44),.13,.075,slc,.04,sl)
# right arm: forearm across the chest, closed fist. left arm: up, hand shading the eyes
def arm(P,R):tube(crv(P,5),np.interp(np.linspace(0,1,(len(P)-1)*5+1),np.linspace(0,1,len(R)),R),green,.025)
arm([(-.35,-.07,1.38),(-.33,-.17,1.33),(-.245,-.255,1.46),(-.195,-.285,1.575)],[.088,.098,.085,.060])
arm([(.42,-.03,1.62),(.545,-.09,1.62),(.52,-.125,1.80),(.415,-.165,2.00),(.37,-.18,2.09)],[.085,.098,.082,.058,.047])
ell((-.175,-.295,1.645),(.066,.058,.075),green,.03,(0,20,0))
for i in range(4):
    z=1.69-.036*i;a=(-.215+.004*i,-.335,z);b=(-.155,-.372,z+.006);c=(-.105,-.345,z);d=(-.115,-.300,z);tube([a,b,c,d],[.023,.024,.021,.018],green,.005)
tube([(-.20,-.29,1.72),(-.15,-.33,1.735),(-.11,-.335,1.715)],[.023,.022,.019],green,.006)
ell((.345,-.195,2.150),(.060,.036,.078),green,.03,(0,-20,0))
for i,(x,z,l) in enumerate(((-.045,.052,.92),(-.012,.070,1.05),(.020,.068,1.0),(.048,.052,.82))):
    a=A([.335+x,-.20,2.155+z]);tube([a,a+A([-.022,-.03,.055])*l,a+A([-.065,-.075,.082])*l,a+A([-.115,-.105,.080])*l],[.0195,.0190,.0175,.0135],green,.004)
tube([(.315,-.205,2.10),(.265,-.225,2.115),(.225,-.232,2.150)],[.023,.021,.016],green,.012)
# neck, head: turned a little to its right
cap((0,-.02,1.62),(0,-.05,1.80),.115,.100,green,.05)
HS=1.13;H=A([0,-.055,2.03]);yaw=rotm((6,0,-12));h=lambda x,y,z:tuple(H+yaw@A([x,y,z])*HS);hr=lambda e:tuple(e)
def E(c,r,col=green,k=.02,e=(0,0,0),**q):
    c_,r_=A(h(*c)),A(r,float)*HS;R=yaw@rotm(e)
    def f(p):v=(p-c_)@R;a=np.linalg.norm(v/r_,axis=-1);b=np.linalg.norm(v/r_**2,axis=-1)+1e-6;return a*(a-1)/b
    put(f,c_,r_.max()+0*r_,col,k,**q)
T=lambda P,R,col=green,k=.012,m=5:tube(crv([h(*p) for p in P],m),np.interp(np.linspace(0,1,(len(P)-1)*m+1),np.linspace(0,1,len(R)),R)*HS if hasattr(R,'__len__') else R*HS,col,k)
E((0,0,.03),(.205,.215,.235));E((0,-.05,-.13),(.155,.16,.125),k=.05);E((0,-.155,-.205),(.075,.062,.05),k=.04)   # skull, jaws, chin
for s in(-1,1):
    E((s*.125,-.135,-.060),(.082,.085,.070),k=.04);E((s*.06,-.17,-.10),(.075,.075,.055),k=.03)           # cheek
    E((s*.098,-.175,.055),(.083,.05,.078),(.012,.045,.02),k=.012,sub=True)  # socket
    T([(s*.012,-.222,.045),(s*.05,-.225,.125),(s*.115,-.200,.155),(s*.185,-.125,.125),(s*.215,-.06,.10)],[.024,.028,.027,.022,.012])   # frowning brow
    T([(s*.020,-.215,.035),(s*.055,-.228,.108),(s*.11,-.218,.128),(s*.165,-.165,.085),(s*.178,-.140,.04)],[.012,.015,.016,.013,.010],k=.006)  # upper lid
    T([(s*.022,-.215,.030),(s*.05,-.228,-.010),(s*.105,-.215,-.032),(s*.158,-.165,.0),(s*.178,-.140,.04)],[.011,.014,.015,.013,.010],k=.006)   # lower lid
    T([(s*.045,-.232,-.040),(s*.10,-.215,-.066),(s*.155,-.155,-.045)],[.008,.012,.007],k=.01)
    E((s*.040,-.252,-.066),(.036,.046,.030),k=.018);E((s*.036,-.280,-.090),(.013,.018,.012),(.01,.03,.015),k=.006,sub=True)       # wings of the nose
    T([(s*.055,-.245,-.075),(s*.115,-.200,-.10),(s*.155,-.140,-.085),(s*.165,-.10,-.03)],[.012,.019,.017,.006],k=.012)   # smile fold
    for i in range(6):   # moustache
        a=.012+.0155*i;T([(s*a,-.268+.005*i,-.096),(s*(a+.008+.005*i),-.272+.007*i,-.115),(s*(a+.020+.009*i),-.262+.011*i,-.132+.002*i)],[.006,.0085,.005],(.10,.13,.075),k=.003,m=3)
    E((s*.105,-.232,-.140),(.012,.013,.030),(.45,.42,.32),k=.003,e=(0,s*12,0))   # small tusks
    # ears: long, with a deep hollow, the rim rolled and ridged like a horn
    E((s*.215,.02,-.01),(.055,.10,.16),k=.035);E((s*.268,.01,.035),(.045,.055,.065),(.01,.03,.015),k=.015,sub=True)
    P=crv([h(*q) for q in((s*.235,-.075,-.02),(s*.262,-.060,.09),(s*.275,.02,.13),(s*.285,.09,.08),(s*.275,.105,-.04),(s*.262,.06,-.14),(s*.245,.0,-.215),(s*.23,-.03,-.225))],7)
    for i,(a,b) in enumerate(zip(P,P[1:])):f=i/len(P);r=.027+.012*math.sin(math.pi*f);r*=1+.16*(i%2);r*=HS;cap(a,b,r,r*.93,green,.006)
E((0,-.20,-.03),(.045,.07,.09),k=.03);E((0,-.215,-.125),(.10,.05,.04),k=.03);T([(0,-.205,.10),(0,-.245,.03),(0,-.285,-.040),(0,-.290,-.062)],[.026,.031,.036,.029],k=.02)
for q in(-.016,.016):T([(q,-.232,.135),(q*.7,-.238,.085)],[.008,.006],k=.006)
T([(-.178,-.140,-.080),(-.115,-.222,-.140),(-.035,-.262,-.150),(0,-.262,-.145),(.035,-.262,-.150),(.115,-.222,-.140),(.178,-.140,-.080)],[.006,.013,.017,.014,.017,.013,.006],(.10,.24,.085),k=.006)
T([(-.160,-.150,-.095),(-.095,-.215,-.168),(0,-.250,-.188),(.095,-.215,-.168),(.160,-.150,-.095)],[.006,.014,.019,.014,.006],(.10,.24,.085),k=.006)
T([(-.178,-.148,-.084),(-.10,-.232,-.154),(0,-.270,-.167),(.10,-.232,-.154),(.178,-.148,-.084)],.0068,(.008,.014,.008),k=.002)
# hair: thick locks combed back from the forehead
for i in range(15):
    a=(i-7)/7*1.38;x,z=math.sin(a),math.cos(a);w=1+.05*(i%2);T([(x*.175,-.120+.03*abs(a),.03+z*.175),(x*.205*w,-.06,.045+z*.215*w),(x*.222*w,.045,.04+z*.225*w),(x*.20,.15,.01+z*.17),(x*.13,.205,-.05+z*.07)],[.016,.026,.029,.026,.016],lambda p:green(p)*.72,k=.004,m=4)
# rim of the bib, twisted cords, belt
def bib(a,rx,rz,zc=1.66):   # on the chest, a = angle from hanging down
    x=rx*math.sin(a);z=zc-rz*math.cos(a);d=1-(x/.30)**2-((z-1.47)/.29)**2;return A([x,.02-.215*math.sqrt(max(.02,d))-.008,z])
tube([bib(a,.225,.36) for a in np.linspace(-1.75,1.75,28)],.022,YE,.012)
for a,b in zip(np.linspace(-1.7,1.6,60),np.linspace(-1.64,1.66,60)):cap(bib(a,.200,.335)+A([0,-.006,0]),bib(b,.196,.325)+A([0,-.006,0]),.009,.006,(.20,.17,.12),.003)
# ---- eyeballs sewn on everywhere: (place, size, colour of the iris)
IR=[(.03,.09,.36),(.40,.045,.03),(.05,.26,.09),(.25,.15,.36),(.42,.18,.03),(.45,.10,.16),(.05,.17,.42)]
EY=[]
def eye(p,r,o,c=None):EY.append((A(p,float),r,A(o,float)/np.linalg.norm(o),IR[rng.integers(7)] if c is None else c))
for a,c in((-.62,3),(0,0),(.62,1)):eye(bib(a*1.25,.115,.135)+A([0,-.012,0]),.047,(math.sin(a)*.5,-1,.15),IR[c])
for a in(-1.25,1.25):eye(bib(a*1.25,.13,.16)+A([0,-.01,0]),.038,(math.sin(a)*.7,-1,.2))
for q,(rx,rz,k,r) in enumerate(((.150,.205,9,.024),(.172,.262,11,.0235),(.180,.305,15,.0135))):
    for a in np.linspace(-1.45,1.45,k):eye(bib(a,rx,rz)+A([0,-.006,0]),r*rng.uniform(.9,1.12),(math.sin(a)*.5,-1,-.05))
def along(P,k,r0,r1,o,off=.0):
    P=crv(P,6)
    for i in range(k):
        t=(i+.5)/k*(len(P)-1);j=int(t);p=P[j]+(P[j+1]-P[j])*(t-j) if j<len(P)-1 else P[j];r=r0+(r1-r0)*i/max(1,k-1);eye(p+A(o)/np.linalg.norm(o)*off,r*rng.uniform(.88,1.12),o)
along([(-.06,-.262,1.15),(-.135,-.300,.98),(-.185,-.325,.80),(-.20,-.315,.69)],10,.017,.022,(-.1,-1,0));along([(-.10,-.235,1.13),(-.21,-.285,.96),(-.275,-.285,.80),(-.29,-.27,.66)],6,.028,.045,(-.45,-1,.05))
along([(.11,-.250,1.13),(.24,-.285,1.02),(.35,-.27,.90),(.41,-.24,.79)],5,.036,.050,(.4,-1,.2));along([(.30,-.29,.85),(.40,-.27,.76),(.46,-.24,.68)],6,.016,.022,(.3,-1,.1))
for s in(-1,1):along([(s*.215,-.16,1.12),(s*.30,-.10,1.05),(s*.33,.03,1.02),(s*.27,.17,1.03),(s*.12,.24,1.05)],11,.020,.020,(s*1,-.2,.2),.0);along([(s*.27,-.19,1.03),(s*.37,-.10,.94),(s*.405,.03,.90),(s*.33,.20,.91),(s*.14,.285,.93)],7,.043,.043,(s*1,0,.2),.0)
fw=yaw@A([0,-1,0])
for i in range(11):
    a=(i%6-2.5)/2.5*.62 if i<6 else (i-8)/2*.42;z=.170+.022*math.cos(a*2) if i<6 else .213;x=math.sin(a)*.17;eye(h(x,-.196+.35*x*x*3+(.030 if i>5 else 0),z),.0165,yaw@A([x*2.4,-1,.65]),(.03,.20,.07) if i%4 else (.05,.10,.40))
BIG=[(A(h(s*.097,-.158,.050)),.074*HS,(yaw@A([s*.16-.10,-1,-.05])),(.13,.15,.30)) for s in(-1,1)]
def ball(p,r,o,ir,q,big=False):  # white ball, painted iris with rays, pupil, a fleck of light
    o=A(o)/np.linalg.norm(o);x=np.cross(o,A([0,0,1.]));x/=np.linalg.norm(x);y=np.cross(x,o);T_=([0,.30,.33,.52,.74,.79,1.1,1.6] if big else [0,.17,.20,.40,.62,.66,1.05,1.6]) if q==0 else [0,.22,.60,.66,1.5] if q==1 else [0,.62,1.4];m=(20 if big else 9) if q==0 else (10 if big else 6) if q==1 else 4;V_=[];C_=[];F=[];W=A([.52,.50,.45]) if not big else A([.40,.42,.52])
    for j,t in enumerate(T_):
        for i in range(m):
            a=2*math.pi*i/m;V_.append(p+r*(o*math.cos(t)+(x*math.cos(a)+y*math.sin(a))*math.sin(t)*(1.0)));ray=.72+.5*(i%2)
            C_.append(A([.010,.010,.012]) if (t<=(.30 if big else .17+.05*(q>0))) else A(ir)*ray if t<(.75 if big else .64) and t>.19 else W if t<1.3 else W*.45)
    if q==0 and not big:
        C_[2]=C_[3]=A([.7,.7,.7])
    for j in range(len(T_)-1):
        for i in range(m):a,b,c,d=j*m+i,j*m+(i+1)%m,(j+1)*m+(i+1)%m,(j+1)*m+i;F+=([(a,b,c)] if j>0 else [])+[(a,c,d)]
    return V_,C_,F
from scipy.ndimage import map_coordinates
dv=lambda p:float(map_coordinates(D,((p-lo)/STEP)[:,None],order=1,mode='nearest')[0])
for i,(p,r,o,c) in enumerate(EY):   # every eye sits on the surface under it
    q=p.copy()
    for _ in range(12):q=q-o*np.clip(dv(q)-.12*r,-.03,.03)*.8
    EY[i]=(q if np.linalg.norm(q-p)<.16 else p,r,o,c)
v,f=mcubes.marching_cubes(D,0.);v=v*STEP+lo
from scipy.ndimage import map_coordinates
cols=np.stack([map_coordinates(C[...,i],((v-lo)/STEP).T,order=1) for i in range(3)],1)
# grooves: darker where the surface dips below a smoothed copy, chalky dust where it looks up
nr=np.zeros_like(v);fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);[np.add.at(nr,f[:,i],fn) for i in range(3)];nr/=np.linalg.norm(nr,axis=1,keepdims=True)+1e-9
if (nr*(v-v.mean(0))).sum(1).mean()<0:nr=-nr;f=f[:,::-1]
tr=cKDTree(v);dd,ix=tr.query(v,24,distance_upper_bound=.05);ix=np.where(ix==len(v),np.arange(len(v))[:,None],ix);cv=((v[ix].mean(1)-v)*nr).sum(1)/STEP
# wider hollows, from the distance field itself
ao=sum(np.clip(map_coordinates(D,((v+nr*q-lo)/STEP).T,order=1,mode='nearest')/q,0,1) for q in(.02,.04,.07))/3
gv=np.clip(1-np.clip(cv,0,.5)*4.5,.12,1)*np.clip(.05+1.05*ao**1.4,.10,1)
cols=np.clip(cols.mean(1,keepdims=True)+(cols-cols.mean(1,keepdims=True))*1.12,.004,1)*gv[:,None];du=np.clip(nr[:,2]-.25,0,1)*.07*np.clip(ao*1.3-.3,0,1)*(.6+.4*np.sin(v[:,0]*31)*np.sin(v[:,1]*27+v[:,2]*13));cols=cols*(1-du[:,None])+A([.40,.36,.26])*du[:,None]
kt=cKDTree(v)
bpy.ops.wm.read_factory_settings(use_empty=True)
for lod,t in((0,27000),(1,4600),(2,700)):
    me=bpy.data.meshes.new('g');me.from_pydata(v.tolist(),[],f.tolist());o=bpy.data.objects.new('g',me);bpy.context.scene.collection.objects.link(o);bpy.context.view_layer.objects.active=o;m=o.modifiers.new('d','DECIMATE');m.ratio=t/len(f);m=o.modifiers.new('t','TRIANGULATE')
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data;v2=np.array([q.co[:] for q in e.vertices]);f2=np.array([q.vertices[:] for q in e.polygons]);_,i2=kt.query(v2,1 if lod==0 else 6);c2=cols[i2] if lod==0 else cols[i2].mean(1)
    Vs=[v2];Cs=[c2];Fs=[f2];nn=len(v2)
    for E_ in BIG+EY if lod<2 else BIG+[q for q in EY if q[1]>.035]:
        a,b,c=ball(*E_,lod,E_[1]>.06);Vs.append(A(a));Cs.append(A(b));Fs.append(A(c)+nn);nn+=len(a)
    V3,C3,F3=map(np.concatenate,(Vs,Cs,Fs));np.savez(f'mz/guard_{lod}.npz',v=V3,f=F3,t=C3);print(lod,len(F3),len(EY));bpy.data.objects.remove(o)
if len(sys.argv)>1 and sys.argv[1]=='p':
    from mathutils import Vector
    me=bpy.data.meshes.new('g');q=np.load('mz/guard_0.npz');me.from_pydata(q['v'].tolist(),[],q['f'].tolist());a=me.color_attributes.new('t','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[q['t'],np.ones(len(q['t']))].ravel());[setattr(p,'use_smooth',True) for p in me.polygons]
    o=bpy.data.objects.new('g',me);sc=bpy.context.scene;sc.collection.objects.link(o);mt=bpy.data.materials.new('m');mt.use_nodes=True;nt=mt.node_tree;b=nt.nodes['Principled BSDF'];at=nt.nodes.new('ShaderNodeAttribute');at.attribute_name='t';nt.links.new(at.outputs[0],b.inputs[0]);b.inputs['Roughness'].default_value=.38;me.materials.append(mt)
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.12,.22,.5,1);s=bpy.data.lights.new('s','SUN');s.energy=4;so=bpy.data.objects.new('s',s);so.rotation_euler=(.8,-.35,.2);sc.collection.objects.link(so)
    sc.render.engine='CYCLES';sc.cycles.samples=16;sc.cycles.use_denoising=True;sc.view_settings.view_transform='Standard'
    from PIL import Image;S=Image.new('RGB',(2000,1200))
    for i,(p,t,l,wd) in enumerate((((-.7,-3.6,.5),(0,0,1.25),42,700),((-.75,-1.2,1.75),(-.02,-.05,1.85),36,1300))):
        cd=bpy.data.cameras.new('c');cd.lens=l;co=bpy.data.objects.new('c',cd);sc.collection.objects.link(co);sc.camera=co;co.location=p;co.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();sc.render.resolution_x,sc.render.resolution_y=wd,1200;sc.render.filepath='/tmp/g.png';bpy.ops.render.render(write_still=True);S.paste(Image.open('/tmp/g.png').convert('RGB'),(0 if i==0 else 700,0))
    S.save('/tmp/guard.jpg')
