# La Contessa, 2002 to 2003 look with the holed sails. +x forward, +y port, metres
from vic import *
random.seed(21); b=B2()
M['sail']=mat('sail',tex='sail_c.png',rough=.95,alpha=True)
OAK=(.72,.58,.42); NAVY=(.085,.10,.125); RED=(.26,.055,.04); GOLD=(.62,.48,.20); IRON=(.10,.09,.085); ROPE=(.52,.44,.33); PALE=(.72,.66,.50)
XB,XS=5.35,-5.35
def lerpt(x,T):
    for (a,p),(c,q) in zip(T,T[1:]):
        if x<=c: return p+(q-p)*sm(a,c,x)
    return T[-1][1]
gun=lambda x: lerpt(x,[(XS,5.30),(-4.0,4.85),(-2.4,4.12),(-1.2,3.88),(1.6,3.90),(2.3,4.25),(3.2,4.42),(XB,4.62)])
MID=[(.10,1.60),(.6,2.02),(1.3,2.32),(2.0,2.36),(2.8,2.18),(3.6,1.98),(5.3,1.90)]; STN=[(.10,1.50),(.6,1.92),(1.2,2.08),(1.9,1.92),(2.6,1.55),(3.4,1.36),(4.4,1.24),(5.3,1.15)]
def hw(x,z):
    m,s=lerpt(z,MID),lerpt(z,STN); t=sm(XS,-1.4,x); w=s+(m-s)*t
    if x>1.6: u=min(1,(x-1.6)/(XB-1.6)); w*=max(0,1-u**2.7)**.52*(1-.10*u*(1-min(z,4)/4))
    return w
def pt(x,v,sd,o=0):
    z=.10+(gun(x)-.10)*v; w=hw(x,z); rk=sm(2.5,XB,x)*(.10+.62*min(1,z/4.0)**1.3-.45*(1-min(1,z/1.0)))
    e=.02; n=V((-(hw(min(XB,x+e),z)-hw(x-e,z))/(min(XB,x+e)-x+e),1,-(hw(x,z+e)-hw(x,z-e))/(2*e)*1)); n.normalize(); 
    p=V((x+rk,w,z))+n*o; return V((p.x,p.y*sd,p.z))
xs=list(np.linspace(XS,1.6,22))+[1.6+(XB-1.6)*(1-(1-t)**1.9) for t in np.linspace(0,1,19)[1:]]
NS=30
for sd in(-1,1):
    for i in range(NS):
        v0,v1=i/NS,(i+1)/NS; band_=v0>.775 ; k=0
        while k<len(xs)-1:
            n=min(len(xs)-1-k,random.randint(3,6)) if k else random.randint(1,5); sh=rr(.62,1.12); g=rr(0,.12); o=rr(.0,.013); 
            col=NAVY if band_ else OAK; wear=(rr(.85,1.25) if band_ else sh)
            if not band_ and rr(0,1)<.10: col=(.42,.36,.30)
            b.tint=tuple(c*wear+(0 if band_ else (g-.04)*(.5)) for c in col); u=rr(0,5); G=[]
            for q in range(k,k+n+1): G.append([pt(xs[q],v0+.001,sd,o+.012),pt(xs[q],v1-.002,sd,o+.002)])
            UV=[[(xs[q]*.45+u,i*.17),(xs[q]*.45+u,i*.17+.14)] for q in range(k,k+n+1)]
            b.grid('wood' if not band_ else 'paint',G,UV,flip=sd<0,smooth=False); b.tint=(.05,.035,.025); b.grid('dark',[[pt(xs[q],v0+.001,sd,o+.012),pt(xs[q],v0-.003,sd,-.01)] for q in range(k,k+n+1)],flip=sd>0,smooth=False)
            b.add('dark',[pt(xs[k],v0,sd,o+.013),pt(xs[k]+.012,v0,sd,o+.013),pt(xs[k]+.012,v1,sd,o+.005),pt(xs[k],v1,sd,o+.005)],[(0,1,2,3),(3,2,1,0)],smooth=False); k+=n
    # inside of the bulwark, wales and cap rail
    b.tint=(.30,.22,.15); b.grid('wood',[[pt(x,.70,sd,-.05),pt(x,1,sd,-.05)] for x in xs],flip=sd>0,smooth=False)
    for v,r,c in((1.0,.055,RED),(.775,.045,RED),(.50,.04,(.30,.21,.14)),(.30,.04,(.30,.21,.14))): b.tint=c; b.tube('wood' if v<.7 else 'paint',[pt(x,v,sd,.02) for x in xs],r,7)
    # carved scroll painted along the dark band
    b.tint=PALE
    for x in np.arange(-.6,3.4,.44):
        c=pt(x,.885,sd,.022); t=(pt(x+.05,.885,sd,.022)-pt(x-.05,.885,sd,.022)).normalized(); u=(pt(x,.93,sd,.022)-pt(x,.84,sd,.022)).normalized(); s=1 if int(round(x/.44))%2 else -1
        scroll(b,c+t*.08,t,u*s,.12,'paint',.013,1.5); scroll(b,c-t*.10,-t,u*s,.085,'paint',.011,1.3)
    # gun ports aft with lids
    for x in(-3.0,-4.0):
        c=pt(x,.80,sd,.03); t=(pt(x+.05,.8,sd)-pt(x-.05,.8,sd)).normalized(); u=(pt(x,.85,sd)-pt(x,.75,sd)).normalized(); n=t.cross(u); R=Matrix((t,n,u)).transposed(); b.tint=PALE; b.box('paint',c,(.44,.05,.36),R); b.tint=(1,1,1); b.box('dark',c+n*sd*-.0+(n if n.y*sd>0 else -n)*.03,(.30,.02,.22),R,.004)
