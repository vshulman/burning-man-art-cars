# Burden of the Beast (2023): a bison of old boards and driftwood that carries a small blue house; measured from five photos (bb/solve.py)
from nwlib import *
from geo2 import *
import json
from sdfl import *
random.seed(77);R0=random.Random(5)
MEAN.update(wood=(.312,.256,.191),drift=(.312,.256,.191),peel=(0.656,0.642,0.629),iron=(.157,.118,.102),copper=(.092,.099,.105),lampglow=(.79,.79,.79),roomglow=(.79,.79,.79))
for k_ in MEAN:
    if k_ not in M:mm(k_,(1,1,1),.5,0)
b=K();SK=K();NR=[]
BR=(.215,.128,.078);GR=(.235,.190,.145);DK=(.085,.055,.038);RD_=(.215,.088,.048);DRF=(.315,.252,.180);BLUE=(.19,.385,.48);LILA=(.24,.17,.31);TRIM=(.52,.52,.47);SH=(.175,.088,.056)
def wood(k=.25):
    r=rr(0,1);c=BR if r<.55 else GR if r<.78 else RD_ if r<.9 else DK;return vary(c,k)
def slab(m,p,d,n,L,w,t,tap=0,lift=0,bot=True):  # a board lying on a surface: p top middle, d along it, n out of it; lifts off at its lower end
    d=V(d).normalized();n=V(n);n=(n-d*n.dot(d)).normalized();y=n.cross(d);q=p+d*L+n*lift;a=w/2;c=w/2*(1-tap);P=[p-y*a+n*t,p+y*a+n*t,q+y*c+n*t,q-y*c+n*t];ou,ov=rr(0,9),rr(0,9)
    b.add(m,P,[(0,3,2,1)],[(ou,ov),(ou,ov+w),(ou+L,ov+w),(ou+L,ov)],False)
    if FARL:return
    Q=[x-n*(t+lift*.0+.004) for x in P]
    S=[(1,2,0,L),(3,0,0,L)]+([(2,3,1,w)] if bot else [])
    for i,j,e,l in S:b.add(m,[P[i],P[j],Q[j],Q[i]],[(0,1,2,3)],[(ou,ov),(ou+(l if not e else .03),ov+(w if e else 0)),(ou+(l if not e else .03),ov+t+(w if e else 0)),(ou,ov+t)],False)
class Limb:  # a leg as a soft tube: points (x,y,z,rx,ry)
    def __init__(s,P):s.P=cat([tuple(p) for p in P],12);s.n=len(s.P)-1;s.L=[0];[s.L.append(s.L[-1]+(V(a[:3])-V(c[:3])).length) for a,c in zip(s.P,s.P[1:])]
    def at(s,t,h):
        q=max(0,min(.9999,t))*s.n;i=int(q);f=q-i;p=[x+(y-x)*f for x,y in zip(s.P[i],s.P[i+1])];d=(V(s.P[min(s.n,i+2)][:3])-V(s.P[max(0,i-1)][:3])).normalized();ax=V((1,0,0));ax=(ax-d*ax.dot(d)).normalized();ay=d.cross(ax);ay=ay if ay.y>0 else -ay
        return V(p[:3])+ax*math.cos(h)*p[3]+ay*math.sin(h)*p[4],(ax*math.cos(h)/p[3]+ay*math.sin(h)/p[4]).normalized(),d,p
    def core(s,m,tint,sh=.93,n=None,t0=0,t1=1,uv=1):
        n=n or pick(14,8,6);k=pick(14,8,5);b.tint=tint;G=[];U=[]
        for i in range(k+1):
            t=t0+(t1-t0)*i/k;r=[]
            for j in range(n+1):
                p,nn,d,q=s.at(t,2*pi*j/n);c=V(q[:3]);r.append(c+(p-c)*sh)
            G.append(r);U.append([(s.L[-1]*t*uv,j/n*2) for j in range(n+1)])
        b.grid(m,G,U)
FR=Limb([(2.55,-1.27,6.62,.66,.42),(2.50,-1.38,5.7,.80,.52),(2.48,-1.40,4.6,.84,.50),(2.72,-1.33,3.3,.66,.42),(3.06,-1.26,2.3,.45,.33),(3.24,-1.22,1.7,.33,.27),(3.44,-1.20,.9,.24,.23),(3.58,-1.20,.3,.26,.26)])
FL=Limb([(2.55,1.14,6.62,.66,.36),(2.50,1.14,5.7,.80,.46),(2.50,1.20,4.6,.80,.48),(2.66,1.30,3.3,.60,.41),(2.86,1.42,2.3,.42,.33),(2.95,1.48,1.7,.31,.27),(3.03,1.55,.9,.24,.23),(3.08,1.60,.3,.27,.26)])
HR=Limb([(-3.0,-.92,6.12,.26,.34),(-3.06,-.97,5.35,.42,.42),(-2.95,-.97,4.40,.98,.44),(-3.25,-.94,3.5,.74,.40),(-3.85,-.91,2.5,.42,.32),(-4.18,-.89,1.95,.28,.25),(-4.10,-.88,1.2,.25,.23),(-3.80,-.87,.45,.27,.25)])
HL=Limb([(-3.0,.92,6.12,.26,.34),(-2.95,.97,5.35,.44,.42),(-2.60,.97,4.40,.90,.44),(-2.90,.96,3.5,.60,.40),(-3.28,.95,2.75,.34,.32),(-3.25,.95,2.3,.27,.26),(-3.0,.95,1.2,.25,.23),(-2.68,.95,.45,.27,.25)])
def fur(L,t0,t1,rows,w0,w1,ln,sd):  # overlapping slats like hair, the upper ones over the lower ones
    global FR
    for i in range(rows):
        t=t1+(t0-t1)*(i+.5)/rows;p,n,d,q=L.at(t,0);C=pi*(3*(q[3]+q[4])-math.sqrt((3*q[3]+q[4])*(q[3]+3*q[4])));k=max(5,int(C/((w0+w1)/2*.92)));o=rr(0,6)
        for j in range(k):
            h=2*pi*(j+rr(-.2,.2))/k+o;p,n,d,q=L.at(t+rr(-.5,.5)/rows*1.3,h)
            tw=(d+n.cross(d)*rr(-.10,.10)).normalized();b.tint=vary((.235,.142,.086) if rr(0,1)<.72 else (.22,.17,.125) if rr(0,1)<.6 else (.13,.075,.045),.28);slab('wood',p-n*.01,tw,n,ln*rr(.75,1.35),rr(w0,w1),pick(.018,.02,.02),rr(0,.45),rr(.004,.030),HQ)
def boards(L,t0,t1,n,w,sd,m='wood',h0=0,h1=2*pi,seg=5,push=.0,tint=None,t=.03):  # long boards along a leg
    for j in range(n):
        h=h0+(h1-h0)*(j+.5)/n+rr(-.05,.05);a,c=t0+rr(-.02,.03),t1+rr(-.05,.03);P=[];N=[]
        for i in range(seg+1):p,nn,d,q=L.at(a+(c-a)*i/seg,h);P.append(p+nn*(push+rr(0,.02)));N.append(nn)
        b.tint=tint(.2) if tint else wood();b.board('wood',P,N,rr(w*.8,w*1.2),t)
