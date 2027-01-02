# The Trojan Horse taken apart so that it can burn: every panel, every stick of its frame and the cart as single pieces, when each of them
# catches fire, and how it falls (worked out once with a physics engine). Corners as in showcase/art/source/a_horse.py.
# Writes trojan.json (numbers about pieces) and trojan.bin. Axes as on the page: x across, y up, the head looks along +z.
import numpy as np,math,json,random,re,gzip,sys
import mujoco
random.seed(7);rng=np.random.default_rng(7);V=lambda *a:np.array(a,float)
K=59.5;DK=1050;src=open('source/art/source/a_horse.py').read()
W=lambda x,y,w:V(w,(1185-y)/K,(x-500)/K);C={};P=[]
def c(n,x,y,w):C[n]=W(x,y,w)
def f(*n):
    for i in range(1,len(n)-1):P.append((n[0],n[i],n[i+1]))
exec(src[src.index("c('rumpT'"):src.index('MID=[')]);exec(src[src.index('MID=['):src.index('SEG=set()')])
ZD=(1185-DK)/K+.02;mi=lambda v:v*V(-1,1,1)
# bones: what moves together while it still hangs together
BN=['cart','torso','neck','fUL','fUR','fLL','fLR','hL','hR','head','rump'];B={n:i for i,n in enumerate(BN)}
PAN=[]  # corners, outward normal, bone
def add(q,ctr,bone):
    o=[]
    for x in q:
        if not o or min(np.linalg.norm(x-y) for y in o)>.02:o.append(np.array(x))
    if len(o)<3:return
    n=np.cross(o[1]-o[0],o[2]-o[0]);l=np.linalg.norm(n)
    if l<1e-4:return
    n/=l
    if n@(sum(o)/len(o)-ctr)<0:o=o[::-1];n=-n
    PAN.append((o,n,bone))
HEAD={'ear','eb','fh','no','nb','jaw','ears','fh2','no2','poll'};NECK={'crest1','crest2','poll','nk1','nk2','ch5','ch4','ch1'}
def bone(t):
    if sum(k in HEAD for k in t)>=2 or ('jaw' in t):return B['head']
    if sum(k in NECK for k in t)>=2 and not('sh2' in t and 'ch1' in t) and 'sh1' not in t:return B['neck']
    return B['torso']
yc=lambda m:W(0,470,0)[1] if m[2]<3.6 else m[1]
for t in P:
    q=[C[k] for k in t];m=sum(q)/3;ce=V(0,yc(m),m[2]) if m[2]<3.6 else V(0,m[1],m[2]-.4*(m[2]>6));bo=bone(t);add(q,ce,bo);add([mi(a) for a in q],ce,bo)
for a,d in MID:
    q=[C[a],C[d],mi(C[d]),mi(C[a])];m=sum(q)/4;add(q,V(0,W(0,500,0)[1] if m[2]<3.6 else W(0,300,0)[1],0 if -4.5<m[2]<4 else m[2]-(.5 if m[2]>6 else .2)),bone((a,d)))
for q,ce in(([C['ch3'],C['ch2']],V(0,12,0)),([C['ch2'],C['bel3']],V(0,12,0)),([C['bt'],C['bel1']],V(0,12,-5))):add([q[0],q[1],mi(q[1]),mi(q[0])],ce,1)
for a in(('el','bel3','ch2'),('b2','bel3','el'),('st','b0','bel1'),('st','bel1','bt')):
    q=[C[k] for k in a];ce=V(0,11,q[0][2]);add(q,ce,1);add([mi(x) for x in q],ce,1)
def leg(rows,bn):
    for s in(1,-1):
        for i in(0,1):
            a,e=[W(*p) for p in rows[i]],[W(*p) for p in rows[i+1]];ce=sum(a+e)/(2*len(a))
            for j in range(len(a)):
                k=(j+1)%len(a);q=[a[j],a[k],e[k],e[j]];T=[(q[0],q[1],q[2]),(q[0],q[2],q[3])] if (i+j)%2 else [(q[0],q[1],q[3]),(q[1],q[2],q[3])]
                for t in T:add([mi(x) for x in t] if s<0 else list(t),mi(ce) if s<0 else ce,bn[i][0 if s<0 else 1])
