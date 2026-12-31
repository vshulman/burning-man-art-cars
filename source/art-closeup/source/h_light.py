from herolib import *
b=H();T_=Matrix;rr=random.uniform;UZ=V((0,0,1));random.seed(12)
CED=[(1.05,.92,.80),(1.18,1.0,.84),(.86,.74,.64),(1.32,1.14,.95),(1.0,.96,.92),(.74,.62,.52),(1.12,.84,.62),(.88,.90,.92),(.98,.98,.97)];BEAMC=(.72,.64,.56);RAIL=(1.42,1.30,1.12);mul=lambda c,k:tuple(x*k for x in c)
wid=lambda p,k:V((p.x*k,p.y*k,p.z));hx=lambda r,z,o=0:[V((math.cos(pi/3*i+o)*r,math.sin(pi/3*i+o)*r,z)) for i in range(6)]
def ced(a=.72,z=1.25):return mul(random.choice(CED),rr(a,z))
class Wall:  # one of the six leaning sides. x runs along it, y up along the slope, h out of it
    def __init__(s,p,q,qt,pt):
        s.o=(p+q)/2;top=(pt+qt)/2;s.d=(q-p).normalized();s.e=top-s.o;s.L=s.e.length;s.e/=s.L;s.n=s.d.cross(s.e).normalized();s.w0,s.w1=(q-p).length,(qt-pt).length;s.M=Matrix((s.d,s.e,s.n)).transposed()
    def w(s,y):return s.w0+(s.w1-s.w0)*y/s.L
    def P(s,x,y,h=0):return s.o+s.d*x+s.e*y+s.n*h
_rb=b.rbox
def rbox(m,c,sz,R=None,tint=None,bev=.012):  # things high up get plain edges and few cuts
    if LOD or (bev>=.008 and max(sz)>.3 and (b.X@V(c)).z<3.6 if b.X is not None else False):return _rb(m,c,sz,R,tint,bev)
    if tint is not None:b.tint=tint
    R=R or Matrix.Identity(3);c=V(c);k=max(range(3),key=lambda i:sz[i]);L=sz[k]/2;n=max(1,int(sz[k]/.9));i,j=(k+1)%3,(k+2)%3;x,y=sz[i]/2,sz[j]/2;O=[(x,-y),(x,y),(-x,y),(-x,-y)];ou,ov=rr(0,3),rr(0,3);P=[];F=[];U=[];cu=[0,2*y,2*y+2*x,4*y+2*x,4*y+4*x]
    def at(t,e):v=[0,0,0];v[k]=t;v[i],v[j]=O[e];return c+R@V(v)
    for e in range(4):
        o=len(P)
        for g in range(n+1):t=-L+2*L*g/n;P+=[at(t,e),at(t,(e+1)%4)];U+=[(cu[e]+ou,t+ov),(cu[e+1]+ou,t+ov)]
        F+=[(o+2*g,o+2*g+1,o+2*g+3,o+2*g+2) for g in range(n)]
    for t,d in((-L,-1),(L,1)):o=len(P);P+=[at(t,e) for e in range(4)];U+=[(q[0]+ou,q[1]+ov) for q in O];F.append(tuple(range(o,o+4)) if d>0 else tuple(range(o+3,o-1,-1)))
    b.raw=True;b.add(m,P,F,U,False);b.raw=False
b.rbox=rbox
def board(W,x0,y0,x1,y1,wd,th,h,tint,cuts=1,lite=0):
    if lite and x1<x0:x0,y0,x1,y1=x1,y1,x0,y0  # a flat board on the wall: face, and the edges that show. Lies h off the wall, its picture's grain runs along it
    a,c=V((x0,y0)),V((x1,y1));l=(c-a).length
    if l<.02:return
    d=(c-a)/l;m=V((-d.y,d.x))*wd/2;n=max(1,int(l/(1.1 if lite else .6))) if cuts else 1;u,v=rr(0,9),rr(0,9);P=[];U=[];F=[]
    for i in range(n+1):
        p=a.lerp(c,i/n)
        for s_,hh in((-1,h),(-1,h+th),(1,h+th),(1,h)):q=p+m*s_;P.append(W.P(q.x,q.y,hh))
        U+=[(u-th,v+l*i/n),(u,v+l*i/n),(u+wd,v+l*i/n),(u+wd+th,v+l*i/n)]
    for i in range(n):
        o=i*4;F+=[(o+k,o+4+k,o+5+k,o+1+k)[::-1] for k in range(2 if lite else 3)]
    if not lite:F+=[(0,1,2,3)[::-1],(n*4,n*4+1,n*4+2,n*4+3)];b.tint=tint
    q=(P[F[1][1]]-P[F[1][0]]).cross(P[F[1][2]]-P[F[1][0]])
    if q.dot(W.n)<0:F=[f[::-1] for f in F]
    b.raw=True;b.add('plank',P,F,U,False);b.raw=False
