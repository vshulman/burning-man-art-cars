from lib2 import *
random.seed(9)
def EM(n,c): M[n]=mat(n,(.85,.83,.8),.4,0,emit=c)
EM('eo',(1,.42,.06));EM('eb',(.06,.22,1));EM('em',(1,.10,.55));EM('ew',(1,.95,.85));EM('mane',(1,1,1));EM('hex',(1,.12,.38))
M['face']=mat('face',tex='face_c.jpg',nor='face_n.jpg',rough=.55); M['disc']=mat('disc',tex='disc_c.jpg',rough=.5); M['mandala']=mat('mandala',tex='mandala_c.jpg',rough=.9); M['cloth']=mat('cloth',(1,1,1),.95,0,nor='canvas_n.jpg')
X=lambda p:(870-p)/108; Z=lambda p:(862-p)/108
BR=(.50,.28,.17);BD=(.27,.15,.10);RB=(.62,.24,.12);DK=(.045,.045,.05)
b=B2()
HW=1.42;CR=.75;FX=6.95
def S(u,z,o=0): # face shell: u is distance back from the nose line, signed by side
    s=1 if u>=0 else -1; a=abs(u); F=FX+.12*sm(1.0,3.6,z)-.10*sm(2.2,1.2,z); fl=HW-CR; L=CR*pi/2
    if a<fl: p=(F,a);n=(1,0)
    elif a<fl+L: t=(a-fl)/CR; p=(F-CR+CR*math.cos(t),fl+CR*math.sin(t)); n=(math.cos(t),math.sin(t))
    else: p=(F-CR-(a-fl-L),HW); n=(0,1)
    return V((p[0]+n[0]*o,s*(p[1]+n[1]*o),z))
UB=HW-CR+CR*pi/2
U=lambda x:UB+(FX+.05-CR-x) # side position x to u
def shell(m,u0,u1,z0,z1,o,nu=40,nz=14,uvk=(.27,.42),f=None,edge=.12):
    P=[];Q=[]
    for i in range(nu):
        u=u0+(u1-u0)*i/(nu-1); P.append([S(u,z0+(z1-z0)*j/(nz-1),o(u,j/(nz-1)) if callable(o) else o) for j in range(nz)]); Q.append([(abs(u)*uvk[0],(z0+(z1-z0)*j/(nz-1))*uvk[1]) for j in range(nz)])
    b.grid(m,P,Q)
    if edge:
        for j,fl in((0,1),(nz-1,0)): b.grid(m,[[r[j],r[j]+(V((3.9,0,r[j].z))-r[j]).normalized()*edge] for r in P],flip=not fl,smooth=False)
        for r,fl in((P[0],0),(P[-1],1)): b.grid(m,[[q,q+V((-.0,-math.copysign(edge,q.y) if abs(q.y)>.1 else 0,0))] for q in r],flip=bool(fl),smooth=False)
