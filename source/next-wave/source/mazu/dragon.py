import mathutils.geometry
# eight steel dragons on the hips of the roof. (s, z, side): metres outwards from the corner of the eaves, up from it, and sideways. Curves read off the photos
MOUTH=[]
DP=dict(
 tall=dict(tail=[(-1.75,.80,0),(-1.62,1.15,0),(-1.70,1.50,0),(-1.90,1.80,0),(-2.02,2.20,0)],body=[(-1.45,.62,0),(-1.30,.95,0),(-1.10,1.42,0),(-.80,1.68,0),(-.48,1.55,0),(-.32,1.15,0),(-.28,.72,0),(-.05,.38,0),(.28,.40,0),(.52,.66,0),(.50,.94,0),(.36,1.18,0),(.40,1.42,0),(.66,1.54,0)],head=(.66,1.54,16),kind='drake',legs=0),
 double=dict(tail=[(-1.62,.88,-.3),(-1.55,1.22,-.3),(-1.22,1.42,-.3),(-.88,1.28,-.28),(-.75,.93,-.25),(-.93,.60,-.2)],body=[(-1.96,.98,0),(-1.78,1.32,0),(-1.48,1.60,0),(-1.10,1.69,0),(-.72,1.55,0),(-.48,1.20,0),(-.44,.75,0),(-.25,.35,.04),(.10,.20,.08),(.50,.32,.12),(.76,.64,.16),(.64,.94,.20),(.28,.96,.24),(-.02,1.02,.26),(-.10,1.30,.25),(.16,1.50,.20),(.42,1.54,.16)],head=(.42,1.54,10),kind='drake',legs=1),
 loop=dict(tail=[(-1.7,1.02,.05),(-2.0,1.14,.05),(-2.25,1.40,.05),(-2.22,1.70,.03),(-2.02,1.80,0)],body=[(-1.7,1.02,.05),(-1.35,1.04,.08),(-1.0,.82,.10),(-.62,.60,.12),(-.25,.58,.12),(.10,.76,.10),(.24,1.06,.06),(.14,1.36,.0),(-.14,1.50,-.06),(-.38,1.30,-.12),(-.36,.96,-.15),(-.10,.62,-.12),(.25,.42,-.05),(.58,.40,0),(.80,.50,0)],head=(.80,.50,12),kind='wing',legs=1),
 low=dict(tail=[],body=[(-1.95,1.02,0),(-1.55,.82,0),(-1.18,.72,0),(-.92,.90,0),(-.70,1.06,0),(-.50,.86,0),(-.24,.48,0),(.10,.36,0),(.40,.52,0),(.50,.82,0),(.28,1.04,0),(-.05,1.16,0),(-.24,1.40,0),(-.10,1.66,0),(.14,1.70,0)],head=(.14,1.70,-32),kind='horn',legs=0),
 horn=dict(tail=[(-.55,.62,.22),(-.88,.70,.22),(-1.08,1.0,.22),(-.95,1.34,.22),(-.62,1.46,.2),(-.38,1.34,.2)],body=[(-.55,.62,.22),(-.72,.50,.1),(-.40,.36,0),(-.08,.52,0),(.06,.86,0),(.10,1.20,0),(.30,1.44,0),(.55,1.42,0)],head=(.55,1.42,-22),kind='horn',legs=2),
 lion=dict(tail=[(-1.05,.72,0),(-1.35,.80,0),(-1.68,.90,0),(-1.92,1.12,0),(-1.86,1.38,0),(-1.62,1.42,0),(-1.44,1.26,0),(-1.42,1.08,0)],body=[(-1.05,.72,0),(-.75,.70,0),(-.45,.74,0),(-.15,.82,0),(.14,.80,0)],head=(.14,.80,-4),kind='lion',legs=4))
ORDER=['lion','tall','horn','low','tall','horn','double','loop']
def tone():  # every sheet of steel has one flat tone of its own
    x=random.random();c=(.50,.475,.42) if x<.45 else(.36,.35,.33) if x<.72 else(.62,.60,.54) if x<.88 else(.27,.29,.33) if x<.96 else(.42,.31,.20);f=rr(.86,1.12);return tuple(v*f for v in c)
