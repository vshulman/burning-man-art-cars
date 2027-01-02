# The Man taken apart so that it can burn: every stick of the figure, its tubes of light, the pavilion under it and the firewood stacked inside.
# When each piece catches fire, how the arms go up before the burn, and how all of it falls (worked out once with a physics engine).
# Sizes as in showcase/source/world.py. Writes man.json and man.bin. Axes as on the page: x across, y up, z to the front.
import numpy as np,math,json,random,gzip
import mujoco
random.seed(5);rng=np.random.default_rng(5);V=lambda *a:np.array(a,float);pi=math.pi
BN=['base','legs','torso','aL','aR','roof'];B={n:i for i,n in enumerate(BN)}
Z=6.8  # the figure's feet
TA=[95.,103.3]  # an arm lets go, and then the other
TC=104.;FPS=10;TB=0.;TE=132.
def sm(a,b,x):x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x)
# when the fire reaches a place: wood stacks at 12, the pavilion, then up the figure from the feet at 21 to the head at 33, as in the videos (foot to head about 20 s there)
def arrive(p):
    r=math.hypot(p[0],p[2]);y=p[1]
    if y>Z-.05:return 21+max(0,(y-Z))*1.0+.6*(p[0]<0)
    if y>1.4:return 12.5+max(0,r-1.5)*1.6+(y-1.5)*.9
    return 20+r*2.2+(1.6-y)*3
pos=[];nor=[];uv=[];pid=[];ign=[];idx=[];PC=[]
def piece(kind_,bone,cen,half,ax,**k):
    ax=tuple(ax);ax=ax if np.linalg.det(np.array(ax,float))>0 else (-np.array(ax[0]),*ax[1:])# HAND: a left-handed set of axes has no turn that leads to it
    PC.append(dict(k=kind_,b=bone,c=cen,h=half,ax=ax,**k));return len(PC)-1
def vert(p,n,t,i,w=None):pos.append(p);nor.append(n);uv.append(t);pid.append(i);ign.append(arrive(p) if w is None else w);return len(pos)-1
def stick(a,b_,w,h,bone,kn=1,seg=.55,up=None,fa=None,**k):
    a,b_=V(*a),V(*b_);d=b_-a;l=np.linalg.norm(d)
    if l<.05:return None
    d/=l;up=V(0,1,0) if up is None else up;u=up-d*(up@d)
    if np.linalg.norm(u)<.15:u=V(0,0,1)-d*d[2]
    u/=np.linalg.norm(u);s=np.cross(d,u);ce=(a+b_)/2;i=piece(kn,bone,ce,(w/2,h/2,l/2),(s,u,d),**k);n=max(1,int(l/seg));ou=random.random()*9;ar=fa or arrive
    ring=[(-1,-1),(1,-1),(1,1),(-1,1)];fc=[((0,1),-u),((1,2),s),((2,3),u),((3,0),-s)]
    for (p,q),nn in fc:
        rows=[]
        for j in range(n+1):
            z=a+d*(l*j/n);t=ar(z);rows.append([vert(z+s*(ring[e][0]*w/2)+u*(ring[e][1]*h/2),nn,(ou+(0 if e==p else .1),l*j/n),i,t) for e in(p,q)])
        for j in range(n):x,y=rows[j],rows[j+1];idx.append([x[0],x[1],y[1]]);idx.append([x[0],y[1],y[0]])
    for e,sg in((a,-1),(b_,1)):
        q=[vert(e+s*(x*w/2)+u*(y*h/2),d*sg,(ou+x*.05,y*.05),i,ar(e)) for x,y in ring];q=q if sg>0 else q[::-1];idx.append([q[0],q[1],q[2]]);idx.append([q[0],q[2],q[3]])
    return i