L=re.findall(r'^leg\((.*)\)$',src,re.M);leg(eval('['+L[0]+']'),[(7,8),(7,8)]);leg(eval('['+L[1]+']'),[(3,4),(5,6)])
T0=[W(78,445,.35),W(80,560,.42),W(66,735,.12),W(38,738,.12)];add(T0,V(-9,9,0),1);add([mi(x) for x in T0],V(9,9,0),1);add([T0[0],T0[3],mi(T0[3]),mi(T0[0])],V(0,9,0),1);add([T0[1],T0[2],mi(T0[2]),mi(T0[1])],V(0,9,-20),1)
print('panels',len(PAN))
# ---- when the fire reaches a place. It climbs fast, creeps sideways, and hardly goes down. Starts where the stores of firewood stood
SEED=[(V(-1.5,2.6,-1.0),6.5),(V(0,8.6,-1.0),12),(V(-1.3,2.7,3.0),10),(V(1.3,2.7,3.4),13),(V(0,1.3,8.6),15),(V(0,8.8,2.6),15),(V(0,13.2,5.0),19)]
def sm(a,b,x):x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x)
# The order of the real video (2011): out of the belly and up its right side, through the neck and the back; the rump and the hind legs stay
# dark against it for a long time and burn last, from the top down. 1 second here is about 6 there
def arrive(p):
    b=99
    for s,t in SEED:
        d=p-s;h=math.hypot(d[0],d[2]);b=min(b,t+math.hypot(h/.62,(d[1]/1.25 if d[1]>0 else -d[1]/.45)))
    k=sm(-2.2,-4.0,p[2]);return b*(1-k)+k*(26+max(0,-3.4-p[2])*1.2+max(0,14-p[1])*.75+(1.2 if p[0]>0 else 0))
# ---- geometry
pos=[];nor=[];uv=[];pid=[];ign=[];idx=[];kind=[];PC=[]  # per piece: kind, bone, centre, half sizes, axes, volume
def piece(kind_,bone,cen,half,ax,**k):
    ax=tuple(ax);ax=ax if np.linalg.det(np.array(ax,float))>0 else (-np.array(ax[0]),*ax[1:])# HAND: a left-handed set of axes has no turn that leads to it
    PC.append(dict(k=kind_,b=bone,c=cen,h=half,ax=ax,**k));return len(PC)-1
def vert(p,n,t,i,w=None):pos.append(p);nor.append(n);uv.append(t);pid.append(i);ign.append(arrive(p) if w is None else w);return len(pos)-1
def inset(p,n,g):
    o=[];k=len(p)
    for i in range(k):
        a,q,r=p[i-1],p[i],p[(i+1)%k];u=(q-a)/np.linalg.norm(q-a);w=(r-q)/np.linalg.norm(r-q);nu=np.cross(n,u);nw=np.cross(n,w);o.append(q+(nu+nw)*(g/max(1+nu@nw,.25)))
    return o
def tri(a,b_,d,n,i,u0,u,v,mx):
    l=[np.linalg.norm(a-b_),np.linalg.norm(b_-d),np.linalg.norm(d-a)];m=max(l)
    if m>mx:
        j=l.index(m);a,b_,d=[(a,b_,d),(b_,d,a),(d,a,b_)][j];e=(a+b_)/2;tri(a,e,d,n,i,u0,u,v,mx);tri(e,b_,d,n,i,u0,u,v,mx);return
    idx.append([vert(x,n,((x-u0)@v,(x-u0)@u),i) for x in(a,b_,d)])
