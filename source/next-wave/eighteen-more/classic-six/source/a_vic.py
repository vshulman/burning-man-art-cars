# La Victrola, The La Victrola Society, 2016, after photographs: a horn of perforated steel on a low stage. x: where the horn leans, -y: front edge of the stage
from c6lib import *
import json
RG=json.load(open('out/vicut.json'));random.seed(5)
for n,c_,ro,me in(('plt',(1,1,1),.45,.4),('gbul',(1,1,1),.4,0),('dsteel',None,.5,.5)):
    MEAN[n]=c_ or MEAN['frame'];mm(n,(1,1,1),ro,me)
b=C6();Z=V((0,0,1));Y=V((0,1,0));DK=(.060,.058,.060);BR=(.155,.098,.050);GR=(.115,.118,.122);BS=(.36,.285,.155);ST=.42
# ---- horn: axis that leans over, width along it
NK=V((-2.45,0,3.02));A0,A1=math.radians(14),math.radians(51);LN=4.55;YW=-1.35;Yh=V((-math.sin(YW),math.cos(YW),0));AX=[];p=NK.copy();N_=90
for i in range(N_+1):
    t=i/N_;a=A0+(A1-A0)*min(1,t/.45);d=V((math.sin(a)*math.cos(YW),math.sin(a)*math.sin(YW),math.cos(a)));AX.append((p.copy(),d));p=p+d*(LN/N_)
RP=[(0,.43),(.10,.45),(.22,.53),(.34,.68),(.47,.94),(.58,1.22),(.68,1.57),(.78,2.05),(.87,2.62),(.94,3.15),(1.0,3.62)]
def itp(t):
    for (a,x),(c,y) in zip(RP,RP[1:]):
        if t<=c+1e-9:
            i=RP.index((a,x));k=(t-a)/(c-a);m0=(RP[i+1][1]-RP[max(0,i-1)][1])/(RP[i+1][0]-RP[max(0,i-1)][0]);j=min(len(RP)-1,i+2);m1=(RP[j][1]-RP[i][1])/(RP[j][0]-RP[i][0]);h=c-a
            return (2*k**3-3*k*k+1)*x+(k**3-2*k*k+k)*h*m0+(3*k*k-2*k**3)*y+(k**3-k*k)*h*m1
    return RP[-1][1]+(t-1)*9
def H(t,th,o=0):  # point on the horn; th angle round the axis
    i=min(N_,max(0,t*N_));i0=int(min(N_-1,i));p=AX[i0][0].lerp(AX[i0+1][0],i-i0)+(AX[i0][1]*(LN/N_)*(i-N_) if i>N_ else V((0,0,0)));d=AX[i0][1];u=Yh.cross(d);s_=max(0,(t-.915)/.085);p=p-d*(.115*s_*s_);r=itp(min(1,t))+o+.045*s_*s_+max(0,t-1)*3.5
    return p+(u*math.cos(th)+Yh*math.sin(th))*r
NG=8;G8=2*pi/NG
def HG(t,g,u,o=0):  # gore g, u -1..1: nearly flat across, rim bulges out
    a=(g+.5)*G8;th=a+u*G8/2;k=math.cos(u*G8/2)
    q=H(t,th,o);f=H(t,a-G8/2,o).lerp(H(t,a+G8/2,o),(u+1)/2);return q.lerp(f,.45)
