from artlib import *
# Mariposa (2023/24). PART: '' tower, body and flowers; 'wing' the right wing, hinge at 0; 'swing' the porch swing, pivot at 0. Kind 'led': uv = place on the butterfly (-1..1), ex = along the strip, kind, length/4, lit
PART=os.environ.get('PART','');b=A();random.seed(3);EX=[];K=.00689;S_=4.2
AL=(.55,.55,.54);DK=(.05,.05,.05)
def led(vs,fs,uv,ex,t=(.75,.75,.75),sm=False):
    if FAR and ex[0][1]<.3:t=(.30,.30,.30)
    b.tint=t;b.add('led',[V(v) for v in vs],fs,uv,sm);EX.extend(ex)
def strip(a,c,w,h,dn,pl,lit=1.0,mode=0.,t=(.70,.70,.69)):  # aluminium channel from a to c, the lamps on the side dn; pl gives the place on the butterfly
    a,c,dn=V(a),V(c),V(dn).normalized();d=(c-a);L=d.length;d/=L;s=d.cross(dn).normalized();up=-dn*h;q=[]
    P=[a-s*w/2,a+s*w/2,c+s*w/2,c-s*w/2];ua,uc=pl(a),pl(c);U=[ua,ua,uc,uc];E=[(0,mode,min(1,L/4),lit),(0,mode,min(1,L/4),lit),(1,mode,min(1,L/4),lit),(1,mode,min(1,L/4),lit)]
    f=(0,1,2,3);n=(P[1]-P[0]).cross(P[2]-P[0]);f=f if n.dot(dn)>0 else f[::-1];led(P,[f],U,E)
    if FAR:led([p+up for p in P],[f[::-1]],U,[(e[0],mode,e[2],lit*.25) for e in E]);return
    T=[p+up for p in P];b.tint=t;Q=P+T;fs=[f[::-1] if 0 else tuple(4+i for i in f[::-1])]
    for i in range(4):
        j=(i+1)%4;g=(i,j,4+j,4+i);n=(Q[j]-Q[i]).cross(Q[4+j]-Q[i]);mid=(Q[i]+Q[j])/2-(a+c)/2;fs.append(g if n.dot(mid)>0 else g[::-1])
    b.add('alu',Q,fs,[(0,0),(.02,0),(.02,L),(0,L)]*2,False)
def smooth(P,n):  # even points along a smooth line through P
    P=[np.array(p,float) for p in P];o=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for t in np.linspace(0,1,20)[:-1]:o.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    o.append(P[-1]);o=np.array(o);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))];q=np.linspace(0,d[-1],n);return np.stack([np.interp(q,d,o[:,k]) for k in range(o.shape[1])],1)
