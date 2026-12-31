# Parts of this script are adapted from LXStudio-TE by the Titanic's End crew, https://github.com/titanicsend/LXStudio-TE, CC BY-NC-SA 4.0; this script is shared under the same license.
# Not included here: the data files in te/ (from te-app/resources/vehicle there) and tfit.py, which reads the points.
# Titanic's End, the iceberg (Big Arts Organization; frame designed and welded by Brian Smith Design, 2022). +x forward, +y left, +z up, metres, 0 = middle of the car on the ground. The audience stands at -y.
# Frame points, panels, speaker boxes: measured data of the crew's public repository titanicsend/LXStudio-TE (te-app/resources/vehicle, CC BY-NC-SA 4.0), checked against five photos (tfit.py). Stage, booth, stairs, trailer: triangulated from photos and the builder's drawing (ttri.py).
from kit import *
from tfit import VT
random.seed(11)
for n_,kw in dict(titpanel=dict(rough=.34),tittube=dict(rough=.42,metal=.05),titled=dict(rough=.35),titwhite=dict(rough=.5),titblk=dict(rough=.7),titsail=dict(rough=.85),titice=dict(rough=.42),titdeck=dict(rough=.8),titsteel=dict(rough=.5,metal=.6),titred=dict(rough=.45),titlamp=dict(rough=.3),titsign=dict(rough=.4),titrub=dict(rough=.9)).items(): M[n_]=mat(n_,(1,1,1),**kw)
b=H(); LED=[]; Z_=V((0,0,1)); N={k:V(v) for k,v in VT.items()}
WH=(.80,.80,.79); PW=(.83,.83,.82); BK=(.03,.03,.032); DK=(.09,.09,.095)
ED=[tuple(int(x) for x in l.split()[0].split('-')) for l in open('te/edges.txt') if l[:1].isdigit()]
PN=[(l.split()[0],l.split()[2:5]) for l in open('te/panels.txt') if l.strip()]
TR=[]
for n,e in PN: q=sorted({int(x) for s in e for x in s.split('-')}); TR.append((n,q))
def heart(p): # a point inside the iceberg, to tell outside from inside
    if p.z>5.15: return V((min(max(p.x,-4.2),5.2),0,min(p.z-1.2,7.2)))
    return V((5.3 if p.x>0 else -5.3,0,2.9))
def normal(a,c,d):
    n=(c-a).cross(d-a).normalized(); m=(a+c+d)/3; return n if n.dot(m-heart(m))>0 else -n
FN={}
for n,q in TR:
    for i in range(3): FN.setdefault(frozenset((q[i],q[(i+1)%3])),[]).append(normal(*[N[k] for k in q]))
def outw(i,j):
    a,c=N[i],N[j]; d=(c-a).normalized(); L=FN.get(frozenset((i,j))); m=(a+c)/2; o=sum(L,V()) if L else m-heart(m); o=o-d*o.dot(d); return (o if o.length>1e-3 else d.orthogonal()).normalized()
ES={frozenset(e) for e in ED}; NB={}
for i,j in ED: NB.setdefault(i,set()).add(j); NB.setdefault(j,set()).add(i)
T2=[[(N[q].x,N[q].z) for q in(i,j,k)] for i,j in ED for k in NB[i]&NB[j]]
def cov(x,z):
    for (a,b_),(c,d),(e,f) in T2:
        s1=(c-a)*(z-b_)-(d-b_)*(x-a); s2=(e-c)*(z-d)-(f-d)*(x-c); s3=(a-e)*(z-f)-(b_-f)*(x-e)
        if (s1>0)==(s2>0)==(s3>0): return True
    return False
def outline(i,j):
    a,c=N[i],N[j]; m=(a+c)/2; dx,dz=c.x-a.x,c.z-a.z; l=math.hypot(dx,dz)
    if l<.3 or (abs(m.x)<3.4 and m.z<5.3) or m.z<1.0: return 0
    return 0 if cov(m.x-dz/l*.12,m.z+dx/l*.12) and cov(m.x+dz/l*.12,m.z-dx/l*.12) else 1
# ================================================================ frame: 3 inch tubes with crushed ends on bolted plates, an LED profile on the outside of each
RT=.038
for i,j in ED:
    a,c=N[i],N[j]; d=(c-a); L=d.length; d.normalize(); o=outw(i,j); s=d.cross(o); v=rr(.94,1.04); b.tint=tuple(x*v for x in WH)
    e0=min(.17,L*.12); b.tube('tittube',[a+d*(e0*.62),a+d*e0,a+d*(e0+.07),c-d*(e0+.07),c-d*e0,c-d*(e0*.62)],[.020,.028,RT,RT,.028,.020],10)
    for p,q in((a,d),(c,-d)): b.tint=(.62,.62,.62); b.bar(p+q*.035,p+q*(e0*.72),.062,.013,'tittube',up=o,bev=.002); b.tint=(.35,.35,.36); b.rivet('titsteel',p+q*(e0*.42)+o*.007,o,.013)
    g=max(.16,e0+.02); A,C_=a+d*g+o*(RT+.007),c-d*g+o*(RT+.007); b.tint=(.55,.55,.55); b.bar(A-o*.013,C_-o*.013,.044,.018,'titblk',up=o,bev=.003); b.tint=(1,1,1)
    n=max(1,int((C_-A).length/.7)); w=.024; OL=outline(i,j)
    vs=[A.lerp(C_,k/n)+s*(w*q)+o*h_ for k in range(n+1) for q,h_ in((-1,.010),(-.72,.027),(.72,.027),(1,.010))]; f=[(4*k+m,4*k+m+1,4*k+m+5,4*k+m+4) for k in range(n) for m in range(3)]
    if (vs[1]-vs[0]).cross(vs[4]-vs[0]).dot(o)<0: f=[x[::-1] for x in f]
    b.add('titled',vs,f,[((v_-A).dot(d),OL) for v_ in vs],smooth=False)
    for k in range(int(L/.45)): p=a+d*((k+.5)*.45); LED.append((*(p+o*.06),1.,*o))
