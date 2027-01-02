# Embrace (2014) as timber: what stood under the boards, measured from photos of its burn (two splayed towers, decks, four truss arms, basket heads of
# ribs and hoops, rough slats nailed all around). When each stick catches fire and how it all comes down. The boards themselves come from the game's model.
# Axes as on the page: x across, y up, z to the front. Writes embrace.json and embrace.bin
import numpy as np,math,json,random,gzip,mujoco
import embrace_sdf as E
from skimage.measure import find_contours
from scipy.ndimage import map_coordinates
random.seed(7);rng=np.random.default_rng(7);V=lambda *a:np.array(a,float);pi=math.pi
BN=['base','T1','T2','S1','S2','HT'];B={n:i for i,n in enumerate(BN)}
FPS=10;TB=0.;TE=132.;TC=95.5  # the smaller tower goes at TS, the taller one at TC
TS=90.;TH=80.;TK=72.  # the two heads: the taller one's tips over the back, the smaller one's caves in
def sm(a,b,x):x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x)
# when the boards catch fire: from the crowns down, between the two first, the backs last. The same formula stands in embrace.js
def skin(p):
    x,y=p[0],p[1]
    if x<.25:return (8+(21.9-y)*1.9 if y>14 else 23+(14-y)*1.5)+max(0,-x-4)*1.3*sm(15,12,y)
    return (9.5+(17.7-y)*2.1 if y>11 else 23.6+(11-y)*1.5)+max(0,x-5)*1.3*sm(12.5,9.5,y)
arrive=lambda p:skin(p)+3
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

b2=lambda x,y,z:V(x,z,-y)  # from the model's axes to the page's
W=.19
def quad(c,hx,hy,z):return [b2(c[0]+sx*hx,c[1]+sy*hy,z) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]
_st=stick
def deep(P):P=np.atleast_2d(P);q=((np.stack([P[:,0],-P[:,2],P[:,1]],1)-np.array(E.O))/E.h).T;return map_coordinates(E.F,q,order=1,mode='nearest')
def stick(a,b,w,h,bone,*r,**k):
    a,b=V(*a),V(*b);n=max(4,int(np.linalg.norm(b-a)/.1));T=np.linspace(0,1,n+1);d=deep(a+(b-a)*T[:,None]);ok=(d<-(.10+max(w,h)*.5))|(a[1]+(b[1]-a[1])*T<-.1);best=(0,0);i=0
    while i<=n:
        if ok[i]:
            j=i
            while j<n and ok[j+1]:j+=1
            if j-i>best[1]-best[0]:best=(i,j)
            i=j
        i+=1
    i,j=best
    if (j-i)/n*np.linalg.norm(b-a)<.3:return None
    return _st(a+(b-a)*T[i],a+(b-a)*T[j],w,h,bone,*r,**k)
# ---- the towers: eight legs each, hoops, crosses in every bay
def tower(c,w0,w1,zs,cut,b1,b_,mid,lw=.30):
    top=zs[-1];w=lambda z:w0+(w1-w0)*min(1,z/13.);L=[]
    bone=lambda z:b1 if z<cut-.01 else b_
    for k in range(len(zs)-1):
        z0,z1=zs[k],zs[k+1];A,C=quad(c,w(z0),w(z0)*.92,z0),quad(c,w(z1),w(z1)*.92,z1);bn=bone(z0)
        for i in range(4):
            a,e,a1,e1=A[i],A[(i+1)%4],C[i],C[(i+1)%4];stick(a,a1,lw,lw,bn,core=1)
            for f in mid:stick(a+(e-a)*f,a1+(e1-a1)*f,.2,.2,bn,core=1)
            stick(a1,e1,.24,.16,bn,core=1);d=(e1-a1)/np.linalg.norm(e1-a1);stick(a1-d*.5+V(0,-.16,0),e1+d*.5+V(0,-.16,0),.09,.22,bn,core=1)
            F=[0,*mid,1]
            for j in range(len(F)-1):
                p,q=F[j],F[j+1];h_=max(1,round(np.linalg.norm(a1-a)/2.1))
                for m in range(h_):
                    u0,u1=m/h_,(m+1)/h_;P=lambda f,u:(a+(e-a)*f)*(1-u)+(a1+(e1-a1)*f)*u
                    if (j+m)%2 or h_==1:stick(P(p,u0),P(q,u1),.13,.10,bn,br=1)
                    if not (j+m)%2 or h_==1:stick(P(q,u0),P(p,u1),.13,.10,bn,br=1)
                    if m:stick(P(p,u0),P(q,u0),.12,.10,bn,br=1)
