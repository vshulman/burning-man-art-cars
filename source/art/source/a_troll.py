from artlib import *
random.seed(8);b=A();WD=[(.52,.35,.20),(.58,.40,.24),(.47,.31,.18),(.62,.44,.27),(.42,.29,.18),(.50,.38,.26)]
def wt(k=1):c=random.choice(WD);q=rr(.8,1.15)*k;return tuple(x*q for x in c)
def ring(c,ax,rx,ry,n,up=(1,0,0),sq=0):  # n corners round an axis; rx along 'up'
    ax=V(ax).normalized();u=V(up);u=(u-ax*u.dot(ax)).normalized();v=ax.cross(u);return [V(c)+u*(math.cos(2*pi*(i+.5)/n)*rx)+v*(math.sin(2*pi*(i+.5)/n)*ry) for i in range(n)]
def quad(m,q,tint,ln=None):
    b.tint=tint;ou,ov=rr(0,3),rr(0,3);u=(q[1]-q[0]);w=(q[3]-q[0]).length;b.add(m,q,[(0,1,2,3)],[(ou,ov),(ou+u.length*.8,ov),(ou+u.length*.8,ov+w*.8),(ou,ov+w*.8)],False)
def planks(R,pw=.17,capA=False,capB=False,ctr=None):  # boards along the limb over a dark core
    n=len(R[0]);cs=[sum(r,V())/n for r in R]
    for i in range(len(R)-1):
        A0,B0=R[i],R[i+1]
        for j in range(n):
            a,c,d,e=A0[j],A0[(j+1)%n],B0[(j+1)%n],B0[j];w=max((c-a).length,(d-e).length);k=max(1,round(w/pw)) if not FAR else 1;nn=(d-a).cross(c-a);nn=nn.normalized() if nn.length>1e-9 else V((0,0,1));mid=(a+c+d+e)/4
            if nn.dot(mid-(cs[i]+cs[i+1])/2)<0:nn=-nn
            for q in range(k):
                g=.06 if not FAR else 0;t0,t1=(q+g*.5)/k,(q+1-g*.5)/k;p=[a.lerp(c,t0),e.lerp(d,t0),e.lerp(d,t1),a.lerp(c,t1)];o=nn*rr(0,.022);p=[x+o for x in p]
                if (p[1]-p[0]).cross(p[3]-p[0]).dot(nn)<0:p=[p[3],p[2],p[1],p[0]]
                quad('plk',p,wt())
            if not FAR:
                s=[a-nn*.012,e-nn*.012,d-nn*.012,c-nn*.012];s=s if (s[1]-s[0]).cross(s[3]-s[0]).dot(nn)>0 else s[::-1];b.tint=(.05,.035,.022);b.add('plain',s,[(0,1,2,3)],None,False)
    for cap,r,cc,o2 in((capA,R[0],cs[0],cs[1]),(capB,R[-1],cs[-1],cs[-2])):
        if not cap:continue
        nn=(cc-o2).normalized();u=(r[1]-r[0]).normalized();v=nn.cross(u);ex=[((x-cc).dot(u),(x-cc).dot(v)) for x in r];y0,y1=min(e[0] for e in ex),max(e[0] for e in ex);k=max(1,round((y1-y0)/pw)) if not FAR else 1
        for q in range(k):  # boards across the end, cut to its outline
            a0,a1=y0+(y1-y0)*q/k,y0+(y1-y0)*(q+1)/k;P=[]
            for lo,side in((a0,1),(a1,-1)):pass
            poly=ex
            def clip(poly,f):
                out=[]
                for i in range(len(poly)):
                    p,c2=poly[i],poly[(i+1)%len(poly)];fp,fc=f(p),f(c2)
                    if fp>=0:out.append(p)
                    if fp*fc<0:t=fp/(fp-fc);out.append((p[0]+(c2[0]-p[0])*t,p[1]+(c2[1]-p[1])*t))
                return out
            poly=clip(clip(poly,lambda p:p[0]-a0-.004),lambda p:a1-.004-p[0])
            if len(poly)<3:continue
            vs=[cc+u*p[0]+v*p[1]+nn*rr(0,.012) for p in poly];b.tint=wt();f=tuple(range(len(vs)));f=f if (vs[1]-vs[0]).cross(vs[2]-vs[0]).dot(nn)>0 else f[::-1];ou=rr(0,3);b.add('plk',vs,[f],[(p[1]*.8+ou,p[0]*.8) for p in poly],False)