for k,p in N.items():
    if not any(k in e for e in ED): continue
    o=(p-heart(p)).normalized(); b.tint=(.50,.50,.50); b.lathe('tittube',p,o,[(-.045,0),(-.045,.045),(.045,.045),(.052,.030),(.052,0)],10); b.tint=(.3,.3,.3)
# ================================================================ panels: white boards full of LEDs, held off the tubes by small black clips
GAP=.078; PB=.0625
NOTCH={'SAC':0,'SAB':0}
def panel(n,q):
    P=[N[k] for k in q]; nn=normal(*P)
    if (P[1]-P[0]).cross(P[2]-P[0]).dot(nn)<0: P=[P[0],P[2],P[1]]; q=[q[0],q[2],q[1]]
    L=[(P[(i+1)%3]-P[i]).length for i in range(3)]; A=(P[1]-P[0]).cross(P[2]-P[0]).length/2; r=2*A/sum(L); I=(P[0]*L[1]+P[1]*L[2]+P[2]*L[0])/sum(L); k=1-GAP/r
    Q=[I+(p-I)*k for p in P]; m=max(range(3),key=lambda i:L[i]); u=(Q[(m+1)%3]-Q[m]).normalized(); w=nn.cross(u); O=Q[m]; lift=nn*.018
    # cut the sharp corners, where the plates of the frame sit
    R=[]
    for i in range(3):
        p,a,c=Q[i],Q[i-1],Q[(i+1)%3]; ang=(a-p).angle(c-p); t=.10 if ang>.7 else .17; R+=[p+(a-p).normalized()*t,p+(c-p).normalized()*t]
    # laser window in the top edge
    for e,(i,j) in enumerate(((0,1),(1,2),(2,0))):
        if frozenset((q[i],q[j])) in WIN and n[0]=='S' and max(p.z for p in P)<4.2:
            a,c=R[2*i+1],R[2*j]; d=(c-a).normalized(); mid=(a+c)/2; down=(I-mid); down=(down-d*down.dot(d)).normalized(); cut=[mid-d*.29,mid-d*.20+down*.21,mid+d*.20+down*.21,mid+d*.29]; at=2*i+2; R[at:at]=cut; break
    tn=rr(.965,1.02); b.tint=tuple(x*tn for x in PW); uv=lambda p:((p-O).dot(u),(p-O).dot(w))
    import mathutils.geometry as mg
    flat=[V(uv(p)) for p in R]; g=[]; lo=(min(f.x for f in flat),min(f.y for f in flat)); hi=(max(f.x for f in flat),max(f.y for f in flat)); s_=.42
    for a_ in np.arange(lo[0]+.2,hi[0],s_):
        for b_ in np.arange(lo[1]+.2,hi[1],s_):
            p=V((a_,b_)); ins=False; mn=9
            for i in range(len(flat)):
                e0,e1=flat[i],flat[(i+1)%len(flat)]
                if (e0.y>p.y)!=(e1.y>p.y) and p.x<(e1.x-e0.x)*(p.y-e0.y)/(e1.y-e0.y)+e0.x: ins=not ins
                de=e1-e0; t=max(0,min(1,(p-e0).dot(de)/max(1e-9,de.length_squared))); mn=min(mn,(e0+de*t-p).length)
            if ins and mn>.10: g.append(p)
    vv,_,ff,*_r=mg.delaunay_2d_cdt(flat+g,[],[list(range(len(flat)))],1,1e-5)
    W3=[O+u*p.x+w*p.y+lift for p in vv]; f=[tuple(x) for x in ff]
    if f and (W3[f[0][1]]-W3[f[0][0]]).cross(W3[f[0][2]]-W3[f[0][0]]).dot(nn)<0: f=[x[::-1] for x in f]
    b.add('titpanel',W3,f,[(p.x,p.y) for p in vv],smooth=False)
    B=[p-nn*.034 for p in W3]; b.tint=(.62,.62,.61); b.add('titwhite',B,[x[::-1] for x in f],[(p.x,p.y) for p in vv],smooth=False)
    m_=len(R); b.tint=(.55,.55,.55); rim=[p+lift for p in R]; b.add('titwhite',rim+[p-nn*.034 for p in rim],[(i,i+m_,(i+1)%m_+m_,(i+1)%m_) for i in range(m_)],smooth=False)
    b.tint=BK
    for i in range(3): # clips
        a,c=R0(R,Q,i); d=(c-a); Ln=d.length; d.normalize(); inn=nn.cross(d)
        if inn.dot(I-a)<0: inn=-inn
        for k in range(int(Ln/.21)): p=a+d*((k+.5)*.21)+lift*1.12; vs=[p-d*.016-inn*.022,p+d*.016-inn*.022,p+d*.013+inn*.017,p-d*.013+inn*.017]; fc=(0,1,2,3); fc=fc if (vs[1]-vs[0]).cross(vs[2]-vs[0]).dot(nn)>0 else fc[::-1]; b.add('titblk',vs,[fc],smooth=False)
    LED.extend([(*(O+u*p.x+w*p.y+nn*.05),3.2,*nn) for p in g[::2]])
def R0(R,Q,i): return Q[i]+(Q[(i+1)%3]-Q[i]).normalized()*.14,Q[(i+1)%3]-(Q[(i+1)%3]-Q[i]).normalized()*.14
WIN={frozenset(x) for x in((26,28),(26,99),(69,90),(69,70))}
for n,q in TR: panel(n,q)
# ================================================================ laser projectors: a grey box with a window, hung from a tube with two clamps
LZ=[]
def laser(p,yaw=0,s=1.,up=.0):
    R=Matrix.Rotation(yaw,3,'Z'); p=V(p); f=R@V((0,-1,0)); b.tint=(.075,.077,.082); b.box('titblk',p,(.40*s,.30*s,.19*s),R,.012); b.tint=(.16,.16,.17); b.box('titblk',p+f*(.152*s),(.36*s,.01,.15*s),R,.004); b.tint=(1,1,1); b.box('titlamp',p+f*(.159*s),(.062,.006,.062),R,.002); LZ.append(p+f*.17)
    b.tint=(.30,.30,.31)
    for q in(-1,1): b.bar(p+R@V((q*.12,0,.09*s)),p+R@V((q*.12,0,.20+up)),.03,.02,'titsteel'); b.box('titsteel',p+R@V((q*.12,0,.23+up)),(.05,.11,.10),R,.01)