def tube(P,r,bone,kn,n=6):  # a bent rod
    P=[V(*p) for p in P];L=sum(np.linalg.norm(P[j+1]-P[j]) for j in range(len(P)-1));ce=sum(P)/len(P);d=P[-1]-P[0];d=d/(np.linalg.norm(d)+1e-9);u=V(0,0,1)-d*d[2];u=u/np.linalg.norm(u) if np.linalg.norm(u)>.1 else V(1,0,0);s=np.cross(d,u)
    i=piece(kn,bone,ce,(r,r,L/2),(s,u,d));g=[];l=0
    for j,p in enumerate(P):
        t=P[min(j+1,len(P)-1)]-P[max(0,j-1)];t/=np.linalg.norm(t);a=np.cross(t,V(.3,.2,.93));a/=np.linalg.norm(a);b=np.cross(t,a)
        if j:l+=np.linalg.norm(p-P[j-1])
        g.append([vert(p+r*(a*math.cos(2*pi*m/n)+b*math.sin(2*pi*m/n)),a*math.cos(2*pi*m/n)+b*math.sin(2*pi*m/n),(r*2*pi*m/n,l),i) for m in range(n+1)])
    for j in range(len(P)-1):
        for m in range(n):idx.append([g[j][m],g[j][m+1],g[j+1][m+1]]);idx.append([g[j][m],g[j+1][m+1],g[j+1][m]])
    return i
def board(q,n,bone,th=.05,kn=2,mx=1.3):
    q=[V(*x) for x in q];n=V(*n);cen=sum(q)/len(q);u=q[1]-q[0];u/=np.linalg.norm(u);v=np.cross(n,u);i=piece(kn,bone,cen,(max(abs((x-cen)@v) for x in q),th/2,max(abs((x-cen)@u) for x in q)),(v,n,u))
    def tri(a,b_,d,nn):
        l=[np.linalg.norm(a-b_),np.linalg.norm(b_-d),np.linalg.norm(d-a)];m=max(l)
        if m>mx:
            j=l.index(m);a,b_,d=[(a,b_,d),(b_,d,a),(d,a,b_)][j];e=(a+b_)/2;tri(a,e,d,nn);tri(e,b_,d,nn);return
        idx.append([vert(x,nn,((x-cen)@v,(x-cen)@u),i) for x in(a,b_,d)])
    for k in range(1,len(q)-1):tri(q[0],q[k],q[k+1],n);tri(*[x-n*th for x in(q[0],q[k+1],q[k])],-n)
    for k in range(len(q)):
        a,e=q[k],q[(k+1)%len(q)];nn=np.cross(e-a,n);nn/=np.linalg.norm(nn)+1e-9;z=[vert(x,nn,((x-cen)@v,(x-cen)@u),i) for x in(a-n*th,e-n*th,e,a)];idx.append([z[0],z[1],z[2]]);idx.append([z[0],z[2],z[3]])
    return i
# ---- the stepped floor: twelve sides, three steps, each of planks
TI=[(7.5,.5),(6.2,.5),(5.0,.5)];y=0;P12=lambda r,i,f=0:V(math.cos(2*pi*(i+f)/12)*r,0,-math.sin(2*pi*(i+f)/12)*r)
for k,(r,h) in enumerate(TI):
    r0=TI[k+1][0]-.35 if k<2 else 0;up=V(0,y+h,0)
    for i in range(12):
        a,b_=P12(r,i),P12(r,i+1);nn=(a+b_);nn/=np.linalg.norm(nn)
        for m in range(2):
            f0,f1=m/2,(m+1)/2;p,q=a+(b_-a)*f0,a+(b_-a)*f1;board([p+V(0,y+.02,0),q+V(0,y+.02,0),q+V(0,y+h-.05,0),p+V(0,y+h-.05,0)],nn,0)
        rs=[r0+(r-r0)*t/(3 if k<2 else 7) for t in range((3 if k<2 else 7)+1)]
        for m in range(len(rs)-1):
            ra,rb=rs[m]+.004,rs[m+1]-.004
            if ra<.1:board([up+P12(rb,i),up+P12(rb,i+1),up],(0,1,0),0)
            else:board([up+P12(ra,i),up+P12(rb,i),up+P12(rb,i+1),up+P12(ra,i+1)],(0,1,0),0)
    y+=h