# stern panel
b.tint=(1,1,1); zs=np.linspace(.10,5.30,39); 
for i in range(38):
    z0,z1=zs[i],zs[i+1]; a=-hw(XS,(z0+z1)/2)-.02; e=-a
    while a<e-.02:
        c=min(e,a+rr(.7,1.6)); k=rr(.55,1.05); g=rr(0,.08); col=(.40,.25,.16) if z0<4.6 else (.30,.19,.13); b.tint=tuple(q*k+g*.4 for q in col); o=rr(0,.012); x=XS-.03-o-.10*sm(2.0,3.2,z0)
        P_=[(a,c)] if not(.30<z0<1.78 and a<.36 and c>-.36) else [(a,min(c,-.36)),(max(a,.36),c)]
        for a_,c_ in P_:
            if c_-a_<.01: continue
            b.add('wood',[(x,a_+.004,z0+.004),(x,c_-.004,z0+.004),(x,c_-.004,z1-.002),(x,a_+.004,z1-.002)],[(3,2,1,0)],[(a*.5+i,i*.15),(c*.5+i,i*.15),(c*.5+i,i*.15+.13),(a*.5+i,i*.15+.13)],smooth=False)
        a=c
b.tint=(.05,.035,.03); b.add('dark',[(XS-.02,s*hw(XS,z),z) for z in zs for s in(-1,1)],[(2*i+1,2*i,2*i+2,2*i+3) for i in range(38)],smooth=False)
for s in(-1,1): b.tint=(.24,.15,.10); b.tube('wood',[(XS-.08,s*(hw(XS,z)+.01),z) for z in zs],.06,7)
b.tint=RED
for z in(2.45,3.95,5.30): b.box('paint',(XS-.15,0,z),(.10,2*hw(XS,z)+.12,.10),bev=.015)
w=Wall((XS-.15,-1.0),(XS-.15,1.0),True); w=w if w.n.x<0 else Wall((XS-.15,-1.0),(XS-.15,1.0))
b.tint=(1,1,1); window(b,w,1.0,.36,.62,1.38,trim=(.26,.17,.11),rise=.16,back=.03,o=.02)
for a in(.52,.84,1.16,1.48): window(b,w,a,3.0,.22,.52,trim=(.58,.47,.28),rise=.10,back=.03,o=.02,case=.04)
b.tint=GOLD
for z in(2.90,3.62): b.box('paint',(XS-.19,0,z),(.10,1.42,.07),bev=.01)
for i in range(9): b.lathe('paint',(XS-.22,-.64+i*.16,2.78),(0,0,1),[(-.08,.0),(-.03,.045),(.03,.035),(.08,.05)],8)
b.tint=(1,1,1)
# decks
def deck(x0,x1,z,o=.10):
    n=28; X=np.linspace(x0,x1,9); m=max(hw(x,z) for x in X)
    for i in range(n):
        y0,y1=-m+2*m*i/n,-m+2*m*(i+1)/n; k=rr(.7,1.1); b.tint=(.50*k,.38*k,.26*k); u=rr(0,3)
        for a,c in zip(X,X[1:]):
            wa,wc=hw(a,z)-o*0,hw(c,z)-o*0; cl=lambda y,w_:max(-w_,min(w_,y)); q=[(a,cl(y0+.004,wa),z),(c,cl(y0+.004,wc),z),(c,cl(y1-.004,wc),z),(a,cl(y1-.004,wa),z)]
            if abs(q[0][1]-q[3][1])+abs(q[1][1]-q[2][1])>.01: b.add('wood',q,[(0,1,2,3)],[(a*.45+u,i*.14),(c*.45+u,i*.14),(c*.45+u,i*.14+.12),(a*.45+u,i*.14+.12)],smooth=False)
