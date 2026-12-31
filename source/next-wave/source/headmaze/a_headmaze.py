# Head Maze (Matt Schultz and The Pier Group, 2019): a closed-eyed head 40 feet tall, thin white cloth glued over a steel lattice, a torn hole at the temple with stained glass behind it.
# The head itself comes from hm2/ (skin.py: three meshes with their places in four painted pictures). x: the head's own left, -y: forward, z up
from nwlib import *
import json,sys
from mathutils.bvhtree import BVHTree
random.seed(40);rng=np.random.default_rng(40);Z=V((0,0,1));HM=['hm0','hm1','hm2','hm3','hm3']
MEAN.update(pane=(1,1,1),sock=(1,1,1),bulb=(1,1,1),wply=(.306,.252,.19),panw=(1,1,1),hmp=(1,1,1),**{k:(1,1,1) for k in HM})
for k_ in('panw','pane','sock','bulb','wply','hm0','hm1','hm2','hm3','hmp'):mm(k_,(1,1,1),.7)
D=np.load('hm2/closed.npz');G=lambda p:np.stack([p[...,1],-p[...,0],p[...,2]],-1);P=G(D['P']);F=[tuple(map(int,f)) for f in D['F']];C0=V((0,1.5,4.5))
def grp(q):
    global P
    n=len(P);P=np.r_[P,G(q)];return list(range(n,n+len(q)))
H,J,N1,N2,JX=[grp(D[k]) for k in('H','J','N1','N2','JX')]
if NEAR:H,J,N1,N2=H[::3],J[::3],N1[::3],N2[::3]
src=open('hm/solve.py').read();exec(src[src.index('def view'):src.index('v0=[]')])
sys.path.insert(0,os.path.abspath('hm'));from pts import PP
cam=json.load(open('hm2/cam2.json'));TF=TS=BVHTree.FromPolygons([tuple(p) for p in P],F)
def ray(k,p,T=TF):
    o,R,U,W,f=view(cam[k]);d=W+R*(p[0]-PP[k][0])/f-U*(p[1]-PP[k][1])/f;q=T.ray_cast(tuple(G(o)),tuple(G(d)));return (q[0],q[1],V(G(d)).normalized())
b=K();S_=K();NB={}
def sk(m,vs,fs,uv,nr,ti):
    S_.tint=(1,1,1);S_.add(m,[tuple(v) for v in vs],fs,uv,True);TI=S_.t[m];M=MEAN[m]
    for i,t in enumerate(ti):TI[len(TI)-len(vs)+i]=tuple(min(2,max(0,t[j])/M[j]) for j in range(3))
    NB.setdefault(m,[]).extend([tuple(n) for n in nr])
# ---- the cloth
Q_=np.load(f'hm2/skin_{LOD}.npz')
for k in range(5):
    if f'V{k}' not in Q_:continue
    v,n,f,u,c=(Q_[a+str(k)] for a in 'VNFUC');u=np.stack([u[:,0],1-u[:,1]],-1);u=u if HQ else (np.clip(u,.004,.996)+np.array([(0,0),(1,0),(0,1),(1,1),(1,1)][k]))/2;v,n=G(v),G(n);sk(HM[k] if HQ else 'hmp',v,[tuple(map(int,t)) for t in f],[tuple(x) for x in u],n,np.ones_like(v))
if not FARL:  # the dark inside
    v=G(D['Vs']);f=D['Ts'][:,[0,2,1]];nn=np.zeros_like(v);fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
    for i in range(3):np.add.at(nn,f[:,i],fn)
    nn/=np.linalg.norm(nn,axis=1)[:,None]+1e-9;sk('sock',v,[tuple(map(int,t)) for t in f],[(0,0)]*len(v),nn,[(.030,.027,.031)]*len(v))
# ---- torn edge of the hole and the gap: cloth rolled round the wire
def hem(L,r,c):
    if FARL:return
    Q=[V(P[i]) for i in L];n=pick(7,3,3);vs=[];fs=[];nr=[];ti=[];N=len(Q)
    for i,p in enumerate(Q):
        d=(Q[(i+1)%N]-Q[i-1]).normalized();a=d.orthogonal().normalized();e=d.cross(a);rr_=r*rng.uniform(.6,1.5)
        for j in range(n+1):t=2*pi*j/n;g=a*math.cos(t)+e*math.sin(t);vs.append(np.array(p+g*rr_*(1+.25*math.sin(3*t+i))));nr.append(tuple(g));ti.append(np.array(c)*rng.uniform(.7,1.1))
    for i in range(N):
        for j in range(n):a,e=i*(n+1)+j,((i+1)%N)*(n+1)+j;fs.append((a,a+1,e+1,e))
    sk('sock',vs,fs,[(0,0)]*len(vs),nr,ti)
