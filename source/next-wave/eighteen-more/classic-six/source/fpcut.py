# Draws the cut-outs of Future's Past after photographs: red = distance to the edge of the metal, green = metal or hole. 2048 wide, 400 dots a metre
import numpy as np,math,random
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from shapely.geometry import Polygon
KK=400;SS=3;A=2048;OUT=np.zeros((A,A,2),np.float32);REG={}
class R_:  # one sheet, origin lower left, metres. metal=1: starts full and is cut, 0: starts empty and is drawn
    def __init__(s,n,x,y,w,h,metal=1,k=1):
        K=s.K=KK*k;s.n,s.x,s.y,s.w,s.h=n,x,y,w,h;s.im=Image.new('L',(int(w*K*SS),int(h*K*SS)),255 if metal else 0);s.d=ImageDraw.Draw(s.im);s.c=0 if metal else 255;s.m=metal;REG[n]=(x/A,y/A,w*K/A,h*K/A)
    def p(s,q):
        K=s.K;return (q[0]*K*SS,(s.h-q[1])*K*SS)
    def dot(s,q,r,c=None):x,y=s.p(q);r*=s.K*SS;s.d.ellipse((x-r,y-r,x+r,y+r),fill=s.c if c is None else c)
    def line(s,P,w=.012,c=None):
        c=s.c if c is None else c;q=[s.p(a) for a in P];s.d.line(q,fill=c,width=max(1,int(w*s.K*SS)))
        for a in P:s.dot(a,w/2,c)
    def poly(s,P,c=None):s.d.polygon([s.p(a) for a in P],fill=s.c if c is None else c)
    def taper(s,P,W,c=None):
        for a,b,w0,w1 in zip(P,P[1:],W,W[1:]):
            L=math.dist(a,b);n=max(1,int(L/max(.003,min(w0,w1)*.12)))
            for i in range(n+1):t=i/n;s.dot((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t),(w0+(w1-w0)*t)/2,c)
    def done(s,rim=0):
        a=np.asarray(s.im,np.float32)/255>.5
        if rim and s.m:k=int(rim*s.K*SS);a=a.copy();a[:k]=1;a[-k:]=1
        D=nd.distance_transform_edt(a)-nd.distance_transform_edt(~a);h,w=a.shape[0]//SS,a.shape[1]//SS;D=D[:h*SS,:w*SS].reshape(h,SS,w,SS).mean((1,3))/SS;g=a[:h*SS,:w*SS].reshape(h,SS,w,SS).mean((1,3))
        assert s.x+w<=A and s.y+h<=A,(s.n,s.x+w,s.y+h);OUT[s.y:s.y+h,s.x:s.x+w,0]=np.clip(.5+D/16,0,1);OUT[s.y:s.y+h,s.x:s.x+w,1]=g