def shingle(W,x,y,wd,ln,tint,h=.012):  # split cedar: thick at its lower edge, thin on top, never quite straight
    t=rr(.012,.026)+h;s=rr(-.03,.03);u,v=rr(0,9),rr(0,9);q=[(x+.003,y),(x+wd-.003,y+s*wd),(x+wd-.003,y+ln),(x+.003,y+ln)];P=[W.P(*q[0],h*.3),W.P(*q[1],h*.3),W.P(*q[0],t),W.P(*q[1],t),W.P(*q[2],h*.4),W.P(*q[3],h*.4)];b.tint=tint;b.raw=True;b.add('plank',P,[(0,1,3,2),(2,3,4,5)],[(u,v-.02),(u+wd,v-.02),(u,v),(u+wd,v),(u+wd,v+ln),(u,v+ln)],False);b.raw=False
def window(W,y,ww,hh,tr=(1.3,1.2,1.05),nx=2,ny=3,lit=.5):
    M=W.M;c=W.P(0,y,.02)
    if LOD<2:b.tint=(lit*1.5,lit*1.35,lit);b.add('warm',[W.P(-ww/2,y-hh/2,.03),W.P(ww/2,y-hh/2,.03),W.P(ww/2,y+hh/2,.03),W.P(-ww/2,y+hh/2,.03)],[(0,1,2,3)],None,False)
    else:b.tint=(lit*1.5,lit*1.35,lit);b.add('warm',[W.P(-ww/2,y-hh/2,.06),W.P(ww/2,y-hh/2,.06),W.P(ww/2,y+hh/2,.06),W.P(-ww/2,y+hh/2,.06)],[(0,1,2,3)],None,False);return
    for s in(-1,1):b.rbox('plank',W.P(s*(ww/2+.05),y,.05),(.11,hh+.2,.09),M,mul(tr,rr(.6,.8)),.008);b.rbox('plank',W.P(0,y+s*(hh/2+.05),.055),(ww+.22,.11,.10),M,mul(tr,rr(.6,.8)),.008)
    for k in range(1,nx+1):b.rbox('plank',W.P(ww*(k/(nx+1)-.5),y,.055),(.028,hh,.035),M,tr,.004)
    for k in range(1,ny+1):b.rbox('plank',W.P(0,y+hh*(k/(ny+1)-.5),.055),(ww,.028,.03),M,tr,.004)