def stick(a,b_,w,h,up,bone,kn,seg=.55,rough=1,**k):  # a length of lumber from a to b_, w wide (across up), h deep. Its edges are bitten into at random, as burnt wood is
    d=b_-a;l=np.linalg.norm(d)
    if l<.12:return None
    d/=l;u=up-d*(up@d)
    if np.linalg.norm(u)<.1:u=V(0,1,0)-d*d[1]
    if np.linalg.norm(u)<.1:u=V(1,0,0)
    u/=np.linalg.norm(u);s=np.cross(d,u);ce=(a+b_)/2;i=piece(kn,bone,ce,(w/2,h/2,l/2),(s,u,d),**k);n=max(1,int(l/seg));ou=random.random()*9
    ring=[(-1,-1),(1,-1),(1,1),(-1,1)];fc=[((0,1),-u),((1,2),s),((2,3),u),((3,0),-s)]
    for (p,q),nn in fc:
        rows=[]
        for j in range(n+1):
            z=a+d*(l*j/n);t=arrive(z);wd=w if nn is s or nn is -s else w
            rows.append([vert(z+s*(ring[e][0]*w/2)+u*(ring[e][1]*h/2),nn,(ou+(0 if e==p else .1),l*j/n),i,t) for e in(p,q)])
        for j in range(n):x,y=rows[j],rows[j+1];idx.append([x[0],x[1],y[1]]);idx.append([x[0],y[1],y[0]])
    for e,sg in((a,-1),(b_,1)):
        q=[vert(e+s*(x*w/2)+u*(y*h/2),d*sg,(ou+x*.05,y*.05),i,arrive(e)) for x,y in ring];q=q if sg>0 else q[::-1];idx.append([q[0],q[1],q[2]]);idx.append([q[0],q[2],q[3]])
    return i
EDG={}
for pi,(q,n,bo) in enumerate(PAN):
    cen=sum(q)/len(q);r=min(np.linalg.norm(q[i]-q[i-1]) for i in range(len(q)));g=min(.045,r*.12);I=inset(q,n,g);u=V(0,1,0)-n*n[1]
    u=u/np.linalg.norm(u) if np.linalg.norm(u)>.15 else V(0,0,1);v=np.cross(n,u);i=piece(0,bo,cen,(.5,.5,.5),(v,n,u),pan=pi,ar=0)
    E=[(x-cen)@v for x in q];F=[(x-cen)@u for x in q];PC[i]['h']=((max(E)-min(E))/2*.75,.02,(max(F)-min(F))/2*.75)
    for k in range(1,len(I)-1):
        PC[i]['ar']+=np.linalg.norm(np.cross(I[k]-I[0],I[k+1]-I[0]))/2
        tri(I[0],I[k],I[k+1],n,i,cen,u,v,1.1)
        tri(*[x-n*.02 for x in(I[0],I[k+1],I[k])],-n,i,cen,u,v,1.6)
    for k in range(len(q)):  # edge of the board
        a,e=I[k],I[(k+1)%len(I)];d=e-a;nn=np.cross(d,n);nn/=np.linalg.norm(nn);z=[vert(x,nn,((x-cen)@v,(x-cen)@u),i) for x in(a-n*.02,e-n*.02,e,a)];idx.append([z[0],z[1],z[2]]);idx.append([z[0],z[2],z[3]])
    # its own frame of 2x4 behind it
    J=inset(q,n,min(.17,r*.30))
    for k in range(len(q)):
        a,e=J[k]-n*.125,J[(k+1)%len(q)]-n*.125;key=tuple(sorted((tuple(np.round(q[k],2)),tuple(np.round(q[(k+1)%len(q)],2)))));j=stick(a,e,.16,.18,n,bo,1,pan=pi)
        if j is not None:EDG.setdefault(key,[]).append(j)
    l=[np.linalg.norm(q[k]-q[k-1]) for k in range(len(q))]
    if PC[i]['ar']>2.2 and len(q)==3:  # a stud across the larger ones
        k=l.index(max(l));m=(q[k]+q[k-1])/2;o=q[(k+1)%3];a=m+(o-m)*.06;e=m+(o-m)*.86;stick(a-n*.10,e-n*.10,.085,.13,n,bo,1,pan=pi,stud=1)
# inside: floor of the belly room, ribs, a spine, posts in the legs
for z in np.arange(-5.2,3.4,.55):stick(V(-1.75,9.0,z),V(1.75,9.0,z),.06,.2,V(0,1,0),1,1,core=1)
for s in(-1,1):
    stick(V(s*.6,8.85,-5.6),V(s*.6,8.85,3.6),.12,.24,V(0,1,0),1,1,core=2);stick(V(s*.42,13.4,-5.0),V(s*.5,13.0,.3),.1,.2,V(0,1,0),1,1,core=2)
    for (x,z0,z1,bt,bb) in((1.55,-5.4,-5.9,7,7),(1.55,3.3,3.1,3,5)):
        b1,b2=(bt,bb) if s<0 else (bt+1,bb+1);km=6.3
        for dz in(-.75,.75):stick(V(s*x,9.3,z0+dz),V(s*x,km,(z0+z1)/2+dz),.26,.26,V(0,0,1),b1,1,core=2);stick(V(s*x,km,(z0+z1)/2+dz),V(s*x,ZD,z1+dz),.26,.26,V(0,0,1),b2,1,core=2)
        for y in np.arange(3.0,9,.9):stick(V(s*x,y,z1-.8),V(s*x,y,z1+.8),.05,.12,V(0,1,0),b2 if y<km else b1,1)
    stick(V(s*.5,10.2,4.0),V(s*.32,15.6,5.4),.22,.26,V(0,0,1),2,1,core=2)