def limb(K,n,pw=.17,up=(1,0,0),capA=False,capB=False):  # K: (centre, rx, ry)
    C=[V(k[0]) for k in K];R=[]
    for i,k in enumerate(K):R.append(ring(C[i],C[min(i+1,len(C)-1)]-C[max(i-1,0)],k[1],k[2],n,up))
    planks(R,pw,capA,capB);return R
# body: a pear, shingled
def body(z):  # half width, half depth, centre y
    K=[(0,1.55,1.45,1.05),(.7,1.78,1.65,1.0),(1.7,1.80,1.62,.95),(2.9,1.62,1.38,.85),(4.0,1.42,1.10,.72),(4.9,1.25,.92,.52),(5.5,.75,.66,.30),(6.0,.5,.5,.2)]
    for a,c in zip(K,K[1:]):
        if z<=c[0]:t=(z-a[0])/(c[0]-a[0]);return[a[i]+(c[i]-a[i])*t for i in(1,2,3)]
    return K[-1][1:]
def bp(z,t,o=0):  # t=0 is the front
    w,d,y=body(z);return V((math.sin(t)*(w+o),y-math.cos(t)*(d+o),z))
b.tint=(.10,.07,.045);G=[[bp(z,2*pi*i/20,-.05) for z in np.linspace(.03,5.9,10)] for i in range(21)];b.grid('plain',G)
nz=27 if not FAR else 0
for r in range(nz):
    z=.12+r*.20;w,d,_=body(z);n=int(2*pi*(w+d)/2/.27)
    for i in range(n):
        t=2*pi*(i+.5*(r%2))/n+rr(-.02,.02);ta=(t+pi)%(2*pi)-pi
        if abs(ta)>2.0:continue  # hair covers the back
        c=bp(z,t);nn=V((math.sin(t)/w,-math.cos(t)/d,0)).normalized();up=(bp(z+.2,t)-c).normalized();sd=up.cross(nn).normalized();h=.34;ww=rr(.20,.27);tl=rr(.03,.10);sk=rr(-.06,.06);lo=c+nn*(tl+.02);hi=c+up*h+nn*.0
        A_=[lo-sd*ww/2+up*sk,lo+sd*ww/2-up*sk,hi+sd*ww/2,hi-sd*ww/2];x=nn if (A_[1]-A_[0]).cross(A_[2]-A_[0]).dot(nn)>0 else -nn
        if x!=nn:A_=[A_[1],A_[0],A_[3],A_[2]]
        q=wt(rr(.75,1.05));b.tint=q;ou=rr(0,3);b.add('plk',A_,[(0,1,2,3)],[(ou,0),(ou,ww),(ou+h,ww),(ou+h,0)],False)
        e=[p-nn*.045 for p in A_[:2]];b.tint=tuple(v*.55 for v in q);b.add('plk',[A_[1],A_[0],e[0],e[1]],[(0,1,2,3)],None,False)
        for s0,s1 in((A_[0],A_[3]),(A_[2],A_[1])):b.add('plk',[s0,s1,s1-nn*.04,s0-nn*.04],[(0,1,2,3)],None,False)
