# ================================================================ cockpit, as in the photo of the pilots' seats: cream walls and posts, dark panel, control column. Seen from the driver's seat
b.tilt=True; CRM=(.86,.83,.72); PO=V((0,0,0))
SW=[[(-2.56,8.97),(-2.73,9.38),(-3.01,9.38),(-3.13,8.91)],[(-3.19,8.89),(-3.1,9.40),(-3.51,9.41),(-3.72,8.86)]]
def inpoly(q,x,z):
    s=[]
    for (a,c),(d,e) in zip(q,q[1:]+q[:1]): s.append((d-a)*(z-c)-(e-c)*(x-a)); 
    return all(v>=0 for v in s) or all(v<=0 for v in s)
CX=np.linspace(-.95,-4.7,94); za=[8.05]+list(np.linspace(8.72,9.62,31)); 
def cang(x): 
    T=float(JS.T_(x)); L_=[]
    for z in za: L_.append(Az(x,min(z,T-.02)))
    a=L_[-1]; return L_+[a+(pi/2-a)*(i+1)/5 for i in range(5)]
CR=[cang(x) for x in CX]
for sd in(1,-1):
    G_=[];Nn=[];nv=len(CR[0])
    for x,A in zip(CX,CR):
        for a in A: n=N(x,a); p=P(x,a)-n*.085; p[2]=max(p[2],8.02); p[1]=max(p[1],0); G_.append(m2(p,sd)); Nn.append(tuple(-c for c in m2(n,sd)))
    F=[]
    for i in range(len(CX)-1):
        for j in range(nv-1):
            c=[P(CX[i+q],CR[i+q][j+w]) for q in(0,1) for w in(0,1)]; m_=sum(c)/4; 
            if any(inpoly(q,m_[0],m_[2]) for q in SW): continue
            if 8.87<m_[2]<9.52 and .0<=m_[1]<1.58 and m_[0]>-2.75: continue
            f=(i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1); vs=[V(G_[k]) for k in f]
            if (vs[2]-vs[0]).cross(vs[3]-vs[1]).length<1e-6: continue
            F.append(f if (vs[2]-vs[0]).cross(vs[3]-vs[1]).dot(V(Nn[f[0]]))>0 else f[::-1])
    b.tint=CRM; b.add('jetcock',G_,F,nor=Nn)
    def ins(x,z,o=.10): a=Az(x,z); return V(m2(P(x,a)-N(x,a)*o,sd))
    # straight posts and rails, broad and flat as in the photo, with a dark rubber seal and screws along them
    def beam(A,D,wd,dp,nn,m='jetcock',t=CRM,bv=.022,ext=.03):
        A=V(A); D=V(D); dd=(D-A).normalized(); n=V(nn); n=(n-dd*n.dot(dd)).normalized(); b.tint=t; b.bar(A-dd*ext,D+dd*ext,wd,dp,m,up=tuple(n),bev=bv); return A,D,dd,n
    def seal(cs,nn): # thin dark line on the glass side of a frame
        for A,D in zip(cs,cs[1:]+cs[:1]): beam(A,D,.030,.030,nn,'jetblk',(.03,.03,.032),.004,.0)
    for q in SW:
        nn=tuple(-c for c in m2(N(sum(p[0] for p in q)/4,Az(sum(p[0] for p in q)/4,9.14)),sd)); cs=[ins(x,z,.10) for x,z in q]
        beam(cs[0],cs[3],.13,.10,nn); beam(cs[1],cs[2],.12,.10,nn)
        A,D,dd,n=beam(cs[0],cs[1],.115,.12,nn,ext=.05); b.tint=(.30,.29,.26)
        beam(cs[3],cs[2],.115,.12,nn,ext=.05)
        for k in range(5): b.lathe('jetsteel',A+(D-A)*(.12+.19*k)+n*.062,n,[(0,.008),(.003,.006),(.003,0)],6)
        m_=sum(cs,V())/4; seal([c+(m_-c).normalized()*.085 for c in cs],nn)
    def fi(y,z,o=.10): x=onhull(y,z); a=Az(x,z); return V(m2(P(x,a)-N(x,a)*o,sd))
    q=[(.045,8.90),(1.60,8.86),(1.42,9.50),(.045,9.53)]; cs=[fi(*p) for p in q]; nn=(-1,-.25*sd,-.35)
    beam(cs[0],cs[1],.16,.12,nn,ext=.05); beam(cs[3],cs[2],.15,.13,nn,ext=.05); A,D,dd,n=beam(cs[1],cs[2],.17,.12,nn,ext=.05)
    for k in range(5): b.tint=(.30,.29,.26); b.lathe('jetsteel',A+(D-A)*(.12+.19*k)+n*.062,n,[(0,.008),(.003,.006),(.003,0)],6)
    if sd>0: beam((cs[0][0],0,cs[0][2]),(cs[3][0],0,cs[3][2]),.15,.12,(-1,0,-.35),ext=.05)
    m_=sum(cs,V())/4; seal([c+(m_-c).normalized()*.10 for c in cs],nn)
    b.tint=CRM
    b.tint=(.52,.50,.43); b.bar((-2.3,sd*1.62,8.52),(-4.6,sd*1.95,8.52),.42,.10,'jetcock',bev=.02); b.bar((-2.3,sd*1.50,8.25),(-4.6,sd*1.80,8.25),.10,.55,'jetcock',bev=.01)
    for x in(-2.9,-3.5): b.tint=(.05,.05,.05); b.box('jetblk',(x,sd*(1.405-(x+2.9)*.13),8.32),(.24,.012,.16),Matrix.Rotation(-sd*.13,3,'Z'),.003)