ue=U(2.9)
b.tint=(1,1,1)
# nose sits proud of the front, brow above, dark mouth below
shell('face',-ue,ue,1.18,3.95,lambda u,t:-.02+.30*max(0,1-abs(u)/.55)**1.2*sm(.98,.55,t)*sm(.15,.24,t),121,30)
b.tint=BR
# brow band wraps the front and drops down behind the eye
b.tint=(1,1,1); shell('face',-U(4.75),U(4.75),3.15,3.96,lambda u,t:.24+.05*math.sin(t*pi),101,9,edge=.28)
for sy in(-1,1):
    def strip(pts,m,o,uv=True,glow=None): # pts: (x,z_low,z_high) plates on the flat side
        P=[];
        for x,x2,z,z2 in pts: P.append([V((x+(x2-x)*k/4,sy*(HW+o+.04*math.sin(k/4*pi)),z+(z2-z)*k/4)) for k in range(5)])
        b.grid(m,P,[[(q.x*.27,q.z*.42) for q in r] for r in P],flip=sy<0)
        for k,f in((0,0),(4,1)): b.grid(m,[[r[k],V((r[k].x,sy*(HW-.05),r[k].z))] for r in P],flip=bool(f)==(sy>0),smooth=False)
        for r,f in((P[0],1),(P[-1],0)): b.grid(m,[[q,V((q.x,sy*(HW-.05),q.z))] for q in r],flip=bool(f)==(sy>0),smooth=False)
    B_=cat([(4.78,4.78,3.15,3.96),(4.45,4.45,2.92,3.72),(4.10,4.10,2.93,3.42),(3.6,3.6,3.05,3.42),(2.95,2.95,3.10,3.55)],6); strip(B_,'face',.26)
    # cheek crescent with fret blocks
    out=cat([(2.88,3.12),(2.92,2.5),(3.15,1.95),(3.6,1.45),(4.2,1.12),(5.0,.98)],7); inn=cat([(3.38,3.08),(3.42,2.6),(3.62,2.12),(3.98,1.74),(4.5,1.50),(5.05,1.36)],7)
    b.tint=BR; strip([(o_[0],i_[0],o_[1],i_[1]) for o_,i_ in zip(out,inn)],'wood',.20)
    b.tint=BD
    for i in range(3,len(out)-3,4):
        c=(V((out[i][0],0,out[i][1]))+V((inn[i][0],0,inn[i][1])))/2; d=V((out[i+1][0]-out[i][0],0,out[i+1][1]-out[i][1])).normalized(); a=math.atan2(d.z,d.x); R=Matrix.Rotation(-a,3,'Y')
        b.box('wood',(c.x,sy*(HW+.245),c.z),(.34,.05,.26),R,.012); b.tint=BR; b.box('wood',(c.x,sy*(HW+.27),c.z),(.20,.05,.13),R,.01); b.tint=BD; b.box('ew',(c.x,sy*(HW+.297),c.z),(.10,.006,.035),R,.002)
    b.tint=(1,1,1); b.tube('ew',[V((i_[0],sy*(HW+.235),i_[1])) for i_ in inn],.012,6)
    # the eye: carved rings and a glowing pupil
    e=V((4.10,sy*(HW-.02),2.34)); n=(0,sy,0); b.tint=(1,1,1)
    b.grid('face',[[e+V((math.cos(t)*r,sy*h,math.sin(t)*r)) for r,h in((.70,.0),(.64,.10),(.56,.12),(.46,.05))] for t in np.linspace(0,2*pi,40)],[[(.52+math.cos(t)*r*.16+.12,.35+math.sin(t)*r*.2) for r in(.70,.64,.56,.46)] for t in np.linspace(0,2*pi,40)],flip=sy>0)
    b.tint=(1.0,.42,.08); b.lathe('paint',e,n,[(.05,.47),(.13,.42),(.15,.36),(.08,.32)],40); b.tint=(1,.75,.2); b.lathe('paint',e,n,[(.08,.32),(.17,.27),(.17,.22),(.10,.20)],36); b.tint=(1,1,1); b.torus('eo',e+V((0,sy*.15,0)),n,.385,.018,40,6); b.torus('ew',e+V((0,sy*.17,0)),n,.245,.016,30,6); b.lathe('ew',e,n,[(.09,.20),(.16,.15),(.19,.08),(.20,0)],24); b.tint=(.8,.1,.05); b.lathe('paint',e,n,[(.165,.125),(.20,.10),(.205,.07),(.18,.06)],20)
    # side eye-screen
    fr=[(U(6.02),1.62),(U(4.98),1.42),(U(4.86),2.95),(U(6.10),2.78)]
    def patch(m,q,o,n=10,flip=False):
        P=[[S(sy*((q[0][0]*(1-a)+q[1][0]*a)*(1-c)+(q[3][0]*(1-a)+q[2][0]*a)*c),(q[0][1]*(1-a)+q[1][1]*a)*(1-c)+(q[3][1]*(1-a)+q[2][1]*a)*c,o) for c in np.linspace(0,1,6)] for a in np.linspace(0,1,n)]
        b.grid(m,P,flip=(sy<0)); return P
    P=patch('dark',[(U(5.95),2.25),(U(5.02),2.55),(U(5.0),2.88),(U(6.0),2.72)],.035); ed=[r[0] for r in P]+P[-1][1:]+[r[-1] for r in P[::-1]][1:]+P[0][::-1][1:-1]
    b.tint=BD; b.tube('wood',[q for q in ed],.03,6,closed=True); b.tint=(1,1,1)
    ed=[]
    for a,c in zip(fr,fr[1:]+fr[:1]): ed+=[S(sy*(a[0]+(c[0]-a[0])*t),a[1]+(c[1]-a[1])*t,.05) for t in np.linspace(0,1,9)[:-1]]
    b.tube('eo',ed,.018,6,closed=True)
    # front eye slits either side of the nose
    P=patch('dark',[(.34,2.45),(1.55,2.62),(1.6,3.0),(.36,2.72)],.05); ed=[r[0] for r in P]+P[-1][1:]+[r[-1] for r in P[::-1]][1:]+P[0][::-1][1:-1]; b.tube('eo',ed,.018,6,closed=True)
    # blue lines on the brow
    for z in(3.24,3.86): b.tube('eb',[S(sy*u,z,.275) for u in np.linspace(.02,U(4.85),40)],.02,6)
    b.tube('eb',[V((4.78-.0,sy*(HW+.29),3.86))]+[V((x,sy*(HW+.29),zh-.05)) for x,_,zl,zh in B_[2:]]+[V((x,sy*(HW+.29),zl+.05)) for x,_,zl,zh in B_[::-1][:-2]],.02,6)