for s in(1,-1):
    # thigh and shin fold at the knee, whose flat cap looks at you
    limb([((s*.95,.75,1.75),.72,.80),((s*1.0,-.2,2.2),.78,.86),((s*1.02,-1.1,2.72),.80,.84),((s*1.02,-1.75,3.02),.72,.70),((s*1.02,-2.02,3.08),.52,.50)],11,capB=True)
    limb([((s*1.02,-1.62,2.95),.40,.36),((s*1.02,-1.80,2.72),.66,.62),((s*1.0,-1.35,2.05),.74,.72),((s*.98,-.75,1.25),.66,.62),((s*.97,-.35,.62),.52,.55)],10)
    limb([((s*.97,-.45,1.02),.48,.50),((s*.98,-.62,.66),.66,.98),((s*1.0,-.75,.30),.84,1.30)],12)
    P=[V((s*1.0+x*s,y,0)) for x,y in((-.62,-1.5),(.72,-1.35),(.86,-.6),(.70,.35),(-.5,.45),(-.72,-.5))];P=P if s>0 else P[::-1]
    planks([[p+V((0,0,.0)) for p in P],[p+V((0,0,.33)) for p in P]],.24,capB=True)
    for i in range(5):  # toes
        x=s*(1.0+(-.52+i*.29));y=-1.72+.07*i;w=.26 if i else .34;b.bx('plk',(x,y,.17),(w,.50,.31),tint=wt(1.1));b.bx('plk',(x,y-.28,.13),(w*.8,.10,.22),tint=wt(1.1))
    # arms: elbows on the knees, hands side by side in front of the face
    sh,el,wr=V((s*1.30,.55,4.95)),V((s*1.52,-.10,3.35)),V((s*.60,-2.85,4.45))
    limb([(sh+V((-.16*s,.05,.70)),.14,.14),(sh+V((-.05*s,.05,.52)),.42,.44),(sh+V((0,.03,.22)),.60,.62),(sh.lerp(el,.12),.62,.66),(sh.lerp(el,.52),.58,.60),(sh.lerp(el,.92),.50,.52)],10,up=(1,0,0),capA=True)
    limb([(el+V((0,.42,-.10)),.36,.36),(el+V((0,.18,-.12)),.52,.52),(el+V((-.08*s,-.25,.05)),.56,.54),(el.lerp(wr,.45),.52,.48),(el.lerp(wr,.98),.38,.36)],10,up=(1,0,0),capA=True)
    HO=V((0,-.40,-.27));_l=limb;limb=lambda K,*a,**k:_l([(V(q[0])+HO,q[1],q[2]) for q in K],*a,**k)
    # hand: a shallow bowl of boards, four curled fingers and a thumb
    hc=V((s*.52,-3.15,5.02));limb([(wr-HO+V((0,.05,-.02)),.36,.34),(V((s*.56,-2.85,4.88)),.52,.34),(V((s*.50,-3.35,5.05)),.56,.27),(V((s*.47,-3.72,5.22)),.52,.22)],10,capB=True)
    for i in range(4):
        x=s*(.10+i*.255);l=(.92,1.06,1.0,.80)[i];y=-3.74+(.0,-.05,-.02,.08)[i];r=.135
        F_=[V((x,y+.08,5.12)),V((x,y-.10,5.38)),V((x*1.0,y-.06,5.38+l*.42)),V((x*.98,y+.14,5.38+l*.80)),V((x*.97,y+.30,5.38+l))]
        limb([(F_[0],r,r*1.1),(F_[1],r*1.08,r*1.2),(F_[2],r,r*1.1),(F_[3],r*.9,r),(F_[4],r*.62,r*.66)],6,.12,capB=True)
    T_=[V((s*.98,-2.95,5.02)),V((s*1.18,-3.1,5.35)),V((s*1.18,-3.22,5.72)),V((s*1.10,-3.32,5.98))];limb([(T_[0],.20,.22),(T_[1],.20,.21),(T_[2],.17,.18),(T_[3],.10,.11)],7,.12,capB=True)
    limb=_l
    # shoulder shingles
    if not FAR:
        for r in range(6):
            for i in range(15):
                t=2*pi*i/15+r*.2;p=sh.lerp(el,-.36+r*.115);R_=(.36,.52,.62,.64,.65,.65)[r];d=V((math.cos(t)*R_,math.sin(t)*R_,0));q=p+d;nn=d.normalized();sd=V((0,0,1)).cross(nn);w=rr(.18,.25);h=.3;A_=[q-sd*w/2+nn*.07,q+sd*w/2+nn*.07,q+sd*w/2+V((0,0,h))-nn*.04,q-sd*w/2+V((0,0,h))-nn*.04]
                x=wt(.9);quad('plk',[A_[3],A_[0],A_[1],A_[2]],x);b.tint=tuple(v*.5 for v in x);b.add('plk',[A_[1],A_[0],A_[0]-nn*.05,A_[1]-nn*.05],[(0,1,2,3)],None,False)