def laths(L,t0,t1,h0,h1,n,sl,w=.05):  # a panel of thin strips nailed across
    w=(t1-t0)*L.L[-1]/n*1.02
    for i in range(n):
        t=t0+(t1-t0)*(i+.5)/n;P=[];N=[];k=pick(4,3,2)
        for j in range(k+1):f=j/k;p,nn,d,q=L.at(t+sl*(f-.5),h0+(h1-h0)*f);P.append(p+nn*.02);N.append(nn)
        b.tint=vary(BR if rr(0,1)<.5 else GR,.3);b.board('wood',P,N,w*rr(.86,1.04),.018)
DARK=(.030,.019,.013)
for L,t0 in((FR,.0),(FL,.0)):
    L.core('wood',DARK if not FARL else(.15,.095,.06),.95 if not FARL else 1.02,t1=.80 if not FARL else 1)
    if not FARL:fur(L,.055,.70,pick(26,10,10),pick(.030,.068,.068),pick(.058,.118,.118),pick(.40,.60,.60),1);boards(L,.66,.97,pick(13,9,9),.11,2,push=.0)
for L in(HR,HL):
    L.core('wood',DARK if not FARL else(.14,.09,.06),.95 if not FARL else 1.02)
    if FARL:continue
    out=-pi/2 if L is HR else pi/2
    for s_,S in((1,out),(-1,-out)):   # outer and inner side
        sg=1 if S<0 else -1          # front edge is h=0
        for t0,t1,sl,n in((.02,.20,.0,10),(.21,.36,.07,15),(.37,.49,-.06,13),(.50,.62,-.03,12)):laths(L,t0,t1,S-1.0,S+1.0,pick(n,n//2,n//2),sl*sg,pick(.055,.10,.10))
        boards(L,.15,.62,2,.15,3,h0=S-1.15,h1=S-.75,push=.035,seg=6);boards(L,.12,.60,2,.15,3,h0=S+.75,h1=S+1.15,push=.035,seg=6)
        b.tint=wood();p=[L.at(t_,S+a_) for t_,a_ in((.17,-.9),(.25,0),(.34,.9))];b.board('wood',[q[0]+q[1]*.04 for q in p],[q[1] for q in p],.13,.03)
        p=[L.at(t_,S+a_) for t_,a_ in((.48,-.9),(.47,0),(.47,.9))];b.tint=wood();b.board('wood',[q[0]+q[1]*.04 for q in p],[q[1] for q in p],.11,.03)
    boards(L,.0,.62,4,.17,3,h0=pi-.7,h1=pi+.7,push=.03,seg=7);boards(L,.22,.62,3,.13,3,h0=-.5,h1=.5,push=.03,seg=7)   # back and front edge
    boards(L,.60,.97,11,.13,4,push=.01,seg=5)
def hoof(L,yaw,wd=.40):  # a fan of boards: down the shin, out over the toes, a wall of short slats in front
    p=V(L.P[-1][:3]);f=V((math.cos(yaw),math.sin(yaw),0));y=V((-f.y,f.x,0));o=V((p.x,p.y,0))+f*.02
    if FARL:b.tint=(.22,.165,.115);b.bx('wood',o+f*.18+V((0,0,.25)),(.62,.66,.5),Matrix.Rotation(yaw,3,'Z'));return
    for i in range(pick(24,12,12)):
        a=-2.5+5.0*i/(pick(24,12,12)-1)+rr(-.03,.03);n=(f*math.cos(a)+y*math.sin(a));q=o+f*(.20 if abs(a)<1.5 else .10)+n*(.36+.10*max(0,math.cos(a)));H=.52-.03*abs(a)+rr(-.07,.07);b.tint=vary((.27,.215,.155),.25);up=(V((0,0,1))-n*.30).normalized();b.board('wood',[q+V((0,0,-.02)),q+up*H],n,pick(.072,.13,.13),.03)
    for i in range(pick(12,7,7)):
        a=-1.1+2.2*i/(pick(12,7,7)-1)+rr(-.05,.05);n=(f*math.cos(a)+y*math.sin(a));s=o-f*.02;P=[s+n*.20+V((0,0,rr(.95,1.15))),s+n*.27+V((0,0,.70)),s+f*.10+n*.34+V((0,0,rr(.44,.54)))];b.tint=vary((.25,.19,.135),.28);b.board('wood',P,[n,(n+V((0,0,.5))).normalized(),(n+V((0,0,1))).normalized()],rr(.05,.085)*pick(1,1.6,1.6),.022)
    b.tint=DARK;b.bx('wood',o+f*.10+V((0,0,.20)),(.40,.40,.40),Matrix.Rotation(yaw,3,'Z'))
for L,y_ in((FR,-.15),(FL,.12),(HR,-.05),(HL,.05)):hoof(L,y_)
# ---- the house
WX,WY,ZF,ZE=1.54,1.47,4.71,6.12
RIDGE=[(-2.36,7.47),(-1.5,7.52),(-.25,7.87),(1.15,8.38),(2.1,8.73),(2.97,9.08)];RC=cat(RIDGE,10)
def ridge(s):q=max(0,min(.99999,s))*(len(RC)-1);i=int(q);f=q-i;return V((RC[i][0]+(RC[i+1][0]-RC[i][0])*f,0,RC[i][1]+(RC[i+1][1]-RC[i][1])*f))
def main(s,t,sd,h=0):  # big roof: from the ridge to the eave, hollow like a tent
    a=ridge(s);e=V((-1.80+3.46*s,sd*1.60,6.06));p=a.lerp(e,t);p.z-=.16*math.sin(pi*t)*(1-.3*t);return p
def dorm(s,t,e_,sd):  # roof of the cross gable: s from the middle to its tip on side sd, t from ridge to eave on end e_
    a=V((-.02,sd*2.18*s,7.67+.05*s*s));e=V((-.02+e_*1.72,sd*(1.98*s+.0),6.02));p=a.lerp(e,t);p.z-=.13*math.sin(pi*t);return p
def height_main(x,y):  # height of the big roof over a spot, None outside
    sd=1 if y>=0 else -1;t=abs(y)/1.60
    if t>1:return -9
    lo,hi=0,1
    for _ in range(18):
        m=(lo+hi)/2
        if main(m,t,sd).x<x:lo=m
        else:hi=m
    return main(lo,t,sd).z if 0.001<lo<.999 else -9
def height_dorm(x,y):
    t=abs(x+.02)/1.72;return -9 if t>1 or abs(y)>2.18-(.2*t) else dorm(abs(y)/(2.18-.2*t),t,1 if x>-.02 else -1,1 if y>0 else -1).z
def shingles(f,other,len_s,len_t,flip):
    rows=max(2,int(len_t/pick(.155,.30,.30)));d=1e-3
    for i in range(rows+1):
        t=(i+.35)/rows*.985;k=int(len_s/pick(.135,.27,.27)*(1-.35*t if f is main_f[0] else 1));o=rr(0,1)
        for j in range(k+1):
            s=(j+o*.9+rr(-.08,.08))/(k+.9);s1=min(.997,max(.003,s));tt=min(1,t+rr(-.012,.012));p=f(s1,tt)
            if other(p.x,p.y)>p.z-.02:continue
            dt=(f(s1,min(1,tt+d))-f(s1,tt-d)).normalized();ds=(f(min(1,s1+d),tt)-f(max(0,s1-d),tt)).normalized();n=ds.cross(dt);n=n if n.z>0 else -n;L=len_t/rows*1.45;b.tint=vary(SH if rr(0,1)<.68 else (.20,.125,.085) if rr(0,1)<.6 else (.115,.075,.06),.24);tw=(dt+ds*rr(-.03,.03)).normalized();slab('wood',p-dt*L*.62+n*.022,tw,n,L,len_s/k*rr(.78,.98)*(1-.33*t if f is main_f[0] else 1),.016,0,.030,True)
def sheetroof(f,other,nu,nv,tint,up,off):
    b.tint=tint
    for i in range(nu):
        for j in range(nv):
            P=[f(i/nu,j/nv),f((i+1)/nu,j/nv),f((i+1)/nu,(j+1)/nv),f(i/nu,(j+1)/nv)];c=sum(P,V((0,0,0)))/4
            if other(c.x,c.y)>c.z+.10:continue
            n=(P[1]-P[0]).cross(P[3]-P[0]);n.normalize()
            if (n.z>0)!=up:P=P[::-1];n=-n
            b.add('wood',[p+V((0,0,off)) for p in P],[(0,1,2,3)],[(i*.5,j*.3),(i*.5+.5,j*.3),(i*.5+.5,j*.3+.3),(i*.5,j*.3+.3)],False)
main_f=[None]
for sd in(-1,1):
    fm=lambda s,t,sd=sd:main(s,t,sd);main_f[0]=fm;sheetroof(fm,height_dorm,pick(16,10,7),pick(6,4,3),DARK if not FARL else vary((.16,.085,.055),.01),True,-.004);sheetroof(fm,height_dorm,pick(16,10,4),pick(6,4,2),(.10,.058,.036),False,-.03)
    if not FARL:shingles(fm,height_dorm,5.6,2.55,0)
    for e_ in(-1,1):
        fd=lambda s,t,sd=sd,e_=e_:dorm(s,t,e_,sd);sheetroof(fd,height_main,pick(8,5,3),pick(6,4,3),DARK if not FARL else vary((.16,.085,.055),.01),True,-.004);sheetroof(fd,height_main,pick(8,5,2),pick(6,4,2),(.10,.058,.036),False,-.03)
        if not FARL:shingles(fd,height_main,2.18,2.45,0)
        # verge board under the gable edge
        P=[dorm(.985,t/8,e_,sd)+V((0,0,-.07)) for t in range(0,9,pick(1,2,4))];b.tint=vary((.13,.07,.045),.1);b.board('wood',P,V((0,sd,0)),.13,.035)
    b.tint=vary((.20,.095,.055),.05);b.beam('wood',(-.02,0,7.74),(-.02,sd*2.24,7.77),.20,.035,(0,0,1));
    if not FARL:b.tint=LILA;b.beam('peel',(-.02,sd*2.0,7.60),(-.02,sd*1.75,7.20),.06,.05,(1,0,0))
for s0,s1 in((.004,.996),):   # eaves and the front and back edge of the big roof
    for sd in(-1,1):
        for s in(s0,s1):P=[main(s,t/6,sd)+V((0,0,-.05)) for t in range(0,7,pick(1,2,3))];b.tint=(.12,.066,.043);b.board('wood',P,V((1 if s>.5 else -1,0,0)),.12,.035)
# ridge board that grows out of the roof and curls up
CU=cat([(-2.52,7.47,.05),(-2.36,7.48,.07),(-1.5,7.56,.08),(-.25,7.92,.09),(1.15,8.44,.095),(2.1,8.80,.10),(2.97,9.16,.115),(3.6,9.53,.125),(4.25,9.97,.14),(4.62,10.13,.155),(4.98,10.10,.165),(5.24,9.88,.155),(5.24,9.60,.125),(5.0,9.41,.10),(4.66,9.36,.08),(4.34,9.43,.06),(4.17,9.58,.05),(4.30,9.74,.035),(4.52,9.80,.022),(4.72,9.80,.006)],pick(6,3,1));O_=[];I_=[]
for i,(x,z,w) in enumerate(CU):
    a,c=CU[max(0,i-1)],CU[min(len(CU)-1,i+1)];d=V((c[0]-a[0],0,c[1]-a[1])).normalized();n=V((-d.z,0,d.x));O_.append(V((x,0,z))+n*w);I_.append(V((x,0,z))-n*w)
T=V((0,.055,0));l=[i*.13/pick(1,.5,.17) for i in range(len(CU))];b.tint=(.165,.062,.034)
b.grid('wood',[[p-T,q-T] for p,q in zip(O_,I_)],[[(u,.0),(u,.25)] for u in l],flip=True,smooth=False);b.grid('wood',[[p+T,q+T] for p,q in zip(O_,I_)],[[(u,.4),(u,.65)] for u in l],smooth=False);b.grid('wood',[[p-T,p+T] for p in O_],[[(u,.7),(u,.81)] for u in l],smooth=True);b.grid('wood',[[p-T,p+T] for p in I_],[[(u,.9),(u,1.01)] for u in l],flip=True,smooth=True)
# walls: clapboards cut to the gable, around door and window
from shapely.geometry import LineString
def wallpoly(w,top,hw):return Polygon([(-w,ZF),(w,ZF),(w+.02,ZE),(.0+(w*.52),(ZE+top)/2-.10),(0,top),(-w*.52,(ZE+top)/2-.10),(-w-.02,ZE)])
def clap(f,P,hole,tint,rows=.125):  # f(a,z,h) gives the place on the wall
    if FARL:
        b.tint=tint;fr=P.difference(hole) if hole else P
        for g in polys(fr):
            for t_ in tri(g):b.add('peel',[f(x,z,0) for x,z in t_],[(0,1,2)],[(x,z) for x,z in t_],False)
        return
    z=ZF;Rg=P.difference(hole.buffer(.02,join_style=2)) if hole else P
    while z<P.bounds[3]-.03:
        h=rows*pick(1,1,1)*rr(.9,1.12);lo=Rg.intersection(LineString([(-4,z+.01),(4,z+.01)]));hi=Rg.intersection(LineString([(-4,z+h-.01),(4,z+h-.01)]))
        A=[g for g in getattr(lo,'geoms',[lo]) if g.length>.02];B_=[g for g in getattr(hi,'geoms',[hi]) if g.length>.0];c0=vary(tint,.10)
        for g in A:
            x0,x1=g.coords[0][0],g.coords[-1][0];m=[q for q in B_ if min(q.coords[-1][0],x1)-max(q.coords[0][0],x0)>.3*min(x1-x0,q.length)]
            y0,y1=(max(x0,m[0].coords[0][0]),min(x1,m[0].coords[-1][0])) if m else(x0*.9+x1*.1,x0*.1+x1*.9)
            if y1<y0:continue
            cu=[0]+([rr(.3,.7)] if x1-x0>1.8 and rr(0,1)<.4 else [])+[1];ou,ov=rr(0,9),rr(0,9)
            for u0,u1 in zip(cu,cu[1:]):
                b.tint=vary(c0,.07);X=lambda a,c_,u:a+(c_-a)*u;gp=.004;F_=[f(X(x0,x1,u0)+gp,z,.044),f(X(x0,x1,u1)-gp,z,.044),f(X(y0,y1,u1)-gp,z+h,.012),f(X(y0,y1,u0)+gp,z+h,.012)];ou+=3.3;W=(x1-x0)*(u1-u0)
                g_=min(.16/max(W,.01),.3);us=[0,g_,1-g_,1];V1=[F_[0].lerp(F_[1],u) for u in us]+[F_[3].lerp(F_[2],u) for u in us];L0=[f(X(x0,x1,u0)+gp,z,.0),f(X(x0,x1,u1)-gp,z,.0)];V2=[L0[0].lerp(L0[1],u) for u in us]+V1[:4]
                k_=pick(.74,None,None);VM=[p.lerp(q,k_) for p,q in zip(V1[:4],V1[4:])] if k_ else [];R_=[V1[:4]]+([VM] if k_ else [])+[V1[4:]];hs=[0]+([k_*h] if k_ else [])+[h];b.add('peel',[p for r in R_ for p in r],[(j*4+i,j*4+i+1,j*4+i+5,j*4+i+4) for j in range(len(R_)-1) for i in range(3)],[(ou+u*W,ov+q) for q in hs for u in us],False);b.tint=tuple(q*.3 for q in b.tint);b.add('peel',V2,[(i,i+1,i+5,i+4) for i in range(3)],[(ou+u*W,ov) for u in us]+[(ou+u*W,ov+.03) for u in us],False)
        z+=h
fR=lambda x,z,h:V((x,-WY-h,z));fL=lambda x,z,h:V((-x,WY+h,z));fB=lambda x,z,h:V((-WX-h,-x,z));fF=lambda x,z,h:V((WX-.02+h,x,z))
box_=lambda a,c,d,e:Polygon([(a,c),(d,c),(d,e),(a,e)])
DX,DZ=(-.36,.30),(ZF+.03,6.82);WN,WZ=(-.46,.69),(5.45,6.84)   # window in the wall's own direction (mirrored)
WX_=(-.46,.69);clap(fR,wallpoly(WX,7.52,0),box_(DX[0],DZ[0],DX[1],DZ[1]),BLUE);clap(fL,wallpoly(WX,7.52,0),box_(WX_[0],WZ[0],WX_[1],WZ[1]),BLUE)
gb=Polygon([(-WY,ZF),(WY,ZF),(WY,ZE),(.62,6.72),(0,7.40),(-.62,6.72),(-WY,ZE)]);gf=Polygon([(-WY,ZF),(WY,ZF),(WY,ZE),(.70,7.05),(0,8.38),(-.70,7.05),(-WY,ZE)]);clap(fB,gb,None,BLUE);clap(fF,gf,None,BLUE)
def frame(f,x0,x1,z0,z1,w,t,c,m='peel',sill=True):
    for p,q,ww in((((x0-w/2),z0-w*(1 if sill else 0)),((x0-w/2),z1+w),w),((x1+w/2,z0-w*(1 if sill else 0)),(x1+w/2,z1+w),w),((x0,z1+w/2),(x1,z1+w/2),w))+((((x0-w*1.1,z0-w/2),(x1+w*1.1,z0-w/2),w),) if sill else()):
        b.tint=vary(c,.05);n=(f(0,0,1)-f(0,0,0));b.beam(m,f(*p,t/2+.01),f(*q,t/2+.01),ww,t,n)
for f in(fR,fL):
    for s in(-1,1):b.tint=vary(TRIM,.05);b.beam('peel',f(s*(WX-.03),ZF,.03),f(s*(WX-.01),ZE,.03),.11,.05,f(0,0,1)-f(0,0,0))
for s in(-1,1):b.tint=vary(TRIM,.05);b.beam('peel',(-WX-.03,s*(WY-.03),ZF),(-WX-.03,s*(WY-.03),ZE),.10,.05,(-1,0,0))
frame(fR,DX[0],DX[1],DZ[0],DZ[1],.085,.05,LILA,sill=False);frame(fL,WX_[0],WX_[1],WZ[0],WZ[1],.10,.05,(.46,.41,.43))
# small half-round window in the back gable
if not FARL:
    P=[fB(.0+.27*math.cos(a),6.55+.27*math.sin(a),.06) for a in [pi*i/pick(14,8,8) for i in range(pick(15,9,9))]];b.tint=(.50,.33,.13);b.board('peel',P,V((-1,0,0)),.09,.05);b.beam('peel',fB(-.32,6.53,.06),fB(.32,6.53,.06),.07,.06,(-1,0,0))
    b.tint=(.020,.022,.025);c_=fB(0,6.55,.045);n=pick(12,6,6);b.add('copper',[c_]+[fB(.24*math.cos(pi*i/n),6.55+.24*math.sin(pi*i/n),.045) for i in range(n+1)],[(0,i+1,i+2) for i in range(n)],[(0,0)]*(n+2),False)
    for a in(pi/4,pi/2,3*pi/4):b.tint=(.50,.33,.13);b.beam('peel',c_,fB(.25*math.cos(a),6.55+.25*math.sin(a),.05),.025,.02,(-1,0,0))
# the room: papered walls, board ceiling, warm light; shutters and the wrought-iron grille
IN=.06;zc=7.25
def sheet(m,P,c,uv=1):b.tint=c;b.add(m,P,[(0,1,2,3)],[(0,0),((P[1]-P[0]).length*uv,0),((P[1]-P[0]).length*uv,(P[3]-P[0]).length*uv),(0,(P[3]-P[0]).length*uv)],False)
w,y=WX-IN,WY-IN;OCH=(.36,.145,.035);CRM=(.44,.36,.25)
sheet('wood',[V((-w,-y,ZF+.04)),V((w,-y,ZF+.04)),V((w,y,ZF+.04)),V((-w,y,ZF+.04))],(.11,.065,.04))
if not FARL:
    sheet('peel',[V((-w,y,ZF)),V((-w,-y,ZF)),V((-w,-y,6.02)),V((-w,y,6.02))],OCH);sheet('peel',[V((w,-y,ZF)),V((w,y,ZF)),V((w,y,6.02)),V((w,-y,6.02))],OCH)
    gi=Polygon([(-w,ZF),(w,ZF),(w,6.02),(.75,6.50),(0,7.35),(-.75,6.50),(-w,6.02)])
    for f,(x0,x1),(z0,z1) in((fR,DX,DZ),(fL,WX_,WZ)):
        b.tint=CRM
        for g in polys(gi.difference(box_(x0,z0,x1,z1))):
            for t_ in tri(g):b.add('peel',[f(x_,z_,-IN) for x_,z_ in t_[::-1]],[(0,1,2)],[(x_,z_) for x_,z_ in t_[::-1]],False)
        for p,q in(((x0,z0),(x0,z1)),((x1,z1),(x1,z0)),((x0,z1),(x1,z1)),((x1,z0),(x0,z0))):sheet('wood',[f(*p,0),f(*p,-IN),f(*q,-IN),f(*q,0)],(.14,.08,.05))
    for e_ in(-1,1):   # ceiling boards
        for i in range(pick(11,5,5)):
            t_=.03+.90*(i+.5)/pick(11,5,5);p=dorm(0,t_,e_,1);b.tint=vary((.23,.045,.035) if i%2 else(.17,.09,.05),.2);b.beam('wood',(p.x,-1.38,p.z-.06),(p.x,1.38,p.z-.06),2.4/pick(11,5,5)*.9,.02,(-e_*.75,0,-1))
    for s in(-1,1):   # shutters, folded in
        x=WX_[0]-.03 if s<0 else WX_[1]+.03;b.tint=(.16,.045,.055);b.bx('peel',fL(x-s*.05*-1,(WZ[0]+WZ[1])/2,-.14),(.05,.34,WZ[1]-WZ[0]),None)
    b.tint=(.030,.024,.022)     # fireplace with its painting on the far wall
    b.bx('iron',(-w+.13,.3,ZF+.50),(.22,.95,.92),None);b.tint=(.16,.10,.045);b.bx('wood',(-w+.05,.3,6.15),(.05,1.15,.78),None);b.tint=(.16,.20,.13);b.bx('wood',(-w+.08,.3,6.15),(.03,.98,.60),None)
    b.tint=(.035,.032,.032)
    for i in range(5):x=WX_[0]+(WX_[1]-WX_[0])*(i+.6)/5.2;b.tube('iron',[fL(x,WZ[0]+.0,-.01),fL(x,WZ[1]-(.0 if i%2 else .18),-.01)]+([fL(x+.05,WZ[1]-.10,-.01),fL(x+.09,WZ[1]-.16,-.01)] if not i%2 and HQ else []),.011,pick(6,4,4))
    for z in(WZ[0]+.18,WZ[0]+.42,WZ[1]-.20):b.tube('iron',[fL(WX_[0],z,-.01),fL(WX_[1],z,-.01)],.011,pick(6,4,4))
    cz=WZ[0]+.80;b.ring('iron',fL(.05,cz,-.01),(0,1,0),.17,.011);P=[fL(.05+.27*math.cos(a),cz+.27*math.sin(a),-.01) for a in [pi*.95-i*.28 for i in range(12)]];b.tube('iron',P,.011,pick(6,4,4));b.ball('iron',fL(.05,cz,-.005),.03)
b.tint=(1,1,1)
sheet('roomglow',[fR(DX[1]-.02,DZ[0]+.02,-.9),fR(DX[0]+.02,DZ[0]+.02,-.9),fR(DX[0]+.02,DZ[1]-.1,-.9),fR(DX[1]-.02,DZ[1]-.1,-.9)],(.5,.2,.06)) if FARL else None
# under the floor: steel frame and joists, the platform in front of the door, the ladder
for s in(-1,1):b.tint=(.060,.062,.07);b.beam('iron',(-2.3,s*1.05,4.58),(2.6,s*1.05,4.58),.20,.09,(0,s,0))
if not FARL:
    for i in range(pick(9,5,5)):x=-1.5+3.0*i/pick(8,4,4);b.tint=wood();b.beam('wood',(x,-1.5,4.64),(x,1.5,4.64),.09,.12,(0,0,1))
b.tint=(.085,.055,.04);b.bx('wood',(0,0,4.69),(3.08,2.94,.04),None)
for i in range(pick(4,2,1)):b.tint=vary(GR,.2);k=pick(4,2,1);b.beam('wood',(-.95+rr(-.1,.1),-1.55-(i+.5)*.5/k,4.69),(1.0+rr(-.1,.15),-1.55-(i+.5)*.5/k,4.69),.48/k,.045,(0,0,1))
LT,LB=[V((-.90,-2.06,5.36)),V((.10,-2.06,5.36))],[V((-1.28,-3.42,-.03)),V((-.05,-3.42,-.03))]
for p,q in zip(LT,LB):b.tint=vary((.25,.165,.10),.1);b.beam('wood',p,q,.065 if not FARL else .1,.13,(1,0,0))
for i in range(pick(11,11,6)):
    t=.14+.80*i/pick(10,10,5);p,q=LT[0].lerp(LB[0],t),LT[1].lerp(LB[1],t);d=(q-p).normalized();b.tint=vary((.27,.18,.11),.15);b.beam('wood',p-d*.14+V((0,-.07,0)),q+d*.14+V((0,-.07,0)),.095,.045,(0,-1,.3))
    if HQ:
        for c in(p,q):b.tint=(.42,.34,.22);b.ring('wood',c+V((0,-.03,0)),(.9,0,.35),.085,.010,8,4);b.ring('wood',c+V((0,-.03,0)),(.9,0,-.35),.085,.010,8,4)
# ---- rump: a box of upright laths with a sloping lid of boards
def rump(a,z):  # outline seen from above, a from -1 (right front) round the back to 1
    q=a*pi/2*1.02;r=V((-1.60-1.62*max(0,math.cos(q))**.75,1.22*math.copysign(abs(math.sin(q))**.8,math.sin(q)),z));k=(z-4.72)/1.55;r.x=-1.6+(r.x+1.6)*(.92+.10*k);return r
n=pick(74,34,9)
if FARL:b.tint=(.15,.10,.065);G=[[rump(-1+2*i/n,z) for z in(4.66,6.28)] for i in range(n+1)];b.grid('wood',G,[[(z,i*.3) for z in(0,1.6)] for i in range(n+1)],flip=True)
else:
    b.tint=DARK;G=[[rump(-1+2*i/24,z)+V((.05,0,0)) for z in(4.66,6.24)] for i in range(25)];b.grid('wood',G,[[(z,i*.3) for z in(0,1.6)] for i in range(25)],flip=True)
    for i in range(n):
        a=-1+2*(i+.5)/n;p,q=rump(a,4.64+rr(-.03,.03)),rump(a,6.26+rr(-.03,.03));c=rump(a+.01,5)-rump(a-.01,5);nn=V((c.y,-c.x,0)).normalized();nn=nn if nn.dot(V((p.x+1.9,p.y,0)))>0 else -nn;w_=(rump(a+1/n,5)-rump(a-1/n,5)).length;b.tint=wood(.3);b.board('wood',[p+nn*rr(.0,.02),q+nn*rr(0,.02)],nn,w_*rr(.8,1.0),.025)
    for z in(4.72,6.20):
        for s in(-1,1):b.tint=wood();b.board('wood',[rump(a_,z)*1.0+V((-.02,s*.02,0)) for a_ in [s*v for v in(.98,.72,.5,.3,.12)]],[V((0,s,0)),V((0,s,0)),V((-.3,s,0)).normalized(),V((-.7,s*.7,0)),V((-1,s*.2,0))],.11,.03)
k=pick(14,8,3)
for i in range(k):y_=-1.22+2.44*(i+.5)/k;e=1-(y_/1.25)**2;b.tint=wood();b.board('wood',[V((-1.50,y_,6.42)),V((-2.2,y_,6.36)),V((-1.72-1.62*max(.1,e)**.5+rr(-.06,.03),y_,6.25))],V((0,0,1)),2.44/k*rr(.95,1.1),.03)
# ---- shoulders: caps of boards set like a chevron, plain boards across the chest, and the hump of red slats
if not FARL:
    for s,L in((-1,FR),(1,FL)):
        for e_ in(-1,1):
            for i in range(pick(9,5,5)):
                f=i/pick(8,4,4);p0=V((2.55+e_*.03,s*(abs(L.P[0][1])+.50),6.60-f*.62));p1=V((2.55+e_*(.70+.06*f),s*(abs(L.P[0][1])+.34),6.36-f*.72));b.tint=vary((.12,.08,.055),.3);b.board('wood',[p0,p0.lerp(p1,.5)+V((0,s*.03,0)),p1],V((e_*.25,s,.1)).normalized(),.16*pick(1,1.5,1.5),.03)
        for i in range(pick(12,6,6)):   # top of the shoulder
            x=1.86+1.42*(i+.5)/pick(12,6,6);b.tint=wood(.3);b.board('wood',[V((x,s*.35,6.70)),V((x+rr(-.04,.04),s*(abs(L.P[0][1])+.52),6.60))],V((0,0,1)),1.42/pick(12,6,6)*1.05,.03)
    for i in range(pick(13,7,7)):
        y_=-1.62+3.06*(i+.5)/pick(13,7,7);b.tint=vary(GR if rr(0,1)<.5 else(.15,.10,.07),.3);b.board('wood',[V((3.30+rr(0,.03),y_,rr(4.45,4.72))),V((3.30+rr(0,.03),y_+rr(-.04,.04),rr(6.55,6.72)))],V((1,0,0)),3.06/pick(13,7,7)*1.03,.035)
    b.tint=DARK;b.bx('wood',(2.45,0,5.6),(1.6,2.1,2.0),None);b.tint=wood();b.beam('wood',(3.34,-1.4,4.62),(3.34,1.4,4.62),.20,.12,(1,0,0))
else:b.tint=(.15,.105,.07);b.bx('wood',(2.45,-.1,5.62),(1.72,2.9,2.05),None)
H_=Limb([(2.50,0,8.16,.16,.14),(2.50,0,7.8,.36,.34),(2.45,0,7.3,.62,.58),(2.40,0,6.5,.82,.80)]);H_.core('wood',DARK if not FARL else RD_,.95 if not FARL else 1.05)
if not FARL:
    for i in range(pick(7,4,4)):
        t=.96-.90*i/pick(6,3,3);_,_,_,q=H_.at(t,0);k=int(2*pi*q[3]/pick(.085,.15,.15))+4
        for j in range(k):h=2*pi*(j+rr(-.2,.2))/k;p,nn,d,q=H_.at(t+rr(-.06,.06),h);b.tint=vary(RD_ if rr(0,1)<.7 else BR,.3);slab('wood',p,d,nn,rr(.32,.52),pick(.085,.15,.15)*rr(.8,1.1),.022,0,.02,HQ)
# ---- the head: driftwood roots grown into a face
CX,CZ=3.95,5.95
def on(y,z,h=0):  # a place on the front of the head
    u=max(-1,min(1,y/1.02));v=(z-CZ)/1.22;r=max(.02,1-u*u*.92-(v*v*.55 if v>0 else .18*v*v));return V((CX+.72*math.sqrt(r)-.13*v+h,y*min(1.04,.70+.34*(z-4.55)/1.6)+.05,z))
hh=pick(.0165,.032,.085);v_=Vol((3.1,-1.35,4.3),(5.2,1.45,7.3),hh);rg=random.Random(21)
def root(P,k=.02,wob=1):  # [(y,z,height,r)...] on the face; a little crooked, with a thinner twin that winds along it
    Q=cat(P,pick(5,4,2));A_=[];ph=[rg.uniform(0,6) for _ in range(4)]
    for i,(y_,z_,h_,r_) in enumerate(Q):
        p=on(y_,z_,h_);p+=V((math.sin(i*.9+ph[0])*.018,math.sin(i*.7+ph[1])*.022,math.cos(i*.8+ph[2])*.022))*wob;A_.append((*p,max(.014,r_*(1+.07*math.sin(i*1.3+ph[3])))))
    bundle(A_,k)
AX=[]
def bundle(A_,k=.02):  # strands twisted round one line, like a root that the sun has split
    n=pick(6,3,0);tw=rg.uniform(-.16,.16);p0=rg.uniform(0,6.3);C=[V(a[:3]) for a in A_];v_.chain([(*a[:3],a[3]*(.62 if n else 1)) for a in A_],k);l=[0];[l.append(l[-1]+(q-p).length) for p,q in zip(C,C[1:])];AX.append((C,l))
    for j in range(n):
        h0=2*pi*j/n+rg.uniform(-.25,.25);sc=rg.uniform(.30,.48);o=rg.uniform(.60,.90);B_=[];i0=rg.randrange(0,3) if len(C)>6 else 0;i1=len(C)-(rg.randrange(0,3) if len(C)>6 else 0)
        for i in range(i0,i1):
            d=(C[min(len(C)-1,i+1)]-C[max(0,i-1)]).normalized();u=V((1,0,0));u=(u-d*u.dot(d)).normalized();w_=d.cross(u);h=h0+tw*i;r=A_[i][3];p=C[i]+(u*math.cos(h)+w_*math.sin(h))*r*o;e_=min(1,(i-i0+.6)/1.6,(i1-i-.4)/1.6);B_.append((*p,max(.010,r*sc*e_)))
        v_.chain(B_,.007)
for s in(-1,1):
    E=(s*.47,6.02)
    root([(s*.12,6.10,.10,.10),(s*.30,6.33,.10,.11),(s*.56,6.36,.06,.11),(s*.82,6.18,.02,.09),(s*.92,5.88,.0,.07)])       # brow over the eye
    root([(s*.10,6.45,.05,.10),(s*.42,6.58,.05,.12),(s*.78,6.46,.0,.10),(s*.98,6.15,-.06,.08)])
    root([(s*.16,5.95,.14,.10),(s*.26,5.74,.13,.10),(s*.52,5.68,.08,.095),(s*.76,5.78,.02,.08),(s*.90,5.98,-.03,.06)])        # under the eye
    root([(s*.30,5.55,.14,.13),(s*.60,5.45,.10,.13),(s*.88,5.40,.0,.11),(s*.96,5.05,-.05,.08)])                                # cheek
    root([(s*.18,5.42,.20,.11),(s*.42,5.24,.17,.12),(s*.70,5.10,.06,.10),(s*.86,4.78,-.02,.06)])
    root([(s*.10,5.12,.26,.085),(s*.24,5.20,.26,.075),(s*.30,5.08,.24,.06),(s*.20,5.00,.25,.05)])                             # nostril
    root([(s*.02,4.92,.20,.08),(s*.30,4.86,.18,.085),(s*.58,4.92,.08,.08),(s*.80,5.15,.0,.06)])                               # lip
    root([(s*.05,4.72,.14,.075),(s*.34,4.68,.10,.075),(s*.62,4.80,.02,.06)])
    for i in range(pick(30,12,2)):
        a=rg.uniform(0,6.28);r=rg.uniform(.5,.95);y_,z_=s*(.52+.40*math.cos(a)),5.75+.85*math.sin(a)*r
        if (abs(y_-E[0])/.24)**2+((z_-E[1])/.20)**2<1.6:continue
        q=rg.uniform(-.8,.8)+(0 if abs(z_-6)<.5 else .7);l=rg.uniform(.22,.5);root([(y_-math.cos(q)*l/2,z_-math.sin(q)*l/2,rg.uniform(-.03,.05),.05),(y_,z_,rg.uniform(.02,.09),rg.uniform(.05,.09)),(y_+math.cos(q)*l/2,z_+math.sin(q)*l/2,-.01,.03)])
root([(0,6.50,.08,.13),(.03,6.18,.15,.15),(-.02,5.80,.21,.15),(.03,5.45,.27,.15),(0,5.16,.30,.12)]);root([(-.09,6.42,.10,.06),(-.13,6.0,.19,.065),(-.10,5.55,.28,.06),(-.16,5.25,.28,.05)]);root([(.12,6.36,.10,.06),(.14,5.9,.20,.06),(.17,5.5,.26,.05)])
for s in(-1,1):   # roots that close the sides of the head, from the neck round to the face
    for i in range(pick(20,9,2)):
        z_=4.95+1.65*(i+.5)/pick(20,9,2)+rg.uniform(-.06,.06);e_=(.70+.34*(z_-4.55)/1.6);w_=rg.uniform(-.25,.30);P=[(3.35,s*.86*e_+.05,z_+w_*.9,.055),(3.70,s*(.99+rg.uniform(-.04,.05))*e_+.05,z_+w_*.4,.085),(4.02,s*(.97+rg.uniform(-.03,.05))*e_+.05,z_+rg.uniform(-.04,.04),.085),(4.28,s*(.80)*e_+.05,z_-w_*.3,.05)]
        if abs(P[3][2]-6.02)<.22:P=P[:3]
        bundle(cat(P,pick(4,3,2)),.02)
for s in(-1,1):   # roots of the horns
    HN=[(3.72,s*.72,6.10,.15),(3.66,s*1.02,6.30,.16),(3.56,s*1.24,6.62,.13),(3.46,s*1.38,7.0,.095)];bundle(cat(HN,4),.02)
    v_.ell((3.62,0,5.9),(.30,.80,.95),.04)
if LOD<2:   # grain: fine ridges that run along, cracks
    def gr(x,y,z):
        a=np.sin((y*1.0+.35*np.sin(z*5+x*3))*58+6*np.sin(z*3.1+y*2.2))*.5+np.sin((z*.9+.3*np.sin(y*6))*47+5*np.sin(y*3.7+x*4))*.5;return a*.0035+.016*np.maximum(0,np.sin(y*6.1+1.9*np.sin(z*5.3+1)+x*3)*np.sin(z*7.3+1.7*np.sin(y*4.7+2)))*np.sin((y*.5+z*.8+x*.4)*33)+.005*np.sin(x*17+3*np.sin(y*7))*np.sin(z*15+2*np.sin(x*9+y*5))
    v_.bump((3.3,-1.3,4.4),(5.2,1.4,7.25),gr)
for s in(-1,1):v_.ell((4.50,s*.47+.05,6.01),(.42,.195,.150),.03,cut=True);v_.ell((4.95,s*.15+.05,5.10),(.16,.05,.05),.02,cut=True)
vv,ff,nn=v_.mesh();vv,ff=dec(vv,ff,pick(46000,7600,420));nn=v_.grad(vv)
def put(P,F,N,m):
    from scipy.spatial import cKDTree
    pc=[];pd=[];pi_=[];pl=[]
    for a,(C,l) in enumerate(AX):
        for i in range(len(C)-1):
            d=(C[i+1]-C[i]);mk=max(1,int(d.length/.03))
            for q in range(mk):pc.append(tuple(C[i]+d*(q/mk)));pd.append(tuple(d.normalized()));pi_.append(a);pl.append(l[i]+d.length*q/mk)
    pc,pd,pi_,pl=map(np.array,(pc,pd,pi_,pl));kt=cKDTree(pc);cen=P[F].mean(1);_,ne=kt.query(cen);ro=pi_[ne];key=F*len(AX)+ro[:,None];u_,inv=np.unique(key.ravel(),return_inverse=True);vi=u_//len(AX);ra=u_%len(AX);F2=inv.reshape(-1,3);Q=P[vi];Nn=N[vi];uv=np.zeros((len(vi),2))
    for a in np.unique(ra):
        mk=ra==a;w_=pi_==a;_,q=cKDTree(pc[w_]).query(Q[mk]);c_=pc[w_][q];d=pd[w_][q];r_=Q[mk]-c_;al=(r_*d).sum(1);n_=np.cross(d,Nn[mk]);n_/=np.linalg.norm(n_,axis=1)[:,None]+1e-6;ang=np.arctan2(r_[:,0],r_@np.array([0,.7,.7]));uv[mk,0]=pl[w_][q]+al+a*.37;uv[mk,1]=(r_@np.array([.25,.68,.68]))+a*.61
    l=noise3(Q,2.6,np.random.default_rng(3));l2=noise3(Q,8,np.random.default_rng(4));cv=sum(v_.at(Q+Nn*q)-q for q in(.03,.06))/.03;T=np.array(DRF)[None]*(1+.18*l+.10*l2)[:,None];wm=np.clip(l2*.5-.15,0,.6)[:,None];T=T*(1-wm)+np.array([.30,.195,.11])*wm;dk=np.clip(-cv*1.0,0,.86)[:,None];T=T*(1-dk)+np.array([.045,.03,.02])*dk;T=T*(1+np.clip(cv,0,.5)*.4)[:,None]
    SK.tint=(1,1,1);SK.add(m,[tuple(q) for q in Q],[tuple(f) for f in F2],[tuple(u) for u in uv],True);TI=SK.t[m]
    for i in range(len(Q)):TI[len(TI)-len(Q)+i]=tuple(min(2,max(.01,T[i,k])/MEAN[m][k]) for k in range(3))
    NR.extend([tuple(n) for n in Nn])
put(vv,ff,nn,'drift')
b.tint=(1,1,1)
for s in(-1,1):   # light behind the eyes, seen between slats
    c=V((4.18,s*.47+.05,6.01));b.tint=(.80,.47,.15);b.add('lampglow',[c+V((.04,y,z)) for y,z in((-.30,-.24),(.30,-.24),(.30,.24),(-.30,.24))],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)],False)
    if not FARL:
        for i in range(4):b.tint=(.10,.06,.035);b.beam('wood',c+V((.05,-.17+i*.115,-.2)),c+V((.05,-.17+i*.115+rr(-.03,.03),.2)),.035,.02,(1,0,0))