W0,W1,HF=1.5,.86,3.66
def face(name,x,y,door=0):
    r=R_(name,x,y,W0,HF);hw=lambda z:(W0+(W1-W0)*z/HF)/2;S=lambda u,v,k=1:(hw(v)+(-u if k<0 else u)*(hw(v)-.055),v)  # u: -1..1 across this half
    def L(P,w=.012,e=1,both=1):
        w*=1.5
        for k in((1,-1) if both else (1,)):
            q=[S(u,v,k) for u,v in P];r.line(q,w)
            if e&1:r.dot(q[-1],w*.85)
            if e&2 or e==1:r.dot(q[0],w*.85)
    def Pg(P,both=1):
        for k in((1,-1) if both else (1,)):r.poly([S(u,v,k) for u,v in P])
    def C(u,v,rad,both=1,c=None):
        for k in((1,-1) if both else (1,)):r.dot(S(u,v,k),rad,c)
    def arc(u0,v0,ru,rv,a0,a1,w=.012,e=1,n=14):L([(u0+ru*math.cos(math.radians(a0+(a1-a0)*i/n)),v0+rv*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)],w,e)
    # 1: nested angular traces with the round window
    for i in range(5):t=i*.034;L([(-.96+t*1.5,.60-t*.9),(-.96+t*1.5,.30-t*.35),(-.76+t*1.1,.11+t*.9),(-.34-t*.3,.11+t*.9)],.0115)
    for i in range(3):t=i*.036;L([(-.50+t*.8,.60-t*.2),(-.50+t*.8,.46-t),(-.30+t*.6,.40-t)],.0115)
    for i in range(5):u=(i-2)*.11;L([(u,.06),(u,.20+.03*abs(i-2)),(u*.62,.27+.03*abs(i-2)),(u*.62,.38-.01*abs(i-2))],.0115,both=0)
    L([(-.60,.045),(-.30,.045)],.0115)
    for i in range(6):L([(-.97,.665+i*.033),(-.40+i*.045,.665+i*.033)],.0125)
    for i in range(4):u=(i-1.5)*.17;L([(u,.66),(u,.73),(u*.45,.79),(u*.45,.845)],.0125,both=0)
    C(0,.525,.100,0,255);C(0,.525,.088,0)
    # 2: comb in the middle, half windows at the sides, keys
    for i in range(7):
        u=(i-3)*.105;L([(u,1.335),(u,1.20-abs(i-3)*.012),(u*.62,1.12-abs(i-3)*.02),(u*.62,1.035)],.0125,both=0)
    for i in range(8):L([((i-3.5)*.062,1.015),((i-3.5)*.062,.985)],.0135,both=0)
    L([(-.62,1.0),(-.30,1.0)],.011)
    for i in range(6):u=(i-2.5)*.085;L([(u,.965),(u,.915),(u*1.5,.875)],.0115,both=0)
    for k in(1,-1):
        cx=S(-.985,1.10,k);r.dot(cx,.088);r.dot((cx[0]-(.088 if k>0 else -.088),cx[1]),.088,255) if 0 else None
    L([(-.66,1.18),(-.56,1.18),(-.56,1.12),(-.64,1.12),(-.64,1.04),(-.56,1.04),(-.56,.98)],.014)
    for a in(0,1):
        v=1.33-a*.0;L([(-.97,v),(-.74,v)],.012);L([(-.94,v-.035),(-.78,v-.035),(-.78,v-.10),(-.88,v-.10),(-.88,v-.068)],.014) if a==0 else None
    Pg([(-.66,1.335),(-.58,1.335),(-.58,1.295),(-.66,1.295)]);L([(-.66,1.26),(-.50,1.26),(-.50,1.335)],.013)
    L([(-.96,.94),(-.78,.94),(-.78,.87),(-.90,.87),(-.90,.905)],.014);L([(-.70,.94),(-.70,.86),(-.50,.86)],.013);L([(-.58,.94),(-.58,.90),(-.42,.90),(-.42,.94)],.013)
    # 3: the face: eye, nose ring, moustache of traces, crescent mouth, arms
    C(0,1.80,.030,0);arc(0,1.80,.0,.0,0,1,.001) if 0 else None;L([(0,1.755),(0,1.66)],.013,both=0);arc(0,1.64,.095,.055,140,400,.015);L([(0,1.585),(0,1.50)],.012,both=0)
    Pg([(-.24,1.425),(-.17,1.475),(-.08,1.505),(0,1.512),(.08,1.505),(.17,1.475),(.24,1.425),(.10,1.455),(-.10,1.455)],0)
    for i in range(6):
        o=i*.075;L([(-.16-o*1.0,1.80-o*.30),(-.16-o*.98,1.66-o*.10),(-.20-o*.9,1.60),(-.30-o*1.02,1.52),(-.33-o*1.02,1.47),(-.36-o*.95,1.415)],.0125)
    L([(-.60,1.64),(-.96,1.64)],.012);L([(-.78,1.69),(-.78,1.59)],.012);L([(-.88,1.665),(-.88,1.615)],.011);L([(-.69,1.665),(-.69,1.615)],.011)
    Pg([(-.98,1.84),(-.90,1.80),(-.74,1.74),(-.62,1.735),(-.74,1.715),(-.92,1.755),(-.98,1.78)]);L([(-.62,1.735),(-.50,1.80),(-.40,1.83)],.013);Pg([(-.98,1.56),(-.90,1.50),(-.86,1.40),(-.98,1.40)])
    # 4: bow ties and arrows in frames
    b,t=1.885,2.165;m=(b+t)/2
    L([(-.46,m),(.46,m)],.013,both=0);Pg([(-.46,m),(-.36,m+.028),(-.26,m),(-.36,m-.028)]);Pg([(-.09,m),(0,m+.045),(.09,m),(0,m-.045)],0);Pg([(-.98,m),(-.84,m+.040),(-.62,m),(-.84,m-.040)])
    for q in(1,-1):
        V=lambda u,v,q=q:(u,m+(v-m)*q);Pg([V(-.98,t),V(-.86,t),V(-.30,m+.030),V(-.50,m+.030),V(-.98,m+.085)]);L([V(-.72,t),V(-.28,t),V(-.28,t-.05)],.012);L([V(-.56,t-.035),V(-.36,t-.035),V(-.36,t-.075),V(-.46,t-.075)],.012)
        L([V(-.16,t),V(-.16,t-.07)],.013);C(0,V(0,t-.03)[1],.017,0);L([V(-.20,m+.03),V(-.20,m+.06),V(-.08,m+.06),V(-.08,t-.055)],.013)
    # 5: fans of rays
    b=2.215
    for i in range(7):a=math.radians(20+i*23.3);L([(.10*math.cos(a)*1.3,b+.035+.05*math.sin(a)),(.44*math.cos(a)*1.1,b+.035+.19*math.sin(a))],.013,both=0)
    for i in range(5):L([(-.98+i*.075,b+.02),(-.98+i*.075,b+.10+i*.015),(-.90+i*.075,b+.14+i*.02)],.0125)
    L([(-.55,b+.01),(-.20,b+.01)],.013);L([(-.96,b+.25),(-.58,b+.25),(-.50,b+.20)],.013);Pg([(-.66,b+.03),(-.52,b+.11),(-.60,b+.15)]);L([(-.30,b+.25),(.30,b+.25)],.013,both=0)
    # above the seam, 6: small windows in a maze. 7: chevrons. 8: star of rays. 9: top
    b=2.585
    for i in range(4):  # round windows, each between two brackets that mirror one another (never hooks that turn round a middle)
        u=-.75+i*.5;C(u,b+.10,.034,0)
        for q in(1,-1):L([(u+q*.05,b+.185),(u+q*.145,b+.185),(u+q*.145,b+.02),(u+q*.05,b+.02)],.012,both=0);L([(u+q*.10,b+.13),(u+q*.10,b+.075)],.012,both=0)
    b=2.825
    for i in range(7):o=i*.135;L([(-.05-o,b+.21-.0*i),(-.05-o,b+.15),(-.19-o if i<6 else -.96,b+.09),(-.19-o if i<6 else -.96,b+.02)],.0125)
    L([(0,b+.21),(0,b+.06)],.013,both=0);C(0,b+.02,.014,0)
    b=3.25
    for i in range(18):
        a=2*math.pi*(i+.5)/18;c,s=math.cos(a),math.sin(a);k=min(.95/max(abs(c),1e-3),.165/max(abs(s)*.50,1e-3)*.5/.5);k=min(k,.95);e=(c*k,b+s*min(.17,k*.34));L([(c*.20,b+s*.062),e],.0125,both=0)
    for i in range(6):a=math.pi*i/6;L([(-.12*math.cos(a),b-.032*math.sin(a)),(.12*math.cos(a),b+.032*math.sin(a))],.009,0,0)
    for i in range(8):u=-.9+i*.257;L([(u,3.50),(u,3.56),(u+.08,3.59)],.0125,both=0)
    if door:r.poly([(-.01,-.01),(.60,-.01),(.52,2.36),(-.01,2.36)],0)
    r.done()