for i,j in((26,28),(26,99),(69,90),(69,70)): 
    o=outw(i,j); m=(N[i]+N[j])/2; laser(m-V((0,0,.27))+V((o.x,o.y,0)).normalized()*-.02,math.atan2(o.x,-o.y),.95)
for x in(-2.35,-.95,.95,2.35): laser((x,-1.23,4.80))
for k in(121,54): laser(N[k]+V((.05,.02,-.30)))
for x in(-3.1,-1.65,0,1.65,3.1): # flood lights between them
    b.tint=(.05,.05,.052); b.lathe('titblk',(x,-1.16,4.72),(0,-.75,-.66),[(-.10,.0),(-.10,.07),(.04,.085),(.10,.09),(.10,.0)],14); b.tint=(1,.92,.80); b.lathe('titlamp',V((x,-1.16,4.72))+V((0,-.75,-.66))*.102,(0,-.75,-.66),[(0,.076),(.004,0)],14); b.tint=(.2,.2,.2); b.bar((x,-1.17,4.8),(x,-1.18,5.04),.03,.02,'titsteel')
# ================================================================ bridge, middle decks and the rooms under them
def slab(poly,z,t,m='titdeck',tint=(.42,.41,.39),edge='titwhite',under=(.72,.72,.70)):
    P=[V((x,y,z)) for x,y in poly]; b.tint=tint; b.fan(m,P,(0,0,-90)); b.tint=under; b.fan(edge,[p-V((0,0,t)) for p in P],(0,0,90)); n=len(P); c=sum(P,V())/n; b.tint=(.66,.66,.65)
    for i in range(n): b.fan(edge,[P[i],P[(i+1)%n],P[(i+1)%n]-V((0,0,t)),P[i]-V((0,0,t))],c)
slab([(-3.12,-1.12),(3.12,-1.12),(3.12,1.12),(-3.12,1.12)],5.10,.05)
for x in np.arange(-2.8,2.9,.7): b.tint=(.70,.70,.69); b.rod([(x,-1.17,5.015),(x,1.17,5.015)],.022,m='tittube')
for s in(-1,1): b.tint=(.6,.6,.6); b.bar((-3.15,s*1.12,5.0),(3.15,s*1.12,5.0),.05,.08,'tittube')
for s in(-1,1):
    X=lambda q:s*q; po=[(X(3.90),-1.24),(X(5.84),-2.18),(X(7.30),-1.28),(X(7.60),0),(X(7.30),1.28),(X(5.84),2.18),(X(3.90),1.24)]; slab(po,3.94,.06)
    for a,c in((( 3.95,-1.18),(3.95,1.18)),((3.95,-1.18),(7.05,-1.18)),((3.95,1.18),(7.05,1.18)),((7.05,-1.18),(7.05,1.18)),((5.5,-1.18),(5.5,1.18))): b.tint=(.70,.70,.69); b.bar((X(a[0]),a[1],3.83),(X(c[0]),c[1],3.83),.10,.10,'tittube')
    zb=1.62 if s>0 else 1.10
    for x in(3.98,5.5,7.0):
        for y in(-1.18,1.18): b.tint=(.70,.70,.69); b.bar((X(x),y,zb),(X(x),y,3.80),.10,.10,'tittube')
    # walls of the lounge (aft) and the generator room (front), a door towards the stage
    W=.70; b.tint=(.70,.70,.69); D0,D1=(.15,.95) if s>0 else (-.95,-.15)
    for y0,y1,z0,z1 in((-1.13,D0,2.1,3.78),(D1,1.13,2.1,3.78),(D0,D1,3.55,3.78)): b.box('titwhite',(X(3.95),(y0+y1)/2,(z0+z1)/2),(.05,y1-y0,z1-z0),None,.004)
    b.tint=(.10,.10,.11); b.box('titblk',(X(4.06),(D0+D1)/2,2.82),(.02,D1-D0,1.46),None,.003)
    for y in(-1.16,1.16): b.tint=(.56,.56,.55); b.box('titwhite',(X(5.5),y,(zb+3.8)/2),(2.9,.03,3.78-zb),None,.003)
    b.tint=(.56,.56,.55); b.box('titwhite',(X(7.02),0,(zb+3.8)/2),(.03,2.3,3.78-zb),None,.003)
    # safety wires round the middle deck and seats
    ring=[(X(7.60),0),(X(7.30),1.28),(X(5.84),2.18),(X(3.95),1.24)]
    for h in(.42,.80): b.tint=(.45,.45,.46); b.rod([(x,y,3.94+h) for x,y in ring],.005,m='titsteel',n=4); b.rod([(x,-y,3.94+h) for x,y in ring],.005,m='titsteel',n=4)
for h in(.45,.95): 
    for y in(-1.05,1.05): b.tint=(.45,.45,.46); b.rod([(-3.1,y,5.1+h),(3.1,y,5.1+h)],.006,m='titsteel',n=4)
def stairs(foot,top,y0,y1,n,rail=.95,ext=.5): # stringers, treads, hand rails
    a,c=V((foot[0],0,foot[1])),V((top[0],0,top[1])); d=c-a; up=V((0,0,rail))
    for y in(y0,y1):
        o=V((0,y,0)); b.tint=(.74,.74,.73); b.bar(a+o,c+o,.045,.13,'titwhite'); q=.021; b.rod([a+o+d*.03,a+o+d*.03+up*.95,c+o+up,c+o+up+V((math.copysign(ext,d.x),0,0)),c+o+V((math.copysign(ext,d.x),0,.02))],q,m='tittube',n=7); b.rod([a+o+d*.03+up*.5,c+o+up*.5,c+o+up*.5+V((math.copysign(ext,d.x),0,0))],q*.75,m='tittube',n=6); b.rod([a+o+d*.5,a+o+d*.5+up],q*.75,m='tittube',n=6); b.rod([c+o,c+o+up],q*.8,m='tittube',n=6)
    for k in range(1,n): p=a+d*(k/n); b.tint=(.60,.60,.59); b.box('titwhite',p+V((0,(y0+y1)/2,0)),(.24,abs(y1-y0)-.05,.03),None,.004)