def deck(x0,x1,y0,y1,z,bn,n=7):
    for i in range(n+1):
        x=x0+(x1-x0)*i/n;stick(b2(x,y0-.3,z-.12),b2(x,y1+.3,z-.12),.1,.24,bn,core=1)
    for y in(y0,y1):stick(b2(x0-.4,y,z-.30),b2(x1+.4,y,z-.30),.16,.26,bn,core=1)
    m=int((y1-y0)/.5)
    for j in range(m):
        y=y0+(y1-y0)*(j+.5)/m
        if rng.random()<.75:stick(b2(x0-rng.uniform(0,.5),y,z+.03),b2(x1+rng.uniform(0,.5),y,z+.03),.34,.05,bn,fl=1)
def truss(a,c,bn,w=1.15):
    a,c=b2(*a),b2(*c);d=c-a;L=np.linalg.norm(d);d/=L;s=np.cross(V(0,1,0),d);s/=np.linalg.norm(s);u=np.cross(d,s);n=max(4,round(L/1.15));g=[a+d*L*i/n for i in range(n+1)];R=[(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)];P=lambda i,k:g[i]+s*w*R[k][0]+u*w*R[k][1]
    for k in range(4):
        for i in range(0,n,3):stick(P(i,k),P(min(n,i+3),k),.15,.15,bn,tr=1)
        for i in range(n):
            e=(k+1)%4;stick(P(i,k),P(i,e),.09,.12,bn,tr=1);stick(P(i,k if i%2 else e),P(i+1,e if i%2 else k),.09,.12,bn,tr=1)
ZT=[0,2.4,4.6,7.75,10.4,13.2,16.1];ZS=[0,2.2,4.4,7.85,10.4,12.75]
tower((-4.0,0),2.9,1.95,ZT,7.75,B['T1'],B['T2'],(.33,.67));tower((4.4,0),2.25,1.25,ZS,7.85,B['S1'],B['S2'],(.5,))
deck(-9.4,-6.2,-3.4,3.4,7.75,0,5);deck(-7.6,-1.4,-2.7,2.7,10.4,B['T2'],8);deck(-6.9,-.6,-2.6,2.6,16.1,B['T2'],8);deck(1.7,7.9,-3.0,3.0,4.4,0,8);deck(2.6,6.6,-2.2,2.2,7.85,B['S2'],6);deck(1.9,6.5,-2.0,2.0,12.75,B['S2'],7)
for x in(-9.4,-6.9):
    for y in(-3.3,0,3.3):stick(b2(x,y,0),b2(x-.25 if x<-9 else x,y,7.6),.2,.2,0,core=2)
    for y in(-3.3,0):
        for z in(0,3.8):stick(b2(x,y,z),b2(x,y+3.3,z+3.7),.12,.1,0,br=1);stick(b2(x,y+3.3,z),b2(x,y,z+3.7),.12,.1,0,br=1)
for y in(-3.3,3.3):
    for z in(0,3.8):stick(b2(-9.4,y,z),b2(-6.9,y,z+3.7),.12,.1,0,br=1)
for x in(1.8,7.8):
    for y in(-2.9,-1,1,2.9):stick(b2(x,y,0),b2(x,y,4.2),.18,.18,0,core=2)
    for y in(-2.9,1):stick(b2(x,y,.1),b2(x,y+1.9,4.1),.12,.1,0,br=1);stick(b2(x,y+1.9,.1),b2(x,y,4.1),.12,.1,0,br=1)