def clad(W,sty,holes,y0=0):
    """covers one side. sty 0: a heap of old picture frames, 1: short offcuts, 2 and 3: bands of cedar shingles and bands of thin slanting strips, with a slanting trim board between them"""
    free=lambda x,y,m=.0:all(abs(x-hx_)>hw/2+m or abs(y-hy)>hh/2+m for hx_,hy,hw,hh in holes);L=W.L
    if LOD:
        ny=max(2,int(L/(.8 if LOD==1 else 6)))
        for j in range(ny):
            f0,f1=L*j/ny,L*(j+1)/ny;nx=max(1,int(W.w(f0)/.8)) if LOD==1 else 1
            for i in range(nx):
                q=[(W.w(f)*(k/nx-.5),f) for k,f in((i,f0),(i+1,f0),(i+1,f1),(i,f1))];b.tint=mul(ced(.8,1.12),.82);u,v=rr(0,5),rr(0,5);b.add('plank',[W.P(*p) for p in q],[(0,1,2,3)],[(p[1]*.9+u,p[0]*.9+v) if sty else (p[0]+u,p[1]+v) for p in q],False)
        return
    # the sheathing behind
    n=int(L/.5)+1
    for j in range(n):
        q=[(W.w(f)*s,f) for s,f in((-.5,L*j/n),(.5,L*j/n),(.5,L*(j+1)/n),(-.5,L*(j+1)/n))];b.tint=(.34,.29,.25);b.add('plank',[W.P(*p,-.01) for p in q],[(0,1,2,3)],q,False)
    if sty==0:
        y=.1
        for _ in range(int(L*W.w(L/2)*14)):
            y=rr(.12,L-.2);x=rr(-.5,.5)*(W.w(y)-.2);a=rr(0,pi);fw,fh=rr(.15,.42),rr(.15,.40);h=rr(.0,.07);t=rr(.025,.055);tb=rr(.035,.075);c=ced(.8,1.35)
            if not free(x,y,.10):continue
            R2=lambda u,v:(x+u*math.cos(a)-v*math.sin(a),y+u*math.sin(a)+v*math.cos(a));k=[(-fw/2,-fh/2),(fw/2,-fh/2),(fw/2,fh/2),(-fw/2,fh/2)]
            if any(abs(R2(*p)[0])>W.w(max(0,min(L,R2(*p)[1])))/2-.03 or not 0<R2(*p)[1]<L for p in k):continue
            for i in range(4):p,q=R2(*k[i]),R2(*k[(i+1)%4]);board(W,*p,*q,tb,t,h,mul(c,rr(.85,1.1)))
            if random.random()<.22:g=rr(.7,1.5);b.tint=(g,g*.85,g*.55);b.add('warm',[W.P(*R2(u*.86,v*.86),h+.006) for u,v in k],[(0,1,2,3)],None,False)
        for _ in range(int(L*14)):  # offcuts between them
            y=rr(.1,L-.1);x=rr(-.5,.5)*(W.w(y)-.3);a=rr(0,pi);l=rr(.15,.5);p,q=(x-math.cos(a)*l/2,y-math.sin(a)*l/2),(x+math.cos(a)*l/2,y+math.sin(a)*l/2)
            if free(x,y,.2) and all(abs(k[0])<W.w(max(0,min(L,k[1])))/2-.02 and 0<k[1]<L for k in(p,q)):board(W,*p,*q,rr(.04,.09),rr(.015,.04),rr(0,.02),ced())
        return
    # where the bands change, as lines y=a+k x
    cuts=[(-9,0)];y=rr(.7,1.4)
    while y<L-.7:cuts.append((y,rr(.10,.30)*random.choice((-1,1))));y+=rr(1.0,2.0)
    cuts.append((L+9,0));kind=random.random()<.5
    for (a0,k0),(a1,k1) in zip(cuts,cuts[1:]):
        kind=not kind;lo=max(0,a0-abs(k0)*W.w0/2);hi=min(L,a1+abs(k1)*W.w0/2);inb=lambda x,y:a0+k0*x<y<a1+k1*x and 0<=y<L-.03
        if sty==1 or kind:
            rh=(.165 if sty>1 else .115);y=lo-rr(0,rh);dark=rr(0,1)
            while y<hi:
                hw=W.w(max(0,min(L,y)))/2-.02;x=-hw
                while x<hw-.03:
                    w_=min(rr(.10,.22) if sty>1 else rr(.16,.50),hw-x)
                    if w_>.02 and inb(x+w_/2,y+rh*.5) and free(x+w_/2,y+rh/2,.02):
                        yy=max(0,y)
                        if sty>1:shingle(W,x,yy,w_,rh*1.25,ced(.78,1.22) if random.random()<.86 else ced(.45,.62))
                        elif random.random()<.93:board(W,x+.004,yy+rh/2,x+w_-.004,yy+rh/2+rr(-.012,.012),rh*rr(.7,1.05),rr(.012,.035),0,ced(.7,1.2),0,1)
                    x+=w_
                y+=rh
        else:
            k=k1 if abs(a1)<L+5 else k0;th=math.atan(k);cs,sn=math.cos(th),math.sin(th);hw0=W.w0/2;v=(lo-abs(k)*hw0)*cs
            while v<(hi+abs(k)*hw0)*cs:
                sw=rr(.045,.09);u=(-hw0+v*sn)/cs-rr(0,.6)
                while u<(hw0+v*sn)/cs:
                    l=rr(.5,1.7);seg=[]
                    for i in range(33):
                        uu=u+(l-.006)*i/32;x=uu*cs-v*sn;y=uu*sn+v*cs
                        if inb(x,y) and abs(x)<W.w(y)/2-.02 and free(x,y,.02):seg.append((x,y))
                        elif seg:break
                    if len(seg)>1:board(W,*seg[0],*seg[-1],sw*.94,rr(.010,.034),0,ced(.75,1.25),1,1)
                    u+=l
                v+=sw
        if 0<a1<L:
            hw=W.w(a1)/2-.02;x0,x1=-hw,hw;hit=[h for h in holes if abs(a1-h[1])<h[3]/2+.1]
            if not hit:board(W,x0,a1+k1*x0,x1,a1+k1*x1,.135,.045,0,ced(.8,1.1))
