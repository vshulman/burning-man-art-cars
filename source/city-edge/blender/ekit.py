# parts for the camp fronts at the city's edge. Front faces -Y, x to the right, metres. No names, no logos: nothing here is a particular camp
from campkit import *
WARM='#ffb765'
def festoon(b,a,c,n=10,sag=.5,col=WARM,lamps=2,w=16,r=.045):
    a,c=V(a),V(c); P=lambda t:a.lerp(c,t)-V((0,0,sag*4*t*(1-t))); b.c('#1c1a19'); b.tube('pole',[P(t) for t in np.linspace(0,1,9)],.008,3)
    for i in range(n): p=P((i+.5)/n); b.c(col if isinstance(col,str) else col[i%len(col)]); b.pill('bulb',p-V((0,0,.06)),(r*2,r*2,r*2.5),None,1.,5,4)
    for i in range(lamps): b.lamp(P((i+.5)/lamps)-V((0,0,.25)),col if isinstance(col,str) else col[i%len(col)],w)
def pole(b,x,y,h,col='#8f8a80',r=.03,top=None,guy=True):
    b.c(col); b.tube('pole',[(x,y,0),(x+rr(-.05,.05),y,h)],r,6)
    if top: b.c(top); b.pill('bulb',(x,y,h+.08),(.18,.18,.2),None,1.,7,5)
def guy(b,a,c): b.c('#cfc8b8'); b.tube('pole',[a,c],.010,3)
def rebar(b,x,y): b.c('#c9542a'); b.tube('pole',[(x,y,0),(x,y,.28)],.022,4)
def feather(b,x,y,h,col,az=0.):
    # tall thin flag on a whip pole
    pole(b,x,y,h,'#b9b4a8',.022); b.c(col,.06); ph=rr(0,6); b.sheet([[V((x+math.cos(az)*w*(.55+.25*math.sin(t*3.1)),y+math.sin(az)*w*.6+.10*math.sin(t*5+ph+w*3)*w,h-.1-(h*.55)*t)) for w in(0,.4,.8,1.)] for t in np.linspace(0,1,10)])
def bike(b,x,y,rz=0,lean=.16,col=None,lit=None):
    X=T((x,y,0),rz)@Matrix.Rotation(lean,4,'X'); R=.33; f=lambda *p:X@V(p); col=col or random.choice(['#a23a3a','#3b6f8f','#d6c9a8','#4f7f58','#c87f2e','#7b4f8e','#d98aa8','#34404a'])
    for cx in(-.54,.54):
        pts=[f(cx+math.cos(a)*R,0,R+math.sin(a)*R) for a in np.linspace(0,2*pi,17)[:-1]]; b.c('#191817'); b.tube('solid',pts,.024,4,closed=True)
        if lit: b.c(lit); b.tube('neon',[f(cx+math.cos(a)*(R-.045),0,R+math.sin(a)*(R-.045)) for a in np.linspace(0,2*pi,15)[:-1]],.011,3,closed=True)
        b.c('#8c8a86')
        for k in range(5): a=k*pi/5+.2; b.tube('pole',[f(cx+math.cos(a)*R*.95,0,R+math.sin(a)*R*.95),f(cx-math.cos(a)*R*.95,0,R-math.sin(a)*R*.95)],.0035,3,cap=False)
    b.c(col)
    for p in([(-.54,0,R),(-.06,0,.30),(.40,0,.80),(-.20,0,.80),(-.06,0,.30)],[(-.54,0,R),(-.20,0,.78),(-.24,0,.92)],[(.54,0,R),(.40,0,.80),(.36,0,1.02)]): b.tube('pole',[f(*q) for q in p],.018,5)
    b.c('#262423'); b.pill('solid',f(-.25,0,.95),(.26,.17,.07),X.to_3x3(),.7,7,4); b.tube('pole',[f(.22,-.30,1.06),f(.36,-.12,1.03),f(.36,.12,1.03),f(.22,.30,1.06)],.013,4)
    if random.random()<.5: b.c(random.choice(['#8a6a43','#5b5a55','#c9b38a'])); b.box('solid',f(.60,0,.88),(.30,.34,.22),X.to_3x3(),.02)