# braces that carry the heads, flaring out under them
for cx,w,z0,z1,o,bn in((-4.0,1.9,13.4,16.0,1.5,B['T2']),(4.4,1.25,10.6,12.6,1.2,B['S2'])):
    for i in range(12):
        a=i/12*2*pi;c_,s_=math.cos(a),math.sin(a);m=w/max(abs(c_),abs(s_));stick(b2(cx+c_*m,s_*m,z0),b2(cx+c_*(w+o)*1.05,s_*(w+o)*.85,z1),.14,.14,bn,core=1)
truss((-8.9,-4.5,9.6),(.0,-5.7,.5),0);truss((-5.2,4.3,10.6),(5.0,5.8,.5),0);truss((9.3,-4.1,6.9),(4.2,-5.1,.5),0,1.0);truss((8.4,3.7,6.9),(.2,6.3,.7),0,.95)
# ---- rings around the body, cut out of its shape a little under the boards
def rings(z,inset,side=0):
    k=(z-E.O[2])/E.h;i=int(k);f=k-i;s=E.F[:,:,i]*(1-f)+E.F[:,:,i+1]*f
    if side:s=np.maximum(s,(E.X[:,:,0]-.35)*side*-1)
    return [c*E.h+np.array(E.O[:2]) for c in find_contours(s,-inset) if len(c)>12]
def walk(c):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))];return d,lambda s:np.array([np.interp(s%d[-1],d,c[:,0]),np.interp(s%d[-1],d,c[:,1])])
def who(x,z):return (B['HT'] if z>16.3 else B['T2'] if z>10.4 else 0) if x<.25 else (B['S2'] if z>7.85 else 0)
def slats(z,lo,hi,skip,w=.13):
    for c in rings(z,.30):
        d,P=walk(c);s=rng.uniform(0,1)
        while s<d[-1]:
            l=rng.uniform(lo,hi);a,e=P(s),P(s+l);s+=l*rng.uniform(.8,1.0)
            if rng.random()<skip or abs((a+e)[0]/2)<.0:continue
            u=(e-a)/(np.linalg.norm(e-a)+1e-6);a=a-u*rng.uniform(.05,.5);e=e+u*rng.uniform(.05,.5);bn=who((a+e)[0]/2,z);stick(b2(*a,z+rng.normal(0,.03)),b2(*e,z+rng.normal(0,.05)),.05,w,bn,sl=1)
for z in np.arange(.7,12.9,.66):slats(z,1.1,2.1,.25)
for z in np.arange(13.1,21.3,.46):slats(z,.9,1.7,.18)
for z0 in np.arange(.1,12.2,2.0):  # uprights between them
    z1=z0+2.1
    for c in rings(z0+.05,.36):
        d,P=walk(c);C1=[x for x in rings(z1,.36)]
        for s in np.arange(rng.uniform(0,1),d[-1],1.35):
            a=P(s);q=min((x[np.argmin(((x-a)**2).sum(1))] for x in C1),key=lambda q:((q-a)**2).sum(),default=None)
            if q is None or np.linalg.norm(q-a)>1.9:continue
            stick(b2(*a,z0),b2(*q,z1),.13,.09,who(a[0],z0+1),up=V(1,0,0),sl=2)