b.tint=(.02,.02,.02); shell('dark',-.95,.95,1.2,1.60,.03,30,4,edge=0)
b.tint=(1.0,.5,.1); b.lathe('paint',S(0,3.56,.27),(1,0,0),[(0,.34),(.05,.30),(.05,.20),(.09,.17),(.10,0)],24)
for i in range(16): t=i*pi/8; c=S(0,3.56,.30); b.add('paint',[c+V((0,math.cos(t-.13)*.30,math.sin(t-.13)*.30)),c+V((0,math.cos(t+.13)*.30,math.sin(t+.13)*.30)),c+V((.01,math.cos(t)*.42,math.sin(t)*.42)),c+V((.05,math.cos(t)*.30,math.sin(t)*.30))],[(0,1,3),(1,2,3),(2,0,3),(0,2,1)],smooth=False)
# jaw: a stepped bumper of carved teeth
b.tint=BR; shell('wood',-U(4.1),U(4.1),.72,1.22,.30,90,6,edge=.35); b.tint=BD; shell('wood',-U(4.3),U(4.3),1.16,1.30,.36,90,3,edge=.35); shell('wood',-U(4.5),U(4.5),.60,.76,.22,80,3,edge=.3)
for sy in(-1,1):
    for k in range(11):
        u=.22+k*.46; p=S(sy*u,.96,.30); q=S(sy*(u+.02),.96,.30); n=(S(sy*u,.96,1)-S(sy*u,.96,0)).normalized(); a=math.atan2(n.y,n.x); R=Matrix.Rotation(a,3,'Z')
        b.tint=(BD,(.40,.2,.1))[k%2]; b.box('wood',p+n*.03,(.10,.38,.36),R,.02); b.tint=BD; b.box('wood',p+n*.075,(.04,.26,.22),R,.01); b.tint=(1,1,1)
        for g in((-.07,.05),(.07,.05),(0,-.05)): b.box('ew',p+n*.098+R@V((0,g[0],g[1])),(.006,.075,.028),R,.002)
b.tint=(1,1,1)
def disc(x,z,r,sy,y=None,th=.14,glow=True):
    y=HW+.02 if y is None else y; c=V((x,sy*y,z)); n=(0,sy,0); b.tint=BD; b.lathe('wood',c,n,[(-.1,r),(th*.8,r),(th,r*.97),(th,r*.93),(th-.03,r*.92)],36)
    b.tint=(1,1,1); vs=[c+V((math.cos(t)*r*.94,sy*(th-.02),math.sin(t)*r*.94)) for t in np.linspace(0,2*pi,36,endpoint=False)]; f=tuple(range(36)); k=min(1,r/.75)*.47; b.add('disc',vs,[f[::-1] if sy>0 else f],[(.5+math.cos(t)*k,.5+math.sin(t)*k) for t in np.linspace(0,2*pi,36,endpoint=False)],smooth=False)
for sy in(-1,1):
    for px,py,r in((185,848,.235),(243,846,.25),(305,842,.255),(367,835,.27),(432,820,.29),(490,778,.29),(538,726,.27)): xx=min(X(px),6.25); disc(xx,Z(py)+.06,r,sy,abs(S(U(xx),1.0,.12).y))
    for i,(px,py,r) in enumerate(((632,648,.83),(630,485,.50),(727,528,.50),(765,643,.47),(686,424,.28),(787,485,.28),(826,594,.27),(732,404,.16),(832,482,.15),(868,590,.14),(884,597,.09))): disc(X(px),Z(py),r,sy,HW+.05+.03*(i%3))