def bikes(b,L,lit=.45):
    # L: (x0, x1, y, how many): a loose row, standing at all angles
    for x0,x1,y,n in L:
        for i in range(n): bike(b,x0+(x1-x0)*(i+.5)/n+rr(-.15,.15),y+rr(-.3,.3),pi/2+rr(-.45,.45)+(pi if random.random()<.4 else 0),rr(.10,.24),None,random.choice(['#ff3fa4','#26c8ff','#47ff7a','#ffb030','#8a5cff']) if random.random()<lit else None)
def truck(b,x,y,rz=0,L_=7.4,box='#d9d6ce',cab='#e3e0d8',ramp=False,open_=False):
    # box truck, nose to +x
    X0=b.X; b.X=T((x,y,0),rz); q=L_/2; b.c(box,.03); b.box('solid',(-.9,0,2.15),(L_-1.9,2.44,2.55),None,.05); b.c('#b9b5aa'); b.box('solid',(-.9,0,.86),(L_-1.9,2.3,.10)); b.c(cab,.03)
    b.box('solid',(q-.95,0,1.35),(1.75,2.2,1.35),None,.16); b.box('solid',(q-1.35,0,2.20),(1.05,2.05,.75),None,.20); b.c('#15181b'); b.box('solid',(q-.84,0,2.16),(.16,1.8,.56),Matrix.Rotation(-.35,3,'Y'),.03)
    for s in(-1,1): b.box('solid',(q-1.38,s*1.03,2.16),(.66,.03,.46),None,.02)
    b.c('#3a3835'); b.box('solid',(0,0,.62),(L_-.6,.9,.22)); b.box('solid',(q-.04,0,.72),(.12,2.1,.26),None,.04); b.c('#c8c4ba'); b.box('solid',(-.9,0,.98),(L_-1.86,2.47,.07))
    for s in(-1,1): b.c('#f2e8c8'); b.pill('solid',(q-.06,s*.78,1.08),(.08,.26,.2),None,.6,7,4)
    for wx in(q-1.05,-q+1.5):
        for s in(-1,1): b.c('#1b1a18'); b.lathe('solid',(wx,s*1.02,.45),(0,s,0),[(-.14,.02),(-.14,.42),(-.10,.45),(.10,.45),(.14,.40),(.14,.24)],16); b.c('#a9a59a'); b.lathe('solid',(wx,s*1.02,.45),(0,s,0),[(.14,.24),(.06,.20),(.08,.06),(.12,.0)],12)
    if open_: b.c('#17130f'); b.box('solid',(-q+.03,0,2.1),(.06,2.1,2.2)); 
    if ramp: b.c('#9c9a94'); b.add('solid',[(-q+.02,-.45,.85),(-q+.02,.45,.85),(-q-2.6,.45,.03),(-q-2.6,-.45,.03)],[(0,1,2,3)])
    b.X=X0
def pickup(b,x,y,rz=0,col='#dcd9d0',L_=5.5,load=True):
    X0=b.X; b.X=T((x,y,0),rz); q=L_/2; b.c(col,.02)
    b.box('solid',(0,0,.78),(L_,1.9,.52),None,.10); b.box('solid',(q-.78,0,1.03),(1.45,1.84,.22),None,.10); b.box('solid',(.35,0,1.30),(1.9,1.78,.40),None,.12); b.box('solid',(.28,0,1.66),(1.35,1.62,.34),None,.16)
    for s in(-1,1): b.box('solid',(-q+1.0,s*.90,1.12),(2.0,.10,.34),None,.04)
    b.box('solid',(-q+.05,0,1.12),(.10,1.8,.34),None,.04); b.c('#17191b'); b.box('solid',(1.08,0,1.56),(.10,1.52,.46),Matrix.Rotation(-.62,3,'Y'),.03); b.box('solid',(-.48,0,1.60),(.05,1.45,.34),None,.02); b.box('solid',(-q+1.0,0,.98),(1.9,1.62,.06))
    for s in(-1,1): b.box('solid',(.32,s*.875,1.60),(1.35,.03,.33),None,.02)
    b.c('#8f8b82'); b.box('solid',(q+.03,0,.62),(.12,1.85,.20),None,.04); b.box('solid',(-q-.03,0,.60),(.12,1.85,.18),None,.04); b.c('#24211f'); b.box('solid',(q-.005,0,.90),(.04,1.1,.20))
    for s in(-1,1): b.c('#f0e6c6'); b.box('solid',(q-.01,s*.72,.92),(.05,.26,.18),None,.03); b.c('#7a1512'); b.box('solid',(-q+.0,s*.84,.98),(.05,.14,.30))
    for wx in(q-.95,-q+1.15):
        for s in(-1,1): b.c('#1b1a18'); b.lathe('solid',(wx,s*.84,.38),(0,s,0),[(-.12,.02),(-.12,.35),(-.08,.38),(.09,.38),(.12,.34),(.12,.20)],16); b.c('#b0aca2'); b.lathe('solid',(wx,s*.84,.38),(0,s,0),[(.12,.20),(.06,.17),(.09,.0)],12)
    if load:
        for i in range(3): b.c(random.choice(['#3b5f86','#a5452f','#8a7a5a','#55604f'])); b.pill('solid',(-q+.5+.55*i,rr(-.4,.4),1.2),(.6,.55,.5),Matrix.Rotation(rr(0,3),3,'Z'),.4,9,5,.1)
    b.X=X0
