# TITANIC, Titanic's End, 2026. Two halves of a sinking ship face each other; the break is an amphitheatre. Measured from six photos (titsolve.py): each half in its own frame, break towards -y
# LOD=0,1,2 python3 a_titanic.py
import os;LOD=int(os.environ.get('LOD','0'));os.environ['FAR']='far' if LOD==2 else ''
from artlib import *
import json
from mathutils.geometry import delaunay_2d_cdt
from mathutils import Vector
HQ=LOD==0;NEAR=LOD==1;FARV=LOD==2;pick=lambda h,n,f:(h,n,f)[LOD];random.seed(8)
MEAN=dict(titwhite=(.545,.493,.438),titdark=(.172,.171,.169),titply=(.542,.407,.247),titlum=(.473,.333,.201),titfun=(1,1,1),frame=(.095,.097,.10),pain=(1,1,1),blackp=(.5,.5,.5),lamw=(1,1,1),bulb=(1,1,1),seam=(1,1,1),rivet=(1,1,1))
for k in MEAN:mm(k,(1,1,1),.6,0)
class E_(A):
    def add(s,m,*a,**k):
        t=s.tint;s.tint=tuple(min(2,x/y) for x,y in zip(t,MEAN[m]));super().add(m,*a,**k);s.tint=t
b=E_()
SL=.593;S30=math.sin(math.atan(SL));C30=math.cos(math.atan(SL))          # slope of the decks
T=V((0,C30,-S30));UPD=V((0,S30,C30))                                      # along the deck to the back, and square to it
XO,XI,TH=5.65,3.49,.30
DZ=lambda y:8.10-SL*(y+6.48)
WHITE=(.60,.575,.545);GREY=(.026,.0285,.034);RED=(.120,.017,.024);PLY=(.69,.53,.315);ORG=(.54,.325,.140);LUM=(.43,.295,.185);LUMD=(.36,.25,.155);DECK=(.34,.255,.180);PAINTL=(.47,.44,.405)
v_=lambda c,r=.07:mul(c,rr(1-r,1+r))
# ---- flat things cut out of boards
def clip(P,a,c,d):   # keep a*u+c*v<=d
    o=[]
    for p,q in zip(P,P[1:]+P[:1]):
        x,y=a*p[0]+c*p[1]-d,a*q[0]+c*q[1]-d
        if x<=0:o.append(p)
        if (x<0<y) or (y<0<x):t=x/(x-y);o.append((p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t))
    return o
def area(P):return sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(P,P[1:]+P[:1]))/2
def tone(c,k):return tuple(x*y for x,y in zip(c,k))
def boards(m,P,at,nrm,col,w=1.98,h=2.44,u0=0,v0=0,st=.7,seam=True,cuts=(),vr=.05,rot=False,colf=None):
    # P: convex outline in (u,v); at(u,v) -> point; boards w x h, each with its own piece of the picture; cuts: lines where the colour changes
    us=[p[0] for p in P];vs=[p[1] for p in P]
    hu=.0 if m=='titdark' else .05
    for i in range(math.floor((min(us)-u0)/w),math.ceil((max(us)-u0)/w)):
        vo=v0-(i%2)*h*.0
        for j in range(math.floor((min(vs)-vo)/h),math.ceil((max(vs)-vo)/h)):
            x0,y0=u0+i*w,vo+j*h;Q=P
            for a,c,d in((-1,0,-x0),(1,0,x0+w),(0,-1,-y0),(0,1,y0+h)):Q=clip(Q,a,c,d) if Q else Q
            if len(Q)<3 or abs(area(Q))<.0004:continue
            ou,ov=rr(0,2),rr(0,2);k=rr(1-vr,1+vr);g_=rr(-hu,hu);k=(k*(1+g_*.4),k,k*(1-g_));fl=random.choice((-1,1));nx,ny=(1,1) if FARV else (max(1,round(w/st)),max(1,round(h/st)))
            for a_ in range(nx):
                for b_ in range(ny):
                    R=Q
                    if not FARV:
                        for a,c,d in((-1,0,-x0-a_*w/nx),(1,0,x0+(a_+1)*w/nx),(0,-1,-y0-b_*h/ny),(0,1,y0+(b_+1)*h/ny)):R=clip(R,a,c,d) if R else R
                    if len(R)<3 or abs(area(R))<.0004:continue
                    vt=[at(*p) for p in R];n=(vt[1]-vt[0]).cross(vt[2]-vt[0]);f=tuple(range(len(R)));f=f if n.dot(V(nrm))>0 else f[::-1]
                    uv=[((p[1] if rot else p[0])*fl+ou,(p[0] if rot else p[1])+ov) for p in R]
                    if colf:
                        tt=b.tint;mm_=None
                    b.tint=tone(col,k);b.add(m,vt,[f],uv if not FARV else [(.5,.5)]*len(R),False)
            if seam and not FARV:
                n=V(nrm).normalized()*.0022;e=.0035 if HQ else .007
                for (c0,c1) in(((x0,-99),(x0,99)),((-99,y0),(99,y0))):
                    ver=c0[0]==c1[0];L=clip(clip(P,-1 if ver else 0,0 if ver else -1,-(c0[0] if ver else c0[1])+e),1 if ver else 0,0 if ver else 1,(c0[0] if ver else c0[1])+e)
                    for a,c,d in(((0,-1,-y0),(0,1,y0+h)) if ver else ((-1,0,-x0),(1,0,x0+w))):L=clip(L,a,c,d) if L else L
                    if len(L)>2 and abs(area(L))>.002:
                        vt=[at(*p)+n for p in L];q=(vt[1]-vt[0]).cross(vt[2]-vt[0]);f=tuple(range(len(L)));b.tint=(.035,.028,.022);b.add('seam',vt,[f if q.dot(V(nrm))>0 else f[::-1]],[(0,0)]*len(L),False)
