# The temple of Mazu (2015) as timber: posts, beams, rafters and window frames under the page's own model (sizes from its builder), the steel column and the
# steel frames of the petals, firewood inside. When each stick catches fire and how the roof comes down, side by side. Axes as on the page. Writes mazu.json/.bin
import re
src=open('build_embrace.py').read();cut=lambda a,b:src[src.index(a):src.index(b)]
exec(cut('import numpy','import embrace_sdf')+'import math,json,random,gzip,mujoco\n')
random.seed(5);rng=np.random.default_rng(5);V=lambda *a:np.array(a,float);pi=math.pi
BN=['base']+[f'R{k}' for k in range(8)];FPS=10;TB=0.;TE=130.
TR=[80.6,81.1,78.6,76.9,75.6,76.2,78.2,80.2];TC=80.6   # when each side of the roof gives way: the back first, the front last
def sm(a,b,x):x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x)
# when the fire gets to a place. The same formula stands in mazu.js
def skin(p):
    r=math.hypot(p[0],p[2]);f=.5+.5*p[2]/max(r,1)
    return 33+(r-1)*2.6+6*f if p[1]>4.3 else 24+r*.9+2.5*f-(p[1]-1.2)*.6
arrive=lambda p:skin(p)+2
exec(cut('pos=[];nor=[]','W=.19'))
RC,RE,ZE,D0,RR,ZR=5.47,6.85,4.41,1.22,.98,6.86
CA=lambda k:math.radians(-90+22.5+45*k);SA=lambda k:math.radians(-90+45*k)
cs=lambda a:V(math.cos(a),0,-math.sin(a));co=lambda R,k,y:cs(CA(k))*R+V(0,y,0)
Y=V(0,1,0)
# posts: two timbers in each corner, one pair further in
for k in range(8):
    c=co(RC,k,0)
    for s in(k,k+1):
        n=cs(SA(s));al=np.cross(Y,n);al=al if al@cs(CA(k))<0 else -al;q=c+al*.11-n*.09;stick(q+Y*D0,q+Y*4.2,.155,.135,0,core=1,up=n,sec=k)
    i=co(3.35,k,0);stick(i+Y*D0,i+Y*4.75,.15,.15,0,core=1,up=cs(CA(k)),sec=k);i=co(3.48,k,0);stick(i+Y*D0,i+Y*4.7,.12,.09,0,core=1,up=cs(CA(k)),sec=k)
    b=1+k;n=cs(SA(k))
    stick(co(RC,k-1,4.29),co(RC,k,4.29),.17,.11,b,core=1,up=n);a,e=co(RC,k-1,0),co(RC,k,0);x=(e-a)/np.linalg.norm(e-a);a,e=a+x*.2-n*.09,e-x*.2-n*.09
    for z,h in((4.17,.05),(3.61,.07)):stick(a+Y*z,e+Y*z,h,.065,b,br=1,up=n)
    stick(co(3.35,k-1,3.98),co(3.35,k,3.98),.08,.15,b,br=1)
    if k not in(0,2,6):
        for z in(D0+.13,D0+.55,D0+1.03):stick(a+Y*z,e+Y*z,.07,.055,0,br=1,up=n)
        for u in(0,.25,.5,.75,1):q=a+(e-a)*u;stick(q+Y*D0,q+Y*2.24,.05,.065,0,br=1,up=n)
    # rafters, hips, and the laths the shingles were nailed to
    A=lambda u,v,l=0.:(co(RE,k-1,ZE)*(1-v)+co(RR,k-1,ZR)*v)*(1-u)+(co(RE,k,ZE)*(1-v)+co(RR,k,ZR)*v)*u-Y*(.09+l)
    for i in range(9):
        u=(i+.5)/9;v=min(.97,min(u,1-u)*2*1.17);p0=A(u,0);p1=p0+(A(.5,1)-A(.5,0))*v
        if np.linalg.norm(p1-p0)>.4:stick(p0,p1,.14,.05,b,core=1,up=x)
    stick(co(RE-.05,k,ZE-.12),co(1.,k,ZR-.12),.07,.17,b,core=1)
    for j in range(11):v=.03+j/11*.93;stick(A(.01,v,-.055),A(.99,v,-.055),.11,.035,b,sl=1)
    stick(A(0,0,0)+n*.02,A(1,0,0)+n*.02,.16,.04,b,br=1,up=n);stick(co(RC-.1,k,4.02),co(1.,k,4.95),.10,.18,b,br=1)
    # the eight-sided windows between the outer and the inner posts
    r=cs(CA(k));n2=np.cross(Y,r);o=co(3.47,k,D0+.24);W_,H_=RC-3.47-.18,2.16;P=lambda u,v:o+r*(u*W_)+Y*(v*H_);X=[0,.075,.29,.71,.925,1];Z=[0,.075,.29,.68,.90,1]
    O=[(X[2],Z[1]),(X[3],Z[1]),(X[4],Z[2]),(X[4],Z[3]),(X[3],Z[4]),(X[2],Z[4]),(X[1],Z[3]),(X[1],Z[2])]
    for i in range(8):stick(P(*O[i]),P(*O[(i+1)%8]),.045,.06,0,br=1,up=n2)
    for a_,b_ in(((0,0),(1,0)),((0,1),(1,1)),((0,0),(0,1)),((1,0),(1,1)),((X[2],Z[4]),(X[2],1)),((X[3],Z[4]),(X[3],1))):stick(P(*a_),P(*b_),.045,.05,0,br=1,up=n2)