def stick(P,r0,r1,n=None,m='drift',c=None):
    P=[V(p) for p in P];P=[V(q) for q in cat([tuple(p) for p in P],pick(3,2,1))];k=len(P);b.tint=c or vary(DRF,.22);b.tube(m,P,[max(.004,(r0+(r1-r0)*(i/(k-1))**1.2)*(1+(.14*math.sin(i*2.1+r0*300) if HQ else 0))) for i in range(k)],n or pick(6,4,3),cap=not FARL)
for s in(-1,1):   # horns: three twisted branches each, the longest stands straight up
    T_=[(3.47,s*1.36,6.95),(3.42,s*1.43,7.25),(3.36,s*1.40,7.52),(3.31,s*1.48,7.72),(3.29,s*1.45,7.95)]
    stick(T_,.085,.012,pick(8,5,3));
    if not FARL:stick([(3.50,s*1.40,6.85),(3.50,s*1.52,7.15),(3.44,s*1.42,7.40),(3.42,s*1.50,7.62)],.055,.010);stick([(3.55,s*1.25,6.75),(3.60,s*1.30,7.05),(3.52,s*1.22,7.32)],.045,.010);stick([(3.60,s*1.05,6.25),(3.72,s*1.30,6.38),(3.66,s*1.45,6.72),(3.58,s*1.40,7.02)],.06,.02,c=vary((.33,.17,.08),.1))