def plank(a,c,w,h,col=LUM,up=(0,0,1),m='titlum',seg=None):   # a board from a to c; the grain runs along it
    a,c=V(a),V(c);d=c-a;l=d.length
    if l<.01:return
    x=d/l;u=V(up)
    if abs(x.dot(u))>.98:u=V((0,1,0)) if abs(x.y)<.9 else V((1,0,0))
    y=u.cross(x).normalized();z=x.cross(y);n=1 if FARV else max(1,round(l/(seg or pick(1.2,2.6,9))));ou=rr(0,3);ov=random.randrange(4)*.3+.02;k=rr(.9,1.08);b.tint=mul(col,k)
    vs=[];fs=[];uv=[]
    for (s,t,ln) in((y*w/2,z*h/2,h),(-y*w/2,-z*h/2,h),(z*h/2,-y*w/2,w),(-z*h/2,y*w/2,w)):
        for j in range(n):
            q=len(vs);p,r=a+x*l*j/n,a+x*l*(j+1)/n;vs+=[p+s-t,r+s-t,r+s+t,p+s+t];fs.append((q+3,q+2,q+1,q));uv+=[(ou+l*j/n,ov),(ou+l*(j+1)/n,ov),(ou+l*(j+1)/n,ov+min(ln,.29)),(ou+l*j/n,ov+min(ln,.29))]
    for p,sg in((a,-1),(c,1)):
        q=len(vs);o=[p-y*w/2-z*h/2,p+y*w/2-z*h/2,p+y*w/2+z*h/2,p-y*w/2+z*h/2];vs+=o if sg>0 else o[::-1];fs.append((q,q+1,q+2,q+3));uv+=[(0,0),(.05,0),(.05,.05),(0,.05)]
    b.add(m,vs,fs,uv if not FARV else [(.5,.5)]*len(vs),False)
def disc(c,n,r,K,m,tint,off=0):
    n=V(n).normalized();x=(V((0,0,1)).cross(n)).normalized() if abs(n.z)<.9 else V((1,0,0));y=n.cross(x);b.tint=tint;b.add(m,[V(c)+n*off+(x*math.cos(2*pi*i/K)+y*math.sin(2*pi*i/K))*r for i in range(K)],[tuple(range(K))],[(.3*math.cos(2*pi*i/K),.3*math.sin(2*pi*i/K)) for i in range(K)],False)
def washer(c,n,r0,r1,t,K,col,bolts=0,m='titply'):
    b.tint=col;b.lathe(m,V(c),V(n),[(0,r1),(t*.8,r1),(t,r1-.005),(t,r0+.005),(t*.8,r0),(0,r0)] if HQ else [(0,r1),(t,r1),(t,r0),(0,r0)],K)
    if bolts and HQ:
        n=V(n).normalized();x=V((0,0,1)).cross(n).normalized();y=n.cross(x)
        for i in range(bolts):a=2*pi*(i+.5)/bolts;b.tint=(.16,.15,.14);b.lathe('frame',V(c)+(x*math.cos(a)+y*math.sin(a))*(r0+r1)/2+n*t,n,[(0,.011),(.004,.010),(.006,0)],6)
def dome(p,n,r=.016,col=(.20,.20,.20)):
    b.tint=col;b.lathe('rivet',V(p),V(n),[(0,r),(r*.55,r*.72),(r*.8,0)],6)
# ---- the boxes people sit on: (x0,x1,front) for every 64 cm step
ST={1:[(-3.19,3.19,-10.55),(-2.05,-.7,-11.2),(-1.4,1.85,-11.85),(-.08,1.2,-12.5)],2:[(-3.19,3.19,-10.15),(-2.3,-.7,-10.85),(-.7,1.26,-11.33)],3:[(-3.19,3.19,-9.75),(-2.25,-.6,-10.25),(-.6,.66,-10.9),(.66,1.9,-10.1)],4:[(-3.19,3.19,-9.35),(-2.2,-1.3,-9.6),(-1.3,.05,-10.15),(1.25,1.9,-9.65)],5:[(-3.19,3.19,-8.95),(-.55,2.0,-9.5)],6:[(-3.19,3.19,-7.3),(-2.75,-1.3,-7.95),(-1.3,2.0,-8.6)]}
SB={1:[(3.5,5.33,-9.85),(3.5,4.08,-10.4)],2:[(3.5,5.33,-9.4),(3.5,4.14,-9.85),(4.74,5.33,-9.8)],3:[(3.5,5.33,-8.95),(3.5,4.2,-9.3)],4:[(3.5,5.33,-8.55)],5:[(3.5,4.75,-7.15)]}
HB=.64
def steps(D,back,mir):
    K=sorted(D);x0=min(r[0] for r in D[1]);x1=max(r[1] for r in D[1]);xs=sorted({x0,x1}|{e for k in K for r in D[k] for e in r[:2]})
    fr=lambda k,x:min([r[2] for j in K if j>=k for r in D[j] if r[0]<=x<=r[1]] or [back])
    for k in K:   # cut every step into cubes
        cu=sorted({x0,x1}|{e for r in D[k] for e in r[:2]});cells=[]
        for a,c in zip(cu,cu[1:]):
            n=max(1,round((c-a)/.64)) if not FARV else 1
            if not FARV and n>=3 and random.random()<.5:cells+=[(a+(c-a)*i/n,a+(c-a)*(i+1)/n) for i in range(n-2)]+[(a+(c-a)*(n-2)/n,c)]
            else:cells+=[(a+(c-a)*i/n,a+(c-a)*(i+1)/n) for i in range(n)]
        for a,c in cells:
            f=fr(k,(a+c)/2);g=.008 if not FARV else 0;f2=f+(rr(0,.018) if not FARV else 0);zb,zt=(k-1)*HB,k*HB-.003
            bk=min(fr(k+1,a+.05),fr(k+1,c-.05),fr(k+1,(a+c)/2));bk=max(fr(k+1,a+.05),fr(k+1,c-.05),fr(k+1,(a+c)/2));bk=back if k==K[-1] else bk+.05;base=mul(PLY,rr(.84,1.12));base=tuple(x*y for x,y in zip(base,random.choice(((1,1,1),(1.13,1.14,1.16),(1.04,.93,.74),(.90,.75,.55),(1.05,1,.9),(.84,.84,.86),(1.1,1.1,1.05))))) if not FARV else PLY
            dust=tuple(x*.62+y*.38 for x,y in zip(base,(.50,.42,.335)))
            s=-1 if mir else 1;X=lambda x:x*s
            def q(P,n,col,uv):
                vt=[V((X(p[0]),p[1],p[2])) for p in P];e=(vt[1]-vt[0]).cross(vt[2]-vt[0]);n=V((n[0]*s,n[1],n[2]));f_=(0,1,2,3);b.tint=col;b.add('titply',vt,[f_ if e.dot(n)>0 else f_[::-1]],uv if not FARV else [(.5,.5)]*4,False)
            o,p_=rr(0,1.3),rr(0,1.3);w=c-a
            # front in two rows, so that the foot of each step can hold its shade
            for z0,z1,t in([(zb,zb+.16,.90),(zb+.16,zt-.019,1),(zt-.019,zt,.62)] if HQ else [(zb,zb+.16,.94),(zb+.16,zt,1)] if not FARV else [(zb,zt,1)]):q([(a+g,f2,z0),(c-g,f2,z0),(c-g,f2,z1),(a+g,f2,z1)],(0,-1,0),mul(base,t),[(o,p_+z0-zb),(o+w,p_+z0-zb),(o+w,p_+z1-zb),(o,p_+z1-zb)])
            m=(f2+bk)/2
            for y0,y1 in([(f2,min(bk,f2+.5)),(min(bk,f2+.5),bk)] if not FARV else [(f2,bk)]):
                if y1-y0>.02:q([(a+g,y0,zt),(c-g,y0,zt),(c-g,y1,zt),(a+g,y1,zt)],(0,0,1),dust,[(o+.3,y0),(o+.3+w,y0),(o+.3+w,y1),(o+.3,y1)])
            for xs_,sd,nb in((a+g,-1,a-.05),(c-g,1,c+.05)):
                fn=fr(k,nb) if x0<nb<x1 else back
                if fn>f2+.03 and (x0<nb<x1):q([(xs_,f2,zb),(xs_,min(fn+.05,back),zb),(xs_,min(fn+.05,back),zt),(xs_,f2,zt)],(sd,0,0),mul(base,.97),[(p_,o),(p_+fn-f2,o),(p_+fn-f2,o+HB),(p_,o+HB)])
            if HQ:   # dark gap between the boxes
                for x in(a,c):
                    if x0<x<x1:b.tint=(.02,.014,.01);b.add('blackp',[V((X(x-g),f2+.03,zb)),V((X(x+g),f2+.03,zb)),V((X(x+g),f2+.03,zt)),V((X(x-g),f2+.03,zt))],[(0,1,2,3) if s>0 else (3,2,1,0)],[(0,0)]*4,False)