def cone(b,x,y,rot=0.):
    b.c('#1d1b1a'); b.box('solid',(x,y,.02),(.36,.36,.04),Matrix.Rotation(rr(0,1),3,'Z'),.01); b.c('#e0501c'); b.lathe('solid',(x,y,.03),(0,0,1),[(0,.135),(.28,.085)],12); b.c('#e6e2da'); b.lathe('solid',(x,y,.03),(0,0,1),[(.28,.085),(.44,.058)],12); b.c('#e0501c'); b.lathe('solid',(x,y,.03),(0,0,1),[(.44,.058),(.68,.022),(.69,.0)],12)
def barricade(b,x,y,rz=0,W=2.4):
    # A-frame road barrier, two boards with orange and white stripes
    X0=b.X; b.X=T((x,y,0),rz)
    for s in(-1,1):
        b.c('#d9d4c8'); b.tube('solid',[(s*(W/2-.2),-.34,0),(s*(W/2-.2),0,1.08)],.028,4); b.tube('solid',[(s*(W/2-.2),.34,0),(s*(W/2-.2),0,1.08)],.028,4)
    for z,y_ in((.92,-.075),(.52,-.19)):
        n=12
        for i in range(n): b.c('#dd5a1e' if i%2 else '#e8e4da'); k=W/n; x0=-W/2+i*k; d=.09; b.add('solid',[(x0-d*(i>0),y_,z-.1),(x0+k-d*(i<n-1),y_,z-.1),(x0+k+d*(i<n-1),y_,z+.1),(x0+d*(i>0),y_,z+.1)],[(0,1,2,3)],smooth=False)
        b.c('#cfc9bc'); b.box('solid',(0,y_+.02,z),(W,.03,.2),None,.004)
    for s in(-1,1): b.c('#ffae2a'); b.pill('bulb',(s*(W/2-.15),0,1.16),(.12,.07,.14),None,.8,7,5)
    b.lamp((0,-.5,1.1),'#ffae2a',7); b.X=X0
def barrel(b,x,y,fire=True):
    b.c('#6b3f2a',.1); b.lathe('solid',(x,y,0),(0,0,1),[(0,.29),(.28,.29),(.30,.305),(.32,.29),(.58,.29),(.60,.305),(.62,.29),(.88,.29),(.89,.27),(.72,.25)],16); b.paint(lambda p:tuple(c*(1+.9*nz((p.x*6,p.y*6,p.z*5),1)) for c in lin('#6b4632')))
    b.c('#ff7a22'); b.lathe('bulb',(x,y,.74),(0,0,1),[(0,.25),(.03,.15),(.07,.0)],9); b.lamp((x,y,1.15),'#ff8a35',42)