for i in range(pick(230,46,14)):   # the crown: a nest of sticks
    a=rg.uniform(-1.9,1.9);r=rg.uniform(.15,1.0);c=V((3.85+.50*math.cos(a)*r,1.0*math.sin(a)*r+.03,6.78+.20*(1-r*r)+rg.uniform(-.14,.08)));d=V((math.cos(a)*.8,math.sin(a),rg.uniform(-.25,.50))).normalized();sw=V((-d.y,d.x,0))*rg.uniform(-.9,.9);d=(d+sw).normalized();l=rg.uniform(.28,.75);q=V((rg.uniform(-.06,.06),rg.uniform(-.06,.06),rg.uniform(0,.10)))
    stick([c-d*l*.5,c+q*.4,c+d*l*.35+q,c+d*l*.62+q*1.3],rg.uniform(.016,.036)*pick(1,1.3,2.6),.008,pick(5,4,3),c=vary((.30,.235,.165) if rg.random()<.7 else(.20,.14,.095),.25))
for i in range(pick(120,26,6)):   # more of them, grown over the forehead
    y_=rg.uniform(-.98,.98);z_=rg.uniform(6.36,6.84)-.10*abs(y_);p=on(y_,z_,rg.uniform(.05,.17));t_=V((rg.uniform(-.1,.25),math.copysign(1,y_)*rg.uniform(.3,1) if rg.random()<.8 else rg.uniform(-1,1),rg.uniform(-.45,.55))).normalized();l=rg.uniform(.22,.60);bd=V((rg.uniform(-.02,.08),0,rg.uniform(-.05,.07)))
    stick([p-t_*l*.5-V((.06,0,0)),p+bd*.6,p+t_*l*.4+bd*.3,p+t_*l*.62+bd*.2+V((rg.uniform(0,.08),0,rg.uniform(-.02,.08)))],rg.uniform(.018,.042)*pick(1,1.3,2.4),.009,pick(6,4,3),c=vary((.31,.245,.175) if rg.random()<.7 else(.19,.135,.09),.25))