# ---- a wall: painted outside, studs inside, planks over the edges
def wall(s,xf,F,A,B,zb,outer):   # s side, xf outer face, points (y,z)
    P=[(F,0),(A[0],A[1]),(B,zb),(B+.08,0)] if zb>.05 else [(F,0),A,(B,0)];at=lambda d:(lambda y,z:V((s*(xf-d),y,z)));n=(s,0,0);tl=lambda y:A[1]+(zb-A[1])*(y-A[0])/(B-A[0])
    fe=lambda z:F+(A[0]-F)*z/A[1]
    if outer:
        yl=lambda o=0:(.574,1,4.44-8.51*.574+o) ;rd=(.65,1,2.02-9.67*.65)     # yellow line and the edge of the red, as lines u*a+v=d
        W=clip(P,-yl()[0],-1,-yl()[2]);D_=clip(P,*yl());G=clip(D_,-rd[0],-1,-rd[2]);R=clip(D_,*rd)
        for m,Q,c in(('titwhite',W,WHITE),('titdark',G,GREY),('titdark',R,RED)):boards(m,Q,at(0),n,c,1.98,2.44,-9.14,-.2,pick(.9,1.0,9),vr=.11 if m=='titwhite' else .48)
        q0=V((s*(xf+.011),-8.49,4.43));q1=V((s*(xf+.011),-.80,.0));b.tint=(.52,.31,.035);b.bar('pain',q0,q1,.022,.085,up=(s,0,0)) if False else plank(q0,q1,.085,.022,(.60,.34,.03),up=(s,0,0),m='pain')
    else:boards('titwhite',P,at(0),n,mul(WHITE,.78),1.98,2.44,-9.1,.5,pick(.9,1.1,9),vr=.15)
    sl=-(tl(B-.001)-A[1])/(B-A[0])
    # planks over the edges
    dF=V((0,A[0]-F,A[1])).normalized();nF=V((0,-dF.z,dF.y));cx=s*(xf-TH/2)
    jn=.5
    for t0,t1 in(((0,jn),(jn,1)) if not FARV else ((0,1),)):
        a=V((cx,F,0)).lerp(V((cx,A[0],A[1])),t0);c=V((cx,F,0)).lerp(V((cx,A[0],A[1])),t1);plank(a+nF*.02,c+nF*.02-dF*.004,TH+.02,.042,mul(LUM,1.02),up=nF)
    dT=V((0,B-A[0],zb-A[1])).normalized();nT=V((0,-dT.z,dT.y));
    a,c=V((cx,A[0],A[1])),V((cx,B,zb));k=3 if not FARV else 1
    if outer or True:
        for i in range(k):plank(a.lerp(c,i/k)+nT*.02,a.lerp(c,(i+1)/k)+nT*.02-dT*.004,TH+.02,.042,mul(LUM,.95) if outer else mul(PAINTL,.95),up=nT)
    if FARV:
        boards('titply',P,at(.05),(-s,0,0),mul(LUMD,.8),9,9);return
    # inside: raw plywood and studs
    boards('titply',P,at(.02),(-s,0,0),mul(ORG,.92),1.22,2.44,-9.1,0,pick(.8,1.3,9),seam=False,vr=.22)
    if outer:ys=[F+.35+.406*i for i in range(60)]
    else:ys=[1.75+.406*i for i in range(40)]
    for y in ys:
        if y>B-.25:break
        zt=min(tl(y),(y-F)*A[1]/(A[0]-F))-.03
        if zt<.2:continue
        plank((s*(xf-.02-.12),y,0),(s*(xf-.02-.12),y,zt),.235,.038,mul(LUMD,1.1),up=(0,1,0),seg=pick(1.5,9,9))
    plank((s*(xf-.14),(F if outer else 1.5)+.1,.02),(s*(xf-.14),B-.05,.02),.235,.04,LUMD)
    if outer and HQ:   # short blocks between the studs
        for y in ys[2:-4]:
            z=rr(1.1,1.5) if int(y*10)%2 else rr(2.4,3.0)
            if z<min(tl(y+.4),(y-F)*A[1]/(A[0]-F))-.3:plank((s*(xf-.14),y+.02,z),(s*(xf-.14),y+.386,z),.235,.038,LUMD)