RI=[('stem',.055,.47),('mid',.47,.775),('rim',.775,1.0)];BU=.045
tt=lambda r,t0,t1,v,u:t0+(t1-t0)*v+((BU*(1-u*u)*v) if r=='rim' else 0)
for r,t0,t1 in RI:
    x0,y0,rw,rh=RG[r];m=pick(8,4,2);n={'stem':pick(10,5,2),'mid':pick(8,4,2),'rim':pick(13,6,3)}[r]
    for g in range(NG):
        G=[];U=[]
        for j in range(n+1):
            v=j/n;G.append([HG(tt(r,t0,t1,v,-1+2*i/m),g,-1+2*i/m) for i in range(m+1)]);U.append([(x0+rw*(i/m),y0+rh*(1-v)) for i in range(m+1)])
        b.tint=vary(BR,.08);b.grid('plt',G,U)
        ed=[HG(tt(r,t0,t1,1,-1+2*i/12),g,-1+2*i/12) for i in range(pick(13,7,3)) ] if 0 else [HG(tt(r,t0,t1,1,-1+2*i/pick(12,6,2)),g,-1+2*i/pick(12,6,2)) for i in range(pick(12,6,2)+1)]
        if r=='rim':  # scalloped tube of the rim, a gap at every rib
            e0=(ed[1]-ed[0]).normalized()*.03;e1=(ed[-2]-ed[-1]).normalized()*.03;ed[0]+=e0;ed[-1]+=e1;b.tint=vary(DK,.06);b.tube('dsteel',ed,.052,pick(8,5,3)) if not FARL else b.tube('dsteel',ed,.055,3)
            if HQ:
                for q in(ed[0],ed[-1]):
                    dd=(H(.99,(g+.5)*G8)-AX[-1][0]).normalized();b.tint=(.07,.068,.07);b.bar('dsteel',q-dd*.10,q+dd*.07,.03,.10)
        elif not FARL:b.tint=vary(DK,.06);b.tube('dsteel',ed,.030 if r=='mid' else .036,pick(6,4,3))
        else:b.tube('dsteel',ed,.045,3)
        if HQ and r!='stem':  # thin stiffening rods behind the sheets
            b.tint=(.10,.10,.10)
            for v in((.33,.68) if r=='rim' else (.45,)):b.tube('dsteel',[HG(tt(r,t0,t1,v,-1+i/4),g,-1+i/4,.022) for i in range(9)],.0065,4)
            b.tube('dsteel',[HG(tt(r,t0,t1,i/6,0),g,0,.022) for i in range(7)],.0065,4)
# curved ribs between the gores, with rivets
for g in range(NG):
    a=g*G8;k=pick(26,12,5);P=[H(.03+.97*i/k,a,.016) for i in range(k+1)];b.tint=vary(DK,.06)
    if FARL:b.tube('dsteel',P,.05,3)
    else:
        for s,w in zip(P,P[1:]):
            e=(w-s).normalized();mid_=(s+w)*.5;cen=AX[0][0];n=(V((math.cos(a),0,0)));t_=AX[min(N_,int((P.index(s)/k)*N_))][1];u=Yh.cross(t_);side=(-u*math.sin(a)+Yh*math.cos(a)).normalized();nn=e.cross(side).normalized()
            h1,h2=.052,.030;c=[s+side*h1+nn*h2,s-side*h1+nn*h2,s-side*h1-nn*h2,s+side*h1-nn*h2];c2=[q+(w-s) for q in c];b.add('dsteel',c+c2,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],None,False)
            if HQ:
                for f in(.2,.7):
                    q=s.lerp(w,f);b.tint=(.10,.098,.10)
                    for sg in(1,-1):b.bolt('dsteel',q+side*sg*.036+nn*(h2 if (nn.dot(q-(AX[40][0]))>0) else -h2)*1.0,nn if nn.dot(q-AX[40][0])>0 else -nn,.011,.008,6)
                    b.tint=vary(DK,.05)
# collar at the foot of the horn
b.tint=(.066,.063,.064);d0=AX[0][1];b.lathe('dsteel',NK-d0*.16,d0,[(-.12,.40),(-.10,.50),(-.02,.545),(.10,.545),(.17,.50),(.24,.47),(.42,.455),(.44,.43),(.44,.30)],pick(40,18,8))
if HQ:
    u=Yh.cross(d0)
    for i in range(20):a=i*pi/10;n=u*math.cos(a)+Yh*math.sin(a);b.bolt('dsteel',NK-d0*.12+n*.545,n,.017,.012,6,.012)
# ---- arm: one bent box of plate, wide at the bend
AP=[(-2.50,2.90),(-2.60,2.55),(-2.70,2.10),(-2.74,1.72),(-2.66,1.40),(-2.44,1.17),(-2.10,1.06),(-1.5,1.035),(.3,1.02),(1.95,1.0)];TH=[.40,.36,.33,.33,.37,.42,.44,.44,.43,.42];WD=[.62,.64,.68,.72,.74,.72,.66,.60,.56,.54]
def smooth(P,n):
    Q=[P[0]]+P+[P[-1]];o=[]
    for i in range(1,len(Q)-2):
        for j in range(n):t=j/n;a,b_,c,d=Q[i-1:i+3];o.append(tuple(.5*(2*b_[k]+(c[k]-a[k])*t+(2*a[k]-5*b_[k]+4*c[k]-d[k])*t*t+(3*b_[k]-a[k]-3*c[k]+d[k])*t**3) for k in range(len(P[0]))))
    return o+[P[-1]]