for i in range(pick(90,20,5)):   # the beard: thin roots hanging from the jaw
    y_=rg.uniform(-.55,.60);p=on(y_,rg.uniform(4.62,4.90),-.05);l=rg.uniform(.40,1.25)*(1-.5*abs(y_));A_=[p]
    for k in range(4):A_.append(A_[-1]+V((rg.uniform(-.07,.04),rg.uniform(-.07,.07)-y_*.05,-l/4)))
    stick(A_,rg.uniform(.012,.026)*pick(1,1.4,2.6),.004,pick(5,3,3))
for s in(-1,1):   # long split boards down the cheeks
    for i in range(pick(11,6,2)):
        y_=s*rg.uniform(.66,1.10);z_=rg.uniform(5.5,6.3);l=rg.uniform(.9,1.7);x_=3.62+rg.uniform(0,.35);b.tint=vary(DRF if rg.random()<.6 else(.15,.11,.08),.3);w_=rg.uniform(.06,.13);P=[V((x_-.05,y_*.94,z_)),V((x_+.06,y_,z_-l*.5)),V((x_+rg.uniform(-.05,.12),y_*1.0+rg.uniform(-.06,.06),z_-l))];b.board('drift',P,V((1,s*.35,0)).normalized(),[w_,w_*.9,w_*.25],.035)