deck(-3.4,2.3,3.30); deck(2.3,5.2,3.95); deck(XS,-3.4,4.25); b.tint=(.30,.20,.14); b.box('wood',(2.3,0,3.62),(.06,3.7,.68)); b.box('wood',(-3.4,0,3.76),(.06,3.0,.98)); 
for i in range(4): b.box('wood',(-3.2+i*.18,.9,4.05-i*.2),(.22,.7,.04)); b.box('wood',(2.15-i*.18,-.9,3.75-i*.16),(.22,.7,.04))
b.tint=(.32,.22,.15); b.box('wood',(-.2,0,3.48),(1.5,1.2,.34),bev=.02); 
for i in range(6): b.box('wood',(-.8+i*.24,0,3.66),(.06,1.1,.03))
# balustrades
def balus(P,h=.55,step=.24):
    b.tint=(.30,.08,.05); P=[V(p) for p in P]; b.tube('paint',[p+Z_*h for p in P],.05,7); L=0
    for p,q in zip(P,P[1:]):
        n=max(1,round((q-p).length/step))
        for i in range(n): c=p.lerp(q,(i+.5)/n); b.tint=(.24,.10,.07); b.lathe('paint',c,(0,0,1),[(0,.045),(.06,.045),(.09,.025),(.20,.05),(.30,.025),(h-.10,.022),(h-.06,.042),(h,.042)],8)
    b.tint=(1,1,1)
fc=[pt(x,1,1,-.05)+Z_*.03 for x in np.linspace(2.35,5.25,9)]; balus(fc+[V((p.x,-p.y,p.z)) for p in fc[::-1]]); balus([V((2.35,-1.8,4.28)),V((2.35,1.8,4.28))])
for sd in(-1,1): balus([pt(x,1,sd,-.04)+Z_*.03 for x in np.linspace(-3.6,-1.0,7)],.50)
# ---------- masts, yards, sails, rigging
def rope(p,q,r=.012,sag=0):
    p,q=V(p),V(q); b.tint=ROPE; b.tube('cloth',[p.lerp(q,t)-Z_*sag*4*t*(1-t) for t in (np.linspace(0,1,7) if sag else (0,1))],r,4,cap=False)
def yard(x,z,L,r=.075,yaw=0):
    d=V((math.sin(yaw),math.cos(yaw),0)); c=V((x+.22,0,z)); b.tint=(.42,.30,.20); b.tube('wood',[c-d*L,c-d*L*.5,c,c+d*L*.5,c+d*L],[r*.55,r*.9,r,r*.9,r*.55],8)
    b.tint=ROPE; b.torus('cloth',c-V((.1,0,0)),(0,0,1),.17,.02,14,5); 
    for i in range(11): b.torus('cloth',c+d*L*(i-5)/5.4,d,r*.95,.013,8,4)
    return c,d