for y in np.arange(10.6,15.4,.6):t=(y-10.2)/5.4;stick(V(-.5+.16*t,y,4.0+1.4*t),V(.5-.16*t,y,4.0+1.4*t),.05,.2,V(0,0,1),2,1)
nH=len(PC)
# the cart
X=2.45;Z0=.24;L2=7.6;E_=10.45
def board(q,n,bone,mx=1.4,th=.05):
    n=np.array(n,float);cen=sum(q)/len(q);u=q[1]-q[0];u/=np.linalg.norm(u);v=np.cross(n,u);E=[abs((x-cen)@v) for x in q];F=[abs((x-cen)@u) for x in q];i=piece(2,0,cen,(max(E),th/2,max(F)),(v,n,u))
    for k in range(1,len(q)-1):tri(q[0],q[k],q[k+1],n,i,cen,u,v,mx);tri(*[x-n*th for x in(q[0],q[k+1],q[k])],-n,i,cen,u,v,mx)
    return i
for s in(1,-1):
    for y0,y1 in((-7.6,-3.85),(-3.85,0),(0,3.85),(3.85,7.6)):
        q=[V(s*X,Z0,y0+.01),V(s*X,ZD-.06,y0+.01),V(s*X,ZD-.06,y1-.01),V(s*X,Z0,y1-.01)];board(q if s<0 else q[::-1],(s,0,0),0) if 0 else board(q[::-1] if s<0 else q,(s,0,0),0)
    for e in(1,-1):
        q=[V(s*X,ZD-.06,e*L2),V(s*X,Z0,e*E_),V(s*X,Z0,e*L2)];n=np.cross(q[1]-q[0],q[2]-q[0]);board(q if n[0]*s>0 else q[::-1],(s,0,0),0);stick(V(s*(X+.02),ZD-.04,e*L2),V(s*(X+.02),Z0+.12,e*E_),.06,.12,V(0,1,0),0,2)
    stick(V(s*(X+.02),ZD-.05,-L2),V(s*(X+.02),ZD-.05,L2),.06,.13,V(0,1,0),0,2,seg=1)
nx,ny=4,6
for i in range(nx):
    for j in range(ny):
        wx=2*X/nx;wy=2*L2/ny;x0=-X+i*wx+.004;z0=-L2+j*wy+.004;board([V(x0,ZD,z0),V(x0,ZD,z0+wy-.008),V(x0+wx-.008,ZD,z0+wy-.008),V(x0+wx-.008,ZD,z0)],(0,1,0),0)
NS=9
for e in(1,-1):
    for i in range(NS):
        h=(ZD-.16)/NS;z=ZD-.06-i*h;y=L2+(E_-L2)*i/NS;yn=L2+(E_-L2)*(i+1)/NS;stick(V(-X+.05,z-h,e*(y+yn)/2),V(X-.05,z-h,e*(y+yn)/2),yn-y+.04,.04,V(0,1,0),0,2,seg=1);stick(V(-X+.05,z-h/2,e*(y+.02)),V(X-.05,z-h/2,e*(y+.02)),.02,h,V(0,1,0),0,2,seg=1)