def lintel(x,y):
    w,h=1.26,.50;r=R_('lintel',x,y,w,h);c=(w/2,h/2);r.poly([(.025,.03),(.19,.03),(.36,.13),(.36,.37),(.19,.47),(.025,.47),(.025,.34),(.14,.30),(.14,.20),(.025,.16)]) if 0 else None
    for k in(1,-1):
        X=lambda u:c[0]+k*u
        for i in range(9):
            t=i/8-.5;y0=c[1]+t*.20;y1=c[1]+t*.42;r.line([(X(.27),y0),(X(.60-(.05 if i%2 else 0)),y1)],.014);r.dot((X(.60-(.05 if i%2 else 0)),y1),.014)
        for s in(1,-1):r.poly([(X(.605),c[1]+s*.06),(X(.605),c[1]+s*.15),(X(.52),c[1]+s*.10)]);r.poly([(X(.605),c[1]+s*.225),(X(.40),c[1]+s*.225),(X(.34),c[1]+s*.16)])
        for i in range(6):o=.035+i*.040;r.line([(X(o*.72),h-.025),(X(o*.72),h-.10-i*.006),(X(o),h-.16),(X(o),.16),(X(o*.72),.10+i*.006),(X(o*.72),.025)],.0135)
    r.line([(c[0],h-.025),(c[0],h-.19)],.0135);r.line([(c[0],.025),(c[0],.19)],.0135)
    for i in range(6):a=math.pi*i/3;r.line([c,(c[0]+.042*math.cos(a),c[1]+.042*math.sin(a))],.011);r.dot((c[0]+.042*math.cos(a),c[1]+.042*math.sin(a)),.010)
    r.done()
