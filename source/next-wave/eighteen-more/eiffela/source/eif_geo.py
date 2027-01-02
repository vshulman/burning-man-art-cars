# Eiffela Broken Dream: the lattice as members, in the frame of each broken part (1/10 of the real tower, z up the tower)
import numpy as np,math,os
LOD=int(os.environ.get('LOD','0'));FARV=LOD==2
def interp(z,P):
    for (a,u),(b,v) in zip(P,P[1:]):
        if z<=b:return u+(v-u)*(z-a)/(b-a)
    return P[-1][1]
ZG=5.76
OUT=[(0,6.25),(ZG,3.28),(6.0,2.98),(8.5,2.42),(11.57,1.87)]
INN=[(0,4.51),(ZG,1.80),(6.0,1.72),(8.5,1.30),(11.57,.86)]
SH=[(11.57,1.62),(12.0,1.55),(13.5,1.28),(15,1.10),(17,.93),(19,.80),(21,.70),(23,.62),(25.3,.55)]
SI=[(11.57,.72),(12.0,.66),(13.5,.46),(15,.34),(17,.22),(19,.14),(21,.10),(25.3,.07)]  # half the gap between two corner legs
wo=lambda z:interp(z,OUT);wi=lambda z:interp(z,INN);so=lambda z:interp(z,SH);si=lambda z:interp(z,SI)
M=[];G=[];BAND=[]   # members (part,p,q,w,t,kind,normal), gussets (part,c,normal,up,r,kind)
def face(k,x,z,w,d=0):  # a point on side k, x along the side, d in from it
    y=-(w-d);c,s=[(1,0),(0,1),(-1,0),(0,-1)][k];return np.array([x*c-y*s,x*s+y*c,z])
def nrm(k):c,s=[(1,0),(0,1),(-1,0),(0,-1)][k];return np.array([s*1.,-c*1.,0.])
def mem(P,p,q,w,t,kind,n):M.append((P,np.array(p,float),np.array(q,float),w,t,kind,np.array(n,float)))
def gus(P,c,n,u,r,kind='star'):G.append((P,np.array(c,float),np.array(n,float),np.array(u,float),r,kind))
def leg(P,zs,wo,wi,ch,br,depth=None,gr=.10,mid=True,half=False):
    """four legs of square section; zs panel heights; ch chord width; br brace width"""
    for k in range(4):
        n=nrm(k)
        for s in(-1,1):
            for a,b in zip(zs,zs[1:]):
                xo=lambda z:s*wo(z);xi=lambda z:s*wi(z)
                F=lambda x,z:face(k,x,z,wo(z))
                mem(P,F(xo(a),a),F(xo(b),b),ch,ch*.75,'chord',n);mem(P,F(xi(a),a),F(xi(b),b),ch,ch*.55,'chord',n)
                m=(a+b)/2;c=(F((xo(a)+xi(a))/2,a)+F((xo(b)+xi(b))/2,b)+F((xo(a)+xi(a))/2,a)*0)/2
                # crossing of the diagonals
                A,B,C,D=F(xo(a),a),F(xi(a),a),F(xo(b),b),F(xi(b),b);la=np.linalg.norm(A-B);lb=np.linalg.norm(C-D);t=la/(la+lb);X=A+(D-A)*t
                for e in(A,B,C,D):mem(P,X,e,br,br*.3,'bar',n)
                mem(P,A,B,br*1.1,br*.5,'bar',n)
                if mid:
                    zm=a+(b-a)*t;mem(P,X,F(xo(zm),zm),br*.9,br*.3,'bar',n);mem(P,X,F(xi(zm),zm),br*.9,br*.3,'bar',n);gus(P,F(xo(zm),zm),n,C-A,gr*.55,'edge');gus(P,F(xi(zm),zm),n,D-B,gr*.55,'edge')
                gus(P,X,n,D-A,gr*.9);gus(P,A,n,C-A,gr,'edge');gus(P,B,n,D-B,gr,'edge')
            z=zs[-1];mem(P,F(xo(z),z),F(xi(z),z),br*1.1,br*.5,'bar',n)
            # inner faces of the leg, a lighter single X
            for a,b in zip(zs,zs[1:]):
                I=lambda x,z:face(k,x,z,wi(z))
                A,B,C,D=I(s*wo(a),a),I(s*wi(a),a),I(s*wo(b),b),I(s*wi(b),b)
                mem(P,B,D,ch*.8,ch*.5,'chord',n) if s>0 else None
                t=np.linalg.norm(A-B);t=t/(t+np.linalg.norm(C-D));X=A+(D-A)*t
                for e in(A,B,C,D):mem(P,X,e,br*.9,br*.3,'inner',-n)
                mem(P,A,B,br*.9,br*.4,'inner',-n);gus(P,X,-n,D-A,gr*.7)