# ---- the heads: ribs from the hoop over the crown, leaning sticks between them
def basket(cx,zs,nr,bn,r=.34):
    R=[]
    for z in zs:
        cs=[c for c in rings(z,r,-1 if cx<0 else 1) if (c[:,0].mean()<.25)==(cx<0)];c=max(cs,key=len);o=c.mean(0);o[0]=o[0]*.5+cx*.5;an=np.unwrap(np.arctan2(c[:,1]-o[1],c[:,0]-o[0]));rr=np.hypot(c[:,0]-o[0],c[:,1]-o[1]);an=np.mod(an,2*pi);j=np.argsort(an)
        R.append([b2(*(o+np.interp(a,an[j],rr[j],period=2*pi)*np.array([math.cos(a),math.sin(a)])),z) for a in [2*pi*i/nr for i in range(nr)]])
    for k in range(len(R)-1):
        for i in range(nr):
            stick(R[k][i],R[k+1][i],.13,.15,bn,rib=1)
            if i%2==0:stick(R[k][i],(R[k+1][i]+R[k+1][(i+1)%nr])/2,.1,.1,bn,rib=2);stick(R[k][(i+1)%nr],(R[k+1][i]+R[k+1][(i+1)%nr])/2,.1,.1,bn,rib=2)
    for k in range(len(R)):
        for i in range(nr):stick(R[k][i],R[k][(i+1)%nr],.12,.2 if k in(0,len(R)-1) else .14,bn,rib=1)
    o=sum(R[-1])/nr+V(0,.15,0)
    for i in range(0,nr,2):stick(R[-1][i],o,.1,.12,bn,rib=1)
basket(-3.9,[16.2,18.2,20.1,21.35],24,B['HT']);basket(4.3,[12.85,14.5,15.9,16.9],22,B['S2'])
N=nH=len(PC);print('pieces',N,'tris',len(idx),'verts',len(pos))
# ---- what moves as a whole
def quat(R):q=np.zeros(4);mujoco.mju_mat2Quat(q,np.array(R,float).ravel());return q
def Rq(q):m=np.zeros(9);mujoco.mju_quat2Mat(m,q);return m.reshape(3,3)
def rot(ax,a):
    ax=np.array(ax,float)/np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
# ---- the towers and the big head come down as what they are: stiff cages, storey by storey and side by side, held together by joints that give way when the load gets
# too high. Worked out with MuJoCo. Nothing is led along a path: the fire takes the legs on one side, the rest follows
NF=int((TE-TB)*FPS)+1;bones=np.zeros((NF,len(BN),7));bones[:,:,3]=1;vel=np.zeros((NF,len(BN),6));REL={};LAND={}
def newbone(n):
    global bones,vel
    BN.append(n);B[n]=len(BN)-1;e=np.zeros((NF,1,7));e[:,:,3]=1;bones=np.concatenate([bones,e],1);vel=np.concatenate([vel,np.zeros((NF,1,6))],1);return B[n]