# ---- the lantern on its chain
la=V((5.07,0,9.36));lt=V((5.05,0,8.86));COP=(.060,.034,.024)
b.tint=COP
if not FARL:
    k=pick(13,6,6)
    for i in range(k):b.ring('copper',la.lerp(lt,(i+.5)/k),(1,0,0) if i%2 else(0,1,0),(la-lt).length/k*.62,.006,pick(8,5,5),pick(4,3,3))
else:b.tube('copper',[la,lt],.015,3)
c=V((5.05,0,0));r=lambda q,z:c+V((0,0,z));H6=[V((math.cos(pi/3*i),math.sin(pi/3*i),0)) for i in range(7)]
prof=[(.06,8.80),(.10,8.70),(.205,8.62),(.215,8.53),(.215,8.17),(.205,8.12),(.12,7.96)]
def hexring(r0,z0,r1,z1,m,t):
    for i in range(6):b.tint=t;b.add(m,[c+H6[i]*r1+V((0,0,z1)),c+H6[i+1]*r1+V((0,0,z1)),c+H6[i+1]*r0+V((0,0,z0)),c+H6[i]*r0+V((0,0,z0))],[(0,1,2,3)],[(0,0),(.2,0),(.2,.2),(0,.2)],False)
GL=(.80,.56,.27)
b.tint=COP;b.lathe('copper',c+V((0,0,8.68)),(0,0,1),[(0.16,0),(.15,.05),(.09,.12),(.03,.16),(.03,.20),(0,.21)],pick(12,8,5))
hexring(.205,8.62,.150,8.68,'copper',COP)
for z0,z1,r0,r1 in((8.53,8.62,.212,.20),(8.22,8.53,.212,.212),(8.13,8.17,.205,.212),(7.985,8.13,.125,.205)):hexring(r0,z0,r1,z1,'lampglow',GL)
b.tint=COP;b.lathe('copper',c+V((0,0,7.985)),(0,0,-1),[(.13,-.01),(.13,.02),(0,.03)],6)
if not FARL:
    for z in(8.62,8.52,8.21,8.13):b.tint=COP;b.tube('copper',[c+h*.222+V((0,0,z)) for h in H6[:6]],.013,pick(5,4,4),closed=True)
    for h in H6[:6]:
        b.tint=COP;b.tube('copper',[c+h*.20+V((0,0,8.63)),c+h*.222+V((0,0,8.52)),c+h*.222+V((0,0,8.13)),c+h*.13+V((0,0,7.985))],.012,pick(5,4,4))
        if HQ:b.tube('copper',[c+h*.22+V((0,0,8.60)),c+h*.25+V((0,0,8.70)),c+h*.235+V((0,0,8.80))],[.010,.008,.002],5)