R=1.62;HW=.36
for s in(1,-1):
    for y in(W(92,0,0)[2],W(603,0,0)[2]):
        xc=s*(X+.05+HW+.02);ce=V(xc,R,y);i=piece(3,0,ce,(HW,R,R),(V(1,0,0),V(0,1,0),V(0,0,1)));n=56;pr=[(r,HW) for r in(0,.3,.7,1.1,1.45,R-.03)]+[(R,HW-.03),(R,HW/3),(R,-HW/3),(R,-HW+.03)]+[(r,-HW) for r in(R-.03,1.45,1.1,.7,.3,0)]
        for k in range(len(pr)-1):
            (r0,x0),(r1,x1)=pr[k],pr[k+1];nn=V(1,0,0) if k<5 else V(-1,0,0) if k>9 else None;g=[]
            for m in range(n+1):
                a=2*pi*m/n if 0 else 2*math.pi*m/n;o=V(0,math.sin(a),math.cos(a));N=o if nn is None else nn;g.append([vert(ce+o*r+V(x,0,0),N,(o[2]*r,o[1]*r) if nn is not None else (x,a*R),i,arrive(ce+o*r*.5)+9) for r,x in((r0,x0),(r1,x1))])
            for m in range(n):
                a,b_=g[m],g[m+1]
                if r0>0:idx.append([a[0],b_[1],b_[0]])
                if r1>0:idx.append([a[0],a[1],b_[1]])
N=len(PC);print('pieces',N,'horse',nH,'tris',len(idx),'verts',len(pos))
# ---- who stays and who falls
twin={}
for k,l in EDG.items():
    for j in l:twin[j]=l
TC=96.  # the front legs give way
for p in PC[:nH]:
    if p['b']==1 and p['c'][2]<-3.1 and p['c'][1]>10.9 and p.get('core')!=2:p['b']=10
for i,p in enumerate(PC):
    a=arrive(p['c']);p['ign']=a;p['rel']=999.
    if p['k']==0:p['rel']=a+rng.normal(19,2.5) if p['b'] not in(5,6) else a+rng.normal(27,4)  # boards: mostly gone by then, the rest drops. Those low on the legs last longest, as in the photographs
    elif p['k']==1 and i<nH:
        y=p['c'][1]
        if p.get('core')==2:p['rel']=999
        elif p.get('stud'):p['rel']=a+rng.uniform(22,42)
        elif p.get('core')==1:p['rel']=a+rng.uniform(34,60)
        else:
            l=twin.get(i,[i]);
            if l and l[0]==i and len(l)>1:p['rel']=a+rng.uniform(24,44)
            elif p['b'] in(1,10):p['rel']=a+rng.uniform(34,70)
            else:p['rel']=a+rng.uniform(44,90)
        if p['b'] in(7,8) and not p.get('stud') and rng.random()<.8:p['rel']=999.  # the hind legs' frame stands to the end, as in the video
        elif p['b'] in(5,6,3,4,2,9) and not p.get('stud') and rng.random()<.45:p['rel']=999.
        if p['rel']>TC-1.5:p['rel']=999.