def jamb(x,y):
    w,p=.19,.17;n=5;r=R_('jamb',x,y,w,p*n)  # five keys, repeated up the post
    for i in range(n):
        c=(w/2,p*(i+.5))
        for s in(1,-1):
            q=lambda u,v:(c[0]+s*u,c[1]+s*v);r.line([q(-.070,-.045),q(-.070,.068),q(.045,.068)],.0125);r.line([q(-.046,-.030),q(-.046,.044),q(.030,.044)],.0125);r.line([q(-.022,-.012),q(-.022,.020),q(.0,.020)],.0125)
    r.done()
def side(x,y):
    w,h=.62,2.5;r=R_('side',x,y,w,h,1,.55)
    for i in range(7):
        z=h-.10-i*.285
        for j in range(4):
            o=j*.050;sl=(.10+.055*i*.72);x1=w-.05-sl*.9-j*.0;r.line([(.045,z-o),(.10+j*.012,z-o),(.16+j*.012 if x1>.25 else .12,z-o-.07),(max(.17,x1-.03-j*.02),z-o-.07),(max(.18,x1-j*.02),z-o-.11)],.0135);r.dot((.045,z-o),.0125);r.dot((max(.18,x1-j*.02),z-o-.11),.0125)
        r.poly([(.06,z-.19),(.13,z-.19),(.17,z-.245),(.06,z-.225)])
    for i in range(7):z=.52-i*.07;r.line([(.05,z),(.05+.11*(1-i/9),z)],.014);r.dot((.05,z),.013);r.dot((.05+.11*(1-i/9),z),.013)
    r.done()
def curl(r,p,a,L,w,side,rg,dep=0,mn=.021):  # a ribbon that flows out, sways once and rolls up at the end
    n=60;P=[p];W=[w];q=p;turn=rg.uniform(3.6,4.8);k0=rg.uniform(.5,1.1);c=rg.uniform(.36,.46)
    for i in range(1,n+1):
        t=i/n;k=-side*k0*math.sin(min(1,t/c)*math.pi)*1.3 if t<c else side*turn*((t-c)/(1-c))**.9*1.9/(1-c);a+=k/n;f=L/n*(1.25 if t<c else 1.25-.55*(t-c)/(1-c));q=(q[0]+math.cos(a)*f,q[1]+math.sin(a)*f);P.append(q);W.append(max(mn,w*(1-t)**.8))
    W[-1]=mn*1.25;r.taper(P,W)
    if dep>0:
        for t,s2 in(((.14,-side),(.25,side),(.36,-side),(.48,side),(.60,-side)) if dep>1 else ((.20,-side),(.42,-side))):
            i=int(t*n);b=math.atan2(P[i+1][1]-P[i][1],P[i+1][0]-P[i][0]);curl(r,P[i],b+s2*rg.uniform(.45,.85),L*rg.uniform(.44,.66),max(mn,W[i]*.72),s2,rg,dep-1,mn)