# ---- small towers of slats in a ring around it
for i in range(6):
    a=2*pi*i/6+.42;o=V((.3+10.3*math.cos(a),10.3*math.sin(a),0));R_=Matrix.Rotation(a+.3,3,'Z');H=2.15+.12*math.sin(i*3);c4=[V((x,y,0)) for x,y in((-1,-1),(1,-1),(1,1),(-1,1))];top=V((0,0,H))
    if FARL:b.tint=(.16,.12,.085);[b.add('wood',[o+R_@(c4[k]*.42),o+R_@(c4[(k+1)%4]*.42),o+top],[(0,1,2)],[(0,0),(.8,0),(.4,2)],False) for k in range(4)];continue
    for k in range(4):
        b.tint=wood();b.beam('wood',o+R_@(c4[k]*.42),o+R_@(c4[k]*.035)+top,.09,.035,R_@(c4[k]+c4[(k+1)%4]))
        for j in range(pick(8,5,5)):
            z=.12+H*.80*j/pick(8,5,5);w_=.44*(1-z/H)+.05;u=(c4[(k+1)%4]-c4[k])*.5;nn=(c4[k]+c4[(k+1)%4])*.5;q=nn*w_+V((0,0,z));b.tint=vary((.20,.085,.05) if rr(0,1)<.15 else(.10,.19,.18) if rr(0,1)<.1 else GR if rr(0,1)<.6 else BR,.28);e=rr(.02,.14);b.beam('wood',o+R_@(q-u*(w_+e)),o+R_@(q+u*(w_+rr(.02,.14))+V((0,0,rr(-.02,.02)))),.10,.022,R_@nn)
for s in(1,-1):   # guy wire
    if not FARL:b.tint=(.08,.08,.08);b.tube('iron',[V((-3.0,s*1.0,6.1)),V((-4.9,s*5.0,0))],.006,3)
e=empty('bison');o=SK.make('body2',parent=e)[0];o.data.normals_split_custom_set_from_vertices(NR);b.make('body',parent=e)
t={o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in sc.objects if o.type=='MESH'};print('TRIS bison',LOD,sum(t.values()),t);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'out/bison_{LOD}.blend'))
