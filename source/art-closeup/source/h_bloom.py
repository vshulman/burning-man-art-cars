# Pulse & Bloom, after the photographs/closeups: wound stems on lumpy cushions, a hand-shaped sensor on each, petals of cut film stretched on wire
from herolib import *
rr=random.uniform;random.seed(11);b=H();FT=.3048
PO=[(0,0)];r2=random.Random(5)
while len(PO)<20:
    a,q=r2.uniform(0,2*pi),8.2*math.sqrt(r2.random());p=(math.cos(a)*q,math.sin(a)*q*.8)
    if min(math.dist(p,o) for o in PO)>2.35:PO.append(p)
HT=[18,17,15,14.5,13.5,13,12.5,12,12,11.5,11,11,10.5,10,10,9.5,9,9,8.5,8]
DAY=[(.60,.535,.47),(.55,.50,.455),(.65,.565,.46)]
from mathutils import noise as mn_
def wn(x,y,z,s):return mn_.noise(V((x*s,y*s,z*s)))
def curve(P,n):
    o=[]
    for i in range(len(P)-1):
        P0,P1,P2,P3=[P[max(0,min(len(P)-1,k))] for k in(i-1,i,i+1,i+2)]
        for q in range(n):t=q/n;o.append(.5*((2*P1)+(P2-P0)*t+(2*P0-5*P1+4*P2-P3)*t*t+(3*P1-P0-3*P2+P3)*t**3))
    return o+[P[-1]]
def hand(o,x,y,s):  # open hand, fingers down, with an eye in the palm
    z=x.cross(y);P=[(-.052,.085),(.052,.085),(.062,.03),(.098,.005),(.108,-.03),(.092,-.045),(.070,-.025),(.062,-.05),(.058,-.105),(.045,-.118),(.032,-.105),(.029,-.060),(.021,-.060),(.018,-.128),(0,-.146),(-.018,-.128),(-.021,-.060),(-.029,-.060),(-.032,-.105),(-.045,-.118),(-.058,-.105),(-.062,-.05),(-.070,-.025),(-.092,-.045),(-.108,-.03),(-.098,.005),(-.062,.03)]
    f=lambda d:(lambda u,v:o+x*(u*s)+y*(v*s)+z*d);b.tint=(.98,.96,.92);hole=[(math.cos(a)*.020,math.sin(a)*.013) for a in lin(0,2*pi,12)[:-1]];b.panel('ply',f(.014),P[::-1],[hole],step=.05,flip=False)
    n=len(P);A,B_=[f(.014)(*p) for p in P],[f(0)(*p) for p in P];b.tint=(.55,.42,.28);b.raw=True
    for i in range(n):j=(i+1)%n;b.add('flat',[A[i],A[j],B_[j],B_[i]],[(3,2,1,0)],None,False)
    b.add('flat',[f(.006)(*p) for p in hole],[tuple(range(len(hole)))],None,False);b.raw=False
    b.tint=(.45,.43,.40);b.dome('flat',f(.007)(0,0),z,.007,.005,8)