z=y  # 1.5
# ---- the pavilion
ROOF=B['roof']
for i in range(12):
    f=lambda r,k,yy:P12(r,k)+V(0,yy,0);o=.52/(2*pi/12)
    stick(f(4.4,i,z),f(3.4,i,z+4.2),.2,.2,0,core=3);stick(f(4.4,i,z),f(3.4,i+o,z+4.2),.1,.1,0,br=1)
    stick(f(3.5,i,z+4.2),f(3.5,i+1,z+4.2),.18,.18,ROOF,core=3);stick(f(3.5,i,z+4.25),V(0,z+5.4,0),.14,.14,ROOF,core=3)
    tube([f(3.55,i,z+4.05),f(3.55,i+1,z+4.05)],.03,ROOF,5,5)
# the firewood the crew stacks inside before the burn: pallets and lengths of lumber, crossed
for lay in range(9):
    yy=z+.1+lay*.27;R=2.3-lay*.10;n=8
    for j in range(n):
        t=-R+2*R*(j+.5)/n;l=math.sqrt(max(.2,R*R*1.25-t*t));a=V(t,yy,-l) if lay%2 else V(-l,yy,t);b_=V(t,yy,l) if lay%2 else V(l,yy,t);stick(a+V(*(rng.normal(0,.08,3)*V(1,.2,1))),b_+V(*(rng.normal(0,.08,3)*V(1,.2,1))),.16,.14,0,pile=1,fa=lambda p:12+np.linalg.norm(p-V(0,z+.5,0))*1.5)
# ---- the figure
NEON=[]
def limb(a,c,w0,w1,bone,depth=.34):
    a,c=V(*a),V(*c);d=c-a;L=np.linalg.norm(d);s=np.cross(V(0,0,1),d/L);s/=np.linalg.norm(s);n=max(3,int(L/.42));R=[]
    for sx in(-1,1):
        for sz in(-1,1):
            p0=a+s*w0*sx+V(0,0,depth*sz);p1=c+s*w1*sx+V(0,0,depth*sz*.8);R.append((p0,p1))
            m=max(2,round(L/2.4))
            for j in range(m):stick(p0+(p1-p0)*j/m,p0+(p1-p0)*(j+1)/m,.09,.09,bone,core=2)
        for sz in(1,-1):
            p0=a+s*w0*sx*1.05+V(0,0,sz*depth*1.35);p1=c+s*w1*sx*1.05+V(0,0,sz*depth*1.2);m=max(2,round(L/1.3))
            for j in range(m):NEON.append(tube([p0+(p1-p0)*j/m,p0+(p1-p0)*(j+1)/m],.035,bone,4))
    for i in range(n+1):
        t=i/n;Q=[p+(q-p)*t for p,q in R];stick(Q[0],Q[1],.05,.05,bone);stick(Q[2],Q[3],.05,.05,bone);stick(Q[0],Q[2],.05,.05,bone);stick(Q[1],Q[3],.05,.05,bone)
        if i<n:
            Q2=[p+(q-p)*(i+1)/n for p,q in R];k=i%2;stick(Q[0 if k else 2],Q2[2 if k else 0],.04,.04,bone,br=1);stick(Q[1 if k else 3],Q2[3 if k else 1],.04,.04,bone,br=1)
LG,TO=B['legs'],B['torso'];SH={}
for sd in(1,-1):
    limb((sd*1.15,Z,0),(sd*.62,Z+5.2,0),.30,.42,LG);SH[sd]=V(sd*1.35,Z+9.3,0);limb(SH[sd],(sd*2.15,Z+4.6,0),.26,.18,B['aR'] if sd>0 else B['aL'],.24)