def rope(P,r=.016,n=6):b.tint=(1.0,.92,.78);b.tube('rope',P,r,n if n<6 else 5,cap=False,uvs=1)
def sagl(p,q,s,n=10):return [p.lerp(q,t)-UZ*(s*4*t*(1-t)) for t in np.linspace(0,1,n)]
def lantern(o,n,s=1):  # iron lantern with amber glass, hanging on a bracket
    if LOD<2:
        b.rbar('frame',o,o+n*.26*s+UZ*.10*s,.025*s);p=o+n*.26*s
        b.lathe('frame',p+UZ*.10*s,UZ,[(-.02,.12*s),(.0,.13*s),(.09*s,.045*s),(.13*s,.015*s),(.17*s,.0)],6);b.lathe('frame',p-UZ*.22*s,UZ,[(-.05*s,0),(-.03*s,.03*s),(0,.075*s),(.02*s,.075*s)],6)
        for i in range(6):a=pi/3*i;c=V((math.cos(a),math.sin(a),0));b.rbar('frame',p-UZ*.2*s+c*.075*s,p+UZ*.09*s+c*.12*s,.012*s)
        o=p
    else:o=o+n*.25
    b.tint=(1,1,1);b.lathe('lant',o-UZ*.2*s,UZ,[(0,.06*s),(.27*s,.105*s)],6)