stairs((-2.12,2.12),(-3.72,3.94),.02,.64,8); stairs((2.12,2.12),(3.72,3.94),.02,.64,8)
stairs((-4.15,3.96),(-3.22,5.10),-.60,-.02,5,.9,.45); stairs((4.15,3.96),(3.22,5.10),.35,.95,5,.9,.45)
# ================================================================ stage: a white box between the two halves, with two bass horns in it
Yf=-2.04; HX,HZ,HA,HB=1.53,1.31,.545,.70
def wallhole(x0,x1,z0,z1): # front sheet with an oval hole
    c=((x0+x1)/2 if abs((x0+x1)/2-HX*(1 if x0+x1>0 else -1))<.0 else HX*(1 if x0+x1>0 else -1),HZ); K=56; O=[];I=[]
    an=sorted([2*pi*i/K for i in range(K)]+[math.atan2(z-c[1],x-c[0])%(2*pi) for x in(x0,x1) for z in(z0,z1)])
    for a in an:
        ca,sa=math.cos(a),math.sin(a); t=min([(x-c[0])/ca for x in(x0,x1) if abs(ca)>1e-6 and (x-c[0])/ca>0]+[(z-c[1])/sa for z in(z0,z1) if abs(sa)>1e-6 and (z-c[1])/sa>0]); O.append(V((c[0]+ca*t,Yf,c[1]+sa*t))); r=1/math.sqrt((ca/HA)**2+(sa/HB)**2); I.append(V((c[0]+ca*r,Yf,c[1]+sa*r)))
    b.sh('titwhite',[[p,q] for p,q in zip(I+I[:1],O+O[:1])],(c[0],9,c[1]),smooth=False,uv=[[(p.x,p.z),(q.x,q.z)] for p,q in zip(I+I[:1],O+O[:1])])
    # the horn behind the hole narrows towards a slot, a curved white fin stands in the middle, two boards cross it
    dp=[(0,1),(.18,.93),(.42,.74),(.68,.50)]; b.tint=(.50,.50,.49); G=[[V((c[0]+(p.x-c[0])*k,Yf+y,c[1]+(p.z-c[1])*(1-(1-k)*.55))) for y,k in dp] for p in I+I[:1]]; Gi=[r[::-1] for r in G]; b.sh('titwhite',Gi,(c[0],Yf+.5,c[1]+40)) if 0 else (b.grid('titwhite',G,None,flip=False),b.grid('titwhite',G,None,flip=True))
    b.tint=BK; b.fan('titblk',[r[-1] for r in G[:-1]],(c[0],9,c[1]))
    b.tint=(.66,.66,.65); F=[[V((c[0]+.17*math.sin(pi*(.12+.76*u))*q,Yf+.05+.5*(1-math.sin(pi*u))*.0+.45*(abs(q)**1.5),c[1]-HB*.97+2*HB*.97*u)) for q in np.linspace(-1,1,7)] for u in np.linspace(0,1,15)]; b.sh('titwhite',F,(c[0],9,c[1])); b.sh('titwhite',F,(c[0],-9,c[1]))
    for z in(-.26,.26): b.tint=(.45,.45,.44); w=HA*math.sqrt(1-(z/HB)**2)*.93; b.box('titwhite',(c[0],Yf+.33,c[1]+z),(2*w,.46,.022),None,.003)
def inner(G,ref): # a sheet that faces ref
    t=0; i=len(G)//4; a,q,d=G[i][0],G[i+1][0],G[i][1]; f=(q-a).cross(d-a).dot(ref-a)<0; b.grid('titwhite',G,None,flip=f)
b.tint=(.80,.80,.79); wallhole(-2.95,-.012,.50,2.04); b.tint=(.80,.80,.79); wallhole(.012,2.95,.50,2.04)
b.tint=(.02,.02,.02); b.box('titblk',(0,Yf+.03,1.27),(.03,.04,1.54),None,.002); b.tint=(.52,.52,.51); b.box('titwhite',(0,-1.2,.50),(5.9,1.66,.03),None,.003)
for x0,x1 in((-2.72,-2.12),(-1.0,-.12),(.12,1.0),(2.12,2.72)):
    for z in(.60,1.93): b.tint=(.03,.03,.03); b.box('titblk',((x0+x1)/2,Yf-.006,z),(x1-x0,.02,.022),None,.002)