def dome(b,x,y,R,cover=None,h=.62,freq=None,bands=5,seg=15,col='#b8b4aa',open_=.9,lit=None):
    # geodesic look: rings with staggered struts; cloth on all but the doorway towards -y
    rings=[]; A0=-pi/2
    for i in range(bands+1):
        t=i/bands; e=t*pi/2*.985-.06*(1-t); r=R*math.cos(e); z=max(0,R*h/.62*.72*math.sin(max(0,e))); rings.append([V((x+math.cos(A0+2*pi*(j+.5*(i%2))/seg)*r,y+math.sin(A0+2*pi*(j+.5*(i%2))/seg)*r,z)) for j in range(seg)])
    b.c(col)
    for i in range(bands+1):
        for j in range(seg):
            p=rings[i][j]; 
            if i<bands: b.tube('pole',[p,rings[i][(j+1)%seg]],.022,4,cap=False)
            if i<bands:
                for k in(0,-1) if i%2==0 else (0,1): b.tube('pole',[p,rings[i+1][(j+k)%seg]],.022,4,cap=False)
    if cover:
        c=V((x,y,0))
        for i in range(bands):
            for j in range(seg):
                a,a2=rings[i][j],rings[i][(j+1)%seg]; u=rings[i+1]; k=j if i%2==0 else (j+1)%seg; up=u[k]; up0=u[(j-1)%seg] if i%2==0 else u[j]
                for tri,ce in(((a,a2,up),(a+a2+up)/3),((a,up,up0),(a+up+up0)/3)):
                    w=math.atan2(ce.x-x,-(ce.y-y))
                    if abs(w)<open_*(1 if i<2 else .55 if i<3 else 0): continue
                    b.c(cover[(i*2+j*3)%len(cover)] if isinstance(cover,(list,tuple)) else cover,.05); o=(ce-c).normalized()*.03; A,B_,C_=[q+o for q in tri]; n=4; vs,fs,uv=[],[],[]
                    for p in range(n+1):
                        for q in range(n+1-p): s,t=p/n,q/n; v=A*(1-s-t)+B_*s+C_*t; v=v-(ce-c).normalized()*.10*27*s*t*(1-s-t); vs.append(v); uv.append((v.x*.45+v.y*.3,v.z*.45))
                    ix=lambda p,q:sum(n+1-m for m in range(p))+q
                    for p in range(n):
                        for q in range(n-p):
                            fs.append((ix(p,q),ix(p+1,q),ix(p,q+1)))
                            if q<n-p-1: fs.append((ix(p+1,q),ix(p+1,q+1),ix(p,q+1)))
                    b.add('cloth',vs,fs,uv)
def sail(b,P,col,sag=.45,n=9):
    # tensioned shade sail with three or four corners, edges curved in
    P=[V(p) for p in P]; 
    if len(P)==3: P=[P[0],P[1],P[2],P[2].lerp(P[0],.02)]
    a,c,d,e=P; G=[]; m=sum(P,V())/4
    for i in range(n+1):
        R=[]
        for j in range(n+1):
            u,v=j/n,i/n; p=a.lerp(c,u).lerp(e.lerp(d,u),v); k=1-.16*(4*u*(1-u)*(2*v-1)**4+4*v*(1-v)*(2*u-1)**4); p=m+(p-m)*k; p.z-=sag*16*u*(1-u)*v*(1-v)*.5; R.append(p)
        G.append(R)
    b.c(col,.05); b.sheet(G)
def mast(b,x,y,h,col='#8a6f4d',r=.09): b.c(col,.08); b.tube('timber',[(x,y,0),(x+rr(-.08,.08),y+rr(-.08,.08),h)],[r,r*.65],7)
def wall(b,x0,x1,y,h,col,scal=.35,post=2.6,pc='#8a6f4d'):
    # cloth fence between posts, top edge hanging in a curve, held tight at the foot
    n=max(1,round(abs(x1-x0)/post)); 
    for i in range(n):
        a=x0+(x1-x0)*i/n; c=x0+(x1-x0)*(i+1)/n; b.c(col if isinstance(col,str) else col[i%len(col)],.06); ph=rr(0,9)
        b.sheet([[V((a+(c-a)*u,y+.05*math.sin(u*9+ph)*math.sin(t*pi)+.10*nz((u*3+a,t*2,ph)),(h-scal*4*u*(1-u))*(1-t))) for u in np.linspace(0,1,11)] for t in np.linspace(0,1,7)])
    for i in range(n+1): mast(b,x0+(x1-x0)*i/n,y+.06,h+.25,pc,.045)