def tree(x,y):  # one half of the flat-cut tree: few thick limbs that swing out, every branch ends in a bold curl. Lobes as in the day photograph
    w,h=1.42,3.58;r=R_('tree',x,y,w,h,0);rg=random.Random(8);G=100;occ=Image.new('L',(int(w*G)+1,int(h*G)+1),0);od=ImageDraw.Draw(occ);tp_=lambda q:(q[0]*G,(h-q[1])*G)
    LOB=Polygon([(0,.95),(.50,1.02),(.80,.86),(1.20,.84),(1.40,1.02),(1.41,1.35),(1.34,1.62),(1.16,1.80),(1.16,2.05),(1.15,2.35),(1.04,2.58),(.92,2.72),(.90,2.95),(.76,3.18),(.52,3.36),(.28,3.48),(0,3.58)])
    def smooth(C,n):
        C=[C[0]]+C+[C[-1]];o=[]
        for i in range(1,len(C)-2):
            for j in range(n):
                t=j/n;a,b,c,d=C[i-1:i+3];o.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in range(len(b))))
        return o+[C[-1]]
    def spiral(p,a,R,s,w0,w1,turn):  # hook at the end: rolls up into a round eye
        P=[];W=[];n=40;q=p
        for i in range(n+1):
            t=i/n;P.append(q);W.append(w0+(w1-w0)*min(1,t*1.1)+(w1*.9*max(0,(t-.86)/.14)));k=1/(R*(1-.62*t));ds=turn*R*(1-.31)/n;a+=s*k*ds;q=(q[0]+math.cos(a)*ds,q[1]+math.sin(a)*ds)
        return P,W
    def mark(P,W):
        for p,w_ in zip(P,W):
            X,Y=tp_(p);k=w_/2*G;od.ellipse((X-k,Y-k,X+k,Y+k),fill=255)
    limbs=[]
    def put(P,W):
        r.taper(P,W);mark(P,W);limbs.append((P,W))
    # trunk
    edge=smooth([(.62,0),(.45,.05),(.36,.15),(.30,.34),(.275,.56),(.285,.74),(.35,.92),(.42,1.02)],8);top_=smooth([(.34,1.08),(.17,1.22),(.105,1.45),(.075,1.9),(.055,2.7),(.04,3.2),(0,3.5)],8);r.poly([(0,0)]+edge+top_);od.polygon([tp_(q) for q in [(0,0)]+edge+top_],fill=255)
    M=[([(.26,.82),(.40,1.03),(.66,1.16),(.95,1.10),(1.13,.98)],.15,.055,-1,.090,4.9),([(.20,.95),(.34,1.18),(.62,1.34),(.98,1.37),(1.22,1.30)],.12,.050,1,.085,5.0),([(.14,1.10),(.28,1.42),(.54,1.63),(.86,1.66),(1.10,1.58)],.10,.046,1,.078,5.0),([(.10,1.40),(.20,1.74),(.44,1.98),(.76,2.04),(.97,1.98)],.088,.044,1,.075,5.0),
       ([(.08,1.72),(.16,2.06),(.36,2.30),(.68,2.42),(.92,2.34)],.078,.042,-1,.070,5.0),([(.07,2.12),(.14,2.44),(.30,2.66),(.56,2.82),(.74,2.80)],.070,.040,1,.064,5.0),([(.05,2.48),(.10,2.78),(.27,3.04),(.48,3.12)],.060,.036,-1,.058,4.8),([(.03,2.80),(.07,3.06),(.15,3.23),(.27,3.30)],.050,.032,1,.045,4.6)]
    for C,w0,w1,s,R,tu in M:
        P=smooth(C,16);n=len(P)-1;W=[w1+(w0-w1)*(1-i/n)**1.3 for i in range(n+1)];a=math.atan2(P[-1][1]-P[-3][1],P[-1][0]-P[-3][0]);P2,W2=spiral(P[-1],a,R,s,w1,.024,tu);put(P+P2[1:],W+W2[1:])
    put([(.02,3.2),(.035,3.36),(.02,3.50),(0,3.57)],[.05,.055,.03,.012])
    # side curls fill the gaps between the limbs without touching: big ones first
    from shapely.geometry import Point
    from shapely.prepared import prep
    lob=prep(LOB)
    for size,tries in((.95,2500),(.76,5000),(.60,9000),(.47,14000),(.38,16000)):
        for _ in range(tries):
            P,W=limbs[rg.randrange(len(limbs))];i=rg.randrange(4,max(5,len(P)-10))
            if i>=len(P)-2:continue
            p=P[i];b=math.atan2(P[i+1][1]-P[i-1][1],P[i+1][0]-P[i-1][0]);sd=rg.choice((-1,1));s=rg.choice((sd,sd,-sd));L=size*rg.uniform(.26,.40);R=size*rg.uniform(.072,.092);a=b+sd*rg.uniform(.5,1.1);w0=min(W[i]*.9,.060*size+.014);w1=max(.022,.034*size+.008);Q=[p];WW=[w0];q=p;n=18
            for k in range(1,n+1):a+=-s*.9/n*math.sin(k/n*3.14)*1.3;q=(q[0]+math.cos(a)*L/n,q[1]+math.sin(a)*L/n);Q.append(q);WW.append(w0+(w1-w0)*k/n)
            P2,W2=spiral(q,a,R,s,w1,max(.019,w1*.72),rg.uniform(4.4,5.3));A=Q+P2[1:];B=WW+W2[1:]
            gap=.013;hit=[]
            for z,w_ in zip(A,B):
                X,Y=tp_(z);k=(w_/2+gap)*G;f=0
                for c in range(10):
                    u,v=int(X+k*math.cos(c*.628)),int(Y+k*math.sin(c*.628))
                    if not(0<=u<occ.size[0] and 0<=v<occ.size[1]) or occ.getpixel((u,v)):f=1;break
                hit.append(f)
            m0=max([k for k,f in enumerate(hit) if f],default=0)+1;ok=m0<=15 and all(lob.contains(Point(z)) for z in A[m0::3])
            if ok:put(A,B)
    print('curls',len(limbs))
    # cut pattern in the trunk: long flames and an eye, two bars
    c=0
    for i in range(4):
        q=smooth([(.045+i*.066,.07,.005),(.040+i*.052,.30,.026),(.034+i*.046,.50,.013),(.045+i*.053,.74,.028),(.050+i*.062,.96,.004)],10);r.taper([(a,b) for a,b,_ in q],[max(.004,k) for *_,k in q],c)
    for z,k in((1.16,.05),(1.34,.034)):r.taper([(.0,z-.07),(.03,z),(.0,z+.07)],[.004,k*.5,.004],c);r.taper([(.06,z-.06),(.085,z+.02),(.075,z+.10)],[.004,.018,.004],c)
    r.done()