# feather fan at the temple
FT=[(.75,.12,.05),(.95,.55,.08),(.55,.08,.05),(.95,.62,.12),(.7,.15,.06),(.5,.28,.12)]
for sy in(-1,1):
    for i in range(6):
        a=.32+i*.17; o_=V((X(545),sy*(HW+.34),Z(505)+.0)); d=V((math.cos(pi-a)*-1,0,math.sin(a))); d=V((math.cos(a),0,math.sin(a))); 
        b.tint=FT[i]; L=1.25-.05*i; R=Matrix.Rotation(-a,3,'Y'); b.box('paint',V((X(565),sy*(HW+.30-.02*i),3.32))+d*L*.55,(L,.10,.15),R,.03)
# crest: padded panels, scarlet at the front, plum behind
def quilt(u0,u1,v0,v1,lean,t,i):
    # u along shell, taper wider at top
    z0,zt=3.97,v1; P=[];w=(u1-u0)
    for a in np.linspace(0,1,9):
        R=[]
        for c in np.linspace(0,1,8):
            uu=(u0+w*a)+(a-.5)*w*.16*c; o=.10+lean*c; R.append(S(uu,3.97,o+.09*(1-(2*a-1)**4)*(1-(2*c-1)**4))+V((0,0,(zt-z0)*c)))
        P.append(R)
    b.tint=t; b.grid('cloth',P); b.grid('cloth',[[q+(V((4.0,0,q.z))-q).normalized()*.12 for q in r] for r in P],flip=True); b.tint=(1,1,1)
    ed=[r[0] for r in P]+P[-1][1:]+[r[-1] for r in P[::-1]][1:]+P[0][::-1][1:-1]; b.tube('em',ed,.024,7,closed=True)
tops=[4.95,5.12,4.98,5.28,5.0,5.35,4.95,5.05]; ed=[0,.62,1.25,1.95,2.85,3.75,4.55,5.2]
CL=[(.52,.02,.05),(.46,.02,.05),(.40,.022,.055),(.38,.025,.06),(.26,.03,.07),(.24,.035,.09),(.16,.035,.09)]
quilt(-.45,.45,0,5.3,.30,CL[0],0)
E_=[.47,1.2,2.0,3.0,3.75,4.55,5.25]
for sy in(-1,1):
    for i in range(len(E_)-1): a,c=E_[i]*sy,E_[i+1]*sy; quilt(min(a,c)+.02,max(a,c)-.02,0,[5.05,5.0,5.32,5.02,5.34,4.95][i],[.30,.32,.36,.28,.32,.2][i]*(1 if i<5 else 1),CL[min(6,i+1)],i)
b.tint=(.5,.4,.32); b.box('wood',(5.0,0,3.98),(4.0,2.7,.05)); b.tint=(1,1,1)
# mane: long light tubes that sweep back over the deck
MC=[(.10,.30,1),(.15,1,.45),(.95,.97,1),(.12,.55,1),(1,.55,.15),(.25,.25,1)]
for i in range(26):
    y=(i/25*2-1)*1.15; x0=rr(2.6,5.4); b.tint=MC[i%6]; h=rr(5.6,6.6); xe=rr(.0,1.0)
    C=cat([(x0,y,4.6),(x0-.25,y*1.02,5.2),(x0-1.1,y*1.0,h),(x0*.45+xe*.5-.2,y*.95,h+.45),(xe,y*.9,6.95+rr(-.35,.25))],10); b.tube('mane',[V(q) for q in C],.021,6)
b.tint=(1,1,1)
FP=[(5.3,.75),(5.3,-.75),(4.4,1.0),(4.4,-1.0),(3.5,1.05),(3.5,-1.05),(2.7,1.0),(2.7,-1.0)]
for i,(x,y) in enumerate(FP):
    zt=6.35; b.tube('black',[(x,y,4.0),(x-.12,y,zt-.1)],.022,6); c=V((x-.12,y,zt)); b.torus('black',c,(0,0,1),.10,.016,18,6); b.tube('black',[c+V((-.1,0,0)),c+V((.1,0,0))],.01,5); b.tube('black',[c+V((0,0,-.1)),c],.012,5); empty(f'fire_{i}',c+V((0,0,.03)))