limb((0,Z+5.0,0),(0,Z+9.6,0),.62,1.35,TO,.42);limb((0,Z+9.6,0),(0,Z+10.3,0),.22,.20,TO,.2)
hd=[(Z+10.2,.10),(Z+10.5,.42),(Z+11.2,.62),(Z+11.9,.55),(Z+12.4,.12)]
def cat(P,n):
    P=[V(*p) for p in P];o=[]
    for i in range(len(P)-1):
        a,b_,c,d=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for j in range(n):t=j/n;o.append(.5*(2*b_+(c-a)*t+(2*a-5*b_+4*c-d)*t*t+(3*b_-a-3*c+d)*t**3))
    return o+[P[-1]]
H=cat(hd,4)
for i in range(8):
    a=2*pi*i/8;tube([V(math.cos(a)*r,h,-math.sin(a)*r) for h,r in H],.04,TO,1,5)
    if i%2==0:NEON.append(tube([V(math.cos(a)*r*1.06,h,-math.sin(a)*r*1.06) for h,r in H],.03,TO,4,5))
for h,r in hd[1:4]:
    for q in range(4):tube([V(math.cos(2*pi*(q+e/6)/4)*r,h,-math.sin(2*pi*(q+e/6)/4)*r) for e in range(7)],.04,TO,1,5)
N=nH=len(PC);print('pieces',N,'tris',len(idx),'verts',len(pos))
# ---- what moves, and when. Arms go up slowly while the Man is still lit
def quat(R):q=np.zeros(4);mujoco.mju_mat2Quat(q,np.array(R,float).ravel());return q
def Rq(q):m=np.zeros(9);mujoco.mju_quat2Mat(m,q);return m.reshape(3,3)
def zrot(a):c,s_=math.cos(a),math.sin(a);return np.array([[c,-s_,0],[s_,c,0],[0,0,1.]])
NF=int((TE-TB)*FPS)+1;bones=np.zeros((NF,len(BN),7));bones[:,:,3]=1;vel=np.zeros((NF,len(BN),6));UP=2.52
def setb(f,b,R,p):bones[f,b,:3]=p;bones[f,b,3:]=quat(R)
arm=lambda t:UP*sm(1.0,6.0,t)+.025*math.sin(t*2.2)*sm(1,3,t)*(1-sm(6,8,t))
for f in range(NF):
    t=TB+f/FPS
    for sd,b in((1,B['aR']),(-1,B['aL'])):R=zrot(sd*arm(t));setb(f,b,R,SH[sd]-R@SH[sd])
# an arm that lets go: a loose body that turns about its shoulder, hangs on for a moment and drops
GEO='<geom type="box" size="60 1 60" pos="0 -1 0" contype="2" conaffinity="1" friction="1.1"/>'+''.join(f'<geom type="cylinder" fromto="0 0 0 0 {.5*(k+1)} 0" size="{r}" contype="2" conaffinity="1" friction="1"/>' for k,(r,_) in enumerate(TI))
ROOFG='<geom name="rf" type="cylinder" fromto="0 5.55 0 0 5.75 0" size="3.5" contype="2" conaffinity="1" friction=".8"/>'
for (sd,b),ta in zip(((1,B['aR']),(-1,B['aL'])),TA):
    R=zrot(sd*UP);ce=(SH[sd]+V(sd*2.15,Z+4.6,0))/2;ax=V(sd*2.15,Z+4.6,0)-SH[sd];L=np.linalg.norm(ax);ax/=L;h=ax*L/2
    m=mujoco.MjModel.from_xml_string(f'<mujoco><option gravity="0 -9.3 0" timestep="0.002" integrator="implicitfast"/><worldbody>{GEO}{ROOFG}<body name="a"><freejoint/><geom type="capsule" fromto="{-h[0]} {-h[1]} 0 {h[0]} {h[1]} 0" size=".25" mass="120" contype="1" conaffinity="2"/></body></worldbody></mujoco>');d=mujoco.MjData(m)
    d.qpos[:3]=R@(ce-SH[sd])+SH[sd];d.qpos[3:]=quat(R);f0=int(ta*FPS)
    for f in range(f0,NF):
        Rn=Rq(d.qpos[3:7]);setb(f,b,Rn,d.qpos[:3]-Rn@ce);vel[f,b,3:]=d.qvel[:3]
        while d.time<(f-f0+1)/FPS:
            s=d.time;d.qfrc_applied[:]=0
            # the shoulder still holds on one side: the arm swings outward and down around it, then tears off
            if s<1.15:
                sh=d.xpos[1]+d.xmat[1].reshape(3,3)@(SH[sd]-ce);ve=np.zeros(6);mujoco.mj_objectVelocity(m,d,mujoco.mjtObj.mjOBJ_BODY,1,ve,0);rr=sh-d.xpos[1];vs=ve[3:]+np.cross(ve[:3],rr);F=6e4*(SH[sd]-sh)-5e3*vs;d.qfrc_applied[:3]=F;d.qfrc_applied[3:6]=d.xmat[1].reshape(3,3).T@(np.cross(rr,F)+V(0,0,-sd*900)+V(0,0,0))
            mujoco.mj_step(m,d)