def root(n,x,y,w,h,seed,mir=0):  # roots that run down a wall
    r=R_(n,x,y,w,h,0);rg=random.Random(seed)
    def go(p,a,L,ww,dep):
        k=26;P=[p];W=[ww];q=p;ph=rg.uniform(0,6);f=rg.uniform(7,12);am=rg.uniform(.25,.5)
        for i in range(1,k+1):
            t=i/k;aa=a*(1-t*.75)+am*math.sin(ph+f*t*L);q=(q[0]+math.sin(aa)*L/k,q[1]-math.cos(aa)*L/k);P.append(q);W.append(max(.010,ww*(1-t)**.8))
        r.taper(P,W)
        if dep:
            for t in(.28,.5,.68):i=int(t*k);s=rg.choice((-1,1));go(P[i],s*rg.uniform(.5,1.0),L*rg.uniform(.35,.55),W[i]*.68,dep-1)
    c=w*.52
    r.poly([(0,h),(w,h),(w,h-.05),(w*.80,h-.09),(c+.16,h-.16),(c+.07,h-.34),(c-.05,h-.34),(c-.15,h-.17),(w*.18,h-.08),(0,h-.05)])
    for s,t in((-1,.32),(1,.36)):r.taper([(c+s*.05,h-.34),(c+s*.20,h-.20),(c+s*t,h-.06)],[.05,.045,.05])
    for s in(-1,1):  # openings between the arms
        r.poly([(c+s*.10,h-.05),(c+s*.28,h-.045),(c+s*.17,h-.13)],0)
    go((c,h-.30),0.04,h*.72,.105,2);go((c+.02,h-.36),.55,h*.42,.06,1);go((c-.02,h-.40),-.55,h*.40,.06,1);go((w*.16,h-.06),-.1,h*.20,.04,0);go((w*.86,h-.06),.1,h*.18,.04,0)
    r.done()