def base():
    zs=[0,1.5,3.2,ZG] if FARV else [0,1.42,2.72,3.90,4.92,ZG]
    leg(0,zs,wo,wi,.080,.046,gr=.135)
    # the arch and the trellis of every side
    R=3.90;zc=.40;R2=R+.24
    for k in range(4):
        n=nrm(k);F=lambda x,z:face(k,x,z,wo(z));a0=math.atan2(.428,.904);N=10 if FARV else 44
        an=[a0+(math.pi-2*a0)*i/N for i in range(N+1)];p1=[(R*math.cos(a),zc+R*math.sin(a)) for a in an];p2=[(R2*math.cos(a),zc+R2*math.sin(a)) for a in an]
        ins=lambda x,z:abs(x)<=wi(z)+.02
        for i in range(N):
            if 1:mem(0,F(*p1[i]),F(*p1[i+1]),.055,.09,'arch',n)
            if not FARV and ins(*p2[i]) and ins(*p2[i+1]):
                mem(0,F(*p2[i]),F(*p2[i+1]),.045,.07,'arch',n);mem(0,F(*p1[i]),F(*p2[i+1]) if i%2 else F(*p2[i]),.022,.02,'thin',n)
                mem(0,F(*(p2[i] if i%2 else p1[i])),F(*(p1[i+1] if i%2 else p2[i+1])),.022,.02,'thin',n)
        # trellis between ring, legs and gallery
        zt=5.42;st=.90 if FARV else .29
        ZL=2.95;XL=wi(ZL);ZC=zc+R2+.13;band=lambda x:ZC+(ZL-ZC)*(abs(x)/XL)**1.35;ok=lambda x,z:z<=zt+1e-6 and abs(x)<=wi(z)+.01 and z>=band(x)-.01
        for s in(-1,1):
            c=-8
            while c<14:
                run=None;t=0;dt=.05
                x=-4.5
                while x<4.5:
                    z=c*1.0+s*x
                    o=ok(x,z)
                    if o and run is None:run=(x,z)
                    if (not o) and run is not None:
                        if x-run[0]>.12:mem(0,F(*run),F(x-.05,c+s*(x-.05)),.026,.014,'thin',n)
                        run=None
                    x+=.05
                c+=st
        for i in range(80) if not FARV else ():
            for j in range(80):
                c1=-8+i*st;c2=-8+j*st;x=(c2-c1)/2;z=(c1+c2)/2
                if z>2.5 and ok(x,z):gus(0,F(x,z),n,(1,0,1) if k%2==0 else (0,1,1),.056 if (i%3==0 and j%3==0) else .037,'dot')
        if not FARV:BAND.append((k,[(x,band(x)) for x in np.linspace(-XL,XL,41)],[(R2*math.cos(a),zc+R2*math.sin(a)) for a in an],zc,R2))
        for a_,b_ in zip(np.linspace(-XL,XL,(5 if FARV else 17)),np.linspace(-XL,XL,(5 if FARV else 17))[1:]):mem(0,F(a_,band(a_)),F(b_,band(b_)),.065,.03,'arch',n)
        xe=wi(zt);mem(0,F(-wo(zt),zt),F(wo(zt),zt),.10,.07,'chord',n);z=4.60;h=wi(z);mem(0,F(-h,z),F(h,z),.075,.05,'chord',n)
    zs=[6.0,9,13.6] if FARV else [6.0,7.15,8.3,9.45,10.6,11.57,12.6,13.6]
    leg(0,zs,wo,wi,.072,.040,gr=.115)
def shaft():
    zs=[7.6,11.1] if FARV else [7.6,8.8,10.0,11.1];leg(1,zs,wo,wi,.07,.038,gr=.10)
    zs=[11.95];h=2.6 if FARV else 1.02
    while zs[-1]<25:zs.append(min(25.3,zs[-1]+h));h=max(2.2,h*.95) if FARV else max(.62,h*.945)
    leg(1,zs,so,si,.058,.032,gr=.088,mid=True)
    for k in range(4):  # the middle of each side: the two corner legs are tied together
        n=nrm(k)
        for i,(a,b) in enumerate(zip(zs,zs[1:])):
            A,B=face(k,-si(a),a,so(a)),face(k,si(a),a,so(a));C,D=face(k,-si(b),b,so(b)),face(k,si(b),b,so(b));mem(1,A,B,.036,.018,'bar',n)
            if si(a)>.2:mem(1,A,D,.034,.012,'bar',n);mem(1,B,C,.034,.012,'bar',n);gus(1,(A+B+C+D)/4,n,D-A,.07)
            else:gus(1,(A+B)/2,n,C-A,.13,'plate')
    return zs
base();ZS=shaft()