# ---- the fall of the big parts
def quat(R):q=np.zeros(4);mujoco.mju_mat2Quat(q,np.array(R,float).ravel());return q
hip=(8.9,-5.5);sho=(9.0,3.2);knF=(6.3,3.1);ftF=(ZD,3.0);ftH=(ZD,-5.9);nkb=(10.4,3.6);hdb=(15.0,5.6)
geo=lambda n,y0,z0,y1,z1,r,m,x=0:f'<geom name="{n}" type="capsule" fromto="{x} {y0} {z0} {x} {y1} {z1}" size="{r}" mass="{m}" contype="1" conaffinity="2"/>'
# mujoco with y up: gravity along -y. Gravity is lowered: witnesses call it "extremely slow", the legs fold bit by bit instead of letting go
xml=f'''<mujoco><option gravity="0 -3.4 0" timestep="0.002" integrator="implicitfast"/><worldbody>
<geom type="box" size="2.5 {ZD/2} 7.6" pos="0 {ZD/2} 0" contype="2" conaffinity="1" friction="1.1"/><geom type="box" size="60 1 60" pos="0 -1 0" contype="2" conaffinity="1" friction="1.2"/>
<body name="hL0"><joint name="fh" type="hinge" axis="1 0 0" pos="0 {ftH[0]} {ftH[1]}" damping="9000"/>{geo('hl',ftH[0]+.5,ftH[1],hip[0],hip[1],.35,2600)}
<body name="torso"><joint name="hip" type="hinge" axis="1 0 0" pos="0 {hip[0]} {hip[1]}" damping="14000"/><joint name="roll" type="hinge" axis="0 0 1" pos="0 9 0" damping="30000" stiffness="60000"/>{geo('t1',10.6,-5,10.4,3.0,1.5,4200)}{geo('t2',10,3.2,10.6,4.6,1.2,900)}
<body name="neck"><joint name="nk" type="hinge" axis="1 0 0" pos="0 {nkb[0]} {nkb[1]}" damping="9000" range="-20 75" limited="true"/><joint name="nkt" type="hinge" axis="0 1 .3" pos="0 {nkb[0]} {nkb[1]}" damping="6000"/>{geo('n',11,4,14.8,5.3,.7,900)}
<body name="head"><joint name="hd" type="hinge" axis="1 0 0" pos="0 {hdb[0]} {hdb[1]}" damping="2500" range="-35 30" limited="true"/>{geo('h1',17.3,6.6,14.0,7.9,.5,620)}</body></body>
'''+''.join(f'''<body name="fU{s}"><joint name="sh{s}" type="hinge" axis="1 0 0" pos="{x} {sho[0]} {sho[1]}" damping="2500"/>{geo('fu'+s,sho[0]-.3,sho[1],knF[0]+.3,knF[1],.35,420,x)}<body name="fL{s}"><joint name="kn{s}" type="hinge" axis="1 0 0" pos="{x} {knF[0]} {knF[1]}" damping="2500"/>{geo('fl'+s,knF[0]-.3,knF[1],ftF[0]+.45,ftF[1],.3,380,x)}</body></body>''' for s,x in(('L',-1.5),('R',1.5)))+'''</body></body></worldbody>
<equality><connect name="ftL" body1="fLL" anchor="-1.5 2.4 3.0" solref="0.03 1"/><connect name="ftR" body1="fLR" anchor="1.5 2.4 3.0" solref="0.03 1"/></equality></mujoco>'''
xml=xml.replace('anchor="-1.5 2.4 3.0"','anchor="-1.5 2.4 3.0"');M=mujoco.MjModel.from_xml_string(xml);D=mujoco.MjData(M);J=lambda n:M.joint(n).id;BO=lambda n:M.body(n).id
qa=lambda n:M.jnt_qposadr[J(n)];va=lambda n:M.jnt_dofadr[J(n)]
FPS=12;T1=22.;TB=60.;bones=np.zeros((int(T1*FPS)+1,len(BN),7));mp={'torso':'torso','neck':'neck','head':'head','fUL':'fUL','fUR':'fUR','fLL':'fLL','fLR':'fLR','hL':'hL0','hR':'hL0'}
step=0;hit=None;vel=np.zeros((len(bones),len(BN),6))
# stiffness that fades: knees first, left a little before right, so that the head turns as it goes down
def ks(t,t0,d):return max(0.,1-max(0,t-t0)/d)**1.5
for fr in range(len(bones)):
    t=fr/FPS
    for n,b in mp.items():
        R_=D.xmat[BO(b)].reshape(3,3) if fr else np.eye(3);p=D.xpos[BO(b)] if fr else np.zeros(3);bones[fr,B[n],:3]=p;bones[fr,B[n],3:]=quat(R_)
        v=np.zeros(6);mujoco.mj_objectVelocity(M,D,mujoco.mjtObj.mjOBJ_BODY,BO(b),v,0);vel[fr,B[n]]=v
    bones[fr,0,3]=1
    while D.time<(fr+1)/FPS:
        s=D.time;D.qfrc_applied[:]=0
        for n,k0,d0,t0,du,rest in(('knL',9e5,3e4,4.2,2.2,.0),('knR',9e5,3e4,4.6,2.4,.0),('hip',1.2e6,9e4,.0,4.5,.0),('fh',1.6e6,1.6e5,.0,5.0,.0),('nk',5e5,2.5e4,2.4,4.0,.0),('nkt',2e5,1e4,2.6,3.5,.38),('hd',2e5,9e3,3.2,3.6,.0)):
            k=ks(s,t0,du);D.qfrc_applied[va(n)]=-k*k0*(D.qpos[qa(n)])-(k*d0)*D.qvel[va(n)]
        for n in('knL','knR'):D.qfrc_applied[va(n)]+=1.5e4*min(1,max(0,s-4.2)/1.5)  # the knee folds forward
        D.qfrc_applied[va('fh')]+=3e4*min(1,s/1.5)  # the lean
        D.qfrc_applied[va('nkt')]+=2.5e3*min(1,max(0,s-2)/2);mujoco.mj_step(M,D)
        if hit is None and any(M.geom(c.geom2).name in('t1','t2') or M.geom(c.geom1).name in('t1','t2') for c in D.contact[:D.ncon]):hit=D.time;print('chest down after',round(hit,2))