def hull_side(s,anchor):
    n=V((s,0,0));X=s*XO
    wall(s,XO,-11.08,(-7.18,6.84),4.85,0,True)
    for k in range(7):
        c=V((X,-7.03+1.43*k,5.18-.82*k))
        if FARV:disc(c,n,.27,8,'blackp',(.03,.027,.025),.004);continue
        disc(c,n,.24,pick(28,14,6),'blackp',(.012,.012,.013),.004);washer(c,n,.232,.300,.030,pick(32,14,6),(.40,.33,.25),12)
    for (y,z,N) in((-8.10,3.43,9),(-8.77,2.26,6)):
        for k in range(N):
            c=V((X,y+.734*k,z-.4185*k))
            if c.z<.20:continue
            if FARV:continue
            washer(c,n,.140,.188,.022,pick(26,10,6),(.42,.37,.30),12)
    # rivets: along the edges, the yellow line and the seams of the boards
    if not FARV:
        st=pick(.155,.36,1);rv=[]
        def row(p,q,o=0):
            p,q=V(p),V(q);k=int((q-p).length/st);rv.extend(p.lerp(q,(i+.5)/k) for i in range(k))
        for d in(.07,.16) if HQ else (.10,):
            row((0,-11.08+d*1.5,.15),(0,-7.18+d*1.1-.02,6.84-d*2.2));
        row((0,-7.0,6.84-.18),(0,4.5,.10));row((0,-8.35,4.44-.16),(0,-1.2,.10));
        if HQ:row((0,-8.40,4.44+.07),(0,-.6,.05))
        for y in(-9.14,-7.16,-5.18,-3.20,-1.22,.76,2.74):
            zt=min(6.84-.5686*(y+7.18),(y+11.08)*6.84/3.9)-.2
            for o in((-.045,.045) if HQ else (.05,)):
                if zt>.5:row((0,y+o,.12),(0,y+o,zt))
        for p in rv:
            up=p.z>4.44-.574*(p.y+8.51);q=V((X,p.y+rr(-.008,.008),p.z+rr(-.008,.008)))
            if HQ:dome(q,n,.0155,(.40,.38,.36) if up else (.20,.20,.205))
            else:disc(q,n,.019,4,'rivet',(.27,.25,.235) if up else (.24,.24,.245),.003)
    # half-round hoods over the edge with a strip of LEDs under each
    d=V((0,4.85+7.18,-6.84)).normalized();u=V((0,-d.z,d.y))
    for k in range(4):
        a=V((X,-5.91+1.82*k,0));a.z=6.84-.5686*(a.y+7.18)+.05;c=a+d*1.38;K=pick(10,5,3);r=.17;vs=[];fs=[];uv=[]
        for i in range(K+1):
            an=pi*i/K;o=n*(.07+math.cos(an)*r)+u*(math.sin(an)*r)
            vs+=[a+o-u*.02,c+o-u*.02];uv+=[(0,i*.05),(1.38,i*.05)]
            if i<K:j=2*i;fs.append((j,j+1,j+3,j+2) if s>0 else (j+1,j,j+2,j+3))
        b.tint=(.50,.46,.42);b.add('titwhite',vs,fs,uv,not FARV)
        for e,sg in((a,-1),(c,1)):
            P=[e-u*.02+n*(.07+math.cos(pi*i/K)*r)+u*math.sin(pi*i/K)*r for i in range(K+1)];f=tuple(range(len(P)));q=(P[1]-P[0]).cross(P[2]-P[0]);b.tint=(.44,.40,.36);b.add('titwhite',P,[f if q.dot(d*sg)>0 else f[::-1]],[(0,0)]*len(P),False)
        b.tint=(.42,.385,.35);q=[a-u*.02+n*(.07-r),c-u*.02+n*(.07-r),c-u*.02+n*(.07+r),a-u*.02+n*(.07+r)];b.add('titwhite',q,[(0,1,2,3) if (q[1]-q[0]).cross(q[2]-q[0]).dot(-u)>0 else (3,2,1,0)],[(0,0),(1.4,0),(1.4,.3),(0,.3)],False)
        if not FARV:
            b.tint=(.03,.03,.032);o=n*.145-u*.035;b.bar('frame',a+d*.06+o,c-d*.06+o,.075,.05,up=n)
            b.tint=(.5,.5,.55);o=n*.145-u*.063;q=[a+d*.1+o-n*.022,c-d*.1+o-n*.022,c-d*.1+o+n*.022,a+d*.1+o+n*.022];b.add('lamw',q,[(0,1,2,3) if (q[1]-q[0]).cross(q[2]-q[0]).dot(-u)>0 else (3,2,1,0)],[(0,0)]*4,False)
    if anchor:   # the chain and the anchor hang on one hull only
        y0=-6.33;zt=5.45;nl=pick(44,16,1)
        if FARV:b.tint=(.05,.045,.04);b.bar('frame',(X+s*.03,y0,zt),(X+s*.03,y0,.3),.05)
        for i in range(nl if not FARV else 0):
            z=zt-(zt-.55)*(i+.5)/nl;h=(zt-.55)/nl*.5+.014;b.tint=(.060,.052,.046)
            if HQ:b.torus('frame',V((X+s*(.03+.006*(i%2)),y0,z)),V((s*.35,.94,0)) if i%2 else V((s,.1,0)),.036,.0105,10,4) if False else b.tube('frame',[V((X+s*.035,y0,z))+(V((0,1,0)) if i%2 else V((s,0,0)))*.030*math.cos(t)+V((0,0,1))*(h*math.sin(t)) for t in[2*pi*q/8 for q in range(9)]],.0095,4)
            else:b.bar('frame',(X+s*.035,y0,z-h),(X+s*.035,y0,z+h),.055 if i%2 else .02,.02 if i%2 else .055)
        if not FARV:
            b.tint=(.07,.06,.053);c=V((X+s*.12,y0,.52));b.tube('frame',[c,c-V((0,0,.42))+V((s*.10,0,0))],.035,pick(8,5,3));b.rod('frame',c+V((0,-.30,-.06)),c+V((0,.30,-.06)),.022,6)
            for g in(-1,1):
                P=[c+V((s*.10,0,-.42)),c+V((s*.13,g*.18,-.41)),c+V((s*.15,g*.34,-.30)),c+V((s*.16,g*.42,-.13))];b.tube('frame',P,[.036,.034,.028,.014],pick(7,4,3))
                b.add('frame',[P[2]+V((0,g*.02,-.02)),P[3]+V((0,g*.09,-.02)),P[3]+V((0,-g*.10,.03))],[(0,1,2),(2,1,0)],None,False)