S_=smooth([(x,z,t,w) for (x,z),t,w in zip(AP,TH,WD)],pick(5,2,1));R4=[]
for i,(x,z,t,w) in enumerate(S_):
    a=S_[max(0,i-1)];c=S_[min(len(S_)-1,i+1)];e=V((c[0]-a[0],0,c[1]-a[1])).normalized();n=V((e.z,0,-e.x));p=V((x,0,z));R4.append([p+n*t/2+Y*w/2,p+n*t/2-Y*w/2,p-n*t/2-Y*w/2,p-n*t/2+Y*w/2])
b.tint=(.15,.112,.092);acc=0;ac=[0]
for q,r in zip(R4,R4[1:]):acc+=(q[0]-r[0]).length;ac.append(acc)
for f in range(4):
    g=(f+1)%4;G=[[r[g],r[f]] for r in R4];w_=[(r[g]-r[f]).length for r in R4];b.grid('dsteel',G,[[(w/2,a),(-w/2,a)] for w,a in zip(w_,ac)])
if not FARL:
    b.tint=(.075,.060,.052)  # flanges that stand out a little on both sides
    for s in(1,-1):
        for k in(0,2):
            pass
    for s in(1,-1):b.bar('dsteel',V((-1.72,s*.16,1.22)),V((-2.42,s*.13,2.42)),.045,.045)  # inner struts
    if HQ:
        for i in range(2,len(S_)-1,2):
            for s in(1,-1):q=R4[i];c=(q[0]+q[3])/2 if s>0 else (q[1]+q[2])/2;e=(q[0]-q[3]).normalized();[b.bolt('dsteel',c+e*(k*.17),Y*s,.012,.006,6) for k in(1,-1)]
# counterweight drum, across the arm, on a saddle of plate
b.tint=(.082,.085,.094);C=V((2.22,0,1.0));b.lathe('dsteel',C-Y*.60,Y,[(0,0),(0,.40),(.012,.45),(.03,.455),(1.17,.455),(1.188,.45),(1.2,.40),(1.2,0)],pick(48,20,10))
if HQ:
    for s in(1,-1):
        b.ring('dsteel',C+Y*s*.603,Y,.43,.010,48,6)
        for i in range(12):a=i*pi/6;b.bolt('dsteel',C+Y*s*.602+V((math.cos(a),0,math.sin(a)))*.37,Y*s,.014,.011,6,.012)
def saddle(x,zt,w0,w1,th,tint):
    b.tint=tint;p=[(-w1,ST),(-w1,ST+.10),(-w0,zt),(w0,zt),(w1,ST+.10),(w1,ST)]
    for o,f in((th,1),(-th,-1)):b.add('dsteel',[V((x+o,y,z)) for y,z in p],[tuple(range(6))[::-f]],[(y,z) for y,z in p],False)
    for (y0,z0),(y1,z1) in zip(p,p[1:]):b.add('dsteel',[V((x-th,y0,z0)),V((x+th,y0,z0)),V((x+th,y1,z1)),V((x-th,y1,z1))],[(0,1,2,3)[::-1] if 1 else 0],None,False)
saddle(2.22,.80,.44,.88,.17,(.060,.060,.064));saddle(-2.02,.86,.33,.80,.13,(.066,.056,.050))
if HQ:
    for x,t in((2.22,.17),(-2.02,.13)):
        b.bx('dsteel',(x,0,ST+.012),(.62,1.95,.022))
        for s in(1,-1):
            for y in(-.85,-.45,0,.45,.85):b.bolt('dsteel',V((x+s*(t+.07),y,ST+.024)),Z,.018,.014,6,.012)