hem(H,.028,(.50,.47,.53));hem(J,.028,(.42,.40,.46))
for n in(N1,N2):
    q=[V(P[i]) for i in n];c=sum(q,V((0,0,0)))/len(q);q=[p+V((0,.05,.03)) for p in q];w=c+V((0,.55,.4));b.tint=(.030,.022,.030)
    for i in range(len(q)):b.add('flat',[q[i],q[(i+1)%len(q)],w],[(0,1,2),(2,1,0)],None,False)
if not FARL:  # rags along the tear, some hanging in
    for L,q in((H,20),(J,26)):
        for _ in range(q if HQ else q//3):
            i=rng.integers(len(L));p=V(P[L[i]]);d=(V(P[L[(i+3)%len(L)]])-p).normalized();w=rng.uniform(.05,.15);l=rng.uniform(.06,.24);o=(C0-p).normalized()*.35-Z*rng.uniform(.4,1);o.normalize();a=[p-d*w,p+d*w,p+d*w*.6+o*l*.6,p+o*l+d*rng.normal(0,.05),p-d*w*.7+o*l*.5];c=np.array((.60,.57,.64))*rng.uniform(.4,.8);x=V((0,0,0))+d.cross(o);x.normalize()
            for g in(1,-1):sk('sock',[np.array(v)+np.array(x)*.002*g for v in a],[(0,1,2,3,4)[::g]],[(0,0)]*5,[tuple(x*g)]*5,[c]*5)
# ---- the stained glass, half a step inside the tear: panels traced from photo D
GL=[((706,297),(755,273),(760,354)),((703,266),(750,279),(706,296)),((706,300),(760,356),(736,392)),((737,222),(754,218),(754,262)),((753,264),(803,225),(792,312)),((803,225),(818,248),(793,311)),((818,250),(794,312),(848,372)),((794,315),(848,374),(827,402)),((820,250),(872,314),(850,374)),((845,222),(895,263),(872,314)),
 ((895,265),(873,322),(937,365)),((895,263),(945,308),(937,365)),((874,328),(937,367),(934,440)),((870,325),(848,375),(903,437)),((857,398),(903,437),(868,455)),((975,245),(946,308),(1004,357)),((945,308),(1004,357),(937,366)),((1004,358),(938,368),(982,405)),((938,369),(982,408),(975,448)),((936,370),(935,440),(972,447)),((884,178),(922,203),(900,262)),((922,203),(933,230),(900,263)),((933,230),(958,250),(946,305)),((1010,293),(1036,386),(1008,360)),
 ((985,408),(1040,398),(1040,440)),((985,412),(1038,442),(1030,490)),((985,412),(1029,489),(1000,455)),((768,357),(740,397),(780,478)),((768,357),(828,403),(780,478)),((828,403),(826,520),(856,500)),((830,406),(868,455),(858,480)),((738,400),(780,482),(745,500)),((745,500),(780,482),(755,545)),((780,482),(805,535),(770,575)),((755,545),(780,482),(772,575)),((805,537),(821,556),(800,585)),((805,537),(800,585),(775,570)),((805,535),(822,526),(802,505))]
WG=[(.62,.62,.68),(.40,.41,.50),(.16,.16,.21),(.70,.68,.64)];CG=[(.01,.17,.14),(.005,.10,.42),(.01,.26,.34),(.58,.012,.10),(.42,.01,.17),(.66,.045,.02),(.72,.20,.01),(.80,.47,.04),(.04,.035,.30),(.24,.04,.24),(.05,.24,.04)]
TH=TF;IN=.24;ND={}
def gpt(q):
    k=(round(q[0]/7),round(q[1]/7))
    for a in ND:
        if math.dist(ND[a][0],q)<7.5:return ND[a][1]
    r=ray('D',q,TH)
    if r[0] is None:return None
    p=r[0]+r[2]*(IN/max(.45,-r[2].dot(r[1])));ND[k]=(q,p);return p
def split(t,mx,d=0):
    a,bb,c=t;ar=(bb-a).cross(c-a).length/2
    if ar<mx*rng.uniform(.5,1.6) or d>6:return[t]
    e=[(bb-a).length,(c-bb).length,(a-c).length];i=e.index(max(e));a,bb,c=((a,bb,c),(bb,c,a),(c,a,bb))[i];m=a.lerp(bb,rng.uniform(.32,.68));return split((a,m,c),mx,d+1)+split((m,bb,c),mx,d+1)
FRM=(.30,.29,.34);bars=set();np_=0
for gi,t in enumerate(GL):
    q=[gpt(x) for x in t]
    if None in q:print('glass missed',gi);continue
    a,bb,c=q;n=(bb-a).cross(c-a)
    if n.length<1e-4:continue
    n.normalize()
    if n.dot(a-C0)<0:bb,c=c,bb;n=-n
    m=(a+bb+c)/3;warm=gi in(27,28,29,30);cool=gi in(8,10,12,13,21,31,32,33,34)
    b.tint=(.30,.29,.35) if not FARL else (.07,.068,.085);b.add('flat',[a-n*.006,bb-n*.006,c-n*.006],[(0,1,2)],[(a.x,a.z),(bb.x,bb.z),(c.x,c.z)],False)
    if not FARL:b.tint=(.05,.045,.05);b.add('flat',[a-n*.02,c-n*.02,bb-n*.02],[(0,1,2)],None,False)
    for x,y,z in split((a,bb,c),pick(.055,.12,.45)):
        g=(x+y+z)/3;s=pick(.80,.86,.92);col=rng.random()
        cc=(CG[rng.choice([5,6,7,7,0,3])] if warm else CG[rng.choice([0,1,1,2,8,3])] if cool else CG[rng.integers(len(CG))]) if col<(.55 if warm else .36) else WG[rng.integers(4)];cc=np.array(cc)*rng.uniform(.8,1.1)
        b.tint=tuple(cc);b.add('pane' if max(cc)>2.2*min(cc) else 'panw',[g+(x-g)*s+n*.006,g+(y-g)*s+n*.006,g+(z-g)*s+n*.006],[(0,1,2)],[(0,0),(1,0),(0,1)],False);np_+=1
        if HQ and rng.random()<.0:pass
    for x,y in((a,bb),(bb,c),(c,a)):bars.add(tuple(sorted((tuple(round(v,3) for v in x),tuple(round(v,3) for v in y)))))
print('panes',np_,'bars',len(bars))
EX=[((754,218),(803,224)),((753,264),(754,218)),((792,312),(768,357)),((820,250),(845,222)),((872,314),(845,222)),((884,178),(900,262)),((900,262),(945,306)),((958,250),(975,245)),((1004,357),(1036,386)),((982,406),(985,455)),((845,222),(851,200)),((851,200),(884,200)),((851,200),(835,192)),((780,480),(828,403)),((805,535),(812,420)),((1008,360),(985,408)),((857,398),(848,374)),((868,455),(858,480)),((903,437),(934,440))]
for x,y in EX:
    x,y=gpt(x),gpt(y)
    if x is not None and y is not None:bars.add(tuple(sorted((tuple(round(v,3) for v in x),tuple(round(v,3) for v in y)))))
for x,y in bars:
    x,y=V(x),V(y);n=TF.find_nearest((x+y)/2)[1]
    if (x-y).length<.03:continue
    b.tint=tuple(v*rng.uniform(.7,1.25) for v in FRM);b.bar('iron' if 0 else 'frame',x,y,.040 if HQ else .05,.055,up=n)
# a second curved row of glass deeper in, half seen through the open triangles
# ---- rooms of plywood inside, on a steel frame
PLY=(.46,.30,.135);STD=(.36,.24,.12);BLK=(.035,.034,.038)
def wall(o,x,y,w,h,t=PLY,m='wply'):
    o,x,y=V(o),V(x),V(y);n=x.cross(y)
    nx=max(1,round(w/1.22))
    for i in range(nx):
        b.tint=vary(t,.10);a=o+x*(w*i/nx+.004);c=o+x*(w*(i+1)/nx-.004);b.add(m,[a,c,c+y*h,a+y*h],[(0,1,2,3),(3,2,1,0)] if not FARL else [(0,1,2,3),(3,2,1,0)],[(0,0),(0,1.2),(h,1.2),(h,0)]*1,False)
        if not FARL:
            for j in(0,.5):b.tint=vary(STD,.15);p=o+x*(w*(i+j)/nx+.02)+n*.045;b.bx('wood',p+y*h/2,(.04,.09,h),frame((0,0,0),x,y).to_3x3())
Xa,Xb,Ya,Yb=-2.9,3.0,-1.2,4.6  # the room
if not FARL or 1:
    wall((Xb,Ya,.0),(0,1,0),Z,Yb-Ya,8.8);wall((Xb,Yb,.0),(-1,0,0),Z,Xb-Xa,8.6);wall((Xa,Yb,0),(0,-1,0),Z,Yb-Ya,8.6);wall((Xa,Ya,0),(1,0,0),Z,Xb-Xa,8.6)
if not FARL:
    b.tint=BLK
    for x,y in((4.9,2.6),(4.9,5.6),(4.4,7.2),(-4.0,7.0),(0,7.8)):b.bar('frame',(x,y,0),(x,y,6.5 if abs(x)>1 else 6.2),.09,.09)
    for z in(4.6,5.62,6.3):b.bar('frame',(4.9,2.6,z),(4.9,5.6,z),.09,.09);b.bar('frame',(4.9,5.6,z),(4.4,7.2,z),.08,.08);b.bar('frame',(4.4,7.2,z),(0,7.8,z),.06,.06);b.bar('frame',(-4.0,7.0,z),(0,7.8,z),.06,.06)
    for x0,y0,z0,x1,y1,z1 in((4.9,2.6,5.62,4.9,3.3,6.3),(4.9,2.6,5.62,4.9,3.3,4.6),(4.9,5.6,5.62,4.9,4.9,6.3),(4.9,5.6,5.62,4.9,4.9,4.6)):b.bar('frame',(x0,y0,z0),(x1,y1,z1),.07,.07)
    wall((4.6,2.3,3.9),(0,1,0),Z,5.0,2.8,(.52,.33,.10))
    # bare lattice across the gap
    up=[V(P[JX[i]]) for i in range(0,13)];lo=[V(P[JX[i]]) for i in range(len(JX)-1,12,-1)];mid=[]
    for i in range(2,17):
        t=i/18;a=up[min(int(t*len(up)),len(up)-1)];c=lo[min(int(t*len(lo)),len(lo)-1)];o=(a+c)/2;o=o+(o-C0).normalized()*rng.uniform(.1,.7);mid.append((a,o,c))
    for i,(a,o,c) in enumerate(mid):
        b.tint=(.10,.095,.09)
        for x,y in((a,o),(o,c))+(((o,mid[i+1][1]),(o,mid[i+1][0 if i%2 else 2])) if i+1<len(mid) else ()):b.tube('iron',[x,y],pick(.011,.014,.01),pick(6,3,3),cap=False)
# the foot of the skin does not quite reach the dust
if not FARL:
    ring=[V(G(q)) for q in D['g']]
    for i in range(len(ring)):
        if i%2:continue
        p=ring[i];o=V((p.x-C0.x,p.y-C0.y,0)).normalized();b.tint=(.09,.085,.08);p=V((p.x,p.y,0))+o*.10;b.tube('iron',[p-Z*.1,p+Z*rng.uniform(.10,.2)],.011,pick(6,3,3))
# ---- lamps on poles, a string of flags, fences
POLE=[(-7.0,-9.6),(-12.4,-1.0),(5.2,-11.2),(13.2,6.6)];LMP=[]
for i,(x,y) in enumerate(POLE):
    o=V((x,y,0));a=math.atan2(C0.y-y,C0.x-x);d=V((math.cos(a),math.sin(a),0));s=V((-d.y,d.x,0));b.tint=BLK;h=2.75
    b.tube('frame',[o,o+Z*h],.028 if not FARL else .04,pick(12,5,3),cap=False);b.bar('frame',o-s*.95,o+s*.95,.05,.05)
    if not FARL:b.bar('frame',o-d*.5,o+d*.5,.05,.05);b.bar('frame',o-s*.35+Z*.02,o+Z*.42,.03,.03);b.bar('frame',o+s*.35+Z*.02,o+Z*.42,.03,.03)
    b.bar('frame',o+Z*(h-.02)-s*.42,o+Z*(h-.02)+s*.42,.045,.045)
    for sx,sz in((-.34,.27),(.34,.27),(-.34,-.28),(.34,-.28)):
        c=o+Z*(h+sz)+s*sx;t=(V((C0.x+rng.uniform(-3,3),C0.y+rng.uniform(-3,3),5.5+rng.uniform(-3,3)))-c).normalized();b.tint=BLK
        b.lathe('frame',c-t*.10,t,[(0,0),(0,.075),(.05,.105),(.18,.11),(.185,.118),(.20,.118),(.20,.10)],pick(20,8,5));b.tint=[(.10,.22,1),(.05,.8,.85),(.35,.10,1),(.08,1,.35)][(i+(sz>0)*2)%4];b.lathe('bulb',c+t*.085,t,[(0,0),(0,.10)][::-1] if 0 else [(0,.10),(.006,0)],pick(20,8,5))
        if HQ:
            b.tint=BLK;b.tube('frame',[c+s*.125+t*0,c+s*.125-Z*sz*.35,c-s*.125-Z*sz*.35,c-s*.125],.010,6);b.tint=(.03,.03,.03);b.rope([c-t*.1,c-t*.16-Z*.12,o+Z*(h-.05)],.008,0,m='frame')
def flags(a,c,n):
    a,c=V(a),V(c);L=(c-a).length;k=pick(24,8,3);pt=lambda t:a.lerp(c,t)-Z*.34*4*t*(1-t);b.tint=(.6,.6,.58)
    if FARL:return
    b.tube('flat',[pt(i/k) for i in range(k+1)],.006,pick(5,3,3),cap=False);d=(c-a).normalized()
    for i in range(int(L/.42)):
        t=(i+.5)*.42/L;p=pt(t);b.tint=[(.62,.02,.03),(.75,.75,.74),(.03,.06,.34)][i%3];w=V((-d.y,d.x,0))*rng.uniform(-.07,.07);b.add('flat',[p-d*.10,p+d*.10,p-Z*.24+w],[(0,1,2),(2,1,0)],None,False)
p=[V((x,y,1.25)) for x,y in POLE];flags(p[0],p[1],0);flags(p[0],p[2],0)
def fence(o,a,L=2.3,h=1.08):
    d=V((math.cos(a),math.sin(a),0));o=V(o);b.tint=(.33,.33,.35);r=.019;t=o+d*L
    if FARL:return
    b.tube('steel',[o+Z*.06,o+Z*h,t+Z*h,t+Z*.06],r,pick(8,4,3));b.tube('steel',[o+Z*.22,t+Z*.22],.013,pick(6,3,3),cap=False);s=V((-d.y,d.x,0))
    n=pick(17,11,0)
    for i in range(1,n):b.tube('steel',[o+d*L*i/n+Z*.22,o+d*L*i/n+Z*h],.0065,pick(5,3,3),cap=False)
    for q in(o+d*.15,t-d*.15):b.bar('steel',q-s*.32+Z*.02,q+s*.32+Z*.02,.045,.012)
fence((6.95,-3.3,0),.15);fence((6.9,.9,0),.05);fence((9.3,-3.0,0),1.45)
# ---- the hands it never got: fingers of bare lattice, lying behind
def finger(o,a,L,r,bend,sd):
    rg=np.random.default_rng(sd);d=V((math.cos(a),math.sin(a),0));s=V((-d.y,d.x,0));n=pick(13,8,5);k=pick(8,6,4);R=[]
    for i in range(n+1):
        t=i/n;c=V(o)+d*L*t+s*bend*t*t;q=r*(.72+.28*math.sin(t*9.0+.8))*(1-.55*max(0,t-.7)/.3);R.append([c+(s*math.cos(2*pi*(j+.5*(i%2))/k)*q*rg.uniform(.9,1.1)+Z*math.sin(2*pi*(j+.5*(i%2))/k)*q*rg.uniform(.9,1.1))+Z*(r*.94) for j in range(k)])
        for p in R[-1]:p.z=max(.02,p.z)
    b.tint=(.12,.115,.11);w=pick(.010,.013,.022);m=pick(5,3,3);E=[]
    for i in range(n+1):
        for j in range(k):
            E.append((R[i][j],R[i][(j+1)%k]))
            if i<n:
                E.append((R[i][j],R[i+1][j]))
                if not FARL:E.append((R[i][j],R[i+1][(j+(1 if i%2 else -1))%k]))
    for x,y in E:b.tube('iron',[x,y],w,m,cap=False) if not FARL else B.tube(b,'iron',[x,y],w,3,cap=False)
finger((2.4,12.0,0),.62,5.6,.62,.7,1);finger((-3.8,12.2,0),1.05,5.0,.60,-.5,2);finger((-1.6,13.2,0),.85,4.4,.5,.3,3)
b.tint=(.42,.10,1);b.ball('bulb',ray('D',(935,215),TH)[0]+V((-.35,.2,-.15)),.055,pick(12,6,4))
print('SIZE',P[:,0].min().round(2),P[:,0].max().round(2),P[:,1].min().round(2),P[:,1].max().round(2),P[:,2].max().round(2))
e=empty('headmaze');os_=S_.make('body2',parent=e)
for o in os_:o.data.normals_split_custom_set_from_vertices(NB[o.data.materials[0].name.split('.')[0]])
b.make('body',parent=e)
t={o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in sc.objects if o.type=='MESH'};print('TRIS headmaze',LOD,sum(t.values()),t);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'out/headmaze_{LOD}.blend'))