for s in(-1,1): b.tint=(.6,.6,.59); b.box('titwhite',(s*2.95,-1.2,1.27),(.03,1.66,1.54),None,.003)
slab([(-2.93,Yf),(2.93,Yf),(3.25,-1.55),(3.9,-1.2),(3.9,1.28),(-3.9,1.28),(-3.9,-1.2),(-3.25,-1.55)],2.10,.06,tint=(.60,.59,.57)); b.tint=(.80,.80,.79); b.box('titwhite',(0,Yf-.004,2.07),(5.9,.03,.065),None,.006)
for x in(-2.55,-1.9,-1.1,-.35,.35,1.1,1.9,2.55): b.tint=(.06,.06,.06); b.box('titblk',(x,-1.80,2.103),(.11,.05,.006),None,.002); b.box('titblk',(x,-1.92,2.103),(.11,.05,.006),None,.002)
b.tint=(.35,.34,.33); b.box('titdeck',(0,-1.68,2.102),(5.8,.012,.004),None,.001); b.box('titdeck',(0,-1.0,2.102),(.012,2.0,.004),None,.001)
# rail at the back of the stage
for x in np.linspace(-1.75,1.75,6): b.tint=(.76,.76,.75); b.rod([(x,1.16,2.1),(x,1.16,3.12)],.021,m='tittube',n=7)
for h in(.52,1.02): b.rod([(-1.95,1.16,2.1+h),(1.95,1.16,2.1+h)],.021,m='tittube',n=7)
# DJ table: facets of ice, painted from white-blue to blue
rs=random.Random(4); top=[(-1.42,-.42),(-1.05,-.86),(-.35,-1.0),(.40,-.98),(1.0,-.92),(1.42,-.55)]; bot=[(-1.62,-.55),(-1.12,-1.12),(-.42,-1.22),(.50,-1.26),(1.12,-1.20),(1.62,-.70)]
T3=[V((x,y,3.02+.05*(-1)**i)) for i,(x,y) in enumerate(top)]; B3=[V((x,y,2.10)) for x,y in bot]; M3=[V(((p.x+q.x+p2.x+q2.x)/4+rs.uniform(-.12,.12),(p.y+q.y+p2.y+q2.y)/4-rs.uniform(.02,.13),2.10+rs.uniform(.36,.62))) for p,q,p2,q2 in zip(T3,B3,T3[1:],B3[1:])]
def ice(p,q,r):
    c=(p+q+r)/3; v=rs.uniform(.82,1.12); h=min(1,max(0,(c.z-2.1)/.95)); b.tint=tuple(v*lerp(x,y,h) for x,y in zip((.16,.42,.60),(.42,.66,.78))); b.fan('titice',[p,q,r],(0,.3,2.5))
for i in range(5):
    for p,q in((T3[i],T3[i+1]),(T3[i+1],B3[i+1]),(B3[i+1],B3[i]),(B3[i],T3[i])): ice(p,q,M3[i])
for s,(t_,b_) in((-1,(T3[0],B3[0])),(1,(T3[-1],B3[-1]))): ice(t_,V((t_.x,.25,t_.z)),b_); ice(b_,V((t_.x,.25,t_.z)),V((b_.x,.25,2.1)))
for x0,x1,y0,h in((-.72,-.05,-1.36,.50),(1.0,1.55,-1.42,.62),(-1.72,-1.3,-1.02,.34)): b.tint=(.30,.55,.68); b.box('titice',((x0+x1)/2,y0+.22,2.10+h/2),(x1-x0,.44,h),Matrix.Rotation(rs.uniform(-.12,.12),3,'Z'),.03)
b.tint=(.62,.70,.74); b.fan('titice',[V((p.x,p.y,3.0)) for p in T3]+[V((1.42,.0,3.0)),V((-1.42,.0,3.0))],(0,0,0)); b.tint=(.10,.10,.105)
for x,w,h in((-.62,.36,.10),(-.20,.36,.10),(.24,.42,.09),(.68,.36,.10)): b.tint=(.045,.045,.05); b.box('titblk',(x,-.42,3.03+h/2),(w,.42,h),None,.01); b.tint=(1,.25,.75); b.box('titlamp',(x,-.36,3.034+h),(w*.5,.12,.004),None,.001); b.tint=(.35,.35,.36); b.lathe('titsteel',(x,-.52,3.034+h),Z_,[(0,.10),(.012,.10),(.014,0)],18)
# the crew's emblem, an iceberg of lines, on the front of the table
EM=dict(a=(385,73),b=(419,105),c=(435,153),d=(445,147),e=(485,163),f=(522,146),g=(551,178),h=(564,207),i=(606,199),j=(627,243),k=(717,285),l=(640,420),m=(640,471),n=(597,502),o=(535,564),p=(495,657),q=(428,779),r=(380,643),s=(343,589),t=(333,502),u=(270,471),v=(251,376),w=(167,285),x=(219,247),y=(277,208),z=(334,165),A=(358,122),B=(441,254),C=(484,324),D=(374,368),E=(458,436),F=(557,436),G=(345,286),H=(463,213),I=(535,261),J=(519,285),K=(480,571),L=(381,606))
EL='ab bc cd de ef fg gh hi ij jk kl lm mn no op pq qr rs st tu uv vw wx xy yz zA Aa xv yv yG GD vD Du DC DE Et Es CE GC yC EF Fk Ek FC FJ Jk Fl Fn Eo KE KL Ls Kp qK bB cB BC AB HC HI eH Hg Ih Ik FI'.split()
em=lambda k:V((-.05+(EM[k][0]-441)*.00062,-1.375,2.42+(426-EM[k][1])*.00062-.03)) # on the block in front of the table
b.tint=(.06,.12,1.)
for l in EL: b.bar(em(l[0])+V((-.33,0,0)),em(l[1])+V((-.33,0,0)),.004,.004,'titsign',up=(0,-1,0),bev=.0005)
# speakers beside the table, floor monitors, small gear
def cab(c,w,d,h,rz=0,g=1,m='titwhite',tint=(.80,.80,.79)):
    R=Matrix.Rotation(rz,3,'Z'); c=V(c); b.tint=tint; b.box(m,c,(w,d,h),R,.012); f=lambda x,y,z:c+R@V((x,y,z)); b.tint=(.32,.32,.32)
    if g: b.fan('titblk',[f(x*w,-d/2-.003,z*h) for x,z in((-.30,-.26),(-.20,-.34),(.20,-.34),(.30,-.26),(.30,.26),(.20,.34),(-.20,.34),(-.30,.26))],f(0,9,0))