# head: facets of pale board, shaped like a face
HC=V((0,-.62,6.42));tilt=Matrix.Rotation(.10,3,'X')
def H(x,z,o=0):  # a point of the face over (x,z)
    e=max(0,1-(x/1.06)**2-(z/1.24)**2 if z>0 else 1-(x/(1.06+.16*z))**2-(z/1.18)**2);y=-math.sqrt(e)*.98;g=lambda cx,cz,sx,sz:math.exp(-((abs(x)-cx)/sx)**2-((z-cz)/sz)**2)
    y+=-.17*g(.52,-.18,.26,.22)+.20*g(.40,.16,.20,.15)-.13*g(.36,.42,.34,.12)-.24*math.exp(-(x/.46)**2-((z+.62)/.30)**2)-.10*math.exp(-(x/.30)**2-((z+.98)/.16)**2)-.10*math.exp(-(x/.16)**2-((z-.10)/.30)**2)
    return HC+tilt@V((x,y-o,z))
XS=[-1.03,-.92,-.76,-.58,-.40,-.22,-.08,.08,.22,.40,.58,.76,.92,1.03];ZS=[-1.12,-1.0,-.84,-.70,-.56,-.40,-.24,-.08,.08,.24,.40,.58,.80,1.0,1.18]
if FAR:XS=XS[::3]+[1.03];ZS=ZS[::3]+[1.18]
def inh(x,z):return 1-(x/1.06)**2-(z/1.24)**2>.0 if z>0 else 1-(x/(1.06+.16*z))**2-(z/1.18)**2>.0
def cl(x,z):
    for _ in range(40):
        if inh(x,z):return x,z
        x*=.97;z*=.985
    return x,z
for i in range(len(XS)-1):
    for j in range(len(ZS)-1):
        q=[cl(XS[i],ZS[j]),cl(XS[i+1],ZS[j]),cl(XS[i+1],ZS[j+1]),cl(XS[i],ZS[j+1])];cx=sum(a[0] for a in q)/4;cz=sum(a[1] for a in q)/4
        if not FAR and abs(cx)<.42 and -.72<cz<-.55:continue   # the mouth stays open
        if not FAR and .28<abs(cx)<.54 and .06<cz<.26:continue # and the eyes
        p=[H(*a) for a in q];t=rr(.93,1.07);c=(.66*t,.48*t,.30*t)
        if (p[2]-p[0]).length<1e-3:continue
        if (i+j)%2:T3=[(0,1,2),(0,2,3)]
        else:T3=[(0,1,3),(1,2,3)]
        for tr in T3:
            v=[p[k] for k in tr];nn=(v[1]-v[0]).cross(v[2]-v[0])
            if nn.length<1e-5:continue
            if nn.dot(sum(v,V())/3-HC)<0:v=v[::-1]
            k=rr(.94,1.06);b.tint=tuple(x*k for x in c);ou=rr(0,3);b.add('plk',v,[(0,1,2)],[(a.x*.8+ou,a.z*.8) for a in v],False)