# firewood: stacks between the posts and around the shaft, and under the edge of the floor
for k in range(8):
    for R,n_ in((2.2,15),(4.5,13)):
        c=cs(SA(k))*R;t=np.cross(Y,cs(SA(k)))
        for i in range(n_):l=rng.uniform(.7,1.3);q=c+cs(SA(k))*rng.uniform(-.45,.45)+t*rng.uniform(-.3,.3)+Y*(D0+.07+.1*(i//3));d=(t if (i//3)%2 else cs(SA(k)))*l/2+Y*rng.normal(0,.03);stick(q-d,q+d,rng.uniform(.07,.13),rng.uniform(.06,.1),0,pile=1)
    if k:
        for i in range(12):q=cs(SA(k)+rng.uniform(-.33,.33))*rng.uniform(6.75,7.5);a_=rng.uniform(0,pi);l=rng.uniform(.5,1.1);d=V(math.cos(a_)*l,rng.uniform(-.06,.06),math.sin(a_)*l);stick(q-d+Y*(.1+.07*(i%4)),q+d+Y*(.1+.07*(i%4)),.12,.06,0,pile=2)
# steel: the column in the middle, the frames of the petals
STEEL=6
def steel(P,r,n=5):
    global arrive
    a=arrive;arrive=lambda p:25+max(0,p[1]-1)*3.;i=tube(P,r,0,STEEL,n);arrive=a;PC[i]['st']=1;return i
steel([(0,y,0) for y in np.linspace(.1,8.5,16)],.17,10)
for y in(6.2,6.9,7.05,7.5):steel([(.34*math.cos(a),y,.34*math.sin(a)) for a in np.linspace(0,2*pi,13)],.05,5)
for a in np.arange(4)*pi/2+.4:steel([(.17*math.cos(a),1.3,.17*math.sin(a)),(.9*math.cos(a),1.25,.9*math.sin(a))],.06,5)
PET=[(0,2.61,11.37,.62,1.66,.44),(.5,3.55,9.96,.70,1.66,.46),(0,4.02,8.29,.74,1.74,.44)];TIP=[]
for ri,(ph,rt,zt,r0,w,dep) in enumerate(PET):
    for i in range(8):
        az=math.radians(-90+45*(i+ph));ax=cs(az);sd=np.cross(Y,ax);p0=np.array((r0,7.02));p3=np.array((rt,zt));d=p3-p0;L=np.linalg.norm(d);nn=np.array((d[1],-d[0]))/L;e1=np.array((1,.12 if ri==2 else .55));p1=p0+e1/np.linalg.norm(e1)*L*.40+nn*L*.12;e2=d/L*.86+np.array((-.30,.75))*.5;p2=p3-e2/np.linalg.norm(e2)*L*.34+nn*L*.075
        C=lambda t:p0*(1-t)**3+p1*3*t*(1-t)**2+p2*3*t*t*(1-t)+p3*t**3;pr=lambda t:float(np.interp(t,[0,.08,.2,.35,.5,.65,.8,.9,.96,1],[.36,.58,.86,1,1,.90,.68,.44,.25,.015]))
        def G(s,v):
            c=C(v);t=C(min(1,v+.01))-C(max(0,v-.01));t/=np.linalg.norm(t);on=np.array((t[1],-t[0]));q=c-on*(dep*pr(v)*abs(s)**2.1*(1-.25*v)+.05);return ax*q[0]+Y*q[1]+sd*(s*w*pr(v)/2*.97)
        vs=np.linspace(0,1,11)
        for s in(-1,-.36,.36,1):steel([G(s,v) for v in vs],.022 if abs(s)==1 else .016,4)
        for v in(.18,.4,.62,.82):steel([G(s,v) for s in np.linspace(-1,1,7)],.014,4)
        steel([(ax*.2+Y*6.95),G(0,0)],.05,5);TIP.append([float(x) for x in G(0,1)])
N=nH=len(PC);print('pieces',N,'tris',len(idx),'verts',len(pos))
# ---- the roof: each side hangs from the ring at the column once its posts are through, swings down, tears off and lies on the floor
exec(cut('def quat(R)','NF=int('))
NF=int((TE-TB)*FPS)+1;bones=np.zeros((NF,len(BN),7));bones[:,:,3]=1;vel=np.zeros((NF,len(BN),6))
HIT=[]
for k in range(8):
    n=cs(SA(k));H=n*.95+Y*6.72;ax=np.cross(n,-Y);ax/=np.linalg.norm(ax);t0=TR[k];a,w=.0,.03;s=0;dt=.002;hit=None;dy=0;vy=0;lim=math.radians(41+3*math.sin(k*2.1))
    for f in range(int(t0*FPS)+1,NF):
        while s<f/FPS-t0:
            s+=dt
            if a<lim and hit is None:w+=1.5*9.3/6.3*math.cos(.40+a)*dt*sm(0,1.1,s+.25);a+=w*dt
            elif hit is None:hit=s
        R=rot(ax,a);bones[f,1+k,:3]=H-R@H;bones[f,1+k,3:]=quat(R)
        if hit is None:om=ax*w;vel[f,1+k,:3]=om;vel[f,1+k,3:]=np.cross(om,-H)
    HIT.append(hit)
print('each side down after',np.round(HIT,2));hT=HIT[0]
R=rot(cs(SA(0))*0+V(1,0,0),0)
exec(cut('def boneAt(b,t)','# ---- who lets go when'))
for i,p in enumerate(PC):
    c=p['c'];u=rng.uniform;b=p['b'];p['ign']=arrive(c);r=999
    if p.get('st'):p['ign']=25+max(0,c[1]-1)*3.;p['rel']=999.;continue
    a=p['ign']
    if p.get('pile'):p['ign']=a=22.5+u(0,3)+(6 if p['pile']==2 else 0);p['rel']=999.;continue
    sec=p.get('sec');near=int(round((math.degrees(math.atan2(-c[2],c[0]))+90)/45))%8
    if b:
        end=TR[b-1]+HIT[b-1]
        r=a+u(13,32) if p.get('sl') else a+u(22,60) if p.get('br') else 999
        r=min(r,end+rng.exponential(.22)) if r>TR[b-1]-.2 else r
    elif sec is not None:
        end=max(TR[sec]+HIT[sec],TR[(sec+1)%8]+HIT[(sec+1)%8]);r=end-u(0,.5) if rng.random()<.62 else u(88,116)
    elif p.get('br'):r=min(a+u(16,50),TR[near]+HIT[near]-u(0,.4))
    p['rel']=min(r,TE-5)
DECK=f'<geom type="cylinder" size="6.75 {D0/2}" pos="0 {D0/2} 0" euler="90 0 0" contype="2" conaffinity="1"/><geom type="capsule" size=".19 3.4" pos="0 4.6 0" euler="90 0 0" contype="2" conaffinity="1"/>'
GEO='<geom type="box" size="60 1 60" pos="0 -1 0" contype="2" conaffinity="1" friction="1.1"/>'+DECK
d_=cut('TF=24;KF','# ---- where the fire feeds')
d_=re.sub(r"H_=\.35\+1\.25.*?\n",f"H_={D0}+.15+.75*min(1,max(0,(T_-60)/22))# the heap that is there already: it grows\n",d_)
d_=d_.replace('size=\\"','size="').replace('size="9.5 {H_:.2f} 5.2"','size="5.6 {H_:.2f} 5.6"').replace('<geom type="ellipsoid" size="3.6 {H_*.45:.2f} 3.4" pos="-4 0 11.5" contype="4" conaffinity="0"/>','')
i=d_.index('ins=any(');j=d_.index(' for x in E_)',i);d_=d_[:i]+"ins=any((x[0]/5.8)**2+(x[1]/(H_+.2))**2+(x[2]/5.8)**2<1"+d_[j:]
d_=d_.replace("o=o/(np.linalg.norm(o)+.5)*(.9 if p['b']==0 else .5)","o=o/(np.linalg.norm(o)+.5)*(.5 if p['b']==0 else .3)")
exec(d_)
exec(cut('SP=[]\nfor i,p','SP=np.array(SP').replace("h=p['h'];","h=p['h'];\n    if p.get('st'):continue\n    ").replace("p['c']+sum","p['c']+sum"))
exec(src[src.index('SP=np.array(SP'):].replace("'embrace.json'","'mazu.json'").replace("'embrace.bin'","'mazu.bin'"))
json.dump([[round(x,2) for x in t] for t in TIP],open('mazu_tips.json','w'))