for s in(-1,1):
    cab((s*1.72,.42,2.50),.62,.60,.80,0,0); cab((s*1.70,.42,3.32),.50,.50,.82,s*.25,0); b.tint=(.10,.10,.10); b.box('titblk',(s*1.70,.42,3.32),(.504,.504,.012),Matrix.Rotation(s*.25,3,'Z'),.002); b.rod([(s*1.72,.13,2.12),(s*1.74,.10,2.6),(s*1.72,.15,3.2)],.009,m='titblk',n=5)
    for x in(1.66,): b.tint=(.78,.78,.77); P=[V((s*x+q*.32,y,z)) for q in(-1,1) for y,z in((-1.92,2.11),(-1.40,2.11),(-1.50,2.43),(-1.80,2.40))]; c=sum(P,V())/8; [b.fan('titwhite',[P[k] for k in f],c) for f in((0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]; b.tint=(.30,.30,.30); b.fan('titblk',[P[3]*.94+P[4]*.06+V((s*.0,-.004,-.02)),P[7]*.94+P[0]*.06+V((0,-.004,-.02)),P[4]*.92+P[3]*.08+V((0,-.004,.02)),P[0]*.92+P[7]*.08+V((0,-.004,.02))],c)
    b.tint=(.72,.72,.71); b.lathe('titwhite',(s*3.05,.95,2.1),Z_,[(0,.14),(.36,.18),(.36,.165),(.05,.13),(.05,0)],16) # bucket
# ================================================================ main speakers on arms at both ends
for s in(1,-1):
    k=lambda x,y,z:V((s*x,y,z)); Pt,Pb=k(9.52,-1.66,5.02),k(9.52,-1.66,4.56); T_,J_=k(8.55,-1.42,5.02),k(8.50,-1.42,4.60); a82,a70,a81=[V((s*abs(N[q].x),N[q].y,N[q].z)) for q in(82,70,81)]
    b.tint=(.78,.78,.77)
    for p,q,r in((Pt,T_,.026),(T_,a82,.026),(Pb,J_,.026),(J_,a70,.026),(J_,a82,.026),(T_,J_,.022),(Pt,J_,.020),(J_,a81,.024),(J_.lerp(a70,.5),a82.lerp(a70,.45),.018),(T_.lerp(a82,.5),J_.lerp(a82,.5),.016)): b.rod([p,q],r,m='tittube',n=8)
    b.rod([Pt+V((0,0,.16)),Pb-V((0,0,.06))],.038,m='tittube',n=10)
    # two bass boxes one above the other
    c0=k(9.595,-2.05,3.11); rz=-s*.36; R=Matrix.Rotation(rz,3,'Z'); f=lambda x,y,z,c=c0:c+R@V((x,y,z))
    for z in(-.64,.64):
        c=c0+V((0,0,z)); b.tint=(.82,.82,.81); b.box('titwhite',c,(1.27,.47,1.262),R,.014); q=[(-.34,-.20),(-.24,-.29),(0,-.31),(.24,-.29),(.34,-.20),(.36,0),(.34,.20),(.24,.29),(0,.31),(-.24,.29),(-.34,.20),(-.36,0)]; b.tint=(.40,.40,.40); b.fan('titblk',[f(x,-.249,y,c) for x,y in q],f(0,9,0,c)); b.tint=(.70,.70,.69); b.tube('titwhite',[f(x,-.243,y,c) for x,y in q],.008,5,closed=True)
        for x in(-.6,.6):
            for y in(-.58,.58,0): b.tint=(.25,.25,.25); b.rivet('titsteel',f(x,-.243,y,c),R@V((0,-1,0)),.011)
        for y in(-.36,.36):
            for q in(-1,1): b.tint=(.06,.06,.06); b.fan('titblk',[f(q*.645,-.05,y+.07,c),f(q*.645,.05,y+.07,c),f(q*.645,.05,y-.07,c),f(q*.645,-.05,y-.07,c)],c)
    b.tint=(.72,.72,.71); [b.box('titwhite',f(x,-.243,0),(.035,.012,1.1),R,.004) for x in(-.60,.60)]
    for x in(-.42,.42): b.tint=(.2,.2,.2); b.rod([f(x,0,1.27),Pb+V((0,0,-.02))],.010,m='titsteel',n=5)
    # the tall horn on its yoke, leaning towards the crowd
    c1=k(9.56,-2.12,5.92); R1=Matrix.Rotation(-s*.24,3,'Z')@Matrix.Rotation(.13,3,'X'); g=lambda x,y,z:c1+R1@V((x,y,z)); w,d,h=.44,.42,.66; b.tint=(.82,.82,.81)
    for A in(((-w,d,-h),(w,d,-h),(w,d,h),(-w,d,h)),((-w,-d,-h),(-w,d,-h),(-w,d,h),(-w,-d,h)),((w,-d,-h),(w,d,-h),(w,d,h),(w,-d,h)),((-w,-d,h),(w,-d,h),(w,d,h),(-w,d,h)),((-w,-d,-h),(w,-d,-h),(w,d,-h),(-w,d,-h))): b.fan('titwhite',[g(*p) for p in A],c1)
    ri=[(-w,-h),(w,-h),(w,h),(-w,h)]; lv=[(-d,1.,1.),(-d+.0,.93,.95),(-d+.42,.52,.80),(-d+.55,.50,.78)]
    for (y0,a0,b0),(y1,a1,b1),tn in zip(lv,lv[1:],(.82,.70,.40)):
        for i in range(4): p,q=ri[i],ri[(i+1)%4]; b.tint=(tn,tn,tn*.99); b.fan('titwhite',[g(p[0]*a0,y0,p[1]*b0),g(q[0]*a0,y0,q[1]*b0),g(q[0]*a1,y1,q[1]*b1),g(p[0]*a1,y1,p[1]*b1)],g(0,9 if y0==y1 else y0,0) if y0==y1 else g(0,y0-0,0)+ (R1@V((p[0]+q[0],0,p[1]+q[1])))*4)
    b.tint=(.17,.17,.17); b.fan('titblk',[g(x*.5,-d+.55,z*.78) for x,z in ri],g(0,9,0)); 
    for z in(-.24,0,.24): b.tint=(.35,.35,.35); b.lathe('titblk',g(0,-d+.545,z),R1@V((0,-1,0)),[(0,.055),(.006,.05),(.008,0)],12)
    for q in(-1,1):
        for z in(-.26,.26): b.tint=(.05,.05,.05); b.fan('titblk',[g(q*(w+.010),-.05,z+.075),g(q*(w+.010),.05,z+.075),g(q*(w+.010),.05,z-.075),g(q*(w+.010),-.05,z-.075)],c1)
    c2=c1+R1@V((0,-.10,-.82)); g2=lambda x,y,z:c2+R1@V((x,y,z)); b.tint=(.80,.80,.79); b.box('titwhite',g2(0,.18,0),(.60,.30,.26),R1,.01)
    for i in range(4): p,q=[(-.36,-.15),(.36,-.15),(.36,.15),(-.36,.15)][i],[(-.36,-.15),(.36,-.15),(.36,.15),(-.36,.15)][(i+1)%4]; b.tint=(.76,.76,.75); Q=[g2(p[0],-.26,p[1]),g2(q[0],-.26,q[1]),g2(q[0]*.55,.04,q[1]*.5),g2(p[0]*.55,.04,p[1]*.5)]; b.fan('titwhite',Q,g2(0,-.2,0)+(R1@V((p[0]+q[0],0,p[1]+q[1])))*4); b.fan('titwhite',Q,g2(0,-.2,0))
    b.tint=(.1,.1,.1); b.fan('titblk',[g2(x*.55,.04,z*.5) for x,z in((-.36,-.15),(.36,-.15),(.36,.15),(-.36,.15))],g2(0,9,0))
    b.tint=(.70,.70,.70); base=Pt+V((0,0,.17)); b.box('titwhite',base,(.62,.12,.07),R1,.01); b.box('titwhite',base,(.12,.42,.07),R1,.01)
    for q in(-1,1): b.bar(base+R1@V((q*.30,0,.0)),g(q*(w+.03),-.12,-h-.10),.09,.02,'titwhite',up=(0,1,0)); b.bar(g(q*(w+.02),-.12,-h-.14),g(q*(w+.02),-.12,-h+.22),.12,.016,'titwhite',up=(1,0,0))
# ================================================================ shade sails of blue cloth, corners tied to the frame, edges pulled into curves
def sail(q,tn=1.,sag=.055,dip=.07):
    P=[N[k] for k in q]; c=sum(P,V())/3; P=[c+(p-c)*.94 for p in P]; K=10; vs=[];ix={}; nn=(P[1]-P[0]).cross(P[2]-P[0]).normalized()
    if nn.dot(c-heart(c))<0: nn=-nn
    for i in range(K+1):
        for j in range(K+1-i): u,v=i/K,j/K; w=1-u-v; p=P[0]*w+P[1]*u+P[2]*v; e=u*v*(1-w)+v*w*(1-u)+u*w*(1-v); pull=sum(((c-(P[a]+P[b_])/2)*(4*t*s_*(1-r_)**3) for a,b_,t,s_,r_ in((0,1,w,u,v),(1,2,u,v,w),(0,2,w,v,u))),V())*sag*4.4; ix[i,j]=len(vs); vs.append(p+pull-nn*(dip*27*u*v*w)-V((0,0,.05*27*u*v*w)))
    f=[]
    for i in range(K):
        for j in range(K-i):
            f.append((ix[i,j],ix[i+1,j],ix[i,j+1]))
            if i+j<K-1: f.append((ix[i+1,j],ix[i+1,j+1],ix[i,j+1]))
    if (vs[f[0][1]]-vs[f[0][0]]).cross(vs[f[0][2]]-vs[f[0][0]]).dot(nn)<0: f=[x[::-1] for x in f]
    b.tint=(.055*tn,.115*tn,.27*tn); b.add('titsail',vs,f,[(v.x+v.y*.6,v.z+v.y*.8) for v in vs])
    for k,p in zip(q,P): b.tint=(.6,.6,.6); b.rod([p,N[k]],.006,m='titsteel',n=4)
for q in((119,121,102),(119,111,110),(119,120,88),(121,120,43),(121,43,39),(39,43,37),(43,36,37),(50,56,45),(56,46,45),(122,54,47),(122,54,82),(122,55,92),(122,55,58)): sail(q,rr(.9,1.12))
# ================================================================ cables along the frame, boxes in the peak
b.tint=(.05,.05,.055)
for Q in([30,31,121,102,26],[33,39,101],[122,54,51,69],[45,50,44]):
    P=[]; 
    for a,c in zip(Q,Q[1:]):
        for t in np.linspace(0,1,9)[:-1]: p=N[a].lerp(N[c],t); P.append(p+V((.03*math.sin(t*17),.05,-.055-.10*math.sin(pi*t)*rr(.3,1))))
    b.rod(P,.011,m='titblk',n=5)
b.tint=(.72,.72,.71); b.box('titwhite',N[31]+V((.10,.30,.12)),(.32,.22,.34),Matrix.Rotation(.3,3,'Z'),.02); b.tint=(.10,.10,.10); b.box('titblk',N[42]+V((.0,-.35,.05)),(.42,.28,.20),None,.02); b.rod([N[31],N[42]],.024,m='tittube')
for h in(0,.32): b.tint=(.7,.7,.7); b.rod([N[121]+V((.3,.3,1.0+h)),N[120]+V((.3,-.3,1.0+h))],.022,m='tittube')
# ================================================================ lowbed trailer, three axles, and the red robot that steers it
b.tint=(.045,.046,.05)
for y in(-1.28,1.28): b.bar((-7.23,y,.98),(4.2,y,1.17),.07,.17,'titsteel'); b.bar((4.2,y,1.50),(7.4,y,1.55),.07,.14,'titsteel')
for y in(-.5,.5): b.bar((-7.23,y,.86),(4.2,y,1.05),.12,.26,'titsteel'); b.bar((4.2,y,1.42),(7.4,y,1.47),.12,.20,'titsteel')
for x in np.linspace(-7.2,4.1,17): b.bar((x,-1.27,.98+.0166*(x+7.23)),(x,1.27,.98+.0166*(x+7.23)),.05,.10,'titsteel')
b.bar((4.2,-1.3,1.28),(4.2,1.3,1.28),.10,.52,'titsteel'); b.bar((7.4,-1.3,1.55),(7.4,1.3,1.55),.10,.16,'titsteel')
b.tint=(.34,.27,.20)
for i in range(9): y=-1.2+i*.30; b.bar((-7.23,y,1.075),(4.17,y,1.265),.285,.035,'titdeck'); b.bar((4.2,y,1.585),(7.42,y,1.635),.285,.035,'titdeck')
for i in range(22): x=-7.1+i*.52; b.tint=(.62,.02,.02) if i%2 else (.75,.75,.72); [b.box('titwhite',(x,q*1.319,1.0+.0166*(x+7.23)),(.30,.004,.05),None,.001) for q in(-1,1)]
def dual(name,x,s,R=.47,W=.27):
    e=empty('wheel_'+name,(x,s*1.10,R)); w=H()
    for q in((0,-.30)): 
        y=q*s; a=(0,s,0); h=W/2; w.tint=(.13,.125,.12); w.lathe('titrub',(0,y,0),a,[(-h*.8,R*.58),(-h,R*.70),(-h,R*.88),(-h*.86,R*.965),*[(h*x,R*r) for x,r in((-.62,.985),(-.60,.945),(-.52,.945),(-.50,.99),(-.22,1.),(-.20,.955),(-.12,.955),(-.10,1.),(.10,1.),(.12,.955),(.20,.955),(.22,1.),(.50,.99),(.52,.945),(.60,.945),(.62,.985))],(h*.86,R*.965),(h,R*.88),(h,R*.70),(h*.8,R*.58)],36)
    h=W/2; w.tint=(.66,.65,.62); w.lathe('titwhite',(0,0,0),(0,s,0),[(h*.78,R*.60),(h*.60,R*.56),(-h*.3,R*.52),(-h*.55,R*.42),(-h*.55,R*.30),(h*.2,R*.27),(h*.35,R*.20),(h*.75,R*.17),(h*.75,0)],30)
    for i in range(10): t=i*2*pi/10; w.tint=(.03,.03,.03); w.lathe('titblk',(math.cos(t)*R*.36,s*(-h*.54),math.sin(t)*R*.36),(0,s,0),[(0,R*.045),(.003,0)],8); w.tint=(.4,.4,.4); w.rivet('titsteel',(math.cos(t+.3)*R*.235,s*h*.28,math.sin(t+.3)*R*.235),(0,s,0),.016)
    w.make('wheel_'+name,parent=e)
for i,x in enumerate((-3.41,-4.94,-6.47)):
    for s,q in((1,'L'),(-1,'R')): dual(f'R{q}{i or ""}',x,s)
    b.tint=(.05,.05,.05); b.rod([(x,-.95,.47),(x,.95,.47)],.065,m='titsteel',n=10); [b.box('titsteel',(x,q*.5,.68),(.60,.09,.09),None,.01) for q in(-1,1)]
RD=(.52,.025,.02); xr=6.35
b.tint=RD; b.box('titred',(xr+.25,0,.74),(1.05,.62,.42),None,.05); b.box('titred',(xr,0,1.05),(.50,.50,.22),None,.04); b.box('titred',(xr,0,1.28),(.95,.95,.06),None,.02); b.box('titred',(xr,0,.50),(.62,.80,.16),None,.03); b.tint=(.35,.35,.37); b.lathe('titsteel',(xr,0,1.16),Z_,[(0,.10),(.30,.10)],16); b.tint=(.65,.65,.64); b.box('titwhite',(xr+.80,.18,.66),(.06,.24,.30),None,.01)
for x,y in((-.92,-.42),(-.92,.42),(1.42,-.42),(1.42,.42)): b.tint=RD; b.box('titred',(xr+x*.94,y,.50),(.42,.16,.05),None,.01); b.tint=(.42,.42,.43); b.bar((xr+x,y,.48),(xr+x+.05,y,.17),.07,.05,'titsteel'); b.tint=(.62,.62,.62); b.lathe('titwhite',(xr+x+.05,y-.04,.155),(0,1,0),[(0,0),(0,.10),(.01,.155),(.07,.155),(.08,.10),(.08,0)],20)
for s,q in((1,'L'),(-1,'R')):
    R,W=.42,.24; e=empty('wheel_F'+q,(xr,s*.58,R)); w=H(); a=(0,s,0); h=W/2; w.tint=(.13,.125,.12); w.lathe('titrub',(0,0,0),a,[(-h*.8,R*.52),(-h,R*.66),(-h,R*.86),(-h*.8,R*.95),(h*.8,R*.95),(h,R*.86),(h,R*.66),(h*.8,R*.52)],32)
    for i in range(22):
        for k in(-1,1): t=2*pi*(i+.25*k)/22; w.box('titrub',(math.cos(t)*R*.965,k*W*.24,math.sin(t)*R*.965),(.035,W*.52,.045),Matrix.Rotation(-t,3,'Y')@Matrix.Rotation(k*.6,3,'X'),.005)
    w.tint=(.30,.30,.32); w.lathe('titsteel',(0,0,0),a,[(h*.8,R*.54),(h*.3,R*.48),(h*.2,R*.2),(h*.8,R*.15),(h*.8,0)],24); w.make('wheel_F'+q,parent=e)
empty('steer',(6.3,.0,4.9)); 
for s in(1,-1): empty('head_'+('L' if s>0 else 'R'),(7.45,.9*s,1.3))
for i,p in enumerate(LZ): print('LZ',i,[round(p.x,2),round(p.z,2),round(-p.y,2)])
b.make('body'); L=np.array(LED,np.float32); np.save('out/titanic_led.npy',L)
from collections import Counter; C=Counter()
for o in bpy.data.objects:
    if o.type=='MESH': C[o.data.materials[0].name]+=sum(len(p.vertices)-2 for p in o.data.polygons)
print('TRIS',sum(C.values()),dict(C),'LED',len(LED)); bpy.ops.wm.save_as_mainfile(filepath='out/titanics_raw.blend')