def funnel(o,L,small,ph):
    ax=UPD;R=frame(o,V((1,0,0)),ax);S=16;r0,r1=(1.32,1.20) if not small else (1.27,1.20);K=pick(3,2,1);nz=pick(8,4,1);FH=5.9;r_=lambda h:r0+(r1-r0)*h/L;P=lambda a,h,r=None:R@V((math.cos(a)*(r or r_(h)),math.sin(a)*(r or r_(h)),h))
    vs=[];fs=[];uv=[]
    for i in range(S):
        for kx in range(K):
            for j in range(nz):
                q=len(vs)
                for (di,dj) in((0,0),(1,0),(1,1),(0,1)):
                    u=(kx+di)/K;h=L*(j+dj)/nz;a0,a1=2*pi*i/S,2*pi*(i+1)/S;p=P(a0,h).lerp(P(a1,h),u)
                    vs.append(p);uv.append(((i+u)/S+ph,1-(h+FH-L)/FH))
                fs.append((q,q+1,q+2,q+3))
    b.tint=(.97,.97,.97)
    if FARV:
        q=L-1.27
        for h0,h1,c in((0,q,(.37,.24,.095)),(q,L,(.045,.045,.047))):
            n=8;vs=[P(2*pi*i/n,h) for h in(h0,h1) for i in range(n)];b.tint=c;b.add('titfun',vs,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],[(.5,.5)]*len(vs),True)
        disc(R@V((0,0,L-.05)),ax,1.15,8,'blackp',(.02,.018,.016));return
    if LOD==1:
        q=L-1.27
        for h0,h1,c in((0,q,(.37,.24,.095)),(q,L,(.045,.045,.047))):
            n=16;vs=[P(2*pi*i/n,h) for h in(h0,h1) for i in range(n)];b.tint=c;b.add('pain',vs,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],[(.5,.5)]*len(vs),True)
    else:b.add('titfun',vs,fs,uv,False)
    b.tint=(.060,.060,.062);b.lathe('frame',R@V((0,0,L)),ax,[(0,r1),(.005,1.03),(.20,1.03),(.20,.985),(-.9,.98),(-.9,0)],pick(32,20,8))
    for k in range(4):a=pi/2*k;p=P(a,L-.02,r1+.05);b.tint=(.05,.05,.052);b.bx('frame',p,(.13,.13,.15),R.to_3x3()@Matrix.Rotation(a,3,'Z'))
    if not small:
        for x,y,w,h in((.0,.45,.34,.46),(-.35,-.5,.22,.22),(.45,-.4,.22,.22)):b.tint=(.035,.035,.036);b.bx('frame',R@V((x,y,L+.14+h*.2)),(w,w*.8,h),R.to_3x3())
        b.tint=(.16,.15,.14);b.rod('frame',R@V((0,0,L-.85)),R@V((0,0,L+.02)),.09,8)
        for k in range(8):a=pi/4*k;plank(P(a,L-.5,.97),P(a+pi,L-.5,.97),.05,.05,mul(LUMD,.6)) if k<4 else 0
    else:
        for h in(L-2.0,L-2.95):
            b.tint=(.66,.42,.02);n=S*1;vs=[P(2*pi*i/n,hh)+(P(2*pi*i/n,hh)-(R@V((0,0,hh)))).normalized()*.004 for hh in(h-.022,h+.022) for i in range(n)];b.add('pain',vs,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],[(0,0)]*len(vs),False)
        for k in range(4):a=pi/2*k+pi/4;p=P(a,L+.02,1.12);b.tint=(.04,.04,.042);b.bx('frame',p,(.14,.12,.16),R.to_3x3()@Matrix.Rotation(a,3,'Z'));b.tint=(.06,.10,1.9);b.lathe('bulb',p+(p-R@V((0,0,L))).normalized()*.08,ax,[(-.05,0),(0,.05),(.05,0)],6)
    return [P(pi/2*k,L-.02,r1+.10) for k in range(4)]
def string(p,q,sag,n):
    p,q=V(p),V(q);P=[p.lerp(q,j/n)-V((0,0,sag*4*(j/n)*(1-j/n))) for j in range(n+1)]
    if FARV:b.tint=(.55,.30,.11);b.bar('bulb',p,q,.055);return
    b.tint=(.05,.05,.05)
    for a,c in zip(P[::pick(1,4,1)],P[pick(1,4,1)::pick(1,4,1)]):b.rod('frame',a,c,.006,3)
    for a in P[1:-1]:b.tint=(.62,.44,.24);b.lathe('bulb',a-V((0,0,.02)),V((0,0,1)),[(-.03,0),(0,.030),(.03,0)],pick(7,4,3))
def par(p,d,sc_=1):   # stage lamp
    p=V(p);d=V(d).normalized();b.tint=(.045,.045,.047);b.lathe('frame',p,d,[(-.12,0),(-.12,.05),(-.06,.085),(.10,.095),(.10,.082),(.085,.080)],pick(14,7,4))
    disc(p,d,.080,pick(14,7,4),'lamw',(.10,.095,.09),.088)
    if HQ:
        for k in range(8):a=pi*k/4;f=frame(p,d.orthogonal(),d);b.bx('frame',f@V((math.cos(a)*.09,math.sin(a)*.09,-.06)),(.05,.008,.09),f.to_3x3()@Matrix.Rotation(a,3,'Z'))
        b.rod('frame',p+V((.11,0,0)),p+V((.11,0,-.16)),.010,4);b.rod('frame',p-V((.11,0,0)),p-V((.11,0,.16)),.010,4);b.rod('frame',p+V((.11,0,-.16)),p-V((.11,0,.16)),.010,4)
def tri(c,n,w=.76,h=.60,out=.17):   # pyramid-shaped hood of plywood with a small lamp under it
    c=V(c);n=V(n);x=V((0,0,1)).cross(n);z=V((0,0,1));A_=c+z*h*.55;L_=c-x*w/2-z*h*.45;R_=c+x*w/2-z*h*.45;T_=c+n*out-z*h*.36;b.tint=v_(ORG,.08);b.add('titply',[A_,L_,T_,A_,T_,R_],[(0,1,2),(3,4,5)],[(.3,.6),(0,0),(.35,.05),(.3,.6),(.35,.05),(.7,0)],False)
    if not FARV:b.add('titply',[L_,R_,T_],[(0,1,2),(2,1,0)],[(0,0),(.7,0),(.35,.1)],False);b.tint=(.05,.09,1.7);b.lathe('bulb',c+n*.10-z*h*.40,n,[(-.03,0),(0,.03),(.03,0)],6)