def tower(x,y,h,r0,r1,lean,az,rz,sty,door=True,ways={}):
    X=T_.Translation((x,y,0))@T_.Rotation(math.radians(lean),4,V((-math.sin(az),math.cos(az),0)))@T_.Rotation(rz,4,'Z');b.X=X;zg=h*.60;A0,A1=hx(r0,-.6),hx(r1,zg)
    for i in range(6):
        j=(i+1)%6;W=Wall(A0[i],A0[j],A1[j],A1[i]);holes=[];wins=[];ys=.62*W.L/(zg+.6)
        for f,zz in((.32,1),(.70,2)):
            if (i+zz)%3==0:ww,hh=.42*r1,.80*r1;wins.append((W.L*f,ww,hh));holes.append((0,W.L*f,ww+.2,hh+.2))
        if i==4 and door:holes.append((0,.62+1.1,1.32,2.35))
        if i in ways:  # a doorway high up, where a bridge begins
            yw=(ways[i]+.6)*W.L/(zg+.6);holes.append((0,yw+1.0,1.12,2.1));b.tint=(.10,.08,.06);b.add('plank',[W.P(-.45,yw,.015),W.P(.45,yw,.015),W.P(.45,yw+1.95,.015),W.P(-.45,yw+1.95,.015)],[(0,1,2,3)],None,False)
            for s in(-1,1):b.rbox('plank',W.P(s*.5,yw+.98,.05),(.11,2.05,.12),W.M,(.95,.85,.75))
            b.rbox('plank',W.P(0,yw+2.02,.05),(1.12,.12,.13),W.M,(.95,.85,.75))
        clad(W,sty,holes)
        for y_,ww,hh in wins:window(W,y_,ww,hh)
        b.rbar('plank',wid(A0[i],1.012)-UZ*0,wid(A1[i],1.016),.15 if h>9 else .11,.09,mul(BEAMC,rr(.9,1.15)),up=V((A0[i].x,A0[i].y,0)),bev=.01)
        if LOD<2 and W.w0>1.5:board(W,-W.w0/2+.05,.66,W.w(.66)/2-.05,.66,.18,.05,0,mul(BEAMC,1.1)) if not(i==4 and door) and LOD==0 else None
        if i==4 and door:
            M=W.M;y1=.62;b.tint=(.10,.08,.06);b.add('plank',[W.P(-.5,y1,.03),W.P(.5,y1,.03),W.P(.5,y1+2.15,.03),W.P(-.5,y1+2.15,.03)],[(0,1,2,3)],None,False)
            for s in(-1,1):b.rbox('plank',W.P(s*.57,y1+1.1,.05),(.15,2.3,.13),M,(.9,.8,.7),.01)
            b.rbox('plank',W.P(0,y1+2.27,.06),(1.4,.17,.17),M,(.9,.8,.7),.01);b.rbox('plank',W.P(0,y1-.03,.12),(1.3,.07,.34),M,(.8,.72,.62),.01)
            if LOD==0:  # the door stands ajar: boards and a brace
                for k in range(5):b.rbox('plank',W.P(-.40+k*.19,y1+1.05,.055),(.18,2.05,.03),M,mul((.62,.54,.46),rr(.85,1.15)),.005)
                b.rbar('plank',W.P(-.42,y1+.3,.085),W.P(.42,y1+1.8,.085),.10,.03,(.7,.6,.5),up=W.n);b.dome('frame',W.P(.36,y1+1.0,.08),W.n,.035,.04,10)
            lantern(W.P(0,y1+2.75,.03),W.n)
    # gallery
    rg=r1+1.0+.02*h;D0,D1=hx(rg,zg),hx(rg,zg+.14)
    if LOD==0:
        for i in range(6):  # deck boards, wedge by wedge, joists below, two boards on edge around it
            p,q=D1[i],D1[(i+1)%6];n=int(rg*.866/.15);
            for k in range(n):
                f0,f1=k/n,(k+.94)/n
                if f1*rg<r1*.8:continue
                P=[p*f0+UZ*(zg+.14)*(1-f0),q*f0+UZ*(zg+.14)*(1-f0),q*f1+UZ*(zg+.14)*(1-f1),p*f1+UZ*(zg+.14)*(1-f1)];o=UZ*-.04;t=rr(0,5);b.tint=mul((.95,.86,.76),rr(.75,1.15));b.add('plank',[v for v in P]+[v+o for v in P],[(0,3,2,1),(4,5,6,7),(3,7,6,2)],[(0,t),(0,t+1.2),(.14,t+1.2),(.14,t)]*2,False)
            for k in range(1,5):f=k/5;e=p.lerp(q,f)-UZ*.11;b.rbar('plank',wid(e,.97)-UZ*.02,V((e.x*.42,e.y*.42,e.z-.02)),.045,.12,mul(BEAMC,rr(.8,1.2)))
            pp,qq=wid(p,1.01),wid(q,1.01);b.rbar('plank',pp-UZ*.10,qq-UZ*.10,.05,.19,mul(RAIL,rr(.55,.8)));b.rbar('plank',wid(p,1.035)-UZ*.02,wid(q,1.035)-UZ*.02,.045,.10,mul(RAIL,rr(.45,.62)))
    else:b.tint=(.62,.55,.48);b.add('plank',D0+D1,[tuple(range(5,-1,-1)),tuple(range(6,12))]+[(i,(i+1)%6,(i+1)%6+6,i+6) for i in range(6)],None,False)
    for i in range(6):
        p,q=wid(D1[i],.985),wid(D1[(i+1)%6],.985);m=(p+q)/2;rt=lambda:mul(RAIL,rr(.82,1.1));out=wid(m,1);out=V((out.x,out.y,0)).normalized();b.rbar('plank',wid(A1[i],.97)-UZ*1.1,wid(D0[i],.95),.11,.11,mul(BEAMC,rr(.9,1.2)))
        b.rbar('plank',p-UZ*.2,p+UZ*1.12,.09,.09,rt(),up=out);b.rbar('plank',p+UZ*1.07,q+UZ*1.07,.12,.045,rt());b.rbar('plank',p+UZ*.12,q+UZ*.12,.05,.09,rt());b.rbar('plank',m-UZ*.2,m+UZ*1.05,.08,.08,rt(),up=out)
        l=(q-p).length;d=(q-p)/l;st=.155 if LOD==0 else .24 if LOD==1 else .6;z0,z1=.16,1.04
        for s,o in((1,p),(-1,q)):  # slats come down from both posts to the middle one
            k=-.88+st*.5
            while k<l/2:
                xa,xb,za,zb=k,k+(z1-z0),z1,z0
                if xa<0:za-=-xa;xa=0
                if xb>l/2:zb+=xb-l/2;xb=l/2
                if za-zb>.1:b.rbar('plank',o+d*s*xa+UZ*za,o+d*s*xb+UZ*zb,.032,.05 if LOD<2 else .09,rt(),up=out,bev=0)
                k+=st
    # the waist with a doorway, a ledge, the lantern room
    rw,zw=r1*.86,zg+.135*h;W0,W1=hx(rw,zg+.1),hx(rw*.93,zw);rl=rw*.92;zl=zw+.13*h
    for i in range(6):
        j=(i+1)%6;W=Wall(W0[i],W0[j],W1[j],W1[i]);dr=i in(1,4);clad(W,sty or 1,[(0,.95,.62*rw+.1,1.95)] if dr else []);b.rbar('plank',wid(W0[i],1.01),wid(W1[i],1.01),.10,.08,mul(BEAMC,rr(.9,1.2)),up=V((W0[i].x,W0[i].y,0)))
        if dr and LOD<2:
            b.tint=(.12,.10,.08);ww=.62*rw;b.add('plank',[W.P(-ww/2,.05,.03),W.P(ww/2,.05,.03),W.P(ww/2,1.85,.03),W.P(-ww/2,1.85,.03)],[(0,1,2,3)],None,False)
            for s in(-1,1):b.rbox('plank',W.P(s*(ww/2+.04),.95,.05),(.08,1.9,.09),W.M,(.95,.85,.75),.008)
            b.rbox('plank',W.P(0,1.92,.05),(ww+.18,.09,.10),W.M,(.95,.85,.75),.008)
    Lp=hx(rw*1.16,zw);b.tint=(.6,.52,.45);b.add('plank',Lp+[p+UZ*.12 for p in Lp],[tuple(range(5,-1,-1)),tuple(range(6,12))]+[(i,(i+1)%6,(i+1)%6+6,i+6) for i in range(6)],[(p.x,p.y) for p in Lp]*2,False)
    L0,L1=hx(rl,zw+.1),hx(rl,zl);zm=zw+(zl-zw)*.42;pw=.15 if h>9 else .10
    for i in range(6):
        p,q,s,t=L0[i],L0[(i+1)%6],L1[(i+1)%6],L1[i];wt=mul(RAIL,rr(.7,.9));out=V((p.x,p.y,0)).normalized();b.rbar('plank',p,t,pw,pw,wt,up=out);b.rbar('plank',t-UZ*.03,s-UZ*.03,.07,.16,wt);b.rbar('plank',p+UZ*.05,q+UZ*.05,.07,.12,wt);u=UZ*(zm-zw-.1);b.rbar('plank',p+u,q+u,.05,.07,wt)
        if LOD==0:  # curved braces under the eaves, and a sash in the lower half
            for a_,c_ in((t,s),(s,t)):
                d=(c_-a_).normalized();ln=(c_-a_).length*.44;pr=None
                for k in range(6):
                    g=k/5*pi/2;v=a_+d*ln*(1-math.cos(g))-UZ*(.08+ln*(1-math.sin(g)))
                    if pr is not None:b.rbar('plank',pr,v,.05,.09,wt,bev=.004)
                    pr=v
            m0,m1=(p+q)/2+UZ*.08,(p+q)/2+u
            if i%2:b.rbar('plank',m0,m1,.035,.035,wt,bev=.004)
    lc=UZ*(zw+zl)/2+V((0,0,0));b.tint=(2,1.9,1.4)
    if LOD==0:  # the beacon: a glass drum with ribs on a stand
        b.lathe('beac',lc-UZ*.30,UZ,[(0,.04)]+[(.04+.07*k+(.02 if s_ else 0),(.17+.05*math.sin(pi*(k+.5)/7)+(.025 if s_ else 0))*max(.6,rl)) for k in range(7) for s_ in(0,1)]+[(.56,.05),(.57,0)],20,sharp=20);b.tint=(.8,.75,.7);b.lathe('frame',lc-UZ*.30,UZ,[(-.02,.22*rl),(.0,.22*rl),(.0,.04)],14);b.rbar('frame',lc-UZ*.3,UZ*(zw+.12),.06);b.lathe('frame',lc+UZ*.27,UZ,[(0,.17*rl),(.02,.17*rl),(.08,.05),(.12,0)],14)
        b.rbar('plank',L0[0].lerp(L0[3],.0)+u,L0[3]+u,.08,.08,(1,.9,.8))
    else:b.lathe('beac',lc-UZ*.32,UZ,[(0,.05),(.06,.16*rl+.05),(.5,.16*rl+.05),(.62,.04),(.64,0)],10)
    H0=hx(rl*1.62,zl-.10);ap=UZ*(zl+rl*1.0)
    for i in range(6):
        p,q=H0[i],H0[(i+1)%6];W=Wall(p,q,ap,ap);kb=(int(W.L/.12),5,1)[LOD]
        for k in range(kb):
            f0,f1=k/kb*W.L,(k+1.12)/kb*W.L;f1=min(f1,W.L);w0,w1=W.w0*(1-f0/W.L),W.w0*(1-f1/W.L)
            if LOD:b.tint=mul((.66,.58,.50),rr(.8,1.15));b.add('plank',[W.P(-w0/2,f0,.03*(k%2)),W.P(w0/2,f0,.03*(k%2)),W.P(w1/2,f1),W.P(-w1/2,f1)] if w1>.01 else [W.P(-w0/2,f0),W.P(w0/2,f0),W.P(0,f1)],[(0,1,2,3) if w1>.01 else(0,1,2)],None,False);continue
            x=-w0/2
            while x<w0/2-.01:  # rows of roof boards, thick at the lower edge
                l=min(rr(.35,1.0),w0/2-x);x1=x+l;c0=min(1,w1/max(w0,.01));t=rr(.022,.034);u_,v_=rr(0,9),rr(0,9);P=[W.P(x,f0,0),W.P(x1,f0,0),W.P(x,f0,t),W.P(x1,f0,t),W.P(max(-w1/2,min(w1/2,x1)),f1,.004),W.P(max(-w1/2,min(w1/2,x)),f1,.004)];b.tint=mul(ced(.7,1.1),.78);b.add('plank',P,[(0,1,3,2),(2,3,4,5)],[(u_,v_),(u_,v_+l),(u_+.03,v_),(u_+.03,v_+l),(u_+.16,v_+l),(u_+.16,v_)],False);x=x1
        if LOD<2:
            b.rbar('plank',p+UZ*.045,ap+UZ*.05,.12,.03,(.62,.55,.48));b.rbar('plank',p-UZ*.05,ap-UZ*.14,.06,.09,(.7,.62,.54));b.rbar('plank',wid(p,.995)-UZ*.02,wid(q,.995)-UZ*.02,.035,.09,(.8,.7,.6))
        b.tint=(.42,.36,.31);b.add('plank',[q-UZ*.01,p-UZ*.01,ap-UZ*.12],[(0,1,2)],[(q.x,q.y),(p.x,p.y),(0,0)],False)
    # rods that reach out, a ring and a small lamp at the end
    for a in(.4,2.5,4.4)[:3 if h>9 else 0]:
        e=V((math.cos(a),math.sin(a),0));p=e*rl+UZ*(zl-.25);q=e*(rl+1.7)+UZ*(zl-.35);b.tint=(1,1,1);b.rod('frame',p,q,.018 if LOD<2 else .034,6)
        if LOD==0:sd=e.cross(UZ);C_=q+e*.13;b.tube('frame',[C_+e*math.cos(t)*.12+UZ*math.sin(t)*.12 for t in np.linspace(0,2*pi,17)[:-1]],.012,6,closed=True)
        b.tint=(1,1,1);b.lathe('lant',q+e*.13-UZ*.075,UZ,[(0,0),(.02,.045),(.075,.07),(.13,.045),(.15,0)],10)
    if LOD==0 and h>9:  # coils and loops of thick rope over the railing
        for _ in range(4):
            i=random.randrange(6);p,q=D1[i],D1[(i+1)%6];f=rr(.1,.6);u_=wid(p.lerp(q,f),1.05)+UZ*rr(.0,1.0);v_=wid(p.lerp(q,f+rr(.12,.35)),1.05)+UZ*rr(.0,1.0)
            for k in range(3):rope(sagl(u_,v_,rr(.6,1.5)+k*.1),.017,6)
    b.X=None;return lambda ang,z,r=rg:X@V((math.cos(ang)*r,math.sin(ang)*r,z)),zg