def fin(x,y):  # the root that grips a corner: wavy plate with long wavy slots
    w,h=.50,1.60;r=R_('fin',x,y,w,h,0);P=[];Z=[i/40 for i in range(41)]
    o=lambda t:(.20+.20*math.exp(-((t-.10)/.10)**2)+.10*math.sin(t*17+.6)*(.35+.65*(1-t))+.06*(1-t))*(1-t**6*.75);q=[(o(t),h*(1-t)-.005) for t in Z];r.poly([(0,h)]+q+[(0,0)])
    for i in range(3):
        f=.25+i*.26;r.taper([(o(t)*f+.012*math.sin(t*25+i),h*(1-t)) for t in Z[3:-6]],[.004+.030*max(0,math.sin(math.pi*((t*3.1+i*.33)%1)))*(1-t*.5) for t in Z[3:-6]],0)
    r.done()
def trunk(x,y):
    w,h=.46,1.10;r=R_('trunk',x,y,w,h);c=w/2
    for s in(1,-1):
        for i in range(4):r.taper([(c+s*(.02+i*.042)*(1+.5*math.cos(t*6.28)),.06+t*1.0) for t in [j/24 for j in range(25)]],[.004+.018*abs(math.sin(t*math.pi*2+i*.5)) for t in [j/24 for j in range(25)]])
    for i in range(10):a=i*math.pi/5;r.taper([(c,.52),(c+.055*math.cos(a),.52+.085*math.sin(a))],[.004,.015])
    r.done()
def altar(x,y):
    w,h=.80,1.20;r=R_('altar',x,y,w,h);c=w/2;mid=.62;hw=lambda z:.36-.17*(1-abs(z-mid)/.6)
    for i in range(10):r.poly([(c-.32+i*.07,1.135),(c-.285+i*.07,1.135),(c-.285+i*.07,1.165),(c-.32+i*.07,1.165)])
    for s in(1,-1):
        for i in range(4):o=i*.033;r.line([(c+s*(.016+o),1.09-o*.2),(c+s*(.016+o),.99+o*.4),(c+s*(.05+o*1.3),.96+o*.5),(c+s*(.05+o*1.3),.93+o*.7)],.011);r.line([(c+s*(.016+o*.75),.40+o*.2),(c+s*(.016+o*.75),.28),(c+s*(.07+o*1.6),.20-o*.25),(c+s*(.07+o*1.9),.10-o*.2)],.0125)
        for i in range(4):r.poly([(c+s*(.008+i*.03),.88),(c+s*(.026+i*.03),.88),(c+s*(.026+i*.03),.855),(c+s*(.008+i*.03),.855)]);r.poly([(c+s*(.008+i*.03),.46),(c+s*(.026+i*.03),.46),(c+s*(.026+i*.03),.435),(c+s*(.008+i*.03),.435)])
    r.poly([(c-.085,.83),(c+.085,.83),(c+.032,.66),(c+.032,.62),(c+.085,.48),(c-.085,.48),(c-.032,.62),(c-.032,.66)]);r.done()
def seed(x,y):
    w=1.26;r=R_('seed',x,y,w,w,0);c=w/2;q=[(c,c)]+[(c+.20*math.cos(math.pi*i/3+.52),c+.20*math.sin(math.pi*i/3+.52)) for i in range(6)]
    def ring(p,R,t):
        n=90;r.line([(p[0]+R*math.cos(2*math.pi*i/n),p[1]+R*math.sin(2*math.pi*i/n)) for i in range(n+1)],t)
    for p in q:
        for R,t in((.20,.018),(.255,.013),(.31,.013),(.365,.018)):ring(p,R,t)
    r.done()
if __name__=='__main__':
    import json,sys
    face('face',4,4);face('faced',612,4,1);tree('tree' and 1220,4)
    lintel(4,1480);jamb(520,1480);side(604,1480) if 0 else None
    root('roota',4,1690,.0+1.05,.88,3) if 0 else None
    fin(1800,4);trunk(1800,660);altar(1728 if 0 else 1724,1446)
    side(1796,1110) if 0 else None
    root('root',612,1480,1.26,1.40,7);side(1140,1484)
    json.dump(REG,open('out/fpcut.json','w'))
    im=np.zeros((A,A,3),np.uint8);im[...,:2]=(OUT*255+.5).astype(np.uint8);Image.fromarray(im).save('hqtex/fpcut.webp',quality=90,method=6);Image.fromarray(im[...,1]).save('/tmp/g.png');print(REG)