def wreck(t0,parts,joints,static,cut,dur,heap,seed,kick=None,stiff=1.,soft=1.0,hard=900):
    """parts: {name:(bone,[pieces])}. joints: [(a,b or None for the ground,force,torque)]. cut(i): is this piece burned through, so that it no longer carries"""
    r=np.random.default_rng(seed);names=list(parts);com={};xml='';gp=[]
    for n in names:
        b,ps=parts[n];w=np.array([8*np.prod(np.maximum(PC[i]['h'],.02)) for i in ps]);com[n]=(np.array([PC[i]['c'] for i in ps])*w[:,None]).sum(0)/w.sum();c=com[n];xml+=f'<body name="{n}" pos="{c[0]:.4f} {c[1]:.4f} {c[2]:.4f}"><freejoint/>'
        for i in ps:
            q=quat(np.array(PC[i]['ax']).T);h=np.maximum(PC[i]['h'],.03);d=PC[i]['c']-c
            if cut(i):ax_=np.array(PC[i]['ax'][2]);ax_=ax_*(1 if ax_[1]>0 else -1);d=d+ax_*h[2]*.80;h=h*V(1,1,.20);REL[i]=t0+.05+.5*r.random()# burned off at the foot
            xml+=f'<geom type="box" pos="{d[0]:.4f} {d[1]:.4f} {d[2]:.4f}" quat="{q[0]:.5f} {q[1]:.5f} {q[2]:.5f} {q[3]:.5f}" size="{h[0]:.3f} {h[1]:.3f} {h[2]:.3f}" density="380" contype="1" conaffinity="{2 if PC[i]['c'][1]<2.6 else 6}"/>';gp.append(i)
        xml+='</body>'
    st=''.join(f'<geom type="box" pos="{c[0]} {c[1]} {c[2]}" size="{h[0]} {h[1]} {h[2]}" contype="2" conaffinity="1"/>' for c,h in static);hp=''.join(f'<geom type="ellipsoid" pos="{c[0]} 0 {c[1]}" size="{h[0]} {h[1]} {h[2]}" contype="4" conaffinity="0"/>' for c,h in heap)
    eq=''.join(f'<weld body1="{a}"'+(f' body2="{b}"' if b else '')+' solref="0.02 1.2"/>' for a,b,*_ in joints)
    m=mujoco.MjModel.from_xml_string(f'<mujoco><option gravity="0 -9.3 0" timestep="0.002" integrator="implicitfast" density="2.2" viscosity="0.0005"/><size memory="200M"/><default><geom friction=".8 .02 .01" solref="0.025 1.4" solimp=".8 .95 .02"/></default><worldbody><geom type="box" size="80 1 80" pos="0 -1 0" contype="2" conaffinity="1"/>{st}{hp}{xml}</worldbody><equality>{eq}</equality></mujoco>');d=mujoco.MjData(m);mujoco.mj_forward(m,d)
    if kick:kick(m,d,names)
    ng0=m.ngeom-len(gp);f0=int(t0*FPS);over=np.zeros(len(joints));top_=np.zeros((len(joints),2));first={};lastf=f0-1;hist=[]
    for st_ in range(int(dur/.002)):
        mujoco.mj_step(m,d);t=t0+d.time
        # joints that are overloaded for a moment give way; all of them get weaker, they are on fire
        if d.nefc:
            e=d.efc_type==0
            if e.any():
                F=d.efc_force[e];I=d.efc_id[e]
                for k in range(len(joints)):
                    f=F[I==k]
                    if len(f)==6 and d.eq_active[k]:
                        fo,to=np.linalg.norm(f[:3]),np.linalg.norm(f[3:]);w=math.exp(-d.time*soft*.35);over[k]=over[k]+.002 if fo>joints[k][2]*w*stiff or to>joints[k][3]*w*stiff else max(0,over[k]-.004)
                        top_[k]=np.maximum(top_[k],(fo,to)) if d.time>.4 else top_[k]
                        if over[k]>.03 and d.time>.5:d.eq_active[k]=0;hist.append((round(d.time,2),joints[k][0],joints[k][1]))
        for k in range(d.ncon):
            c=d.contact[k];g=max(c.geom1,c.geom2)-ng0
            if g<0:continue
            f6=np.zeros(6);mujoco.mj_contactForce(m,d,k,f6);b=m.geom_bodyid[g+ng0]-1;i=gp[g]
            if f6[0]>hard and d.time>.6:
                if b not in first and f6[0]>hard*2.8:first[b]=t
                if f6[0]>hard*1.7:REL.setdefault(i,t+r.exponential(.18))
        f=int(t*FPS)
        if f>lastf:
            lastf=f
            for n,bi in zip(names,range(1,len(names)+1)):
                R=d.xmat[bi].reshape(3,3);x=d.xpos[bi];b=parts[n][0];setb(f,b,R,x-R@com[n]);v6=np.zeros(6);mujoco.mj_objectVelocity(m,d,mujoco.mjtObj.mjOBJ_BODY,bi,v6,0);vel[f,b,:3]=v6[:3];vel[f,b,3:]=v6[3:]+np.cross(v6[:3],-R@com[n]);bones[f+1:,b]=bones[f,b]
    last=sorted(first.values())[int(len(first)*.7)] if first else t0+2
    for bi,n in enumerate(names):
        a=min(first.get(bi,9e9),last+.4);LAND[n]=a
        for i in parts[n][1]:REL[i]=min(REL.get(i,9e9),a+.15+min(1.6,r.exponential(.5)))
    print('mass',round(sum(m.body_mass[1:])),'top loads',[(int(a),int(b)) for a,b in top_]);print('wreck',t0,'joints',hist,'landed',{n:round(LAND[n]-t0,2) for n in names})
def setb(f,b,R,p):
    if f<NF:bones[f,b,:3]=p;bones[f,b,3:]=quat(R)