b.tint=(.09,.06,.04);b.add('plain',[HC+V((math.sin(a)*1.0,-math.cos(a)*.35+.1,math.sin(e)*1.0)) for a,e in((-1.4,-.9),(1.4,-.9),(1.4,.7),(-1.4,.7))],[(0,1,2,3)],None,False)
BLK=(.012,.010,.008)
for s in(1,-1):
    E_=[H(s*.41+math.cos(2*pi*i/7)*.17,.16+math.sin(2*pi*i/7)*.125,-.05) for i in range(7)];b.tint=BLK;b.add('plain',[sum(E_,V())/7]+E_,[(0,i+1,(i+1)%7+1)[::s] for i in range(7)],None,False)
    for i in range(7):b.bar('plk',E_[i]+V((0,-.07,0)),E_[(i+1)%7]+V((0,-.07,0)),.12,.055,tint=wt(1.15))
    b.tint=(.28,.24,.20);b.tube('bark',[H(s*x,z,.05) for x,z in((.16,.44),(.34,.53),(.54,.52),(.70,.42))],[.045,.07,.065,.035],5)
    # ear
    ec=HC+V((s*1.02,.30,.06));O=[ec+V((s*(.10+.16*math.sin(a)**2),.10+math.cos(a)*.30,.05+math.sin(a)*(.52 if math.sin(a)>0 else .44))) for a in np.linspace(0,2*pi,11)[:-1]]
    I=[ec+(o-ec)*.55+V((-s*.10,0,0)) for o in O]
    for i in range(10):
        q=[O[i],O[(i+1)%10],I[(i+1)%10],I[i]];nn=(q[1]-q[0]).cross(q[3]-q[0]);q=q if nn.dot(V((s,-.6,0)))>0 else q[::-1];quad('plk',q,wt(1.2));q=[O[i],O[(i+1)%10],ec+V((-s*.05,.42,0))];nn=(q[1]-q[0]).cross(q[2]-q[0]);q=q if nn.dot(V((s*.2,1,0)))>0 else q[::-1];b.tint=wt(.9);b.add('plk',q,[(0,1,2)],None,False)
    b.tint=(.10,.07,.045);nn=V((s,0,0));f=tuple(range(10));b.add('plain',I,[f if (I[1]-I[0]).cross(I[2]-I[0]).dot(nn)>0 else f[::-1]],None,False)
# nose
N_=[(H(0,.20,-.02),.13,.09),(H(0,.02,.05),.17,.14),(H(0,-.13,.15),.25,.19),(H(0,-.25,.18),.29,.17),(H(0,-.35,.08),.20,.10)];limb(N_,8,.16,capB=True)
# mouth, lips and the few teeth
L_=[(-.46,-.52),(-.26,-.58),(0,-.60),(.26,-.57),(.48,-.48)];U_=[(-.46,-.52),(-.26,-.66),(0,-.74),(.26,-.67),(.48,-.48)];b.tint=BLK;vs=[H(x,z,-.12) for x,z in L_+U_[::-1][1:-1]];b.add('plain',vs,[tuple(range(len(vs)))[::-1]],None,False);b.add('plain',vs,[tuple(range(len(vs)))],None,False)
for Q in(L_,U_):
    for a,c in zip(Q,Q[1:]):b.bar('plk',H(*a,.03),H(*c,.03),.12,.06,tint=wt(1.2))
if not FAR:
    for x in(-.17,-.05,.09):b.bx('plk',H(x,-.625,-.01),(.085,.05,.09),tint=(.72,.60,.44))
# hair of branches, layer over layer, from the crown down the back to the ground
b.tint=(.16,.12,.085);G=[];
for i in range(17):
    t=-1.95+3.9*i/16;row=[]
    for z in np.linspace(.15,7.55,12):
        if z<5.6:w,d,y=body(z);o=.10;row.append(V((math.sin(t)*(w+o),y+math.cos(t)*(d+o),z)))
        else:
            k=(z-6.42)/1.22;q=math.sqrt(max(0,1-k*k));row.append(V((math.sin(t)*1.08*q,HC.y+.12+math.cos(t)*1.05*q,z)))
    G.append(row)