def sail(x,zt,zb,L0,L1,q,yaw,belly=.42):
    c,d=yard(x,zt,L0+.18,yaw=yaw); f=V((d.y,-d.x,0)); nu,nv=22,18; P=[];UV=[]; j,i_=divmod(q,2)
    for i in range(nu+1):
        u=i/nu; r=[];t=[]
        for k in range(nv+1):
            v=k/nv; L=L0+(L1-L0)*v; bl=belly*math.sin(pi*min(1,v*.92+.04))*(1-(2*u-1)**2*.75)+.05*math.sin(u*17+v*5)*v; r.append(c+d*(2*u-1)*L+f*(.04+bl)+Z_*(-(zt-zb)*v-.07)); t.append(((u*.984+.008+i_)/2,1-(v*.984+.008+j)/2))
        P.append(r);UV.append(t)
    b.tint=(1,1,1); b.grid('sail',P,UV); 
    for s in(0,-1): rope(P[s][-1],V((x,(1.9 if s else -1.9),4.0 if x>1 else 4.1)),.012,.05)
    for s in(-1,1): rope(c+d*L0*s,V((x,0,zt+1.2)),.011)
FM,MM=2.75,-1.55
def mast(x,z0,H,top): 
    b.tint=(.52,.37,.24); b.tube('wood',[(x,0,z0),(x-.02,0,z0+3),(x-.05,0,H)],[.19,.165,.12],14); b.tint=(.60,.55,.46); b.tube('wood',[(x-.05,0,H-.5),(x-.08,0,top)],[.055,.025],8)
    for z in np.arange(z0+.6,H,.95): b.tint=ROPE if int(z*3)%2 else IRON; b.torus('cloth',(x-.02,0,z),(0,0,1),.17,.03,14,6)
    b.tint=(.45,.33,.2); b.lathe('wood',(x-.08,0,top),(0,0,1),[(-.02,.02),(.0,.06),(.05,.06),(.08,0)],10)
mast(FM,3.9,10.3,13.6); mast(MM,3.3,11.9,15.6)
sail(FM,7.0,4.95,1.95,1.80,0,.12); sail(FM,10.0,7.5,1.05,1.55,1,.12,.34); sail(MM,7.75,5.1,2.25,2.05,2,.08); sail(MM,11.3,9.35,1.15,1.45,3,.08,.30); yard(MM,13.7,.62,.045); yard(FM,12.0,.55,.04)
# crow's nest barrel and the fore platform
def barrel(x,z,r0,r1,h):
    for i in range(20):
        a0,a1=2*pi*i/20+.012,2*pi*(i+1)/20-.012; k=rr(.7,1.1); b.tint=(.52*k,.35*k,.21*k); q=[(math.cos(a)*r,math.sin(a)*r) for r in(r0,r1) for a in(a0,a1)]; v=[V((x+q[0][0],q[0][1],z)),V((x+q[1][0],q[1][1],z)),V((x+q[3][0],q[3][1],z+h)),V((x+q[2][0],q[2][1],z+h))]
        b.add('wood',v,[(0,1,2,3),(3,2,1,0)],[(i*.13,0),(i*.13+.12,0),(i*.13+.12,h*.6),(i*.13,h*.6)],smooth=False)
    b.tint=IRON
    for t in(.12,.85): b.torus('steel',(x,0,z+h*t),(0,0,1),r0+(r1-r0)*t+.012,.02,26,5)
    b.tint=(.4,.28,.18); b.lathe('wood',(x,0,z),(0,0,1),[(-.03,0),(-.03,r0),(.02,r0),(.02,0)],20)