# emblem: outline and inner knots read off the front photo (crop pixels), x and z on the plane of the slats
EX=lambda u:(330+u*.721-999.5)*.01153*.985+.0;EZ=lambda v:7.74-(360+v*.721-490)*.01153
EO=[(903,205),(928,238),(957,235),(975,262),(997,257),(1020,285),(1050,297),(1015,385),(965,440),(925,530),(900,502),(882,450),(870,400),(840,372),(830,335),(803,303),(840,278),(868,252)];EN=[(905,298),(886,372),(938,368),(946,306),(918,262),(968,290),(905,432),(948,418),(918,468),(852,312),(990,330),(880,330)]
ECX=.5*(EX(803)+EX(1050))
def emblem(y):
    O=[(EX(u)-ECX-.05,EZ(w)) for u,w in EO];N_=[(EX(u)-ECX-.05,EZ(w)) for u,w in EN];n=len(O);P=O+(N_ if not FARV else []);v,e,f,*_=delaunay_2d_cdt([Vector(p) for p in P],[(i,(i+1)%n) for i in range(n)],[],1,1e-5);v=[V((p.x,y,p.y)) for p in v]
    b.tint=mul(PLY,1.0)
    for i in range(n):j=(i+1)%n;q=[V((O[i][0],y,O[i][1])),V((O[j][0],y,O[j][1]))];q+=[q[1]+V((0,.15,0)),q[0]+V((0,.15,0))];b.add('titply',q,[(0,1,2,3),(3,2,1,0)] if FARV else [(0,1,2,3),(3,2,1,0)],[(0,0),(.2,0),(.2,.15),(0,.15)],False)
    ed=set()
    for t in f:
        k=rr(.75,1.15);b.tint=(.78*k,.72*k,.76*k);q=[v[i] for i in t];c=sum(q,V((0,0,0)))/3;nr=(q[1]-q[0]).cross(q[2]-q[0]);b.add('bulb' if False else 'lamp',[p+V((0,.02,0)) for p in q],[(0,1,2) if nr.y<0 else (2,1,0)],[(0,0)]*3,False)
        for a,c_ in((t[0],t[1]),(t[1],t[2]),(t[2],t[0])):ed.add((min(a,c_),max(a,c_)))
    for a,c_ in ed:b.tint=v_(PLY,.05);b.bar('titply',v[a],v[c_],.055 if not FARV else .09,.02,up=(0,1,0)) if False else plank(v[a]-V((0,.004,0)),v[c_]-V((0,.004,0)),.058 if not FARV else .09,.024,mul(PLY,1.05),up=(0,1,0),m='titply')
MEAN['lamp']=(1,1,1);mm('lamp',(1,1,1),.5,0)
def slats(x0,x1,z0,z1,y,frames,pitch=.09):
    n=round((x1-x0)/pitch)
    if FARV:
        for i in range(0,9):x=x0+(x1-x0)*(i+.5)/9;b.tint=mul(LUM,.85);b.bar('titlum',(x,y,z0),(x,y,z1),(x1-x0)/19,.03)
        return
    for i in range(n+1):
        x=x0+(x1-x0)*i/n;b.tint=(0,0,0);plank((x,y,z0),(x,y,z1),.044,.034,mul(LUM,rr(.66,1.18)),up=(0,1,0),seg=pick(1.3,9,9))
    for a,c in frames:plank(V(a)+V((0,-.030,0)),V(c)+V((0,-.030,0)),.085,.03,mul(LUM,1.02),up=(0,1,0))