# the Man itself. None of the videos shows this: it tips forward over its feet, breaks at the hips as it comes down across the pavilion, and the roof goes under it
HP=Z+5.1;mt='contype="1" conaffinity="2"'
m=mujoco.MjModel.from_xml_string(f'''<mujoco><option gravity="0 -9.3 0" timestep="0.001" integrator="implicitfast"/><worldbody>{GEO}{ROOFG}
<body name="legs"><joint name="sx" type="slide" axis="1 0 0"/><joint name="sy" type="slide" axis="0 1 0"/><joint name="sz" type="slide" axis="0 0 1"/><joint name="lb" type="ball" pos="0 {Z} 0"/>
<geom type="capsule" fromto="1.15 {Z+.3} 0 .62 {Z+5} 0" size=".28" mass="420" {mt}/><geom type="capsule" fromto="-1.15 {Z+.3} 0 -.62 {Z+5} 0" size=".28" mass="420" {mt}/>
<body name="torso"><joint name="tb" type="ball" pos="0 {HP} 0" damping="900"/><geom type="capsule" fromto="-.5 {Z+5.6} 0 -.9 {Z+9.2} 0" size=".35" mass="330" {mt}/><geom type="capsule" fromto=".5 {Z+5.6} 0 .9 {Z+9.2} 0" size=".35" mass="330" {mt}/><geom type="sphere" pos="0 {Z+11.3} 0" size=".6" mass="150" {mt}/></body></body></worldbody></mujoco>''');d=mujoco.MjData(m)
def rv(q):w=q[0];v=q[1:];n=np.linalg.norm(v);return v*0 if n<1e-9 else v/n*2*math.atan2(n,w)
f0=int(TC*FPS);hit=None;ld,td=m.jnt_dofadr[3],m.jnt_dofadr[4];lq,tq=m.jnt_qposadr[3],m.jnt_qposadr[4]
for f in range(f0,NF):
    for nm,b in(('legs',LG),('torso',TO)):
        k=m.body(nm).id;setb(f,b,d.xmat[k].reshape(3,3) if f>f0 else np.eye(3),d.xpos[k].copy() if f>f0 else np.zeros(3));v=np.zeros(6);mujoco.mj_objectVelocity(m,d,mujoco.mjtObj.mjOBJ_BODY,k,v,0);vel[f,b]=v
    while d.time<(f-f0+1)/FPS:
        s=d.time;d.qfrc_applied[:]=0;grip=1-sm(3.9,4.5,s)
        for j in range(3):d.qfrc_applied[j]=-grip*(4e5*d.qpos[j]+3e4*d.qvel[j])+(0 if grip>.01 else 0)
        kl=(1-sm(0,1.6,s))*9e4;d.qfrc_applied[ld:ld+3]=-kl*rv(d.qpos[lq:lq+4])-2500*d.qvel[ld:ld+3]+(V(2600,0,-900)*min(1,s) if s<3.5 else 0)
        kt=(1 if hit is None else max(0,1-(s-hit)/.25))*1.6e5;d.qfrc_applied[td:td+3]+=-kt*rv(d.qpos[tq:tq+4])-(kt*.08)*d.qvel[td:td+3]
        mujoco.mj_step(m,d)
        if hit is None and d.ncon:hit=d.time;print('strikes after',round(hit,2))