barrel(MM-.02,8.35,.50,.66,.72); b.tint=(.45,.32,.21); b.lathe('wood',(FM-.02,0,7.25),(0,0,1),[(-.05,.1),(-.05,.62),(.0,.66),(.0,.1)],22); b.tint=IRON
for i in range(8): t=i*pi/4; b.tube('steel',[(FM-.02+.6*math.cos(t),.6*math.sin(t),7.2),(FM-.02+.15*math.cos(t),.15*math.sin(t),6.75)],.018,5); t=i*pi/4; b.tube('steel',[(MM-.02+.48*math.cos(t),.48*math.sin(t),8.33),(MM-.02+.16*math.cos(t),.16*math.sin(t),7.85)],.018,5)
# shrouds with ratlines
for x,zt in((FM,7.2),(MM,8.3)):
    for s in(-1,1):
        F=[pt(x+dx,.99,s,.08) for dx in(-.75,-.30,.15,.55)]; T_=V((x-.02,s*.14,zt)); 
        for f in F: rope(f,T_,.014); b.tint=IRON; b.lathe('wood',f+Z_*.04,(0,0,1),[(0,.0),(.0,.05),(.09,.05),(.09,0)],8)
        for k in range(1,14): t=k/15; b.tint=ROPE; b.tube('cloth',[f.lerp(T_,t) for f in F],.008,3,cap=False)
        rope(pt(x-1.1,.99,s,.05),(x-.06,0,zt+3.0),.011); rope(T_+V((0,s*.45,.05)),(x-.06,0,zt+2.9),.010)
tip=V((8.95,0,5.35)); rope(tip,(FM,0,7.2),.014); rope(tip,(FM-.05,0,10.2),.013); rope((FM-.05,0,10.2),(MM-.03,0,8.9),.012,.1); rope((FM-.05,0,10.1),(MM-.05,0,11.8),.011,.05); rope((MM-.05,0,11.8),(XS,.9,5.3),.012); rope((MM-.05,0,11.8),(XS,-.9,5.3),.012); rope((MM,0,8.2),(XS,0,5.3),.012)
# flags
for x,z,s in((FM-.08,13.45,.9),(MM-.08,15.45,1.15)):
    for q,(c,v0,v1) in enumerate((((.05,.06,.10),0,.42),((.42,.05,.05),.42,.58),((.05,.06,.10),.58,1))):
        b.tint=c; b.grid('cloth',[[V((x-.02-u*1.5*s,.16*math.sin(u*6+v)*u,z-(v*.62*(1-.45*u)+.22*u+.55*u*u)*s-.12*s*abs(v-.5)*0)) for v in np.linspace(v0,v1,3)] for u in np.linspace(0,1,14)])
# ---------- bowsprit, beakhead, figurehead
b.tint=(.55,.40,.25); b.tube('wood',[(3.6,0,4.32),(6,0,4.78),tip],[.17,.15,.085],12); b.tint=ROPE
for t in(.1,.35,.6,.9): c=V((3.6,0,4.32)).lerp(tip,.3+.65*t); [b.torus('cloth',c+V((k*.035,0,k*.007)),(1,0,.2),.14-.05*t,.02,12,5) for k in range(4)]
BK=[(5.55,1.9),(6.15,2.25),(6.65,2.75),(6.98,3.35)]; BT=[(5.70,2.75),(6.05,2.95),(6.45,3.25),(6.80,3.62)]; b.tint=(.24,.06,.045)
G0=[]; 
for (x0,z0),(x1,z1) in zip([tuple(p) for p in cat(BK,5)],[tuple(p) for p in cat(BT,5)]): t=(x0-5.55)/1.43; wd=.42*(1-t)**1.1+.07; G0.append([V((x0,wd*.6,z0)),V((x1,wd,z1)),V((x1,-wd,z1)),V((x0,-wd*.6,z0))])
b.grid('paint',G0,close_v=True,flip=True,smooth=False); b.grid('paint',G0,close_v=True,smooth=False)
for s in(-1,1):
    b.tint=(.35,.24,.15)
    for k in(0,1): b.tube('wood',[g[(k if s>0 else 3-k)]+V((0,s*.02,0)) for g in G0],.04,6)
    # gilded head rail: a flat band dipping from the figurehead and sweeping back up to the forecastle
    C=[V(c) for c in cat([(6.62,s*.10,4.72),(6.52,s*.22,4.30),(6.28,s*.45,3.70),(5.90,s*.95,3.30),(5.30,s*1.42,3.22),(4.70,s*1.86,3.45),(4.30,s*2.08,3.95),(4.22,s*2.12,4.45)],7)]; b.tint=GOLD; G=[]
    for i,c in enumerate(C): t=(C[min(i+1,len(C)-1)]-C[max(i-1,0)]).normalized(); o=V((.35,s,0)).normalized(); u=t.cross(o).normalized(); u=u if u.z>0 or abs(u.z)<.3 and u.x<0 else -u; h=.11+.05*math.sin(pi*i/len(C)); G.append([c+u*h+o*.03,c-u*h+o*.03,c-u*h-o*.03,c+u*h-o*.03])
    for i in range(1,len(G)):
        if (G[i][0]-G[i][1]).dot(G[i-1][0]-G[i-1][1])<0: G[i]=[G[i][1],G[i][0],G[i][3],G[i][2]]
    b.grid('brass',G,close_v=True,smooth=False); b.grid('brass',G,close_v=True,flip=True,smooth=False)
    for t in(.25,.6): c=C[int(len(C)*t)]; b.tint=(.4,.28,.17); b.tube('wood',[c-Z_*.05,(c.x-.25,c.y*.75,2.8)],.05,6)
    b.tint=PALE; c=V((5.95,s*.52,2.72)); scroll(b,c,V((.8,-.25*s,.35)).normalized(),V((-.3,0,.9)).normalized(),.26,'paint',.02,1.6); scroll(b,c+V((.42,-.16*s,.30)),V((.8,-.2*s,.4)).normalized(),V((.3,0,-.9)).normalized(),.17,'paint',.016,1.5)