b.tint=(.40,.36,.27); b.fan('jetcock',[(-1.2,-1.7,8.03),(-1.2,1.7,8.03),(-4.7,1.9,8.03),(-4.7,-1.9,8.03)],(-3,0,5)); b.tint=(.42,.41,.37); b.fan('jetcock',[(-4.7,-2.2,8.0),(-4.7,2.2,8.0),(-4.7,1.9,9.6),(-4.7,.9,10.2),(-4.7,-.9,10.2),(-4.7,-1.9,9.6)],(-9,0,9))
RP=Matrix.Rotation(.18,3,'Y'); PN=RP@V((-1,0,0)); PU=RP@V((0,0,1)); PC=V((-2.28,0,8.52))-V((.0,0,0)); pp=lambda y,h,o=.034:PC+V((0,y,0))+PU*h+PN*o
b.tint=(.026,.026,.028); b.bar((-2.14,-1.36,8.83),(-2.14,1.36,8.83),.50,.045,'jetblk',bev=.02) # glare shield, straight in the middle, arched over each pilot's dials
for y0 in(-.62,.62):
    A_=[V((-2.36,y0+.50*math.cos(t),8.775+.115*math.sin(t))) for t in np.linspace(pi,0,13)]
    for p,q in zip(A_,A_[1:]): b.bar(p,q,.17,.022,'jetblk',up=(0,-(q-p)[2],(q-p)[1]),bev=.006)
b.tint=(.050,.055,.062); b.box('jetblk',(-2.40,0,8.80),(.07,.62,.115),None,.012)
for k in range(9): b.tint=(.020,.022,.026); b.box('jetglass',(-2.438,-.26+k*.065,8.818),(.008,.048,.034),None,.002); b.tint=(.45,.45,.43); b.lathe('jetsteel',(-2.436,-.26+k*.065,8.772),(-1,0,0),[(0,.011),(.018,.009),(.018,0)],8)
b.tint=(.105,.115,.130); b.box('jetblk',PC,(.06,2.6,.56),RP,.01)
for y in(-1.0,-.33,.33,1.0): b.tint=(.06,.065,.075); b.box('jetblk',pp(y,0,.032),(.006,.008,.52),RP,.001)
def dial(y,h,r,face): # a round instrument: rim, black face, white scale and hand; without face the empty hole it left, as in the photo
    c=pp(y,h); b.tint=(.17,.18,.195); b.tube('jetsteel',[c+V((0,1,0))*(r*math.cos(t))+PU*(r*math.sin(t))+PN*.006 for t in np.linspace(0,2*pi,17)[:-1]],.0065,5,closed=True)
    b.tint=(.006,.006,.007); b.lathe('jetblk',c+PN*.001,PN,[(.002,r),(.002,0)],16)
    if not face: return
    b.tint=(1,1,1)
    for k in range(11):
        t=-.75*pi+k*.15*pi+pi/2; d=V((0,1,0))*math.cos(t)+PU*math.sin(t); b.bar(c+d*r*.74+PN*.0045,c+d*r*.92+PN*.0045,.005 if k%5 else .009,.002,'jetlamp',up=tuple(PN),bev=0)
    t=rr(-.7*pi,.7*pi)+pi/2; d=V((0,1,0))*math.cos(t)+PU*math.sin(t); b.bar(c-d*r*.2+PN*.006,c+d*r*.70+PN*.006,.008,.002,'jetlamp',up=tuple(PN),bev=0)
for y0 in(-.665,.665):
    for i in range(4):
        for j in range(2): dial(y0+(i-1.5)*.150,.125-j*.150,.060,(i+j*3+(y0>0))%4!=1)
    for i in range(3): dial(y0+(i-1)*.12,-.155,.042,i==1)