def dragon(k,o):
    D=DP[o];rad=cs(CA(k));sd=Z.cross(rad)*(1 if k%2 else -1);E0=co(RE,k,ZE);W=lambda p:E0+rad*p[0]+Z*p[1]+sd*(p[2] if len(p)>2 else 0)
    def sheet(P,t=None,m='stl',uv=None):
        P=[V(p) for p in P];B0.tint=t or tone();n=len(P);u=random.random()*3;x=(P[1]-P[0]);l=x.length or 1;x=x/l;nn=x.cross(P[-1]-P[0]);y=nn.normalized().cross(x) if nn.length>1e-9 else Z
        B0.add(m,P,[tuple(range(n))] if n<5 else [(0,i,i+1) for i in range(1,n-1)],uv or [((p-P[0]).dot(x)+u,(p-P[0]).dot(y)+u) for p in P],False)
    lion=o=='lion'
    def pipe(P,R,scale=True,plates=True):
        m=pick(6,3,2);C=[W(q) for q in cat([(p+(0,))[:3] for p in P],m)];n=len(C);L=[0]
        for a,b in zip(C,C[1:]):L.append(L[-1]+(b-a).length)
        tot=L[-1];step=pick(.115,.26,.45);ns=max(3,int(tot/step));S=[]
        for i in range(ns+1):
            d=tot*i/ns;j=max(0,min(n-2,next((q for q in range(n-1) if L[q+1]>=d),n-2)));f=(d-L[j])/max(1e-6,L[j+1]-L[j]);S.append(C[j].lerp(C[j+1],min(1,max(0,f))))
        T=[(S[min(i+1,ns)]-S[max(i-1,0)]).normalized() for i in range(ns+1)];sg=pick(12,7,4)
        def fr(i):
            t=T[i];y=(sd-t*sd.dot(t)).normalized();return y,y.cross(t)*1  # side, dorsal (stays on one side of the curve all the way)
        sgn=1 if fr(0)[1].z>0 else -1
        rf=lambda i:float(np.interp(i/ns,[q[0] for q in R],[q[1] for q in R]))
        per=pick(2,1,1)   # rings per sheet of pierced steel
        for i in range(0,ns,per):
            j=min(ns,i+per);y0,d0=fr(i);y1,d1=fr(j);r0,r1=rf(i)*1.0,rf(j)*.955 if HQ else rf(j);P=[];U=[];ph=(i//per)*.0
            mids=[i]+([i+1] if per==2 and j-i==2 else [])+[j]
            for q_ in mids:
                y,d=fr(q_);r=rf(q_)*(1-.045*(q_-i)/max(1,j-i)) if HQ else rf(q_)
                for a in range(sg+1):t=TAU*a/sg;P.append(S[q_]+(y*math.cos(t)+d*sgn*math.sin(t))*r);U.append((a/sg*TAU*max(.10,r)*2,L[-1]*q_/ns*2))
            B0.tint=vary((.40,.375,.31),.10);w=sg+1;FC=[(q*w+a,q*w+a+1,(q+1)*w+a+1,(q+1)*w+a) for q in range(len(mids)-1) for a in range(sg)];nq=(P[1]-P[0]).cross(P[w]-P[0]);FC=FC if nq.dot(P[0]-S[i])>0 else [f[::-1] for f in FC];B0.add('perf',P,FC,U,True)
        if plates and not FARL:
            pn=int(tot/pick(.078,.21,1))
            for i in range(pn):
                g=(i+.5)/pn*ns;j=min(ns-1,int(g));f=g-j;c=S[j].lerp(S[j+1],f);t=T[j].lerp(T[j+1],f).normalized();y,d=fr(j);d=d*sgn;r=rf(g)
                for side in((-1,1) if HQ else((-1)**i,)):
                    an=side*rr(.15,1.05) if HQ else side*.35;out=(d*math.cos(an)+y*math.sin(an));lat=t.cross(out);l=rr(.15,.27)*(.35+r*4.0)*(1 if HQ else 1.25);w=l*rr(.62,.85);bk=-t   # tip towards the tail
                    b=c+out*(r*1.02);li=rr(.15,.75);tip=b+bk*l*math.cos(li)+out*l*math.sin(li);mid=b+bk*l*.38+out*(l*.38*math.tan(li)*.6);sheet([b+t*l*.18,mid+lat*w/2,tip,mid-lat*w/2])
        return S,T,rf
    
    if D['tail']:
        if o in('loop','horn','lion'):pipe(D['tail'],[(0,.135 if not lion else .10),(.5,.10 if not lion else .09),(.9,.055),(1,.02)])
        else:pipe(D['tail'],[(0,.15),(.5,.115),(.9,.05),(1,.015)] if o=='tall' else[(0,.03),(.2,.09),(1,.15)])
    if not lion:S,T,rf=pipe(D['body'],[(0,.165),(.25,.21),(.75,.20),(.93,.15),(1,.115)])
    # the head: x along the muzzle, z up, y sideways
    hs,hz,hp=D['head'];hx=(rad*math.cos(math.radians(hp))+Z*math.sin(math.radians(hp)));hy=sd;hu=hx.cross(hy);hu=hu if hu.z>0 else -hu;H0=W((hs,hz,D['body'][-1][2] if len(D['body'][-1])>2 else 0));sc=1.0 if not lion else 1.25
    h=lambda x,y,z:H0+(hx*x+hy*y+hu*z)*sc
    def plate(O,Y,t,m='dst',both=(-1,1)):  # a cut sheet on each side of the head, bent to the width Y(x)
        O=cat([(x,0,z) for x,z in O]+[(O[0][0],0,O[0][1])],pick(3,2,1))[:-1] if HQ or NEAR else [V((x,0,z)) for x,z in O]
        T_=mathutils.geometry.tessellate_polygon([[V((q[0],q[2],0)) for q in O]])
        for s in both:B0.tint=vary(t,.08);B0.add(m,[h(q[0],s*Y(q[0],q[2]),q[2]) for q in O],[tuple(f) for f in T_],[(q[0],q[2]) for q in O],False)
    def roof(C,Y,t,crown,gap=.0,m='dst'):  # strips over the top (or under the chin) that join both sides
        C=[V(q) for q in cat([(x,0,z) for x,z in C],pick(4,2,1))];tt=t
        for i,(a,b) in enumerate(zip(C,C[1:])):
            if i%2==0:tt=vary(t,.16)
            b=a.lerp(b,1-gap);n=pick(5,3,2);R=lambda q:[h(q[0]+(0),Y(q[0],q[2])*math.cos(pi*k/n),q[2]+crown*math.sin(pi*k/n)*Y(q[0],q[2])) for k in range(n+1)];A_,B_=R(a),R(b);B0.tint=tt;B0.add(m,A_+B_,[(k,k+1,n+2+k,n+1+k) for k in range(n)],[(k*.05,q[0]) for q in(a,b) for k in range(n+1)],True)
    dj=lambda L:[(x,z-.30*max(0,x-.03)+(.02 if z<-.15 else 0)) for x,z in L]
    BLU=(.115,.125,.155);BRZ=(.30,.24,.165);IR_=(.21,.205,.20)
    if FARL:
        B0.tint=(.15,.15,.16);B0.add('dst',[h(-.05,-.12,-.05),h(-.05,.12,-.05),h(-.05,0,.2),h(.62,-.05,.12),h(.62,.05,.12),h(.6,0,-.12),h(.1,0,-.14)],[(0,2,3),(1,4,2),(2,4,3),(0,3,1),(3,4,1),(0,1,6),(0,6,5),(1,5,6)],None,False);MOUTH.append((h(.5,0,.02),hx));return
    def loft(sec,t,m='dst',close=False,sm=False):  # sheets bent over ribs: sec = [(x,[(y,z)...])]
        for (x0,a),(x1,b) in zip(sec,sec[1:]):
            tt=vary(t,.16)
            for i in range(len(a)-1):sheet([h(x0,*a[i]),h(x1,*b[i]),h(x1,*b[i+1]),h(x0,*a[i+1])],vary(tt,.05),m)
    def mir(L):return L+[(-y,z) for y,z in L[-2::-1]]
    def curl(P,r=.006,t=(.20,.19,.18)):B0.tint=t;B0.tube('dst',cat(P,pick(4,2,1)),r,pick(5,3,3),cap=False)
    def tooth(x,y,z,l,w,dx=0,ty=0):
        a=h(x,y,z);tip=h(x+dx,y+ty,z+l);r=w*sc
        if HQ:B0.tint=(.36,.34,.30);B0.lathe('stl',a,(tip-a).normalized(),[(0,r),((tip-a).length*.55,r*.62),((tip-a).length,0)],5)
        else:sheet([a+hx*r,a-hx*r,tip],(.36,.34,.30))
    if not lion:
        # upper jaw with raised nose, lower jaw hanging open, the same burnt blue steel
        Y=lambda x,z:float(np.interp(x,[-.1,.1,.3,.5,.62],[.150,.135,.098,.070,.045]))
        TOP=[(-.08,.15),(.04,.235),(.16,.25),(.29,.20),(.41,.185),(.52,.235),(.60,.215)];CH=[(-.06,-.12),(.06,-.19),(.20,-.24),(.36,-.23),(.49,-.16),(.57,-.05)];CH=dj(CH)
        uc=BLU if D['kind']!='wing' else IR_;lc=(.17,.165,.165) if D['kind']!='wing' else BRZ
        plate(TOP+[(.61,.13),(.50,.10),(.36,.07),(.20,.045),(.08,.02),(-.06,.02)],Y,uc);plate(dj([(.02,-.03),(.10,-.05),(.22,-.085),(.36,-.075),(.49,-.01),(.56,.025)])+CH[::-1],Y,lc)
        roof(TOP,Y,uc,.55,.10 if HQ else 0);roof(CH,Y,lc,-.65)
        AR=[math.radians(a) for a in(62,90,120,150,180,210,240,270,298)];plate([(.10+.185*math.cos(a),.0+.205*math.sin(a)) for a in AR]+[(.155+.115*math.cos(a),.0+.125*math.sin(a)) for a in AR[::-1]],lambda x,z:Y(x,z)+.018,(.26,.25,.235))
        if HQ:
            for q in(.30,.38,.46):curl([h(q,-Y(q,0)*.9,.09),h(q+.01,0,.13),h(q,Y(q,0)*.9,.09)],.006)   # bars of the palate
            for q in(.05,.12,.19,.26,.33,.40):sheet([h(q-.035,0,float(np.interp(q,[p[0] for p in TOP],[p[1] for p in TOP]))+.06),h(q+.035,0,float(np.interp(q,[p[0] for p in TOP],[p[1] for p in TOP]))+.055),h(q-.045,0,float(np.interp(q,[p[0] for p in TOP],[p[1] for p in TOP]))+.125)],vary(uc,.2),'dst')
            sheet([h(.10,-.04,-.07),h(.10,.04,-.07),h(.34,.03,-.10),h(.47,0,-.04),h(.34,-.03,-.10)],(.16,.12,.09),'dst')
        nt=pick(8,4,1)
        for s in(-1,1):
            for i in range(nt):
                f=(i+.5)/nt;x=.18+.42*f;tooth(x,s*(Y(x,0)-.004),.055+.055*f,-(.060+.05*(i%3==0)+.035*(f>.8)),.014,-.012,-s*.004)
                x=.16+.36*f;tooth(x,s*(Y(x,0)-.006),-.085+.075*max(0,f-.35)*1.4-.30*(x-.03),.052+.035*(i%3==1),.012,-.010,-s*.004)
            # eye: pierced socket, a bright ball with a slit
            c=h(.13,s*.128,.165);B0.tint=(.46,.44,.36);B0.ball('stl',c,.034*sc,pick(10,5,4));B0.tint=(.02,.02,.02)
            if HQ:
                for a in(-1,1):sheet([h(.13-.010,s*.163,.165),h(.13,s*.161,.165+.026),h(.13+.010,s*.163,.165),h(.13,s*.161,.165-.026)],(.02,.02,.02));break
                B0.tint=(.24,.23,.21);B0.ring('dst',c+hy*s*.006,hy,.043*sc,.006,14,5)
            curl([h(.24,s*.075,.17),h(.14,s*.12,.205),h(.02,s*.135,.19),h(-.12,s*.15,.20),h(-.26,s*.17,.25)],.008)
            if D['kind']!='wing' or HQ:curl([h(.56,s*.05,.16),h(.63,s*.075,.20),h(.58,s*.09,.26),h(.50,s*.085,.24)],.005)
            # frill: spikes with steel webs between them, like a bat's wing
            A=[(104,.30),(134,.42),(164,.44),(196,.42),(226,.37),(256,.27)] if D['kind']=='wing' else[(112,.27),(142,.40),(174,.36),(206,.38),(240,.28)] if D['kind']=='drake' else[(100,.26),(132,.42),(160,.46),(190,.36),(224,.30)]
            root=lambda a:h(-.03+.055*math.cos(math.radians(a)),s*.125,.01+.10*math.sin(math.radians(a)));tp=lambda a,l:h(-.03+l*math.cos(math.radians(a)),s*(.13+l*.26),.01+l*1.0*math.sin(math.radians(a)))
            for i,(a,l) in enumerate(A):
                if HQ:B0.tint=(.24,.235,.23);B0.tube('dst',[root(a),tp(a,l*.55)+hu*.01,tp(a,l)],[.009,.007,.002],5)
                if i<len(A)-1:
                    a2,l2=A[i+1];am=(a+a2)/2;c1,c2=(tp(a+(a2-a)*q,min(l,l2)*(.60+.40*abs(q*2-1)**1.6)) for q in(.33,.67));t=vary((.25,.25,.265),.14)
                    sheet([root(a),tp(a,l),c1,root(am)],t,'dst');sheet([root(am),c1,c2],t,'dst');sheet([root(am),c2,tp(a2,l2),root(a2)],vary(t,.05),'dst')
            if D['kind']=='horn':
                for a,l in((.10,.40),(.05,.30)):curl([h(-.02,s*a,.18),h(-.12,s*(a+.05),.30),h(-.24,s*(a+.09),.36),h(-.20-l*.45,s*(a+.12),.32+l*.35)],.013,(.30,.285,.26))
                sheet([h(.02,s*.03,.21),h(-.14,s*.05,.42),h(-.10,s*.04,.20)],None,'stl')
        if HQ:  # the gas pipe inside the mouth, a chin fin
            B0.tint=(.10,.095,.09);B0.tube('dst',cat([h(-.10,0,.0),h(.08,0,-.02),h(.22,0,-.03),h(.34,0,-.01)],4),.017,8)
            sheet([h(.06,0,-.18),h(.22,0,-.20),h(.10,0,-.33)],vary(BLU,.1),'dst');sheet([h(.16,0,-.20),h(.34,0,-.205),h(.24,0,-.29)],vary(BLU,.1),'dst')
        MOUTH.append((h(.40,0,-.01),hx))
    else:
        # the lion dog: open ribs, fans on hips and shoulders, a jagged collar, fangs
        Cb=[W(q) for q in cat(D['body'],pick(5,3,1))];n=len(Cb)
        for i in range(n):
            f=i/(n-1);r=(.20+.10*math.sin(pi*min(1,f*1.15))**1.0)*(1.05 if f>.6 else .92);c=Cb[i]
            if HQ or i%2==0:B0.tint=(.27,.26,.24);B0.ring('dst',c,rad,r,.007,pick(16,8,6),pick(5,3,3))
        for s in(-1,1):
            for q in range(pick(4,2,1)):
                a=.25+.42*q;P=[c+(sd*s*math.sin(a)+Z*math.cos(a))*(.20+.10*math.sin(pi*min(1,i/(n-1)*1.15))) for i,c in enumerate(Cb)];B0.tint=(.27,.26,.24);B0.tube('dst',P,.007,pick(5,3,3),cap=False)
            B0.tint=(.30,.28,.235);P=[];U=[];nn=pick(8,4,2)   # pierced belly
            for i,c in enumerate(Cb):
                for q in range(nn+1):a=1.55+1.55*q/nn;r=.195+.10*math.sin(pi*min(1,i/(n-1)*1.15));P.append(c+(sd*s*math.sin(a)+Z*math.cos(a))*r);U.append((q*.1,i*.16))
            B0.add('perf',P,[(i*(nn+1)+q,(i+1)*(nn+1)+q,(i+1)*(nn+1)+q+1,i*(nn+1)+q+1) for i in range(n-1) for q in range(nn)],U,True)
            for cx,cz,R,a0,a1 in((-.92,.72,.34,-150,40),(-.12,1.0,.30,10,190)):  # fans of narrow strips
                nf=pick(14,7,1);c=W((cx,cz,s*.27))
                for i in range(nf):
                    a=math.radians(a0+(a1-a0)*(i+.5)/nf);d=rad*math.cos(a)+Z*math.sin(a);e=rad*-math.sin(a)+Z*math.cos(a);sheet([c+d*R*.25-e*.007,c+d*R*.25+e*.007,c+d*R+e*.017+sd*s*.05,c+d*R-e*.017+sd*s*.05],vary((.42,.40,.35),.18))
                if HQ:B0.tint=(.30,.29,.26);B0.tube('stl',[c+(rad*math.cos(math.radians(a0+(a1-a0)*q/12))+Z*math.sin(math.radians(a0+(a1-a0)*q/12)))*R+sd*s*.05 for q in range(13)],.008,5,cap=False)
            # collar with a jagged rear edge
            nj=pick(26,12,1);c=lambda x,z:h(x,s*(.17+.05*abs(x)),z)
            for ring_,(r0,r1,t) in enumerate(((.12,.22,(.52,.50,.45)),(.21,.33,(.46,.44,.40)),(.31,.42,(.38,.365,.33)))):
                for i in range(nj):
                    a=math.radians(62+240*i/nj);b=math.radians(62+240*(i+1)/nj);g=lambda r,q:h(-.02+r*math.cos(q),s*(.18+.30*(r-.10)),.02+r*math.sin(q));P=[g(r0,a),g(r1,a),g(r1*(1.13 if ring_ else 1.02),(a+b)/2+.05),g(r1,b),g(r0,b)];sheet(P,vary(t,.07),'stl')
        for i in range(pick(64,16,0)):  # curved plates thrown over the ribs
            f=rr(.0,.95);j=min(n-2,int(f*(n-1)));c=Cb[j].lerp(Cb[j+1],f*(n-1)-j);s=(-1)**i;an=rr(.15,1.45);r=.205+.10*math.sin(pi*min(1,f*1.15));o_=lambda q:(sd*s*math.sin(q)+Z*math.cos(q))*r;l=rr(.12,.22);w=rr(.18,.34);sheet([c+o_(an)*1.03,c+o_(an+w)*1.03,c-rad*l*.8+o_(an+w*.9)*1.16,c-rad*l+o_(an+w*.4)*1.24,c-rad*l*.6+o_(an-.05)*1.12])
        for i in range(pick(15,7,1)):  # fins along the back
            f=(i+.5)/pick(15,7,1);j=min(n-2,int(f*(n-1)));c=Cb[j].lerp(Cb[j+1],f*(n-1)-j)+Z*(.185+.10*math.sin(pi*min(1,f*1.15)));sheet([c-rad*.03,c+rad*.07,c-rad*.09+Z*.12],vary((.36,.35,.32),.2),'stl')
        Y=lambda x,z:float(np.interp(x,[-.1,.1,.25,.45],[.175,.165,.13,.105]));TOP=[(-.08,.19),(.04,.27),(.15,.265),(.25,.19),(.36,.18),(.44,.20)];CH=[(-.05,-.13),(.06,-.19),(.20,-.205),(.33,-.17),(.38,-.10)]
        plate(TOP+[(.45,.10),(.32,.07),(.18,.05),(.05,.03),(-.06,.02)],Y,(.24,.225,.20));plate([(-.02,-.04),(.10,-.07),(.24,-.10),(.37,-.085)]+CH[::-1],Y,(.20,.195,.18));roof(TOP,Y,(.24,.225,.20),.45,.12 if HQ else 0);roof(CH,Y,(.20,.195,.18),-.5)
        for s in(-1,1):   # heavy brows
            plate([(.02,.20),(.06,.30),(.16,.31),(.24,.22),(.16,.265),(.08,.26)],lambda x,z:.185,(.30,.28,.24),both=(s,))
        for s in(-1,1):
            B0.tint=(.16,.15,.14);B0.lathe('dst',h(.44,s*.055,.165),hy,[(-.05,0),(-.05,.062),(.05,.062),(.05,0)],pick(14,7,4));c=h(.14,s*.165,.185);B0.tint=(.50,.40,.18);B0.ball('stl',c,.042,pick(10,5,4));B0.tint=(.02,.02,.02);B0.ball('dst',c+hy*s*.030+hx*.010,.020,pick(8,4,4))
            for i in range(pick(6,3,1)):tooth(.10+.048*i,s*(Y(.1+.048*i,0)-.006),.055+.006*i,-.062,.014);tooth(.08+.045*i,s*(Y(.08+.045*i,0)-.008),-.07-.006*i,.058,.013)
            tooth(.40,s*.10,.09,-.25,.026,.01);tooth(.34,s*.10,-.10,.15,.020,.01);sheet([h(-.02,s*.06,.19),h(-.10,s*.13,.34),h(.06,s*.11,.21)],None,'dst');curl([h(.10,s*.10,.19),h(.0,s*.13,.27),h(.10,s*.15,.36),h(.24,s*.14,.36)],.006);curl([h(.38,s*.08,.12),h(.46,s*.16,.10),h(.44,s*.24,.18)],.005)
        sheet([h(.10,0,-.16),h(.24,0,-.17),h(.06,0,-.34)],vary(BLU,.1),'dst')
        MOUTH.append((h(.30,0,-.01),hx))
    # legs: thin pierced sleeves with three claws
    L=dict(double=[(.30,.30)],loop=[(-.42,.52)],horn=[(.02,.75),(-.38,.42)],lion=[(-.98,.66),(-.10,.72)]).get(o,[])
    for ls,lz in L:
        for s in(-1,1):
            y0=.13 if not lion else .20;fz=-ls*.408+.06 if ls<0 else -.12;kf=(ls-.20,(lz+fz)/2+.10,s*(y0+.16));ft=(ls+rr(.05,.20)+(.30 if o=='horn' and ls>0 else 0),max(fz,-.15)+(.35 if o=='horn' and ls>0 else 0),s*(y0+.20));B0.tint=vary((.33,.31,.26),.08);P=[W((ls,lz,s*y0)),W(kf),W(ft)];B0.tube('perf',cat(P,pick(3,2,1)),pick([.062,.055,.046,.040,.034,.028,.022],[.06,.05,.04,.03,.022],.05),pick(8,4,3),cap=False,uvs=2)
            for j in(-1,0,1):a=W(ft);d=(rad*1+sd*j*.55-Z*.35).normalized();sheet([a-sd*.02,a+sd*.02,a+d*.17] if not HQ else[a-sd*.022+Z*.01,a+d*.08+Z*.045,a+d*.18-Z*.02,a+sd*.022],vary((.22,.21,.20),.2),'dst')
    # the ladder-like steel frame every dragon stands on; it bends up past the eaves
    if not FARL:
        for y in(-.11,.11):
            P=[W((s_,-s_*.408+.10 if s_<0 else .10-.06*min(1,s_*4)+(max(0,s_-.12)*1.0),y)) for s_ in(-1.9,-1.2,-.6,0,.14,.30,.46)];B0.tint=(.36,.355,.33);B0.tube('stl',P,.014,pick(6,3,3),cap=False);B0.tube('stl',[p-(Z*.0+rad*0)+Z*-.085 if i>2 else p+Z*-.05 for i,p in enumerate(P)],.012,pick(6,3,3),cap=False)
        if HQ:
            for s_ in(-1.6,-1.2,-.8,-.4,0,.2,.46):z_=-s_*.408+.10 if s_<0 else .10-.06*min(1,s_*4)+max(0,s_-.12);B0.bar('stl',W((s_,z_,-.11)),W((s_,z_,.11)),.022,.022,(.36,.355,.33))
        c=W((.47,.42,0));B0.tint=(.42,.41,.38);B0.bx('stl',W((.50,.36,0)),(.14,.20,.18),Matrix((rad,sd,Z)).transposed())
for k in range(8):dragon(k,ORDER[k])
MOUTH=[(tuple(a),tuple(b)) for a,b in MOUTH]