def storeys(tag,bs,ys,axis,mid,t0,edge,drop_,seed,F0,T0):
    parts={};P0=[i for i,p in enumerate(PC) if p['b'] in bs]
    for k in range(len(ys)-1):
        for sd in(0,1):
            l=[i for i in P0 if (ys[k]-.35<=PC[i]['c'][1]<(ys[k+1]-.35 if k<len(ys)-2 else 99)) and (PC[i]['c'][axis]>mid)==bool(sd)]
            n=f'{tag}{k}{sd}';b=newbone(n)
            for i in l:PC[i]['b']=b
            parts[n]=(b,[i for i in l if PC[i].get('core') or PC[i].get('fl') or PC[i].get('rib')==1 or i in STAY])
    J=[]
    for k in range(len(ys)-1):
        h=1-.55*k/len(ys);J.append((f'{tag}{k}0',f'{tag}{k}1',F0*.5*h,T0*.5*h))
        if k:
            for sd in(0,1):J.append((f'{tag}{k-1}{sd}',f'{tag}{k}{sd}',F0*h,T0*h))
    other=1-edge;J.append((f'{tag}0{other}',None,F0*.11,T0*.10))
    lowc=lambda i:PC[i]['b']==B[f'{tag}0{edge}'] and abs(PC[i]['ax'][2][1])>.5
    wreck(t0,parts,J,[],lowc,8.,drop_,seed)
STAY=set()
S_H=[((0,0),(9.0,.75,4.9))]
storeys('S',(B['S1'],B['S2']),ZS,0,4.4,TS,1,S_H,3,3.2e5,6e5)
storeys('T',(B['T1'],B['T2']),ZT,0,-4.,TC,1,S_H,4,6.0e5,1.1e6)
hS=min(v for k,v in LAND.items() if k[0]=='S' and k[1]>'1')-TS;hT=min(v for k,v in LAND.items() if k[0]=='T' and k[1]>'1')-TC
# the taller head: what carries it gives way on the outside. It leans out, rolls over the edge, knocks against the decks on its way, and breaks up
HP={}
for i,p in enumerate(PC):
    if p['b']!=B['HT']:continue
    c=p['c'];k=int((math.atan2(c[2],c[0]+3.9)+pi)/(pi/2))%4;n=f'H{k}'
    if n not in HP:HP[n]=(newbone(n),[])
    p['b']=HP[n][0]
    if p.get('rib'):HP[n][1].append(i)
wreck(TH,HP,[(f'H{a}',f'H{b_}',1.5e4,2.6e4) for a,b_ in((0,1),(1,2),(2,3),(3,0),(0,2),(1,3))],[((-1.5,15.95,0),(1.5,.12,2.5)),((-3.2,14.2,0),(1.5,1.2,1.9)),((-4.4,10.3,0),(3.1,.12,2.7)),((-4,9,0),(2.1,1.2,2.)),((-7.8,7.6,0),(1.6,.12,3.4)),((-5.6,3.8,0),(3.6,3.7,3.2))],lambda i:False,6.,[((-9,0),(3.5,.5,4))],5,hard=5000)
hH=max(LAND[n] for n in HP)-TH;print('strike after',hS,hT,'head',hH)
def boneAt(b,t):
    x=max(0,min(len(bones)-1.001,(t-TB)*FPS));i=int(x);k=x-i;p=bones[i,b]*(1-k)+bones[i+1,b]*k;q=p[3:]/np.linalg.norm(p[3:]);return p[:3],Rq(q),vel[i,b]