b.grid('bark',G,smooth=False);b.grid('bark',G,smooth=False,flip=True)
def stick(p,q,r,k):
    m=(p+q)/2+V((rr(-.07,.07),rr(-.05,.08),rr(-.04,.04)));c=rr(.55,1.25);b.tint=tuple(x*c for x in random.choice([(.24,.18,.13),(.28,.22,.17),(.20,.145,.10),(.30,.25,.20)]));b.tube('bark',[p,m,q],[r,r*.9,r*.55],4,cap=False)
nh=780 if not FAR else 80
for i in range(nh):
    t=rr(-2.0,2.0);f=i/nh;z=(.9+4.9*f)+rr(-.2,.2);L=rr(1.0,2.0)
    if FAR:t=-1.9+3.8*((i*.618)%1)
    w,d,y=body(min(z,5.9));w2,d2,y2=body(max(.02,z-L));o=.14+rr(0,.22);p=V((math.sin(t)*(w+o),y+math.cos(t)*(d+o),z));e=.22+rr(0,.28)*(1.5 if z-L<.6 else 1);t2=t+rr(-.10,.10);q=V((math.sin(t2)*(w2+e),y2+math.cos(t2)*(d2+e),max(.05,z-L)));stick(p,q,rr(.032,.064) if not FAR else .11,i)
nh=330 if not FAR else 44
for i in range(nh):  # head: swept back from the brow
    t=rr(-1.25,1.25) if i%3 else rr(-.95,.95);u=rr(0,1)**.8;a0=1.05-u*2.0
    def hp(t,a,o):  # a: angle over the top, from brow to nape
        return HC+V((math.sin(t)*math.cos(a*.55)*(1.06+o)*(1 if abs(t)<1.6 else 1),.10-math.sin(a)*(1.02+o)*math.cos(t*.75),math.cos(a)*math.cos(t)*(1.22+o)))
    a1=a0-rr(.7,1.3);p,q=hp(t,a0,.08+rr(0,.12)),hp(t*1.10,a1,.16+rr(0,.26));stick(p,q,rr(.026,.05) if not FAR else .10,i)
for i in range(90 if not FAR else 0):  # locks in front of the ears
    s=random.choice((1,-1));p=HC+V((s*rr(.95,1.2),rr(-.22,.5),rr(.35,.8)));stick(p,p+V((s*rr(-.10,.12),rr(-.05,.25),-rr(1.0,1.9))),rr(.02,.035),i)
for i in range(150 if not FAR else 14):  # and over the shoulders
    s=(1,-1)[i%2];u=rr(0,1);p=HC+V((s*rr(.80,1.12),.15+u*1.0,rr(-.15,.45)));q=V((s*rr(1.05,1.62),.35+u*1.3+rr(-.1,.2),rr(3.9,4.9)));m=(p+q)/2+V((s*rr(.15,.32),0,.1));b.tint=mul(random.choice([(.24,.18,.13),(.28,.22,.17),(.20,.145,.10)]),rr(.6,1.2));r=rr(.026,.048) if not FAR else .10;b.tube('bark',[p,m,q],[r,r*.9,r*.6],4,cap=False)
# rock in front and the handrail wire up the arm
b.tint=(.30,.27,.24);b.lathe('plain',(-2.5,-2.4,0),(0,0,1),[(0,.52),(.22,.56),(.42,.40),(.52,.16),(.53,0)],9)
if not FAR:
    for s in(1,-1):b.rod('blk',(s*.5,-3.1,4.9),(s*.5,-3.1,5.7),.012,4,tint=(.1,.1,.1));b.rod('blk',(s*.5,-3.1,5.7),(s*.8,-1.1,4.4),.008,3)
done(b,'rose-wonders')