# ---- stage: plywood in plates on a frame of I-beams
X0,X1,Y0,Y1=-3.75,4.75,-3.85,3.85;xs=[X0+(X1-X0)*i/4 for i in range(5)];ys=[Y0+(Y1-Y0)*i/3 for i in range(4)]
for i in range(4):
    for j in range(3):
        g=pick(.006,.006,0);w,h=xs[i+1]-xs[i]-g,ys[j+1]-ys[j]-g;c=V(((xs[i]+xs[i+1])/2,(ys[j]+ys[j+1])/2,ST-.011));b.tint=vary((.33,.305,.265),.10);b.bx('wood',c,(w,h,.022))
        if HQ:
            b.tint=(.16,.15,.14)
            for a in(-1,0,1):
                for k in(-1,1):b.bolt('dsteel',c+V((a*(w/2-.06),k*(h/2-.05),.011)),Z,.008,.003,6)
def ibeam(a,c,n,z0=.06,z1=ST-.022):  # n: outward
    b.tint=vary((.105,.098,.088),.08);a,c=V(a),V(c);L=c-a;e=L.normalized();m_=(a+c)/2;ry=Matrix((e,n,Z)).transposed()
    def bb(off,z,sz):b.obx('dsteel',m_+n*off+Z*z,sz,ry) if hasattr(b,'obx') else b.bar('dsteel',a+n*off+Z*z,c+n*off+Z*z,sz[1],sz[2])
    b.bar('dsteel',a+Z*((z0+z1)/2)-n*.055,c+Z*((z0+z1)/2)-n*.055,.012 if not FARL else .05,z1-z0)
    if not FARL:
        for z in(z0+.008,z1-.008):b.bar('dsteel',a+Z*z-n*.05,c+Z*z-n*.05,.11,.016)
for n,y in((-Y,Y0),(Y,Y1)):
    for x0,x1 in((X0,.5),(.5,X1)):ibeam((x0,y,0),(x1,y,0),n)
for n,x in((V((-1,0,0)),X0),(V((1,0,0)),X1)):
    for y0,y1 in((Y0,0),(0,Y1)):ibeam((x,y0,0),(x,y1,0),n)
if not FARL:
    for n,y in((-Y,Y0),(Y,Y1)):  # bolted joints
        for x in(.5-.09,.5+.09,X0+.62 if 0 else X1-.12):
            b.tint=(.15,.125,.095);b.bx('dsteel',(x,y+n.y*-.045,.225),(.13,.012,.30))
            if HQ:
                for a in(-.035,.035):
                    for z in(.12,.19,.26,.33):b.bolt('dsteel',V((x+a,y-n.y*.038,z)),n,.013,.010,6,.012)
# sloping bench tops along the front edge
def wedge(x0,x1):
    y0,y1,y2=Y0+.03,Y0+.48,Y0+.56;z0,z1=ST+.01,ST+.36;P=[(y0,z0),(y1,z1),(y2,z1),(y2,z0)];b.tint=vary((.27,.265,.25),.06)
    v=[V((x,y,z)) for x in(x0,x1) for y,z in P];b.add('dsteel',v,[(0,4,5,1),(1,5,6,2),(2,6,7,3),(0,1,2,3),(7,6,5,4)],[(p.x,p.y*1.2+p.z*.3) for p in v],False)
wedge(-2.78,.25);wedge(.78,3.82)
# steps of steel plate at the horn's side
def box_(c,s,t,r=0):
    b.tint=t;R_=rz(r) if 'rz' in globals() else None;b.bx('dsteel',c,s)
    if HQ:  # worn edges: a thin light strip
        b.tint=(.30,.285,.25);x,y,z=c;w,d,h=s
        for sx in(1,-1):b.bar('dsteel',V((x+sx*(w/2-.004),y-d/2,z+h/2-.003)),V((x+sx*(w/2-.004),y+d/2,z+h/2-.003)),.012,.010);b.bar('dsteel',V((x-w/2,y+sx*(d/2-.004),z+h/2-.003)),V((x+w/2,y+sx*(d/2-.004),z+h/2-.003)),.010,.012);[b.bar('dsteel',V((x+sx*(w/2-.003),y+sy*(d/2-.003),z-h/2)),V((x+sx*(w/2-.003),y+sy*(d/2-.003),z+h/2)),.010,.010) for sy in(1,-1)]