for k,((x,y),h) in enumerate(zip(PO,HT)):
    h*=FT;id_=k/255;s=.66+.36*(h/5.5);lean=rr(.15,.55)*h/4;a=rr(0,2*pi);wob=rr(-.14,.14);top=V((x+math.cos(a)*lean,y+math.sin(a)*lean,h-.60*s));mid=V((x+math.cos(a+2.6)*lean*.38,y+math.sin(a+2.6)*lean*.38,h*.42))
    st=curve([V(p) for p in((x,y,.18),(x+wob*.25,y,.75),tuple(mid),tuple(top.lerp(mid,.35)+V((wob,wob,.05))),tuple(top))],(10,5,2)[LOD]);L=len(st)-1
    r0=.050+.016*(h/5.5);RS=[r0*(1-.26*i/L)*(1+(.035*math.sin(i*5.1+k) if LOD==0 else 0)) for i in range(L+1)]
    # stem: a bent steel pipe wound with a strap
    n=(14,7,4)[LOD];P=[];U=[];N_=[];up=None;l=0
    for i,p in enumerate(st):
        t=(st[min(i+1,L)]-st[max(i-1,0)]).normalized();up=(up-t*up.dot(t)).normalized() if up is not None else t.orthogonal().normalized();sd=t.cross(up);l+=(p-st[i-1]).length if i else 0
        for j in range(n+1):q=2*pi*j/n;d=up*math.cos(q)+sd*math.sin(q);P.append(p+d*RS[i]);N_.append(d);U.append((j/n*.42,l))
    g=rr(.62,.82);b.tint=(g,g*rr(.95,1.0),g*rr(.86,1));b.raw=LOD==2;b.add('wrap',P,[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(L) for j in range(n)],U,True,N_);b.raw=False
    # cushion: a stuffed canvas roll, pinched by cords, under a painted cloth
    R=.80+.17*s;ph=rr(0,6);nb=int(rr(9,13));Rm=lambda t:R*(1+.05*math.sin(3*t+k)+.04*math.sin(2*t+ph))
    def pin(t):u=(t/(2*pi)*nb+.18*math.sin(t*2+ph))%1;return min(u,1-u)
    def roll(t,v):
        w=1-.30*math.exp(-(pin(t)/.10)**2)+.05*wn(math.cos(t)*3,math.sin(t)*3,k,1.7);r_=.150*w;c=Rm(t);return V((x+math.cos(t)*(c+math.cos(v)*r_*1.12),y+math.sin(t)*(c+math.cos(v)*r_*1.12),.140+math.sin(v)*r_*.94))
    b.tint=tuple(q*rr(.85,1.05) for q in(.44,.36,.265));m=(72,26,10)[LOD];b.surf('cloth',roll,lin(0,2*pi,m),lin(0,2*pi,(12,6,4)[LOD]),c=None,flip=False)
    edge=lambda t:.10*math.sin(t*4+ph)+.07*math.sin(t*7+k)+.05*math.sin(t*13)
    def quilt(t,q):  # q: 0 at the stem, 1 at the hem that hangs over the roll
        c=Rm(t);e=1.22+.5*edge(t)*.45;ro=q*c*e;xx,yy=math.cos(t)*ro,math.sin(t)*ro;d=ro/c;z=.35-.05*d*d if d<.86 else .313-1.0*(d-.86)**1.6
        lump=.115*wn(xx,yy,k*3.1,1.9)+.060*wn(xx,yy,k*3.1,4.6)+.018*wn(xx,yy,k*3.1,11);dimple=-.05*math.exp(-(d/.16)**2);pi_=-.030*math.exp(-(pin(t)/.10)**2)*sm(.6,1,d)
        return V((x+xx,y+yy,max(.05,z+lump*(1-.4*sm(.8,1.1,d))+dimple+pi_)))
    b.tint=tuple(q*rr(.80,1.12) for q in(.66,.62,.60));oo=rr(0,3);b.surf('sari',quilt,lin(0,2*pi,(80,28,12)[LOD]),lin(.03,1,(16,6,3)[LOD]),uv=lambda t,q:(math.cos(t)*q*R+oo,math.sin(t)*q*R+oo*.7),c=(x,y,-2))
    if LOD==0:
        b.tint=(.40,.34,.26)
        for i in range(nb):  # the cords
            t=next((t for t in lin(2*pi*(i-.6)/nb,2*pi*(i+.6)/nb,60) if pin(t)<.012),None)
            if t is not None:b.tube('flat',[roll(t,v)+(roll(t,v)-V((x+math.cos(t)*Rm(t),y+math.sin(t)*Rm(t),.14))).normalized()*.003 for v in lin(-1.2,2.0,12)],.0045,5)
        if k%3==0:
            for j in(-1,0,1):b.tint=(1,.92,.84);b.rbox('ply',(x,y+j*R*.55,.035),(R*1.9,.10,.07),bev=.004)
    # glowing cord that wanders round some of the cushions
    if k in(0,2,5,8,11,14) and LOD<2:
        a0=rr(0,6);w=[V((x+math.cos(t)*Rm(t)*(1.24+.05*math.sin(t*9)+.05*math.sin(t*23+k)),y+math.sin(t)*Rm(t)*(1.24+.05*math.sin(t*9)+.05*math.sin(t*23+k)),.035+.10*max(0,math.sin(t*5+k))**3)) for t in lin(a0,a0+rr(3.6,5.4),(90,30)[LOD])];b.tint=(.80,.92,.90);b.raw=True;b.tube('elw',w,(.0055,.012)[LOD],(5,3)[LOD]);b.raw=False
    # the hand to lay your own on, tied to the stem
    if LOD<2:
        i=min(range(L+1),key=lambda i:abs(st[i].z-1.02));p=st[i];t=(st[i+1]-st[i-1]).normalized();o=V((-x,-y,0))+V((rr(-3,3),rr(-3,3),0));o=V((-o.x,-o.y,0)) if k%2 else o;o=(o-t*o.dot(t)).normalized();x_=t.cross(o)
        if LOD==0:hand(p+o*(r0+.012),x_,t,1.05)
        else:b.tint=(.98,.96,.92);b.bar('ply',p+o*(r0+.02)-t*.14,p+o*(r0+.02)+t*.08,.015,.13,up=tuple(x_))
        if LOD==0:
            b.tint=(.5,.42,.30)
            for q in(.045,-.035,.065):b.tube('rope',[p+t*q+(o*math.cos(v)+x_*math.sin(v))*(r0+.010)+t*.01*math.sin(v*3) for v in lin(0,2*pi,18)[:-1]],.007,6,closed=True)
            b.tint=(1,1,1);b.dome('lred' if k%4==0 else 'lamb',p+o*(r0+.03)+t*.062,o,.006,.005,6)
    # steel disc with flat arms
    d=(st[-1]-st[-3]).normalized();U_=d.cross(V((0,0,1)));U_=(U_ if U_.length>.05 else V((1,0,0))).normalized();W_=d.cross(U_).normalized();RD=.135*s
    b.tint=(.80,1,.92);b.raw=True;b.dome('elw',top+d*.012,d,.050*s,.035*s,8) if LOD<2 else None;b.raw=False;b.tint=(.17,.125,.085);b.lathe('flat',top,d,[(-.03,r0*.7),(-.012,r0*1.2),(-.012,RD),(0,RD),(0,0)],22)
    RINGS=[(3,1.02,.27,.36,rr(0,1),.02),(5,1.14,.74,.37,rr(0,1),.12),(4,1.0,1.26,.25,rr(0,1),.20)]
    for q,(np_,LL,op,wd,ph0,out) in enumerate(RINGS):
        for i in range(np_):
            t=2*pi*(i+ph0)/np_+rr(-.08,.08);e=U_*math.cos(t)+W_*math.sin(t);sd=d.cross(e);L_=LL*s*rr(.92,1.08);op_=op+rr(-.10,.10);wd_=wd*s*rr(.9,1.1);root=top+d*.012+e*(RD*.8+out*s)
            if LOD<2:
                b.tint=(.17,.125,.085);b.rbar('flat',top+e*RD*.35+d*.008,root+e*.03*s-d*.004,.045*s,.007,up=tuple(d),bev=.001)
            def sheet(g,w):  # w along the petal, g across
                z0=V((0,0,0));m_=6
                for j in range(m_):
                    z=w*(j+.5)/m_;an=op_*(1.45-.80*z) if q<2 else op_*(1.0+.10*z);z0+=(e*math.sin(an)+d*math.cos(an))*(L_*w/m_)
                an=op_*(1.45-.80*w) if q<2 else op_*(1.0+.10*w);nn=e*math.cos(an)-d*math.sin(an);w_=min(1,max(0,w));hw=wd_*hwf(w_)
                cr=(.012*math.sin(g*6+i*2+w*5)+.010*math.sin(w*17+g*3+k)+.012*wn(g*1.3+i,w*2+k,q,3)*2)*s*(1-abs(g)**3) if LOD==0 else 0
                return root+z0+sd*g*hw-nn*(abs(g)**1.8*hw*.55)+nn*cr,sd,nn
            hwf=lambda w:max(.05,math.sin(pi*min(1,max(0,.045+.925*w))**.88)**.86)*(1-.30*sm(.80,1,w))
            NU,NV=((7,15),(3,6),(1,3))[LOD];ve=[];uv=[]
            for iv in range(NV+1):
                w=iv/NV
                for iu in range(NU+1):g=iu/NU*2-1;ve.append(sheet(g,w)[0]);uv.append((.5+g*hwf(w)*.47,w))
            b.tint=random.choice(DAY);b.pv=(id_,0,rr(0,1),1);b.raw=True;b.add('glow',ve,[(iv*(NU+1)+iu,iv*(NU+1)+iu+1,(iv+1)*(NU+1)+iu+1,(iv+1)*(NU+1)+iu) for iv in range(NV) for iu in range(NU)],uv)
            if LOD==0:  # little gathered knot at the tip, wire frame, bolts
                tp,sx,nn=sheet(0,1.0);ax=(tp-sheet(0,.94)[0]).normalized()
                for a_ in(-1.0,-.1,.9):
                    v=(ax*math.cos(a_)+sx*math.sin(a_)).normalized();w2=(sx*math.cos(a_)-ax*math.sin(a_)+nn*.5).normalized();z_=.045*s;b.add('glow',[tp,tp+v*z_*.7+w2*z_*.38,tp+v*z_*1.15,tp+v*z_*.7-w2*z_*.38],[(0,1,2,3)],[(.5,.97)]*4)
                b.tint=(.10,.080,.065);ed=[sheet(-.985,w)[0] for w in lin(0,.985,10)]+[sheet(.985,w)[0] for w in lin(.985,0,10)];b.tube('flat',ed,.0052*s+.001,3)
                for g in(-.95,.95):
                    for w in(.20,.42,.66,.86):c,_,nn=sheet(g,w);b.dome('flat',c,nn,.010*s,.005,5)
            b.raw=False;b.pv=(1,1,1,1)
# the plywood desk that stands between the flowers, with its slanted top
if LOD<2:
    ox,oy=-1.35,1.75;b.X=Matrix.Translation((ox,oy,0))@Matrix.Rotation(.5,4,'Z');PW=(1.02,.93,.86);t=.02
    for sx in(-1,1):b.tint=tuple(q*rr(.9,1) for q in PW);b.panel('ply',lambda u,v,sx=sx:V((sx*.47,u,v)),[(-.27,0),(.27,0),(.27,1.02),(-.27,.78)],step=.3,flip=sx<0,two=t)
    b.tint=PW;b.rbar('ply',(0,-.33,.775),(0,.33,1.045),1.04,.022,up=(0,0,1),bev=.003);b.rbox('ply',(0,.25,.51),(.92,.02,1.0),bev=.002);b.rbox('ply',(0,0,.38),(.92,.5,.02),bev=.002);b.X=None
hdone(b,'pulse-and-bloom')