Z2,Z3=14.6*.6-.6,13.2*.6-.9;t1,g1=tower(1.0,2.0,19,2.9,1.55,3,0.2,.15,2,True,{2:Z2,5:Z3});t2,g2=tower(-6.4,1.6,14.6,2.25,1.15,6,pi+.2,.5,3);t3,g3=tower(7.6,1.2,13.2,2.2,1.05,9,.1,.35,1);t4,g4=tower(-2.6,-5.2,10.8,1.85,.98,4,1.9,.1,0);t5,g5=tower(13.6,-5.6,6.6,1.3,.82,7,.6,.25,2)
def bridge(p,q,sag):
    n=(24,14,5)[LOD];d=q-p;s=d.cross(UZ).normalized()*.45;f=lambda t:p.lerp(q,t)-UZ*(sag*4*t*(1-t));R=lambda t,k,z=1:f(t)+s*k*(1+.12*z)+UZ*((1.0+.25*(2*t-1)**2)*z);l=d.length
    for k in(-1,1):
        rope([R(i/n,k) for i in range(n+1)],(.022,.025,.05)[LOD]);rope([f(i/n)+s*k-UZ*.03 for i in range(n+1)],(.022,.025,.05)[LOD])
        if LOD==0:rope([R(i/n,k,.5) for i in range(n+1)],.012,5)
    m=int(l/.15) if LOD==0 else n
    for i in range(m):
        t=(i+.5)/m;b.rbox('plank',f(t),(1.0,l/m*(.9 if LOD<2 else 1),.035),frame((0,0,0),s,UZ).to_3x3(),mul((.72,.63,.55),rr(.75,1.2)),.006)
    if LOD==0:  # knotted net on both sides, long ropes overhead that carry it
        c=int(l/.11);h=5
        for k in(-1,1):
            G=lambda i,j:R(max(0,min(1,i/c)),k,j/h)
            for i in range(-h,c+1):
                for sg_ in(1,-1):
                    P=[G(i+j if sg_>0 else i+h-j,j) for j in range(h+1) if 0<=(i+j if sg_>0 else i+h-j)<=c]
                    if len(P)>1:b.tint=(.62,.60,.52);b.tube('rope',P,.0032,3,cap=False)
    elif LOD==1:
        for i in range(n*2):
            for k in(-1,1):b.tint=(.8,.75,.65);b.rod('rope',f(i/n/2)+s*k,R(min(1,(i+1)/n/2),k),.013,3)