# ---------------- body
b.tint=RB
x0,x1=2.95,-6.55
for sy in(-1,1):
    b.box('wood',((x0+x1)/2,sy*1.30,3.16),(x0-x1,.14,.62),bev=.02); b.box('wood',((x0+x1)/2,sy*1.32,1.06),(x0-x1,.12,.62),bev=.02); b.box('wood',(-6.3,sy*1.30,2.1),(.55,.14,1.6),bev=.02); b.box('wood',(1.7,sy*1.28,2.1),(2.4,.12,1.6),bev=.02)
b.tint=DK; b.box('matte',(-2.7,0,2.1),(7.3,2.2,1.7))
for i in range(7): 
    for sy in(-1,1): b.tint=(.09,.09,.095); x=.62-i*1.08; b.box('matte',(x,sy*1.20,2.12),(.17,.24,1.5),bev=.03)
for i in range(6):
    for sy in(-1,1):
        for d in(-.23,.23):
            x=.08-i*1.08+d; b.tint=(.055,.055,.06); b.box('matte',(x,sy*1.10,2.12),(.43,.10,1.42),bev=.02); b.tint=(1,1,1); b.box('dark',(x,sy*1.156,2.12),(.36,.01,1.32),bev=.003)
            for z in(1.6,2.1,2.6): b.lathe('rubber',(x,sy*1.158,z),(0,sy,0),[(0,.17),(.012,.165),(.004,.13),(-.0,.05),(.01,0)],20)
b.tint=(.35,.30,.26); b.box('wood',(-1.9,0,3.48),(9.6,2.74,.06)); b.tint=(1,1,1)
b.tint=(.2,.2,.2); 
for y in(-.45,.45): b.box('steel',(-.4,y,.72),(12.6,.12,.24))
b.box('steel',(-2.0,0,.62),(2.2,1.7,.10))
# rear cage
b.tint=(.42,.24,.15)
for i in range(9): z=1.2+i*.27; b.box('wood',(-6.95,0,z),(.75-.05*abs(i-4),2.5,.05),bev=.01)
for y in np.linspace(-1.2,1.2,9): b.tube('steel',[(-6.62,y,1.1),(-7.28,y,1.9),(-7.30,y,2.7),(-6.62,y,3.5)],.022,6)
b.tint=(1,1,1)
for y in(-.9,.9): b.lathe('eo',(-7.3,y,1.05),(-1,0,0),[(0,.09),(.02,.08),(.03,0)],16); empty('tail_'+('L' if y>0 else 'R'),(-7.35,y,1.05))
# hexagon tiles that thin out toward the edges
hr_=.172; dx=hr_*math.sqrt(3); dz=hr_*1.5
def hexes(x0,x1,z0,z1,p,sy):
    nz=int((z1-z0)/dz)+1; nx=int((x0-x1)/dx)+1
    for j in range(nz):
        for i in range(nx):
            x=x0-(i+.5*(j%2))*dx; z=z0+j*dz; q=.5+.5*math.sin(x*1.9+sy*.3+z*1.3)*math.sin(x*.77+1.2)+rr(-.12,.12)
            if q<p: 
                if q>p-.10:
                    b.tint=(.8,.75,.7); C=[(x+math.cos(k*pi/3+pi/6)*hr_*.93,sy*1.40,z+math.sin(k*pi/3+pi/6)*hr_*.93) for k in range(6)]; b.tube('steel',C,.014,5,closed=True)
                continue
            c=V((x,sy*1.415,z)); O=[c+V((math.cos(k*pi/3+pi/6)*hr_*.95,-sy*.035,math.sin(k*pi/3+pi/6)*hr_*.95)) for k in range(6)]; I=[c+V((math.cos(k*pi/3+pi/6)*hr_*.80,0,math.sin(k*pi/3+pi/6)*hr_*.80)) for k in range(6)]
            g=rr(.55,1); b.tint=random.choice([(1,.35,.9),(1,.25,.6),(1,.6,1.1),(1,.2,.35)]); b.tint=tuple(k*g for k in b.tint)
            vs=O+I; b.add('hex',vs,[((k+1)%6,k,k+6,(k+1)%6+6) if sy>0 else (k,(k+1)%6,(k+1)%6+6,k+6) for k in range(6)],smooth=False)
            for k in range(3): # carved star of three raised petals
                a=[c+V((0,sy*.012,0)),I[(2*k)%6]+V((0,sy*.0,0)),I[(2*k+1)%6]+V((0,sy*.028,0)),I[(2*k+2)%6]]; t=[a[0].lerp(q_,.88)+(sum(a,V())/4-a[0])*.10 for q_ in a]; b.add('hex',t,[(0,3,2,1) if sy>0 else (0,1,2,3)],smooth=False)
            b.tint=BD; b.add('wood',[q_+V((0,-sy*.004,0)) for q_ in I],[tuple(range(6))[::-1] if sy>0 else tuple(range(6))],smooth=False)