for y,w,d,h,x in((-2.72,.95,1.15,.46,-4.28),(-1.15,1.0,1.25,.50,-4.33),(.52,.85,1.15,.30,-4.24)):box_((x,y,h/2),(w,d,h),vary(GR,.08))
# pillars with brass fronts
def pillar(x0,x1,y0,y1,h,face=-1):
    box_(((x0+x1)/2,(y0+y1)/2,h/2),(x1-x0,y1-y0,h),vary((.092,.095,.10),.06));x_,y_,rw,rh=RG['lat'];m=.022
    yf=(y0-.006) if face<0 else y1+.006;q=[V((x0+m,yf,m)),V((x1-m,yf,m)),V((x1-m,yf,h-m)),V((x0+m,yf,h-m))];U=[(x_,y_+rh),(x_+rw,y_+rh),(x_+rw,y_),(x_,y_)];b.tint=vary(BS,.05);b.add('plt',q,[(0,1,2,3) if face<0 else (3,2,1,0)],U,False)
    if HQ:
        b.tint=(.30,.24,.13)
        for z in(m+.03,h/2,h-m-.03):
            for x in(x0+m+.025,x1-m-.025):b.bolt('dsteel',V((x,yf,z)),V((0,face,0)),.009,.006,6)
pillar(-3.86,-3.0,-4.72,-3.96,1.50);pillar(-4.50,-3.88,-4.66,-4.02,1.16);pillar(3.95,4.80,-4.72,-3.96,1.50);pillar(4.82,5.42,-4.66,-4.02,1.10)
box_((-4.5,5.0,.72),(1.05,.95,1.44),(.10,.095,.09))
if not FARL:  # the box at the back: brackets and a cable on its front
    b.tint=(.20,.165,.11)
    for k in range(5):b.bar('dsteel',V((-4.86,4.515,.62+k*.12)),V((-4.2,4.515,.62+k*.12)),.02,.02)
    b.tint=(.30,.28,.25);b.tube('dsteel',[V((-4.72+.5*i/14,4.49-.01*math.sin(i),.92-.62*math.sin(pi*i/14))) for i in range(15)],.014,pick(6,4,3))
# ---- stage lamps: round cans with lenses, on yokes
LM=[(3.0,-2.95,0),(.9,-3.05,1),(-.7,-3.05,0),(-2.3,-2.85,1),(4.25,2.6,0),(3.7,3.15,0),(2.1,3.25,1),(1.4,3.25,0),(-3.35,1.2,1),(-3.3,2.1,1)]
for x,y,rd in LM:
    c=V((x,y,ST+.25));aim=(V((-1.9,-2.1,6.0))-c).normalized();b.tint=(.05,.05,.053)
    if FARL:b.ball('dsteel',c,.12,4);b.tint=(1.,.05,.03) if rd else (1.,.72,.42);b.ball('gbul',c+aim*.09,.07,3);continue
    u=aim.cross(Z).normalized();b.lathe('dsteel',c-aim*.13,aim,[(-.02,0),(-.015,.07),(.03,.105),(.10,.118),(.25,.118),(.25,.108),(.21,.104)],pick(24,12,5));b.tint=(.09,.02,.018) if rd else (.10,.085,.07);b.lathe('dsteel',c+aim*.082,aim,[(0,0),(0,.104)],pick(20,10,5)) if 0 else None
    for s in(1,-1):b.bar('dsteel',c+u*s*.128,c+u*s*.128-Z*.20,.03,.010)
    b.bar('dsteel',c-u*.13-Z*.20,c+u*.13-Z*.20,.03,.010);b.bar('dsteel',c-Z*.215-aim*.0-u*.10,c-Z*.235+u*.10,.16,.016)
    v=u.cross(aim);b.tint=(1.,.05,.03) if rd else (1.,.72,.42)
    for k in range(pick(13,1,1)):
        r_=0 if k==0 else (.042 if k<7 else .078);a=k*pi/3 if k<7 else (k-7)*pi/3+.5;b.ball('gbul',c+aim*.10+(u*math.cos(a)+v*math.sin(a))*r_,.017 if HQ else .07,pick(6,5,3))
    b.tint=(.02,.02,.02)
    if not FARL:b.tube('dsteel',[c-aim*.12,c-aim*.16-Z*.12,V((x+.10,y*1.03,ST+.02)),V((x+.5,y*1.09,ST+.015))],.010,pick(5,3,3))
save('la-victrola',(b,'body'))