def half(X,mir,anchor,sm,benches):
    b.X=X
    for s in(-1,1):
        hull_side(s,anchor and s==-1);wall(s,XI,-11.14,(-6.48,8.10),5.78,.83,False)
        if not FARV:
            # inner face beside the steps
            F,A_=-11.14,(-6.48,8.1);P=[(F+.06,0),(A_[0],A_[1]-.04),(-6.45,8.0),(-6.45,0)];boards('titply',P,lambda y,z:V((s*(XI-TH),y,z)),(-s,0,0),mul(ORG,1.12),1.22,2.44,-11.3,0,pick(.5,1.0,9),vr=.20,rot=True)
            plank((s*(XI-TH/2),5.82,0),(s*(XI-TH/2),5.82,.83),TH,.05,LUM,up=(0,1,0))
        else:b.tint=mul(ORG,.9);P=[V((s*(XI-TH),-11.1,0)),V((s*(XI-TH),-6.48,8.05)),V((s*(XI-TH),-6.48,0))];b.add('titply',P,[(0,1,2),(2,1,0)],[(.5,.5)]*3,False)
        # roof of the side bay, its beams, screen and back wall
        xa,xb=XI,XO-TH+.05;y0,y1=-8.06,-4.6;z0=5.30;zc=lambda y:z0-SL*(y-y0)
        boards('titply',[(y0,xa),(y1,xa),(y1,xb),(y0,xb)],lambda y,x:V((s*x,y,zc(y)+.10)),UPD,DECK,1.22,2.44,y0,0,pick(.8,2,9));boards('titply',[(y0,xa),(y1,xa),(y1,xb),(y0,xb)],lambda y,x:V((s*x,y,zc(y)+.08)),-UPD,ORG,1.22,2.44,y0,0,9,seam=False)
        plank((s*xa,y0-.02,z0+.01),(s*xb,y0-.02,z0+.01),.045,.19,mul(LUM,1.05))
        if not FARV:
            for i in range(4):x=xa+.05+(xb-xa-.1)*i/3;plank((s*x,y0,zc(y0)),(s*x,y1,zc(y1)),.04,.15,LUMD,up=UPD)
        steps(SB,-6.5,s<0)
        ya=-6.42;zt=zc(ya)-.02;slats(s*(xa+.03) if s>0 else s*(xb-.03),s*(xb-.03) if s>0 else s*(xa+.03),2.56,zt,ya,[((s*(xa+.05),ya,2.6),(s*(xb-.05),ya,zt-.1)),((s*(xa),ya,zt-.06),(s*xb,ya,zt-.06))])
        ya=-4.75;zz=2.35;boards('titply',[(xa,0),(xb,0),(xb,zz),(xa,zz)],lambda x,z:V((s*x,ya,z)),(0,1,0),ORG,1.22,2.44,xa,0,pick(.8,2,9));b.tint=(.006,.006,.007);q=[V((s*(xa+.55),ya+.012,0)),V((s*(xa+1.45),ya+.012,0)),V((s*(xa+1.45),ya+.012,1.98)),V((s*(xa+.55),ya+.012,1.98))];b.add('blackp',q,[(0,1,2,3),(3,2,1,0)],[(0,0)]*4,False)
        if not FARV:
            slats(min(s*xa,s*xb)+.04,max(s*xa,s*xb)-.04,zz,zc(ya)-.03,ya,[]);tri((s*(xa+1.0),ya+.02,2.22),(0,1,0),.5,.4,.12)
        for k in range(3):tri((s*XI,-1.9+1.55*k,2.75-.62*k),(s,0,0),.62,.5,.15)
        # railing, leaning lamp poles
        x=s*(XI-.06);B=lambda y:V((x,y,DZ(y)+.17/C30));nP=14;ye=1.55
        if FARV:
            for h in(.42,.80):plank(B(-6.42)+UPD*h,B(ye)+UPD*h,.06,.10,PAINTL,up=UPD)
        for i in range(nP+1 if not FARV else 0):
            y=-6.42+(ye+6.42)*i/nP;plank(B(y)-UPD*.1,B(y)+UPD*.80,.040,.085,PAINTL,up=(1,0,0));
            if HQ or NEAR:
                for g in(-1,1):
                    if 0<=i*1+g*.5<=nP and HQ:
                        p=B(y)+UPD*.765;b.tint=mul(PAINTL,.95);t=s*.021;q=[p+T*g*.04+V((t,0,0)),p+T*g*.15+V((t,0,0)),p+T*g*.04-UPD*.11+V((t,0,0))];b.add('titwhite',q+[a-V((2*t,0,0)) for a in q],[(0,1,2),(2,1,0),(3,4,5),(5,4,3)],[(0,0)]*6,False)
        if not FARV:
            for h,w in((.80,.085),(.42,.085)):
                for i in range(3):a=-6.45+(ye+6.45)*i/3;c=-6.45+(ye+6.45)*(i+1)/3;plank(B(a)+UPD*h,B(c)+UPD*h,.040 if h<.6 else .09,w if h<.6 else .04,PAINTL,up=UPD)
        for y in(-5.64,-3.88,-2.16,-.47):
            p=V((s*(XI+.05),y,DZ(y)+.10));d=(UPD+V((0,.04,0))).normalized();b.tint=(.035,.035,.037)
            if FARV:b.bar('frame',p,p+d*1.55,.10);continue
            b.rod('frame',p,p+d*1.5,.016,pick(6,4,3));b.bx('frame',p,(.06,.16,.05))
            for j in range(6):
                c=p+d*(.52+.185*j)+V((s*.03,0,0));b.tint=(.060,.058,.055);b.lathe('frame',c,V((s,0,0)),[(-.03,0),(-.03,.07),(.025,.088),(.03,.080)],pick(14,7,4));disc(c,(s,0,0),.078,pick(14,7,4),'bulb',(.30,.25,.19),.031)
        # bent air pipes: one on the end of each wall with a lid, one on the deck
        for p,r in((V((s*(XI-.14),1.72,DZ(1.72)+.02)),.17),(V((s*1.85,.15,DZ(.15)+.1)),.15)):
            K=pick(8,4,2);P=[p,p+V((0,0,.34))]+[p+V((0,.24*(1-math.cos(pi/2*i/K)),.34+.24*math.sin(pi/2*i/K))) for i in range(1,K+1)]+[p+V((0,.36,.58))];b.tint=(.46,.44,.42);b.tube('titwhite',P,[r*.9]*2+[r*(.9+.3*i/K) for i in range(1,K+1)]+[r*1.3],pick(18,9,6),uvs=.4)
            disc(P[-1],(0,1,0),r*1.28,pick(18,9,6),'titply',ORG if r>.16 else (.40,.38,.36),.004)
    # deck of boards with a hole for the funnel (the curb hides its edge), brackets, lintel
    hole=(-3.95,-.95,1.52);DP=lambda y,x:V((x,y,DZ(y)))+UPD*.16
    for (ya,yb,xa,xb) in((-6.60,hole[0],-XI-.03,XI+.03),(hole[1],1.62,-XI-.03,XI+.03),(hole[0],hole[1],-XI-.03,-hole[2]),(hole[0],hole[1],hole[2],XI+.03)):boards('titply',[(ya,xa),(yb,xa),(yb,xb),(ya,xb)],DP,UPD,DECK,1.22/1.0,2.44,-6.60,-XI-.03,pick(.9,1.3,9),vr=.17)
    for s in(-1,1):plank(V((s*(XI+.01),-6.62,DZ(-6.62)))+UPD*.08,V((s*(XI+.01),1.62,DZ(1.62)))+UPD*.08,.05,.16,mul(LUM,.80),up=UPD)
    plank((-XI,1.60,DZ(1.6)+.07),(XI,1.60,DZ(1.6)+.07),.05,.18,mul(ORG,.9));plank((-XI+.28,-6.60,7.97),(XI-.28,-6.60,7.97),.06,.42,(.56,.40,.23));plank((-XI,-6.635,8.245),(XI,-6.635,8.245),.05,.15,(.30,.29,.28),m='pain')
    plank(V((-XI,-6.56,DZ(-6.56)))+UPD*.19,V((XI,-6.56,DZ(-6.56)))+UPD*.19,.16,.02,(.42,.41,.40),up=UPD,m='pain')
    if not FARV:
        boards('titply',[(-6.3,-XI+.3),(1.5,-XI+.3),(1.5,XI-.3),(-6.3,XI-.3)],lambda y,x:V((x,y,DZ(y)-.03)),-UPD,mul(ORG,.8),2.44,2.44,-6.3,-XI,9,seam=False)
        for i in range(9):x=-2.9+5.8*i/8;plank(V((x,-6.3,DZ(-6.3)-.16)),V((x,1.4,DZ(1.4)-.16)),.045,.24,LUMD,up=UPD,seg=3)
        c0=(hole[0],hole[1])
        for y in c0:plank(DP(y,-hole[2])+UPD*.09,DP(y,hole[2])+UPD*.09,.05,.22,mul(ORG,1.0),up=UPD)
        for x in(-hole[2],hole[2]):plank(DP(hole[0],x)+UPD*.09,DP(hole[1],x)+UPD*.09,.05,.22,mul(ORG,1.0),up=UPD)
        if HQ:   # steel plates along the edges
            for i in range(17):x=-3.2+6.4*i/16;b.tint=(.30,.31,.32);b.bx('frame',(x,1.633,DZ(1.6)+.02),(.11,.012,.10))
            for s in(-1,1):
                for i in range(11):y=-6.2+.76*i;b.tint=(.36,.38,.40);b.bx('frame',V((s*(XI+.040),y,DZ(y)))+UPD*.02,(.008,.13,.10),Matrix((V((1,0,0)),T,UPD)).transposed())
            for x0_,y0_,x1_,y1_ in((-3.1,-5.5,-1.6,-3.6),(-1.6,-.4,-3.0,1.2),(1.7,-.5,3.1,1.1),(2.6,-5.9,1.6,-3.4),(-3.1,1.25,3.1,1.3)):   # cables on the deck
                P=[DP(y0_+(y1_-y0_)*t,x0_+(x1_-x0_)*t+.10*math.sin(t*9+x0_*3))+UPD*.012 for t in[i/14 for i in range(15)]];b.tint=(.03,.03,.03);b.tube('frame',P,.008,4,uvs=1)
        for i,(x,y) in enumerate(((-1.85,-3.3),(-1.95,-1.3),(0,-.62),(1.95,-1.3),(1.85,-3.3),(0,-4.3))):
            p=DP(y,x)+UPD*.17;par(p,V((-x*.55,(-2.43-y)*.5,0))+UPD*1.1)
    for x in(-2.9,-2.2,-1.55,-.85,.55,1.3,1.95,2.65):par((x,-6.64,DZ(-6.64)+.29),(0,-.75,-.9)) if not FARV else None
    steps(ST,-6.5,mir)
    z0,z1=3.84,7.73;y=-6.5;fr_=[((-3.19,y,5.61),(3.19,y,5.61)),((-3.19,y,4.92),(3.19,y,4.92))]
    for s in(-1,1):fr_+=[((s*3.14,y,7.68),(s*1.68,y,5.64)),((s*1.72,y,5.25),(s*2.95,y,3.9)),((s*1.66,y,7.68),(s*.2,y,5.64)),((s*.30,y,5.0),(s*1.36,y,3.9)),((s*1.62,y,z0),(s*1.62,y,z1))]
    slats(-3.16,3.16,z0,z1,y,fr_);emblem(-6.84)
    if not FARV:b.tint=(.02,.016,.012);b.add('blackp',[V((-3.19,-6.0,3.2)),V((3.19,-6.0,3.2)),V((3.19,1.4,3.0)),V((-3.19,1.4,3.0))],[(0,1,2,3)],[(0,0)]*4,False)
    b.tint=(.028,.022,.016);b.add('blackp',[V((-3.18,-5.85,3.0)),V((3.18,-5.85,3.0)),V((3.18,-5.85,7.6)),V((-3.18,-5.85,7.6))],[(0,1,2,3)],[(0,0)]*4,False)
    # back wall with door, hoods, gas box, bench
    yb=1.50;boards('titwhite',[(-3.19,0),(3.19,0),(3.19,DZ(yb)),(-3.19,DZ(yb))],lambda x,z:V((x,yb,z)),(0,1,0),mul(WHITE,1.0),1.60,2.44,-3.19,.9,pick(.5,1.1,9),vr=.07)
    if not FARV:
        boards('titply',[(-3.19,0),(3.19,0),(3.19,DZ(yb)),(-3.19,DZ(yb))],lambda x,z:V((x,yb-.03,z)),(0,-1,0),ORG,1.22,2.44,0,0,9,seam=False)
        cx,w,h,r=2.27,.46,2.2,.2;O=[(cx-w,.03),(cx+w,.03)]+[(cx+w-r+r*math.cos(a),h-r+r*math.sin(a)) for a in[pi/2*i/5 for i in range(6)]]+[(cx-w+r-r*math.sin(a),h-r+r*math.cos(a)) for a in[pi/2*i/5 for i in range(6)]]
        for g,of,m,c in((1.0,.004,'blackp',(.03,.024,.02)),(.985,.007,'titply',mul(ORG,.95))):b.tint=c;P=[V((cx+(x-cx)*(g if g==1 else .975),yb+of,1.1+(z-1.1)*(g if g==1 else .99))) for x,z in O];f=tuple(range(len(P)));b.add(m,P,[f if (P[1]-P[0]).cross(P[2]-P[0]).y>0 else f[::-1]],[(z_.z,z_.x) for z_ in P],False)
        b.tint=ORG;bxp=V((-2.55,yb+.17,1.15));b.bx('titply',bxp,(1.24,.34,1.36));b.add('titply',[bxp+V((-.66,-.17,1.0)),bxp+V((.66,-.17,1.0)),bxp+V((.66,.22,.68)),bxp+V((-.66,.22,.68))],[(0,1,2,3),(3,2,1,0)],[(0,0),(1.3,0),(1.3,.5),(0,.5)],False)
        for x in(-.5,.42):
            b.tint=(.62,.62,.60);b.bx('pain',bxp+V((x,.172,-.57)),(.27,.006,.18));b.tint=(.50,.02,.02);b.bx('pain',bxp+V((x,.176,-.52)),(.22,.004,.06))
            for i in range(3):b.tint=(.05,.05,.05);b.bx('pain',bxp+V((x,.176,-.585-.022*i)),(.20,.004,.008))
        b.tint=PLY;b.bx('titply',(-.25,yb+.55,.27),(1.5,.55,.54))
    for x in(2.0,.58,-.82,-2.12):tri((x,yb+.01,2.76),(0,1,0))
    # funnel and strings of lamps
    LG=funnel(V((0,-2.43,5.89))-UPD*.38,5.86,False,0)
    if FARV:LG=[V((1.2,.3,10.6)),None,V((-1.2,.3,10.6)),None]
    for s,p in((1,LG[0]),(-1,LG[2])):string(p,(s*3.2,-6.2,DZ(-6.2)+.35),.32,pick(54,24,1));string(p,(s*3.1,1.35,DZ(1.35)+.35),.25,pick(46,21,1))
    funnel(V((sm[0],sm[1],-.1)),4.3,True,.37)
    for x,y,a in benches:
        b.tint=v_(mul(PLY,.97));b.bx('titply',(x,y,.29),(1.85,.60,.58),Matrix.Rotation(a,3,'Z'))