# ---- who lets go when
for p in PC:
    c=p['c'];a=arrive(c);b=p['b'];u=rng.uniform;x=c[0]
    if p.get('core'):a+=u(3,8)
    p['ign']=a
    own=TC if x<.25 else TS;hit=own+(hT if x<.25 else hS)
    if p.get('sl')==1:r=a+u(10,34)
    elif p.get('sl')==2:r=a+u(16,42)
    elif p.get('tr'):r=(u(60,74) if x>0 else u(68,88))
    elif p.get('br'):r=a+u(30,90) if rng.random()<.45 else 999
    elif p.get('fl'):r=a+u(14,50)
    elif p.get('rib')==2:r=a+u(28,60)
    elif p.get('rib'):r=999 if BN[b][0]=='H' else TK+(18-c[1])*.45+rng.exponential(.5)
    elif p.get('core')==2:r=u(78,own+2)
    elif b==0:r=u(66,own)
    else:r=999
    i=len([0 for q in PC if 'rel' in q]);br_=REL.get(i)
    if br_ is not None:r=min(r,br_) if p.get('rib')!=2 else r
    elif b:r=min(r,LAND[BN[b]]+rng.exponential(.5))
    if b==0:r=min(r,hit+.1+min(.7 if c[1]>3 else 3.,rng.exponential(.25 if c[1]>3 else .5)))# nothing is left to hold it up once its tower is down
    p['rel']=min(r,TE-4)
GEO='<geom type="box" size="60 1 60" pos="0 -1 0" contype="2" conaffinity="1" friction="1.1"/>'
TF=24;KF=np.zeros((nH,TF,7));FD=.18
def drop(ids):
    b='';T_=np.mean([PC[i]['rel'] for i in ids]);H_=.35+1.25*min(1,max(0,(T_-60)/42))# the heap that is there already: it grows
    b+=f'<geom type="ellipsoid" size="9.5 {H_:.2f} 5.2" contype="4" conaffinity="0"/><geom type="ellipsoid" size="3.6 {H_*.45:.2f} 3.4" pos="-4 0 11.5" contype="4" conaffinity="0"/>'
    for i in ids:
        bp,bR,_=boneAt(PC[i]['b'],PC[i]['rel']);E_=[bR@(PC[i]['c']+np.array(PC[i]['ax'][2])*PC[i]['h'][2]*e)+bp for e in(-1,-.5,0,.5,1)];ins=any(((x[0]/9.7)**2+(x[1]/(H_+.2))**2+(x[2]/5.4)**2)<1 or ((x[0]+4)/3.8)**2+(x[1]/(H_*.45+.2))**2+((x[2]-11.5)/3.6)**2<1 for x in E_)# what stands in the heap already is not thrown out by it
        h=[max(.02,x) for x in PC[i]['h']];vol=8*h[0]*h[1]*h[2];b+=f'<body name="p{i}"><freejoint/><geom type="box" size="{h[0]:.3f} {h[1]:.3f} {h[2]:.3f}" mass="{max(3.,vol*350):.2f}" contype="1" conaffinity="{2 if ins else 6}"/></body>'
    m=mujoco.MjModel.from_xml_string(f'<mujoco><option gravity="0 -9.3 0" timestep="0.0025" integrator="implicitfast" density="1.1" viscosity="0.0005"/><default><geom friction=".9 .02 .01" solref="0.02 1.1"/></default><worldbody>{GEO}{b}</worldbody></mujoco>');d=mujoco.MjData(m)
    for j,i in enumerate(ids):
        p=PC[i];t=p['rel'];bp,bR,bv=boneAt(p['b'],t);x=bR@p['c']+bp;Q=bR@np.array(p['ax']).T;d.qpos[j*7:j*7+3]=x;d.qpos[j*7+3:j*7+7]=quat(Q);k=.7
        v=bv[3:]+np.cross(bv[:3],x-bp) if np.any(bv) else np.zeros(3);v[1]=min(v[1],.3);o=V(x[0],0,x[2]);o=o/(np.linalg.norm(o)+.5)*(.9 if p['b']==0 else .5)
        d.qvel[j*6:j*6+3]=np.clip(v,-9,9)*.8+rng.normal(0,k,3)*V(1,.3,1)+o;d.qvel[j*6+3:j*6+6]=rng.normal(0,.9,3)
    for f_ in range(TF):
        for j,i in enumerate(ids):q=Rq(d.qpos[j*7+3:j*7+7])@np.array(PC[i]['ax']);KF[i,f_,:3]=d.qpos[j*7:j*7+3];KF[i,f_,3:]=quat(q)
        while d.time<(f_+1)*FD:
            mujoco.mj_step(m,d);v=d.qvel.reshape(-1,6);v[:,1]=np.minimum(v[:,1],.9)# two sticks that began inside each other must not shoot apart
            sp_=np.hypot(v[:,0],v[:,2]);k=np.minimum(1,5.5/np.maximum(sp_,1e-6));v[:,0]*=k;v[:,2]*=k;v[:,3:]=np.clip(v[:,3:],-9,9)