def limb(P,r,m='paint',n=12): b.tube(m,[V(c) for c in cat(P,5)],[float(q[0]) for q in cat([(k,0) for k in r],5)],n)
SK=(.86,.76,.58); b.tint=SK # figurehead: a carved woman leaning forward, one arm raised to the lantern
limb([(6.82,0,3.52),(6.93,0,3.72),(6.98,0,3.92),(7.03,0,4.10)],[.16,.135,.175,.10]); limb([(7.03,0,4.08),(7.07,0,4.22)],[.055,.05]); b.lathe('paint',(7.09,0,4.20),(.12,0,1),[(-.02,.02),(.02,.07),(.09,.098),(.17,.10),(.23,.07),(.26,0)],16)
b.lathe('paint',(7.17,0,4.29),(1,0,0),[(0,.03),(.02,.018),(.03,0)],8)
for s in(-1,1): b.lathe('paint',(7.08,s*.07,3.95),(1,0,-.1),[(0,.075),(.05,.06),(.08,.0)],12); limb([(7.0,s*.13,4.08),(6.98,s*.19,4.04)],[.06,.055])
limb([(6.98,.19,4.04),(7.06,.26,4.28),(7.16,.24,4.52),(7.22,.20,4.62)],[.055,.045,.035,.04]); limb([(6.98,-.19,4.04),(6.95,-.30,3.80),(7.05,-.20,3.62)],[.055,.045,.035])
b.tint=(.40,.24,.13); limb([(7.03,0,4.42),(6.94,0,4.38),(6.86,0,4.18),(6.82,0,3.92)],[.09,.12,.11,.03])
b.tint=(.62,.60,.52); G=[]
for i in range(15):
    t=i/14; c=V((6.86-.42*t**1.4+.10*math.sin(pi*t),0,3.68-1.10*t)); r=.17+.20*t**.8; G.append([c+V((math.cos(a)*r*(1+.16*t*math.sin(a*9+t*3))*.85,math.sin(a)*r*(1+.16*t*math.sin(a*9+t*3)),.05*t*math.sin(a*5))) for a in np.linspace(0,2*pi,41)[:-1]])
b.grid('paint',G,close_v=True); b.tint=SK; limb([(6.55,.08,2.68),(6.62,.09,2.52),(6.72,.09,2.46)],[.05,.04,.03]); limb([(6.5,-.07,2.7),(6.56,-.08,2.56),(6.66,-.08,2.50)],[.05,.04,.03])
# lanterns
def lantern(c,s=1,hang=False):
    c=V(c); b.tint=IRON; n=6
    b.lathe('steel',c,(0,0,1),[(-.02*s,.03*s),(0,.12*s),(.03*s,.13*s)],n); b.lathe('steel',c+Z_*.62*s,(0,0,1),[(0,.26*s),(.03*s,.27*s),(.12*s,.15*s),(.18*s,.05*s),(.26*s,.05*s),(.30*s,0)],n)
    for i in range(n): t=2*pi*i/n; d=V((math.cos(t),math.sin(t),0)); b.tube('steel',[c+d*.12*s,c+d*.25*s+Z_*.62*s],.013*s,5)
    for k in(.2,.42): b.torus('steel',c+Z_*k*s,(0,0,1),(.12+.13*k/.62)*s,.010*s,n,4)
    b.tint=(1,1,1); b.lathe('glow',c,(0,0,1),[(.03*s,.03*s),(.04*s,.105*s),(.58*s,.225*s),(.60*s,0)],n)