# ---- the two halves as they stood: the left one in the frame of the right one, measured from two drone photos; turned so that the break opens towards the visitor
TR=Matrix.Rotation(math.radians(-54),4,'Z');XL=Matrix.Translation((-17.1,-22.6,0))@Matrix.Rotation(math.radians(108),4,'Z');cR=V((0,-3,0));cL=XL@V((0,-3,0));mid=(cR+cL)/2;WR=TR@Matrix.Translation(-mid);WL=WR@XL
json.dump({'L':[list(r) for r in WL],'R':[list(r) for r in WR]},open('out/titanic_halves.json','w'))
if __name__=='__main__':
    half(WL,True,True,(.2,11.8),[(3.7,14.9,.5),(-5.3,9.0,-.6),(7.2,16.6,.45)]);half(WR,False,False,(.9,11.3),[(-10.6,.57,-.15),(-8.2,-1.4,-.55)])
    b.X=None;done(b,f'titanic_{LOD}')
    bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'out/titanic_{LOD}.blend'))
    for n,M_ in(('L',WL),('R',WR)):print('INFO',n,[tuple(round(c,2) for c in M_@V(p)) for p in((0,-11.1,0),(0,5.8,0),(0,14,0),(5.65,-11,0),(-5.65,-11,0),(0,.7,11.3))])