RA=lambda z:(2.9+(1.55-2.9)*(z+.6)/12)*.866-.02
bridge(t2(-.1-.5,g2+.15),t1(5*pi/6,g2-.6,RA(g2-.6)),.55);bridge(t1(-pi/6,g3-.9,RA(g3-.9)),t3(pi-.35,g3+.15),.75)
for f,g,z,s in((t1,t2,g1+1,1.6),(t1,t3,g1+1,2.4)):
    p,q=f(pi if g is t2 else 0,z),g(0 if g is t2 else pi,g2+1.1 if g is t2 else g3+1.1);rope(sagl(p,q,s),(.018,.022,.05)[LOD])
    if LOD==0:rope([v+V((0,.55,0)) for v in sagl(p,q,s)],.018);[b.rbar('plank',v,v+V((0,.55,0)),.04,.04,(.9,.8,.7)) for v in sagl(p,q,s,5)[1:-1]]
for x,y in((-3.6,4.2),(3.6,-1.4),(9.4,-1.6),(-8.6,-.6),(-1.6,-1.2)):  # floodlights at the foot
    b.rbox('frame',(x,y,.20),(.40,.26,.30),None,(.55,.55,.55),.015);b.tint=(1.5,1.4,1.2);b.add('warm',[V((x+u,y+v,.356)) for u,v in((-.16,-.09),(.16,-.09),(.16,.09),(-.16,.09))],[(0,1,2,3)],None,False)
    if LOD==0:b.rbar('frame',(x-.24,y,.02),(x-.24,y,.28),.03);b.rbar('frame',(x+.24,y,.02),(x+.24,y,.28),.03)
hdone(b,'black-rock-lighthouse')