def bell(b,x,y,R,h,col,lit=True,door=True,glow='#ffb765'):
    # round canvas tent with a low wall
    n=24; w=.75; b.c(col,.03); P=[]
    for r,z in((R,0),(R*1.0,w*.5),(R*1.02,w),(R*.72,w+(h-w)*.24),(R*.44,w+(h-w)*.50),(R*.2,w+(h-w)*.77),(.03,h)): P.append([V((x+math.cos(2*pi*j/n-pi/2)*r*(1+.018*math.cos(j*pi)),y+math.sin(2*pi*j/n-pi/2)*r*(1+.018*math.cos(j*pi)),z)) for j in range(n+1)])
    b.sheet(P); 
    if door: b.c('#2a1c12'); b.add('cloth',[(x-.6,y-R*1.02-.05,.02),(x+.6,y-R*1.02-.05,.02),(x+.5,y-R*1.02-.05,w),(x-.5,y-R*1.02-.05,w),(x,y-R*.60-.05,w+(h-w)*.37)],[(0,1,2,3),(3,2,4)]); b.c('#ffb765'); b.pill('bulb',(x,y-R*1.02-.12,w*1.1),(.16,.12,.2),None,1.,6,4)
    for j in range(8): a=2*pi*(j+.5)/8; guy(b,(x+math.cos(a)*R*1.02,y+math.sin(a)*R*1.02,w),(x+math.cos(a)*R*1.45,y+math.sin(a)*R*1.45,.02))
    if lit: b.lamp((x,y,h*.45),glow,70); b.lamp((x,y-R*1.3,1.1),glow,14)
def hexa(b,x,y,rz=0,col='#c2c4c4',R=2.44):
    # hexayurt: foil insulation boards taped at the seams
    X0=b.X; b.X=T((x,y,0),rz); k=[V((math.cos(pi*i/3)*R,math.sin(pi*i/3)*R,0)) for i in range(6)]; top=V((0,0,2.44))
    for i in range(6):
        a,c=k[i],k[(i+1)%6]; up=V((0,0,1.22)); b.c(col,.10); G=[[(a.lerp(c,u)+up*t) for u in np.linspace(0,1,5)] for t in(1,.5,0)]; b.grid('solid',G); b.c(col,.10); b.grid('solid',[[(a.lerp(c,u)+up).lerp(top,t) for u in np.linspace(0,1,5)] for t in(1,.66,.33,0)]); b.c('#e2e0da'); b.tube('solid',[a,a+up,top],.035,4)
    b.c('#8d8b85'); b.box('solid',(k[3]+k[4])/2+V((-.02,-.03,.58)),(.75,.05,1.05),Matrix.Rotation(-pi/3,3,'Z'),.01); b.X=X0
def hut(b,x,y,rz=0,w=3.6,d=6,h=2.5,col='#9fa7a8'):
    # half-round tarp over bent pipes
    X0=b.X; b.X=T((x,y,0),rz); P=[[V((-math.cos(a)*w/2,yy,math.sin(a)**.85*h*(1-.03*math.sin(i*pi)))) for a in np.linspace(.02,pi-.02,15)] for i,yy in enumerate(np.linspace(-d/2,d/2,9))]; b.c(col,.04); b.sheet(P); b.c('#dcdad2')
    for yy in np.linspace(-d/2,d/2,4): b.tube('pole',[V((-math.cos(a)*w/2,yy,math.sin(a)**.85*h)) for a in np.linspace(0,pi,13)],.022,5)
    b.X=X0
def carport(b,x,y,w=6,d=5,h=2.5,col='#d6d1c4',sides=None,valance=True):
    b.c(col,.03); b.span((x-w/2,y-d/2,h),(x+w/2,y-d/2,h),(x+w/2,y+d/2,h+.25),(x-w/2,y+d/2,h+.25),.16,10,8,.05); b.c('#a9a7a2')
    for i in(-1,0,1):
        for j in(-1,1): b.tube('pole',[(x+i*w/2,y+j*d/2,0),(x+i*w/2,y+j*d/2,h+(.25 if j>0 else 0))],.024,5)
    if valance: b.c(col,.04); b.curtain((x-w/2,y-d/2,h),(x+w/2,y-d/2,h),.34,.02,.6,k=2)
    if sides: b.c(sides,.05); b.curtain((x-w/2,y+d/2,h+.2),(x+w/2,y+d/2,h+.2),h+.15,.05,.8,k=5)
def junk(b,x0,x1,y0,y1,n=8):
    for _ in range(n):
        x,y,k=rr(x0,x1),rr(y0,y1),random.random()
        if k<.3: b.cooler(x,y,rr(0,3),random.choice(['#2f6fb0','#a8322c','#d8d4c8']))
        elif k<.5: b.jug(x,y,rr(0,3))
        elif k<.75: b.c(random.choice(['#3f3f3c','#5a6b52','#6b5a44','#2f4a66']),.1); b.box('solid',(x,y,.2),(.75,.5,.4),Matrix.Rotation(rr(0,3),3,'Z'),.04)
        else: b.chair(x,y,rr(-.6,.6),random.choice(['#35587a','#7a2f2f','#3d6446','#4a4a48']))