print('end: torso',bones[-1,1].round(2),'neck',bones[-1,2].round(2),'hind',bones[-1,7].round(2))
for s in(2,4,6,8,10,14,20):print(s,'chest height',round((bones[int(s*FPS),1,:3]+np.zeros(3))[1],2),end=' | ')
print()
def zrot(a):c,s_=math.cos(a),math.sin(a);return np.array([[c,-s_,0],[s_,c,0],[0,0,1.]])
n0=int((TC-TB)*FPS);still=np.zeros((n0,len(BN),7));still[:,:,3]=1;bones=np.concatenate([still,bones]);vel=np.concatenate([np.zeros((n0,len(BN),6)),vel]);h_=V(1.75,10.9,-5.)
for fr in range(len(bones)):
    t=TB+fr/FPS;a=1.05*sm(64,71,t)**1.7;R_=zrot(-a);x=h_-R_@h_-V(0,1.1*sm(65,71,t),0);bones[fr,10,:3]=x;bones[fr,10,3:]=quat(R_)
    if t>TC:bones[fr,10]=bones[fr,1]
hit=hit or 6.;NK=5.4
def Rq(q):m=np.zeros(9);mujoco.mju_quat2Mat(m,q);return m.reshape(3,3)
def boneAt(b,t):
    x=max(0,min(len(bones)-1.001,(t-TB)*FPS));i=int(x);k=x-i;p=bones[i,b]*(1-k)+bones[i+1,b]*k;q=p[3:]/np.linalg.norm(p[3:]);return p[:3],Rq(q),vel[i,b]
# what is left lets go as the big parts strike the deck
for i,p in enumerate(PC[:nH]):
    if p['b']==10:p['rel']=min(p['rel'],rng.uniform(68,80));continue
    if p['rel']>900:
        b=p['b'];core=p.get('core')==2;t=TC+hit+(rng.exponential(.5) if not core else rng.uniform(.1,1.1))# nothing hangs in the air once the body is down
        if b in(2,9):t=TC+min(hit,NK)+rng.exponential(.35)
        if b in(5,6):t=TC+rng.uniform(1.5,7)
        if b in(3,4):t=TC+rng.uniform(3,8)
        if b in(7,8):t+=rng.uniform(1,7)
        p['rel']=min(t,TC+20)
# ---- and the single pieces, each on its own against deck, stairs and ground
TF=24;KF=np.zeros((nH,TF,7));FD=.125
def drop(ids):
    b=''
    for i in ids:
        h=[max(.02,x) for x in PC[i]['h']];vol=8*h[0]*h[1]*h[2];b+=f'<body name="p{i}"><freejoint/><geom type="box" size="{h[0]:.3f} {h[1]:.3f} {h[2]:.3f}" mass="{max(3.,vol*350):.2f}" contype="1" conaffinity="2"/></body>'
    st=''.join(f'<geom type="box" size="2.45 {(ZD-.1)*(1-(k+.5)/5)/2:.3f} .29" pos="0 {(ZD-.1)*(1-(k+.5)/5)/2:.3f} {e*(7.6+.57*(k+.5)):.3f}" contype="2" conaffinity="1"/>' for k in range(5) for e in(1,-1))
    m=mujoco.MjModel.from_xml_string(f'<mujoco><option gravity="0 -9.3 0" timestep="0.0025" integrator="implicitfast" density="1.1" viscosity="0.0005"/><default><geom friction=".9 .02 .01" solref="0.02 1.1"/></default><worldbody><geom type="box" size="2.5 {ZD/2} 7.6" pos="0 {ZD/2} 0" contype="2" conaffinity="1"/>{st}<geom type="box" size="60 1 60" pos="0 -1 0" contype="2" conaffinity="1"/>{b}</worldbody></mujoco>');d=mujoco.MjData(m)
    for j,i in enumerate(ids):
        p=PC[i];t=p['rel'];bp,bR,bv=boneAt(p['b'],t);x=bR@p['c']+bp;Q=bR@np.array(p['ax']).T;d.qpos[j*7:j*7+3]=x;d.qpos[j*7+3:j*7+7]=quat(Q)
        v=bv[3:]+np.cross(bv[:3],x-bp) if t>TC and p['b']!=10 else np.zeros(3);k=.5 if p['k'] else .9;o=V(p['c'][0]*.35,0,0);d.qvel[j*6:j*6+3]=np.clip(v,V(-9,-9,-9),V(9,2.5,9))*.8+rng.normal(0,k,3)*V(1,.3,1)+o;d.qvel[j*6+3:j*6+6]=rng.normal(0,.9,3)
    for f_ in range(TF):
        for j,i in enumerate(ids):
            # kept relative to how the piece sits in the whole horse: x' = q*(x-c)+p
            q=Rq(d.qpos[j*7+3:j*7+7])@np.array(PC[i]['ax']);KF[i,f_,:3]=d.qpos[j*7:j*7+3];KF[i,f_,3:]=quat(q)
        while d.time<(f_+1)*FD:mujoco.mj_step(m,d)