for y,s in((0,1.45),(-.85,1.05),(.85,1.05)): z=5.62+(.18 if y==0 else 0); b.tint=IRON; b.tube('steel',[V(c) for c in cat([(XS+.02,y,5.25),(XS-.22,y,5.35),(XS-.28,y,z)],5)],.035,7); lantern((XS-.28,y,z),s)
rope(tip-V((.12,0,.05)),(8.75,0,4.55),.014); lantern((8.75,0,3.95),.85)
for x,y in((2.35,1.75),(2.35,-1.75),(-3.35,1.35),(-3.35,-1.35)): b.tint=IRON; z=5.0 if x>0 else 5.3; b.tube('steel',[(x,y,4.2),(x,y,z)],.022,6); lantern((x,y,z),.55)
# folded side platforms
for sd in(-1,1):
    for x0,x1,v in((-.2,1.5,.76),(-3.4,-1.9,.70)):
        A=pt(x0,v,sd,.02);B_=pt(x1,v,sd,.02); 
        for k in range(4):
            q=k*.17+.08; b.tint=tuple(c*rr(.7,1) for c in (.45,.33,.22)); a,c=A+V((0,sd*q,0)),B_+V((0,sd*q,0)); b.box('wood',(a+c)/2,((c-a).length,.155,.035),bev=.005)
        for p in(A,B_): rope(p+V((0,sd*.68,0)),pt(p.x,.995,sd,.04),.013); b.tint=IRON; b.tube('steel',[p+V((0,sd*.66,-.03)),pt(p.x,v-.14,sd,.02)],.02,5)
    # chain plates, a hanging buoy lamp
    b.tint=(1,1,1); c=pt(4.4,.86,sd,.05); n=V((.5,sd,.1)).normalized(); b.lathe('brass',c,n,[(0,.12),(.05,.12),(.06,.09)],18); b.lathe('glow',c,n,[(.03,.09),(.055,.05),(.06,0)],16)
# helm on the stern deck, headlights low in the stem
b.tint=(.42,.28,.17); b.box('wood',(-3.95,0,4.62),(.18,.22,.75),bev=.02); b.tint=(1,1,1)
st=empty('steer',(-4.08,0,5.0)); w=B2(); ax=V((-1,0,0)); w.tint=(.45,.28,.15); w.torus('wood',(0,0,0),ax,.36,.03,28,7); w.torus('brass',(0,0,0),ax,.11,.03,18,7); q=ax.orthogonal().normalized(); z=ax.cross(q)
for i in range(8): t=i*pi/4; k=q*math.cos(t)+z*math.sin(t); w.tube('wood',[k*.05,k*.26,k*.40,k*.47,k*.53],[.017,.022,.015,.026,.014],7)
w.make('steer',parent=st); empty('seat',(-4.55,0,5.95))
for s in(-1,1): c=pt(4.75,.34,s,.02); n=V((1,s*.35,0)).normalized(); b.lathe('chrome',c,n,[(0,.15),(.05,.15),(.06,.12)],20); b.lathe('glow',c,n,[(.03,.12),(.05,.08),(.06,0)],18); empty('head_'+('L' if s>0 else 'R'),c+n*.08)
b.tint=(.03,.028,.027); b.box('dark',(0,0,.55),(7.5,2.2,.5))
b.make('body')
for n,(x,y) in {'FL':(3.0,.95),'FR':(3.0,-.95),'RL':(-2.6,1.05),'RR':(-2.6,-1.05)}.items(): wheel(n,x,y,.48,.30)
finish_('contessa')