hit=hit or 3.
for s in(0,1,2,2.5,3,3.5,4,5,7):
    b=bones[min(NF-1,int((TC+s)*FPS)),TO];print(s,'head at',(Rq(b[3:]/np.linalg.norm(b[3:]))@V(0,Z+11.3,0)+b[:3]).round(1),end=' | ')
print()
TR=TC+hit+.25  # then the roof
for f in range(NF):
    t=TB+f/FPS
    if t>TR:
        s=t-TR;y=min(3.7,.5*7*s*s);k=sm(0,1.1,s);R=zrot(-.10*k);c,q=math.cos(.3*k),math.sin(.3*k);Ry=np.array([[c,0,q],[0,1,0],[-q,0,c]]);Rx=np.array([[1,0,0],[0,math.cos(.22*k),-math.sin(.22*k)],[0,math.sin(.22*k),math.cos(.22*k)]]);R=Ry@Rx@R;pv=V(0,5.7,0);setb(f,ROOF,R,pv-R@pv+V(.5*k,-y,.9*k));vel[f,ROOF,4]=-7*s if s<1 else 0
def boneAt(b,t):
    x=max(0,min(len(bones)-1.001,(t-TB)*FPS));i=int(x);k=x-i;p=bones[i,b]*(1-k)+bones[i+1,b]*k;q=p[3:]/np.linalg.norm(p[3:]);return p[:3],Rq(q),vel[i,b]
# ---- who lets go when
for p in PC:
    a=arrive(p['c']) if not p.get('pile') else 12+np.linalg.norm(p['c']-V(0,2,0))*1.5;p['ign']=a;b=p['b'];u=rng.uniform
    if p['k']==4:r=a+u(6,26)                 # the tubes crack and drop
    elif p['k']==5:r=a+u(12,40)
    elif p['k']==2:r=999.
    elif p.get('pile'):r=a+u(45,100)
    elif b==0:r=TR+u(.0,.7)+(u(1,9) if rng.random()<.3 else 0) if p.get('core') else a+u(28,70)   # posts
    elif b==ROOF:r=TR+u(.75,1.1)
    elif p.get('core')==2:r=999
    elif p.get('br'):r=a+u(26,75) if rng.random()<.6 else 999
    else:r=a+u(30,80) if rng.random()<.4 else 999
    if b in(3,4) and r>TA[1 if b==3 else 0]-.5:r=TA[1 if b==3 else 0]+u(1.9,3.2)
    if b in(1,2) and r>TC-.5:r=TC+hit+(rng.exponential(.5) if b==2 else rng.exponential(.9)+.1)
    p['rel']=min(r,TE-4) if r<998 else 999.
TF=24;KF=np.zeros((nH,TF,7));FD=.125
def drop(ids):
    b=''
    for i in ids:
        h=[max(.02,x) for x in PC[i]['h']];vol=8*h[0]*h[1]*h[2];b+=f'<body name="p{i}"><freejoint/><geom type="box" size="{h[0]:.3f} {h[1]:.3f} {h[2]:.3f}" mass="{max(3.,vol*350):.2f}" contype="1" conaffinity="2"/></body>'
    m=mujoco.MjModel.from_xml_string(f'<mujoco><option gravity="0 -9.3 0" timestep="0.0025" integrator="implicitfast" density="1.1" viscosity="0.0005"/><default><geom friction=".9 .02 .01" solref="0.02 1.1"/></default><worldbody>{GEO}<geom type="box" size="1.5 .7 1.5" pos="0 2.1 0" contype="2" conaffinity="1"/>{b}</worldbody></mujoco>');d=mujoco.MjData(m)
    for j,i in enumerate(ids):
        p=PC[i];t=p['rel'];bp,bR,bv=boneAt(p['b'],t);x=bR@p['c']+bp;Q=bR@np.array(p['ax']).T;d.qpos[j*7:j*7+3]=x;d.qpos[j*7+3:j*7+7]=quat(Q);k=.7
        v=bv[3:]+np.cross(bv[:3],x-bp) if np.any(bv) else np.zeros(3);o=V(x[0],0,x[2]);o=o/(np.linalg.norm(o)+.5)*(.9 if p['b']==0 else .5)
        d.qvel[j*6:j*6+3]=np.clip(v,-9,9)*.8+rng.normal(0,k,3)*V(1,.3,1)+o;d.qvel[j*6+3:j*6+6]=rng.normal(0,.9,3)
    for f_ in range(TF):
        for j,i in enumerate(ids):q=Rq(d.qpos[j*7+3:j*7+7])@np.array(PC[i]['ax']);KF[i,f_,:3]=d.qpos[j*7:j*7+3];KF[i,f_,3:]=quat(q)
        while d.time<(f_+1)*FD:mujoco.mj_step(m,d)