ids=sorted([i for i in range(nH) if PC[i]['rel']<900],key=lambda i:PC[i]['rel'])
for k in range(0,len(ids),40):drop(ids[k:k+40])
for i in range(nH):
    if PC[i]['rel']>900:KF[i,:,:3]=PC[i]['c'];KF[i,:,3]=1
for A in(KF,bones.transpose(1,0,2)):
    for i in range(A.shape[0]):
        for k in range(1,A.shape[1]):
            if A[i,k,3:]@A[i,k-1,3:]<0:A[i,k,3:]*=-1
L_=[i for i in range(nH) if PC[i]['rel']<900];up=[i for i in L_ if abs((Rq(KF[i,-1,3:])@PC[i]['ax'][2])[1])>.45 and max(PC[i]['h'])>.5];print('still upright',len(up),'of',len(L_),'high',sum(KF[i,-1,1]>1.2 for i in L_),'latest',max(PC[i]['rel'] for i in L_))
# ---- where the fire feeds
SP=[]
for i,p in enumerate(PC):
    h=p['h'];n=4*(h[0]+h[1])*h[2]*(3.2 if p.get('core') else 2.6 if not p.get('sl') else 2.4);n=max(0,int(n)+(rng.random()<n%1))
    for _ in range(n):
        x=p['c']+sum(a*g*rng.uniform(-1,1) for a,g in zip(p['ax'],h));SP.append((*x,i,max(p['ign'],arrive(x))+rng.normal(0,.6),rng.random()))
SP=np.array(SP,np.float32);rng.shuffle(SP);print('fire points',len(SP))
np.savez('/tmp/px.npz',ax=np.array([p['ax'][2] for p in PC]),h=np.array([p['h'][2] for p in PC]))
out={'n':N,'nH':nH,'tc':TC,'tb':TB,'hit':float(hT),'bf':FPS,'bn':len(BN),'bt':len(bones),'kf':TF,'kd':FD,'nv':len(pos),'ni':len(idx)*3,'ns':len(SP)};buf=b'';o={}
def put(n,a):
    global buf
    buf+=b'\0'*(-len(buf)%4);o[n]=[len(buf),a.size,a.dtype.name];buf+=a.tobytes()
q16=lambda a,s:np.clip(np.round(a*s),-32767,32767).astype(np.int16)
put('pos',q16(np.array(pos),1500));put('nor',np.clip(np.round(np.array(nor)*127),-127,127).astype(np.int8));put('uv',q16(np.array(uv),1500));put('pid',np.array(pid,np.uint16));put('ign',q16(np.array(ign),200));put('idx',np.array(idx,np.uint32 if len(pos)>65535 else np.uint16).ravel())
put('pk',np.array([p['k'] for p in PC],np.uint8));put('pb',np.array([p['b'] for p in PC],np.uint8));put('pc',q16(np.array([p['c'] for p in PC]),1500));put('pt',np.array([[p['ign'],p['rel']] for p in PC],np.float32))
put('bo',np.concatenate([q16(bones[:,:,:3],1000),q16(bones[:,:,3:],32767)],2).transpose(1,0,2).copy());put('fr',np.concatenate([q16(KF[:,:,:3],1000),q16(KF[:,:,3:],32767)],2));put('sp',SP)
out['o']=o;json.dump(out,open('embrace.json','w'));open('embrace.bin','wb').write(buf);print('bytes',len(buf),'packed',len(gzip.compress(buf,9)))