ids=list(range(nH))
for k in range(0,nH,40):drop(ids[k:k+40])
for A in(KF,bones.transpose(1,0,2)):
    for i in range(A.shape[0]):
        for k in range(1,A.shape[1]):
            if A[i,k,3:]@A[i,k-1,3:]<0:A[i,k,3:]*=-1
# ---- where the fire feeds: points all over the wood
SP=[]
for i,p in enumerate(PC):
    h=p['h'];ar=p['ar'] if p['k']==0 else 4*(h[0]+h[1])*h[2]*(1 if p['k']==1 else .5)
    if p['k']==3:ar=6
    n=ar*(4.2 if p['k']==0 else 5.5);n=int(n)+(rng.random()<n%1);tr=[]
    if p['k']==0:
        q=PAN[p['pan']][0];tr=[(q[0],q[k],q[k+1]) for k in range(1,len(q)-1)];w=np.array([np.linalg.norm(np.cross(b_-a,e-a)) for a,b_,e in tr]);w/=w.sum()
    for _ in range(n):
        if tr:
            a,b_,e=tr[rng.choice(len(tr),p=w)];r=math.sqrt(rng.random());s=rng.random();x=a*(1-r)+b_*(r*(1-s))+e*(r*s)
        else:x=p['c']+sum(a*g*rng.uniform(-1,1) for a,g in zip(p['ax'],h))
        SP.append((*x,i,arrive(x)+rng.normal(0,.5)+(9 if p['k']==3 else 0),rng.random()))
SP=np.array(SP,np.float32);rng.shuffle(SP);print('fire points',len(SP))
out={'n':N,'nH':nH,'tc':TC,'tb':TB,'hit':float(hit),'bf':FPS,'bn':len(BN),'bt':len(bones),'kf':TF,'kd':FD,'nv':len(pos),'ni':len(idx)*3,'ns':len(SP)};buf=b'';o={}
def put(n,a):
    global buf
    buf+=b'\0'*(-len(buf)%4);o[n]=[len(buf),a.size,a.dtype.name];buf+=a.tobytes()
q16=lambda a,s:np.clip(np.round(a*s),-32767,32767).astype(np.int16)
put('pos',q16(np.array(pos),1500));put('nor',np.clip(np.round(np.array(nor)*127),-127,127).astype(np.int8));put('uv',q16(np.array(uv),1500));put('pid',np.array(pid,np.uint16));put('ign',q16(np.array(ign),200));put('idx',np.array(idx,np.uint32).ravel())
put('pk',np.array([p['k'] for p in PC],np.uint8));put('pb',np.array([p['b'] for p in PC],np.uint8));put('pc',q16(np.array([p['c'] for p in PC]),1500));put('pt',np.array([[p['ign'],p['rel']] for p in PC],np.float32))
put('bo',np.concatenate([q16(bones[:,:,:3],1000),q16(bones[:,:,3:],32767)],2).transpose(1,0,2).copy());put('fr',np.concatenate([q16(KF[:,:,:3],1000),q16(KF[:,:,3:],32767)],2));put('sp',SP)
out['o']=o;json.dump(out,open('trojan.json','w'));open('trojan.bin','wb').write(buf);print('bytes',len(buf),'packed',len(gzip.compress(buf,9)))