FO=[(20,470),(105,388),(210,322),(315,270),(410,231),(495,208),(550,206),(577,226),(571,258),(547,292),(536,325),(537,400),(534,485),(524,538),(505,551)]
HI=[(470,560),(503,566),(535,592),(553,640),(553,700),(535,755),(495,810),(440,855),(370,892),(312,906),(277,898)]
HX=.17;w2=lambda p,z=0:V((p[0]*K-HX,-(558-p[1])*K,z));pl=lambda v:((v.x+HX)/S_,-v.y/S_)
if PART=='wing':
    W=.030 if not FAR else .075;H=.014;dn=(0,0,-1);st=1 if not FAR else 2
    fo=smooth(FO,140);hi=smooth(HI,120)
    # the frame: bent aluminium tube with lamps on its lower side
    for o in(fo,hi):
        q=smooth(o,34 if not FAR else 16)
        if not FAR:b.tint=AL;b.tube('alu',[w2(p,.012) for p in q],.020,8)
        for p,r in zip(q[:-1],q[1:]):strip(w2(p,-.010),w2(r,-.010),W*.9,.006,dn,pl)
    for (y0,y1),far_ in(((470,552),(20,552)),):pass
    b.tint=AL
    if not FAR:
        b.tube('alu',[w2((22,553),.012),w2((505,551),.012)],.018,8);b.tube('alu',[w2((22,563),.012),w2((470,560),.012)],.018,8);b.tube('alu',[w2((26,650),.012),w2((277,898),.012)],.018,8)
        b.bx('alu',w2((24,560),.02),(.045,2.0*.72,.05),None,AL)
    # the strips fan out from the body to the edge
    n=31;e=smooth(FO[1:],400)
    def at(o,f):return o[min(len(o)-1,max(0,int(round(f*(len(o)-1)))))]
    for i in range(0,n,st):
        f=(i+.6)/n;g=f**.86;q=at(e,g);y=474+f*76;strip(w2((22,y),0),w2(q,0),W,H,dn,pl)
    e=smooth(HI,400)
    for i in range(0,n,st):
        f=(i+.4)/n;q=at(e,f);y=566+f*84;strip(w2((22,y),0),w2(q,0),W,H,dn,pl)
    # the grey plate around the hinge that carries the electronics
    c=w2((8,558),.018);R=100*K;a=[-math.radians(x) for x in np.linspace(-62,52,12)] if 0 else np.linspace(math.radians(-50),math.radians(48),12)
    P=[c]+[c+V((math.cos(x)*R,math.sin(x)*R,0)) for x in a];b.tint=(.10,.10,.105);b.add('plain',P,[(0,i,i+1) for i in range(1,12)],[(p.x,p.y) for p in P],False);b.add('plain',[p-V((0,0,.003)) for p in P],[(0,i+1,i) for i in range(1,12)],[(p.x,p.y) for p in P],False)
    if not FAR:
        for i in range(5):x=rr(-.6,.6);r=rr(.28,.52);b.bx('blk',c+V((math.cos(x)*r,math.sin(x)*r,.02)),(.13,.08,.035),Matrix.Rotation(x,3,'Z'),(.03,.03,.03))
elif PART=='swing':  # pivot bar at 0; the bench hangs 2.9 m below
    Z=-2.88;b.tint=AL
    for s in(-1,1):
        b.bar('alu',(s*1.10,0,.42),(s*1.30,0,Z+.05),.055,.075,AL)
        b.bar('alu',(s*1.30,-.28,Z+.03),(s*1.30,.34,Z+.03),.05,.06,AL);b.bar('alu',(s*1.27,.30,Z),(s*1.24,.44,Z+.50),.045,.05,AL);b.bar('alu',(s*1.28,-.22,Z+.02),(s*1.28,-.22,Z+.30),.04,.04,AL);b.bar('plain',(s*1.28,-.27,Z+.31),(s*1.27,.36,Z+.31),.09,.03,(.34,.23,.13))
        if not FAR:b.lathe('stl',(s*1.07,0,0),(s,0,0),[(0,0),(0,.05),(.09,.05),(.09,0)],10)
    b.bar('alu',(-1.17,0,-.32),(1.17,0,-.32),.05,.09,AL);b.bar('alu',(-1.21,0,-.98),(1.21,0,-.98),.05,.09,AL);b.bar('alu',(-1.10,0,.42),(1.10,0,.42),.04,.04,AL)
    if not FAR:
        b.tint=(.4,.4,.4);b.tube('stl',[(-1.13,0,-.34),(1.20,0,-.96)],.006,4);b.tube('stl',[(1.13,0,-.34),(-1.20,0,-.96)],.006,4);b.bx('alu',(0,0,.42),(.05,.09,.26),None,AL)
        for i in range(5):b.bx('plk',(0,-.24+i*.115,Z+.07),(2.52,.105,.028),None,tuple(c*rr(.8,1.15) for c in(.50,.35,.20)))
        for i in range(4):b.bx('plk',(0,.325+i*.030,Z+.17+i*.115),(2.46,.022,.10),Matrix.Rotation(-.25,3,'X'),tuple(c*rr(.8,1.15) for c in(.50,.35,.20)))
    else:b.bx('plain',(0,-.02,Z+.07),(2.52,.55,.03),None,(.42,.29,.17));b.bar('plain',(0,.31,Z+.12),(0,.42,Z+.56),2.46,.03,(.42,.29,.17),(1,0,0)) if 0 else b.bx('plain',(0,.37,Z+.34),(2.46,.03,.46),Matrix.Rotation(-.25,3,'X'),(.42,.29,.17))