ids=[i for i in range(nH) if PC[i]['rel']<900]
for k in range(0,len(ids),40):drop(ids[k:k+40])
for i in range(nH):
    if PC[i]['rel']>900:KF[i,:,:3]=PC[i]['c'];KF[i,:,3]=1
for A in(KF,bones.transpose(1,0,2)):
    for i in range(A.shape[0]):
        for k in range(1,A.shape[1]):
            if A[i,k,3:]@A[i,k-1,3:]<0:A[i,k,3:]*=-1
# ---- where the fire feeds
SP=[]
for i,p in enumerate(PC):
    if p['k']>3:continue
    h=p['h'];ar=4*(h[0]+h[1])*h[2] if p['k']==1 else 4*h[0]*h[2];n=ar*(5.5 if p['k']==1 else 2.2)*(.55 if p.get('pile') else 1);n=max(1 if p['k']==1 else 0,int(n)+(rng.random()<n%1))
    for _ in range(n):
        x=p['c']+sum(a*g*rng.uniform(-1,1) for a,g in zip(p['ax'],h));t=arrive(x) if not p.get('pile') else 12+np.linalg.norm(x-V(0,2,0))*1.5;SP.append((*x,i,t+rng.normal(0,.5),rng.random()))
SP=np.array(SP,np.float32);rng.shuffle(SP);print('fire points',len(SP))
out={'n':N,'nH':nH,'tc':TC,'tb':TB,'hit':float(hit),'bf':FPS,'bn':len(BN),'bt':len(bones),'kf':TF,'kd':FD,'nv':len(pos),'ni':len(idx)*3,'ns':len(SP)};buf=b'';o={}
def put(n,a):
    global buf
    buf+=b'\0'*(-len(buf)%4);o[n]=[len(buf),a.size,a.dtype.name];buf+=a.tobytes()
q16=lambda a,s:np.clip(np.round(a*s),-32767,32767).astype(np.int16)
put('pos',q16(np.array(pos),1500));put('nor',np.clip(np.round(np.array(nor)*127),-127,127).astype(np.int8));put('uv',q16(np.array(uv),1500));put('pid',np.array(pid,np.uint16));put('ign',q16(np.array(ign),200));put('idx',np.array(idx,np.uint32 if len(pos)>65535 else np.uint16).ravel())
put('pk',np.array([p['k'] for p in PC],np.uint8));put('pb',np.array([p['b'] for p in PC],np.uint8));put('pc',q16(np.array([p['c'] for p in PC]),1500));put('pt',np.array([[p['ign'],p['rel']] for p in PC],np.float32))
put('bo',np.concatenate([q16(bones[:,:,:3],1000),q16(bones[:,:,3:],32767)],2).transpose(1,0,2).copy());put('fr',np.concatenate([q16(KF[:,:,:3],1000),q16(KF[:,:,3:],32767)],2));put('sp',SP)
out['o']=o;json.dump(out,open('man.json','w'));open('man.bin','wb').write(buf);print('bytes',len(buf),'packed',len(gzip.compress(buf,9)))