for sy in(-1,1): hexes(-.9,-6.5,3.0,3.42,.42,sy); hexes(2.7,-6.5,.60,1.32,.40,sy); hexes(-5.95,-6.55,1.55,2.8,.30,sy); hexes(.45,.1,3.0,3.42,.2,sy)
# ---------------- deck: rail trusses, booth, arrays, wheel
BM=(.62,.42,.20)
for sy in(-1,1):
    b.tint=BM
    for z in(4.35,4.05): b.tube('matte',[(1.6,sy*1.30,z),(-6.5,sy*1.30,z)],.03,7)
    for i in range(17): x=1.6-i*.5; b.tube('matte',[(x,sy*1.30,3.5),(x-.0,sy*1.30,4.35)],.022,6); 
    for i in range(8): x=.6-i*.75; b.tube('matte',[(x,sy*1.32,3.55),(x-.28,sy*1.55,4.5)],.032,7)
    b.tube('matte',[(-.2,sy*1.55,4.5),(-5.2,sy*1.55,4.5)],.032,7)
    # god's eyes on the rail
    for i in range(6):
        x=-.4-i*.95; c=V((x,sy*1.60,4.72)); 
        for k,(r,t) in enumerate(((.20,(.8,.15,.08)),(.15,(.95,.6,.08)),(.10,(.08,.45,.55)),(.05,(.7,.1,.3)))): b.tint=t; h=sy*.012*k; b.add('cloth',[c+V((r,h,0)),c+V((0,h,r)),c+V((-r,h,0)),c+V((0,h,-r)),c+V((0,h+sy*.02,0))],[((k_+1)%4,k_,4) if sy<0 else (k_,(k_+1)%4,4) for k_ in range(4)][::1],smooth=False); b.add('cloth',[c+V((r,h-sy*.01,0)),c+V((0,h-sy*.01,r)),c+V((-r,h-sy*.01,0)),c+V((0,h-sy*.01,-r))],[(0,1,2,3),(3,2,1,0)],smooth=False)
        b.tint=BM; b.tube('matte',[c+V((0,0,-.45)),c+V((0,0,.22))],.012,5)
    # line arrays
    for cx,z0,n in((-.42,3.35,10),(-6.12,3.35,9)):
        b.tint=(.09,.09,.10)
        for i in range(n):
            t=.02*(n-i-2); b.X=T((cx,sy*1.42,z0+.17+i*.345),rx=sy*t*.7); b.tint=(.10,.10,.105); b.box('matte',(0,0,0),(.86,.52,.325),bev=.03); b.tint=(.42,.41,.38); b.box('matte',(0,sy*.265,0),(.80,.02,.30),bev=.012); b.tint=(1,1,1)
            for q in(-1,1): b.box('steel',(q*.44,0,0),(.02,.30,.06),bev=.006)
            b.X=None
        b.tint=(.15,.15,.16); H=z0+n*.345
        for x in(cx-.52,cx+.52):
            for y in(1.0,1.25): b.tube('steel',[(x,sy*y,3.5),(x,sy*y,H+.35)],.025,6)
            for i in range(8): z=3.6+i*(H-3.4)/8; b.tube('steel',[(x,sy*1.0,z),(x,sy*1.25,z+(H-3.4)/8)],.012,5)
        b.box('steel',(cx,sy*1.25,H+.12),(1.15,.6,.06)); b.box('dark',(cx,sy*1.2,H+.38),(.8,.4,.34),bev=.04)
        for q in(-.25,.05,.3): b.X=T((cx+q,sy*1.45,H+.62),rx=-sy*.5); b.tint=(1,1,1); b.lathe('black',(0,0,0),(0,sy,0),[(-.16,.05),(-.14,.10),(.12,.11),(.13,.09),(.08,.0)],14); b.lathe('ew',(0,0,0),(0,sy,0),[(.085,.085),(.10,.05),(.11,0)],14); b.X=None