else:
    # tower: straight front legs, leaning back legs, steel cables, two arms that carry the butterfly in front of it
    ft=[(-1.42,.0),(1.42,.0)];F0=[V((s*1.46,.05,0)) for s in(-1,1)];F1=[V((s*1.34,.05,4.75)) for s in(-1,1)];R0=[V((s*1.46,2.7,0)) for s in(-1,1)];R1=[V((s*1.30,1.35,5.48)) for s in(-1,1)]
    L=lambda p,q,t:p+(q-p)*t
    for i in(0,1):
        b.bar('alu',F0[i],F1[i],.075,.075,AL,(0,1,0));b.bar('alu',R0[i],R1[i],.075,.075,AL,(0,1,0));b.bar('alu',F1[i],R1[i],.06,.08,AL);b.bar('alu',L(F0[i],F1[i],.50),L(R0[i],R1[i],.43),.05,.05,AL);b.bar('alu',F0[i]+V((0,0,.05)),R0[i]+V((0,0,.05)),.06,.05,AL)
        for p in(F0[i],R0[i]):b.bx('stl',p+V((0,0,.015)),(.26,.26,.03),None,(.3,.3,.3))
        s=-1 if i==0 else 1
        b.bar('alu',R1[i],(s*.24,-1.75,5.42),.05,.06,AL);b.bar('alu',F1[i],(s*.24,-1.30,5.18),.045,.05,AL);b.bar('alu',(s*.24,-1.75,5.42),(s*.05,-1.75,5.22),.035,.035,AL)
        if not FAR:
            b.tint=(.35,.35,.35)
            for p,q in((F0[i],L(R0[i],R1[i],.43)),(R0[i],L(F0[i],F1[i],.5)),(L(F0[i],F1[i],.5),R1[i]),(L(R0[i],R1[i],.43),F1[i])):b.tube('stl',[p+V((0,0,.1)),q],.006,4)
            for z in(1.35,2.9):  # coils of rope and cable on the legs
                b.tint=(.25,.42,.50) if z<2 else (.05,.05,.05)
                for k in range(4):c=L(F0[i],F1[i],z/4.75)+V((s*.06,-.03,0));b.tube('rub',[c+V((math.cos(a)*(.05+k*.006),-.03-k*.008,math.sin(a)*(.17+k*.008)-.12)) for a in np.linspace(0,2*pi,13)],.008,4)
    b.bar('alu',R1[0],R1[1],.06,.08,AL);b.bar('alu',F1[0],F1[1],.06,.08,AL);b.bar('alu',(-1.375,.05,3.48),(1.375,.05,3.48),.07,.09,AL);b.bar('alu',L(R0[0],R1[0],.43),L(R0[1],R1[1],.43),.05,.06,AL);b.bar('alu',R0[0]+V((0,0,.05)),R0[1]+V((0,0,.05)),.06,.05,AL);b.bar('alu',(-.24,-1.75,5.42),(.24,-1.75,5.42),.04,.04,AL)
    if not FAR:
        b.tint=(.35,.35,.35)
        for p,q in((R0[0],L(R0[1],R1[1],.43)),(R0[1],L(R0[0],R1[0],.43)),(L(R0[0],R1[0],.43),R1[1]),(L(R0[1],R1[1],.43),R1[0])):b.tube('stl',[p,q],.006,4)
        for s in(-1,1):b.tint=(.45,.45,.45);b.tube('alu',[(s*1.0,.02,3.95),(s*.98,-.55,4.78)],.012,6)
        for x in(-.7,0,.7):b.lathe('blk',(x,.02,5.0),(0,-.4,-1),[(0,0),(0,.05),(.10,.07),(.10,0)],8)
    for s in(-1,1):  # stay cables to stakes
        b.tint=(.4,.4,.4);b.tube('stl',[R1[(s+1)//2],(s*2.7,4.6,0)],.007,4);b.rod('stl',(s*2.7,4.6,-.1),(s*2.72,4.66,.35),.018,6,(.5,.2,.05))
    # body in its own frame: f forward along the spine from the wing joint, tilted nose up
    TI=math.radians(13);O=V((0,-1.25,4.95));M=Matrix.Rotation(-TI,3,'X') # -y forward goes up
    fr=lambda x,f,u:O+M@V((x,-f,u));pb=lambda x,f:(x/S_,f/S_)
    r_=lambda f:float(np.interp(f,[-1.17,-1.08,-.80,-.50,-.3,.1,.5,.62,.70,.80,.90,.96],[.045,.075,.095,.115,.15,.175,.165,.13,.155,.165,.13,.06]))
    fs=list(np.arange(-1.15,.60,.046))+[.66,.70,.74,.78,.82,.86,.90,.94]
    if FAR:fs=fs[::2]
    nS=20 if not FAR else 9;w=.022 if not FAR else .05
    for f in fs:
        r=r_(f);P=[];uv=[];ex=[]
        for q in range(nS+1):
            a=2*pi*q/nS
            for d in(-w/2,w/2):P.append(fr(math.cos(a)*r,f+d,math.sin(a)*r-.03));uv.append(pb(math.cos(a)*r,f));ex.append((q/nS,0,min(1,2*pi*r/4),1))
        led(P,[(2*q,2*q+1,2*q+3,2*q+2) for q in range(nS)],uv,ex,(.62,.60,.56),True)
        if not FAR:b.tint=(.38,.25,.14);b.tube('plain',[fr(math.cos(a)*(r-.012),f,math.sin(a)*(r-.012)-.03) for a in np.linspace(0,2*pi,15)],.008,4,cap=False)
    b.tint=(.08,.08,.08);b.tube('blk',[fr(0,-1.12,-.02),fr(0,.2,.02),fr(0,.9,-.02)],.035,8)
    b.bar('alu',fr(0,-.95,.16),fr(0,.55,.20),.10,.05,AL)
    for s in(-1,1):
        c=fr(s*.13,.86,-.02);b.tint=(.05,.09,.06);b.lathe('gls',c,(s,-.55,-.15),[(-math.cos(t)*.105,math.sin(t)*.105) for t in np.linspace(0,pi,9)],16)
        if not FAR:
            for k in range(9):  # sparks inside the plasma globes
                d=V((s*.8,-.5,-.1)).normalized();e=(d+V((rr(-.9,.9),rr(-.9,.9),rr(-.9,.9)))).normalized();led([c+e*.107,c+e*.107+V((.006,.004,.012)),c+e*.103*.6+d*.05,],[(0,1,2)],[pb(0,.9)]*3,[(0,.75,.1,1)]*3,(.55,.25,1))
        def line(P,w_):
            for p,q in zip(P[:-1],P[1:]):strip(p,q,w_,.006,(0,-.35,-1),lambda v:pb(v.x,-(v.y-O.y)),1,0.)
        n=12 if not FAR else 5
        line([fr(*p) for p in smooth([(s*.05,.93,.05),(s*.13,1.20,.22),(s*.30,1.50,.42),(s*.52,1.72,.46)],n)],.022 if not FAR else .05)
        for f0,f1,x1 in((.45,.62,.42),(.10,.02,.50),(-.25,-.62,.44)):line([fr(*p) for p in smooth([(s*.12,f0,-.12),(s*.30,(f0+f1)/2+.05,-.16),(s*(x1-.10),f1,-.34),(s*x1,f1-.14,-.62)],n-2)],.018 if not FAR else .045)
    # flower pots that hide the loudspeakers, each with two tall glowing flowers
    PT=[(-4.3,-4.2,0),(4.3,-4.2,1),(-5.0,.6,2),(5.0,.6,3)]
    for px,py,k in PT:
        c=V((px,py,0));b.tint=(.055,.05,.05);b.lathe('plain',c,(0,0,1),[(0,0),(0,.26),(.72,.38),(.72,.42),(.88,.43),(.88,.37),(.80,.35),(.80,0)],28)
        d=V((-px,-py-1.5,0)).normalized();
        if not FAR:
            for z,r in((.30,.13),(.58,.08)):b.tint=(.02,.02,.02);b.lathe('rub',c+d*(.285+z*.165)+V((0,0,z)),(d.x,d.y,.0),[(0,r),(.03,r),(.03,r*.86),(.008,r*.35),(.02,.0)],16)
            for i in range(26):a=rr(0,6.28);r=rr(0,.33);s=rr(.02,.05);b.bx('plain',c+V((math.cos(a)*r,math.sin(a)*r,.80)),(s,s,s),Matrix.Rotation(a,3,'Z'),(.10,.07,.05))
        for j in(0,1):
            a=math.atan2(d.y,d.x)+(1 if j else -1)*(.55+.25*random.random());o=V((math.cos(a),math.sin(a),0));ht=(2.55,1.95)[j]+rr(-.15,.15);out=(.75,.60)[j]
            S=[V(p) for p in smooth([tuple(c+V((0,0,.78))),tuple(c+o*out*.12+V((0,0,ht*.55))),tuple(c+o*out*.45+V((0,0,ht*.88))),tuple(c+o*out+V((0,0,ht)))],14 if not FAR else 6)]
            m=8 if not FAR else 3;P=[];uv=[];ex=[];F=[]
            for i,p in enumerate(S):
                t=(S[min(i+1,len(S)-1)]-S[max(i-1,0)]).normalized();u=t.cross(V((0,0,1)) if abs(t.z)<.95 else V((1,0,0))).normalized();v=t.cross(u);R=.024 if not FAR else .04
                for q in range(m):x=2*pi*q/m;P.append(p+(u*math.cos(x)+v*math.sin(x))*R);uv.append((k*.1,i/13));ex.append((i/(len(S)-1),.5,.6,1))
            F=[(i*m+q,i*m+(q+1)%m,(i+1)*m+(q+1)%m,(i+1)*m+q) for i in range(len(S)-1) for q in range(m)];led(P,F,uv,ex,(.03,.75,.22),True)
            ax=(S[-1]-S[-2]).normalized();ax=(ax+V((0,0,-.25))+d*.35).normalized();u=ax.cross(V((0,0,1))).normalized();v=ax.cross(u);C=[(.85,.10,.75),(.42,.16,.95),(.95,.16,.42),(.20,.30,1.0),(1.0,.34,.20),(.70,.12,.95)][(k*2+j)%6]
            # crumpled cellophane petals with a ribbed heart
            nr,na=(9,44) if not FAR else (3,10);P=[];uv=[];ex=[];o_=S[-1];ph=rr(0,6)
            for i in range(nr+1):
                f=i/nr
                for q in range(na):
                    x=2*pi*q/na;pet=.80+.20*abs(math.cos(x*2.5+ph));R=(.05+.33*f**.8)*pet*(1+.0*f);cr=0 if FAR else .035*f*(math.sin(x*11+f*9+ph)+math.sin(x*17-f*13));h_=.30*f**.75-.10*f**4+cr;P.append(o_+ax*h_+(u*math.cos(x)+v*math.sin(x))*(R+cr*.5));uv.append((x/6.2832,f));ex.append((f,1,.5,1))
            led(P,[(i*na+q,i*na+(q+1)%na,(i+1)*na+(q+1)%na,(i+1)*na+q) for i in range(nr) for q in range(na)],uv,ex,C,True)
            for z,sd in((.42,1),(.62,-1)):  # leaves: a lit rim and veins of wire
                p=S[int(z*(len(S)-1))];t=(o*.6+V((-o.y,o.x,0))*sd*.9+V((0,0,.55))).normalized();n_=t.cross(V((0,0,1))).normalized();N=6 if not FAR else 3;P=[];uv=[];ex=[];LL=.44
                for i in range(N+1):
                    f=i/N;w_=.15*math.sin(pi*f**.8)*(1-.15*f)
                    for e in(-1,0,1):P.append(p+t*LL*f+n_*w_*e+V((0,0,-.10*f*f+(.03 if e else 0))));uv.append((f,e*.5+.5));ex.append((f,.875,.5,1))
                led(P,[(i*3+e,i*3+e+1,i*3+e+4,i*3+e+3) for i in range(N) for e in(0,1)],uv,ex,(.75,.35,.62) if sd>0 else (.25,.70,.35),True)
nm='mariposa'+('_'+PART if PART else '');done(b,nm)
if EX:np.save(f'out/{nm}{FAR}_ex.npy',np.array(EX,np.float32))