for i in range(4):
    for j in range(3): dial((i-1.5)*.125,.150-j*.120,.044,(i*2+j)%5!=3)
for y,h,e_ in((.93,-.12,-.05),(-.40,.10,-.10),(.52,-.03,.13),(-.86,-.02,.06),(.40,-.10,-.06),(.76,.12,.10)): # wires that hang out where instruments were taken
    for k in range(3): b.tint=[(.55,.42,.03),(.45,.05,.03),(.50,.50,.48)][k]; q=k*.012; b.rod([pp(y+q,h),pp(y+q+e_*.3,h-.02,.09),pp(y+q+e_*.7,h-.10-.02*k,.10),pp(y+q+e_,h-.17-.03*k,.05)],.0042,m='jetrub',n=4)
b.tint=(.10,.11,.13); b.box('jetblk',(-2.82,0,8.34),(1.05,.46,.52),Matrix.Rotation(.20,3,'Y'),.03)
for i in range(4): b.tint=(.55,.55,.53); b.bar((-2.84,-.13+i*.087,8.56),(-2.70,-.13+i*.087,8.74),.035,.02,'jetsteel',up=(0,1,0)); b.box('jetsteel',(-2.70,-.13+i*.087,8.76),(.05,.06,.04),None,.01)
for i in range(18): b.tint=random.choice([(.6,.6,.58),(.5,.08,.05),(.55,.40,.08),(.2,.2,.2)]); b.box('jetsteel',(rr(-3.22,-2.95),rr(-.19,.19),8.52),(.025,.02,.03),None,.003)
for sd in(1,-1): # columns, seats, headset hook
    y=sd*.56; b.tint=(.30,.31,.33); b.rod([(-2.55,y,8.03),(-2.58,y,8.12),(-2.72,y,8.62)],.045,m='jetsteel',n=10); b.tint=(.50,.48,.40); b.lathe('jetcock',(-2.55,y,8.03),Z_,[(0,.17),(.05,.15),(.09,.07)],16)
    if sd<0: b.tint=(.03,.03,.033); b.box('jetblk',(-2.76,y,8.66),(.08,.13,.10),Matrix.Rotation(-.35,3,'Y'),.02); b.rod([(-2.80,y-.20,8.80),(-2.80,y-.21,8.70),(-2.80,y-.14,8.62),(-2.79,y,8.64),(-2.80,y+.14,8.62),(-2.80,y+.21,8.70),(-2.80,y+.20,8.80)],.017,m='jetblk',n=7)
    b.tint=(.07,.08,.10)
    if sd<0: b.box('jetblk',(-3.62,y,8.42),(.52,.50,.12),None,.05); b.box('jetblk',(-3.92,y,8.80),(.12,.48,.72),Matrix.Rotation(-.12,3,'Y'),.05); b.box('jetblk',(-3.98,y,9.24),(.09,.26,.18),None,.04); b.tint=(.25,.25,.26); b.box('jetsteel',(-3.62,y,8.20),(.30,.30,.34),None,.02)
b.tint=(.09,.095,.10); b.box('jetblk',(-3.35,0,9.86),(1.0,.62,.05),Matrix.Rotation(-.10,3,'Y'),.02)
for i in range(6):
    for j in range(5): b.tint=random.choice([(.5,.5,.48),(.4,.4,.4),(.5,.35,.08)]); b.lathe('jetsteel',(-3.75+i*.15,-.22+j*.11,9.835-.10*(i*.15-.4)),(0,0,-1),[(0,.010),(.022,.008),(.022,0)],5)
# the captain's yoke turns with the wheels: its own small object
st_=bpy.data.objects['steer']; pw=V((-2.78+SH,.56,8.70+TH*2.78)); st_.location=pw; axv=V((-.93,0,.37)).normalized(); st_.rotation_euler=axv.to_track_quat('Z','Y').to_euler(); bb=b; b=J(); b.tilt=False
b.tint=(.03,.03,.033); b.box('jetblk',(0,0,.02),(.12,.16,.07),None,.02)
UPL=st_.rotation_euler.to_matrix().inverted()@V((0,0,1)); UPL.z=0; UPL.normalize(); SDL=V((0,0,1)).cross(UPL)
b.rod([SDL*q+UPL*w+Z_*.02 for q,w in((-.20,.13),(-.215,.03),(-.15,-.06),(-.05,-.02),(.05,-.02),(.15,-.06),(.215,.03),(.20,.13))],.017,m='jetblk',n=8); b.tint=(.5,.5,.5); b.box('jetsteel',Z_*.06,(.06,.05,.006),None,.002)
b.make('yoke',parent=st_); b=bb