b.tint=(.10,.10,.11); b.box('matte',(-2.6,0,4.0),(2.6,1.0,.95),bev=.04)
for sy in(-1,1): b.box('matte',(-2.6,sy*.42,4.5),(2.6,.5,.06)); b.tint=(1,1,1); [b.box('dark',(-3.5+i*.45,sy*.45,4.57),(.38,.36,.08),bev=.012) for i in range(5)]; b.tint=(.10,.10,.11)
for x in(-.95,-4.3):
    for z in(3.85,4.45): b.box('matte',(x,0,z),(.6,1.1,.55),bev=.04)
wx,wz=-1.75,6.55; b.tint=(.52,.49,.44); n=(0,1,0)
def ring(m,r0,r1,h,n_=48):
    b.lathe(m,(wx,0,wz),n,[(-h,r0),(-h,r1),(h,r1),(h,r0),(-h,r0)],n_)
ring('matte',1.08,1.52,.07); b.tint=(.14,.12,.11); ring('steel',1.05,1.09,.09); ring('steel',1.51,1.55,.09)
b.tint=(.45,.42,.38)
for i in range(24): t=i*pi/12; 
b.tint=(1,1,1)
for sy in(-1,1):
    vs=[(wx+math.cos(t)*.98,sy*.05,wz+math.sin(t)*.98) for t in np.linspace(0,2*pi,48,endpoint=False)]; f=tuple(range(48)); b.add('mandala',vs,[f[::-1] if sy>0 else f],[(.5+math.cos(t)*.49,.5+math.sin(t)*.49) for t in np.linspace(0,2*pi,48,endpoint=False)],smooth=False)
    b.torus('em',(wx,sy*.07,wz),n,1.0,.02,48,6); b.torus('ew',(wx,sy*.09,wz),n,1.30,.012,48,5)
for i in range(12):
    t=i*pi/6+pi/12*0; L=[3.05,2.6,2.9,3.2,2.9,2.6][i%6]; 
    if 200<math.degrees(t)<340: L=1.9
    a,c=V((wx+math.cos(t)*1.05,0,wz+math.sin(t)*1.05)),V((wx+math.cos(t)*L,0,wz+math.sin(t)*L)); R=Matrix.Rotation(-t,3,'Y'); b.tint=(.42,.33,.25); b.box('wood',(a+c)/2,((c-a).length,.13,.13),R,.015); b.tint=(1,1,1)
    for sy in(-1,1): 
        for k in range(int((c-a).length/.16)): q=a+(c-a).normalized()*(.1+k*.16); b.box('ew',q+V((0,sy*.068,0)),(.035,.008,.035),R,.003)
b.tint=(.16,.14,.13)
for sx in(-1,1):
    for y in(-.55,.55): b.tube('steel',[(wx+sx*2.1,y,3.5),(wx+sx*1.38,0,wz+.75)],.045,7); b.tube('steel',[(wx+sx*.9,y,3.5),(wx+sx*1.0,0,wz-1.2)],.045,7)
    b.tube('steel',[(wx+sx*1.35,-.4,4.7),(wx+sx*1.35,.4,4.7)],.03,6)
# flag, railing at the back
b.tint=(1,1,1); b.tube('black',[(-6.6,1.2,3.5),(-6.9,1.2,7.0)],.016,5); b.tint=(.04,.04,.05); P=[[V((-6.88-.5*i/8,1.2+.06*math.sin(i*.9),6.95-.28*j-.12*i/8)) for j in(0,1)] for i in range(9)]; b.grid('cloth',P); b.grid('cloth',P,flip=True)
empty('seat',(5.95,.55,2.92)); empty('head_L',(7.25,1.0,.9)); empty('head_R',(7.25,-1.0,.9)); empty('steer',(5.6,.55,2.3))
b.make('body')
for n,(x,y) in {'FL':(3.45,1.12),'FR':(3.45,-1.12),'RL':(-3.65,1.10),'RR':(-3.65,-1.10),'RL2':(-2.25,1.10),'RR2':(-2.25,-1.10),'RL3':(-4.75,1.10),'RR3':(-4.75,-1.10)}.items(): wheel(n,x,y,.53,.34,rim=(.55,.52,.48))
bpy.context.view_layer.update()
print('TRIS',sum(len(p.vertices)-2 for o in sc.objects if o.type=='MESH' for p in o.data.polygons))
bpy.ops.wm.save_as_mainfile(filepath='/root/work/out/mayan_raw.blend')
