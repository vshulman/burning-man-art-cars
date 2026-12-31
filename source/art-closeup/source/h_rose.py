# Rose Wonders, measured in 3D from nineteen photographs of the real troll (rose_face.py, sf/). Written in the units of that measurement, one unit is 3.72 m. Front is -y
from herolib import *
import os
import rose_face as rf
random.seed(31);LT=bool(os.environ.get('LITE'));b=H();
if LOD:  # the plain versions use a picture whose grain runs the other way
    _ad=b.add;b.add=lambda m,P,F,U=None,*a,**k:_ad(m,P,F,[(v,u) for u,v in U] if U and m=='pine' else U,*a,**k)
K=3.72;rr=random.uniform
W=lambda p:V(((p[0]+.0)*K,(p[1]-2.68)*K,(p[2]+.5)*K))
PAL=[(.62,.42,.265),(.70,.49,.31),(.56,.375,.235),(.74,.55,.37),(.50,.37,.265),(.70,.43,.235),(.58,.45,.335),(.46,.31,.20),(.64,.39,.21),(.52,.42,.33)]
def wt(k=1):
    c=random.choice(PAL);q=rr(.80,1.15)*k*(1 if random.random()>.09 else rr(.55,.72));q*=.86;return(c[0]*q*1.05,c[1]*q,c[2]*q*.86)
mul=lambda c,k:tuple(x*k for x in c)
def screw(o,x,y,r):  # five corners, turned any which way; none in the phone version
    if LT:return
    a=rr(0,6);b.add('screw',[o+(x*math.cos(a+1.2566*i)+y*math.sin(a+1.2566*i))*r for i in range(5)],[(0,1,2,3,4)],None,False)
def inside(p,q,m):  # q well inside the flat outline p
    s=0
    for (x0,y0),(x1,y1) in zip(p,p[1:]+p[:1]):
        l=math.hypot(x1-x0,y1-y0)
        if l<1e-6:continue
        d=((x1-x0)*(q[1]-y0)-(y1-y0)*(q[0]-x0))/l;g=1 if d>0 else -1
        if abs(d)<m or s*g<0:return False
        s=g
    return True
def ori(P,n):return P if sum(((P[i]-P[0]).cross(P[i+1]-P[0]) for i in range(1,len(P)-1)),V((0,0,0))).dot(n)>0 else P[::-1]
def board(m,a,c,d,e,n,tint,screws=True,th=.022,sides=3):  # a,c: the near end, d,e: the far one. n: outward
    L=((d+e)/2-(a+c)/2);l=L.length;w=(c-a).length;w2=(d-e).length;ou,ov=rr(0,3),rr(0,3);b.tint=tint;P=[a,c,d,e];U=[(ou-w/2,ov),(ou+w/2,ov),(ou+w2/2,ov+l),(ou-w2/2,ov+l)]
    if sum(((P[i]-P[0]).cross(P[i+1]-P[0]) for i in(1,2)),V((0,0,0))).dot(n)<0:P=P[::-1];U=U[::-1]
    b.add(m,P,[(0,1,2,3)],U,False)
    if LOD or LT:return
    b.tint=mul(tint,.62);dn=n*th
    for p,q,k in((a,e,1),(c,d,2)):
        if sides&k:s=(p-(a+c+d+e)/4);s=s-n*s.dot(n);b.add(m,ori([p,q,q-dn,p-dn],s),[(0,1,2,3)],[(ou,ov),(ou,ov+l),(ou+th,ov+l),(ou+th,ov)],False)
    if screws and w>.05:
        y=L/l;x=n.cross(y).normalized();b.tint=(.62,.61,.59)
        for end,ww,sg_ in((a.lerp(c,.5),w,1),(e.lerp(d,.5),w2,-1)):
            for t in(-.27,.27):
                if ww>.05:o=end+x*(ww*t+rr(-.008,.008))+y*sg_*rr(.03,.055)+n*.0016;r=.0062;screw(o,x,y,r)
def planks(R,pw=.135,capA=False,capB=False,m='pine',k_=1,cs=None):  # rings of corners; boards run along the limb over a dark core
    n=len(R[0]);cs=cs or [sum(r,V((0,0,0)))/n for r in R]
    for i in range(len(R)-1):
        for j in range(n):
            a,c,d,e=R[i][j],R[i][(j+1)%n],R[i+1][(j+1)%n],R[i+1][j];w=max((c-a).length,(d-e).length);q=max(1,round(w/pw)) if not LOD else max(1,round(w/(.30 if LOD==1 else 9)));nn=(d-a).cross(e-c)
            if nn.length<1e-6 or w<.01:continue
            nn.normalize();mid=(a+c+d+e)/4;nn=nn if nn.dot(mid-(cs[i]+cs[i+1])/2)>0 else -nn;yy=((d+e)/2-(a+c)/2).normalized()
            for t in range(q):
                g=(.0035/max(w/q,.05)) if not LOD else 0;t0,t1=(t+g)/q,(t+1-g)/q;o=nn*(rr(0,.013) if not LOD else 0);o1=nn*(rr(0,.012) if not LOD else 0);z0,z1=(rr(-.006,.006) if not LOD else 0 for _ in(0,1))
                board(m,a.lerp(c,t0)+o+yy*z0,a.lerp(c,t1)+o1+yy*z0,e.lerp(d,t1)+o1+yy*z1,e.lerp(d,t0)+o+yy*z1,nn,wt(k_))
            if not LOD:b.tint=(.045,.032,.022);b.add('dark',ori([a-nn*.02,c-nn*.02,d-nn*.02,e-nn*.02],nn),[(0,1,2,3)],None,False)
    for cp,r,c0,c1 in((capA,R[0],cs[0],cs[1]),(capB,R[-1],cs[-1],cs[-2])):
        if cp:face_boards(r,(c0-c1).normalized(),V(cp) if not isinstance(cp,bool) else None,pw,m,k_)
def clip(poly,f):
    out=[]
    for i in range(len(poly)):
        p,c=poly[i],poly[(i+1)%len(poly)];fp,fc=f(p),f(c)
        if fp>=0:out.append(p)
        if fp*fc<0:t=fp/(fp-fc);out.append((p[0]+(c[0]-p[0])*t,p[1]+(c[1]-p[1])*t))
    return out
def face_boards(r,nn,along=None,pw=.135,m='pine',k_=1,scr=True,tint=None,lift=.010,gap=.0035):  # flat outline covered with boards that run along a direction
    cc=sum(r,V((0,0,0)))/len(r);n=sum(((r[i]-cc).cross(r[(i+1)%len(r)]-cc) for i in range(len(r))),V((0,0,0))).normalized();n=n if n.dot(nn)>0 else -n
    y=along if along is not None else V((0,0,1));y=(y-n*y.dot(n)).normalized();x=y.cross(n);ex=[((p-cc).dot(x),(p-cc).dot(y),(p-cc).dot(n)) for p in r]
    A_=np.array([[e[0],e[1],1] for e in ex]);h_=lambda px,py:sum((1/(1e-5+(px-e[0])**2+(py-e[1])**2))*e[2] for e in ex)/sum(1/(1e-5+(px-e[0])**2+(py-e[1])**2) for e in ex)
    x0,x1=min(e[0] for e in ex),max(e[0] for e in ex);k=max(1,round((x1-x0)/pw)) if not LOD else 1;E=[(e[0],e[1]) for e in ex]
    for q in range(k):
        a0,a1=x0+(x1-x0)*q/k,x0+(x1-x0)*(q+1)/k;g=gap if k>1 else 0;p=clip(clip(E,lambda p:p[0]-a0-g*(q>0)),lambda p:a1-g*(q<k-1)-p[0])
        if len(p)<3:continue
        l=rr(0,lift) if k>1 and not LOD else 0;ou,ov=rr(0,3),rr(0,3);T=tint(q) if tint else wt(k_);b.tint=T;vs=[cc+x*u+y*v+n*(h_(u,v)+l) for u,v in p];U=[(u+ou,v+ov) for u,v in p]
        s=sum(((vs[i]-vs[0]).cross(vs[i+1]-vs[0]) for i in range(1,len(vs)-1)),V((0,0,0))).dot(n)
        if s<0:vs,U=vs[::-1],U[::-1]
        b.add(m,vs,[tuple(range(len(vs)))],U,False)
        if scr and not LOD:
            v0,v1=min(t[1] for t in p),max(t[1] for t in p);um=(a0+a1)/2;b.tint=(.62,.61,.59)
            for vv in(v0+.05,v1-.05):
                for du in(-.27,.27):o=cc+x*(um+du*(a1-a0))+y*vv+n*(h_(um,vv)+l+.0016);d=.0062;inside(p,(um+du*(a1-a0),vv),.012) and screw(o,x,y,d)
    if not LOD:b.tint=(.045,.032,.022);b.add('dark',ori([p-n*.02 for p in r],n),[tuple(range(len(r)))],None,False)
def ring(c,ax,rx,ry,n,up,ph=.5,sq=1.):  # corners round an axis; rx across, ry along `up`. sq<1: boxier
    ax=V(ax).normalized();u=V(up);u=(u-ax*u.dot(ax)).normalized();v=u.cross(ax);o=[]
    for i in range(n):a=2*pi*(i+ph)/n;co,si=math.cos(a),math.sin(a);o.append(V(c)+v*(math.copysign(abs(co)**sq,co)*rx)+u*(math.copysign(abs(si)**sq,si)*ry))
    return o
def limb(Q,n,up,pw=.135,capA=False,capB=False,ph=.5,sq=1.,k_=1):  # Q: (centre, across, along up) in measured units
    C=[W(q[0]) for q in Q];R=[]
    for i,q in enumerate(Q):ax=(C[min(i+1,len(C)-1)]-C[max(i-1,0)]) if len(q)<4 else V(q[3]);R.append(ring(C[i],ax,q[1]*K,q[2]*K,n,up,ph,sq))
    planks(R,pw,capA,capB,k_=k_);return R
# ---- face
FP={k:W(p) for k,p in rf.points().items()};HC=W((0,2.66,1.25))
def fs():return 'face'
def facecol(p,f):  # clean pale boards
    k=rr(.94,1.06)*.92;return tuple(x*k for x in (random.choice([(.80,.60,.385),(.83,.635,.42),(.77,.565,.35),(.81,.62,.41)])))
for sx in(1,-1):
    P={k:V((p.x*sx,p.y,p.z)) for k,p in FP.items()}
    for f in rf.FACES:
        r=[P[k] for k in f];cc=sum(r,V((0,0,0)))/len(r);n=sum(((r[i]-cc).cross(r[(i+1)%len(r)]-cc) for i in range(len(r))),V((0,0,0)))
        if n.length<1e-7:continue
        out=(cc-HC);out.z*=.4;hz=V((0,0,1)).cross(n.normalized());hz=hz if hz.length>.15 else V((1,0,0))
        # these look away from the outward direction: under the brow, under the nose
        n=n.normalized();o2=n if n.dot(out)>0 else -n
        face_boards(r,o2 if ' '.join(f) not in rf.FLIP else -o2,hz+V((0,0,rr(-.12,.12))),(.31,9,9)[LOD],scr=False,tint=lambda q:facecol(None,f),lift=.0,gap=.003,m='face')
        if not LOD and (r[0]-r[1]).length>.25:
            for i in range(len(r)):  # a small screw near some corners
                if random.random()<.5:o=r[i].lerp(cc,.12)+o2*.004;x=hz.normalized()*.0045;y=o2.cross(x).normalized()*.0045;b.tint=(.45,.42,.38);LT or b.add('screw',[o+x,o+y,o-x,o-y],[(0,1,2,3)],None,False)
    # eye: a deep wooden frame, wire mesh behind
    E=[P[k] for k in('e1','e2','e3','e4','e5','e6')];ec=sum(E,V((0,0,0)))/6;en=sum(((E[i]-ec).cross(E[(i+1)%6]-ec) for i in range(6)),V((0,0,0))).normalized();en=en if en.y<0 else -en
    I_=[p.lerp(ec,.24)+en*.045 for p in E];J=[p.lerp(ec,.30)-en*.16 for p in E]
    for i in range(6):
        j=(i+1)%6;b.tint=facecol(0,0);cq=lambda p:(p-ec);q=ori([E[i],E[j],I_[j],I_[i]],en+cq((E[i]+E[j])/2)*.6);L=(E[j]-E[i]).length;ou,ov=rr(0,3),rr(0,3);uv=lambda q:[(ou+(p-E[i]).dot(en)+(p-ec).length,ov+(p-E[i]).dot((E[j]-E[i]).normalized())) for p in q];b.add('pine',q,[(0,1,2,3)],uv(q),False)
        b.tint=mul(facecol(0,0),.62);q=ori([I_[i],I_[j],J[j],J[i]],-cq((I_[i]+I_[j])/2));b.add('pine',q,[(0,1,2,3)],uv(q),False)
    b.tint=(.035,.030,.026);b.add('mesh',ori(J,en),[tuple(range(6))],[((p-ec).dot(V((1,0,0))),(p-ec).z) for p in ori(J,en)],False)
    # brow of thick bark
    if LOD<2:
        BR=[(728,428),(800,392),(880,366),(970,345),(1050,335),(1130,322),(1200,330),(1270,368),(1335,402)]
        z=np.load('sf/R.npz')['F'];pts=[]
        for x,y in BR:
            i=int((1687-y)/rf.K/.0025);j=int(x/13/.25);r=float(np.nanmedian(z[i-3:i+4,j-3:j+4]));a=math.radians(x/13-120);pts.append(W((sx*r*math.sin(a),rf.AX-r*math.cos(a),.9+(1687-y)/rf.K)))
        for lay in range(4 if not LOD else 1):
            for i in range(len(pts)-1):
                p,q=pts[i],pts[i+1];d=(q-p).normalized();o=(p-HC);o.z=0;o.normalize();up=d.cross(o);up=up if up.z>0 else -up;w=(.055,.085,.105,.11,.11,.105,.095,.075,.045);h=(.012+.018*(3-lay)*.9);s0=(lay-1.5)*.05;x0=.75+.1*lay
                a0,a1=p+up*(s0-.035)*w[i]/.165+o*h*rr(.8,1.2),p+up*(s0+.035)*w[i]/.165+o*h*.7;c0,c1=q+up*(s0-.035)*w[i+1]/.165+o*h*rr(.8,1.2),q+up*(s0+.035)*w[i+1]/.165+o*h*.7;b.tint=mul((.21,.165,.125),rr(.7,1.2));ou=rr(0,2)
                for q4 in([a0,c0,c1,a1],[a0-o*.04,c0-o*.04,c0,a0],[a1,c1,c1-o*.04,a1-o*.04]):nn=o if q4[0] is a0 and q4[1] is c0 else (-up if q4[2] is c0 else up);q5=ori(q4,nn);b.add('bark',q5,[(0,1,2,3)],[((t-p).dot(up)+ou,(t-p).dot(d)+ou) for t in q5],False)
# nose bridge middle is shared by both halves. Mouth: red-brown inside, uneven teeth
b.tint=(.030,.018,.012);mz=lambda x,y,z:W((x,y,z))
b.add('dark',[mz(-.2,2.57,1.12),mz(.2,2.57,1.12),mz(.2,2.57,.99),mz(-.2,2.57,.99)],[(0,1,2,3)],None,False);b.add('dark',[mz(-.2,2.57,.99),mz(.2,2.57,.99),mz(.2,2.57,1.12),mz(-.2,2.57,1.12)],[(0,1,2,3)],None,False)
for k_,up in(('v',1),('O',-1)):  # the lips are thick boards
    ch=[('M','v2','v3','v4','v0'),('M','O1','O2','O3','O0')][k_=='O']
    for sx in(1,-1):
        for p,q in zip(ch,ch[1:]):a,c=(V((FP[t].x*sx,FP[t].y,FP[t].z)) for t in(p,q));bk=V((0,.22,.02*up));Q4=ori([a,c,c+bk,a+bk],V((0,0,-up)));b.tint=(.36,.20,.12);b.add('pine',Q4,[(0,1,2,3)],[(t.y,t.x) for t in Q4],False)
if LOD<2:
    for x,z,w,h,ti in((-.082,1.056,.036,.026,-.12),(-.036,1.050,.042,.032,.05),(.012,1.050,.036,.028,.10),(.075,1.055,.034,.026,.12)):b.rbox('pine',W((x,2.436+abs(x)*.34,z+.006)),(w*K*.86,.09,h*K*.95),Matrix.Rotation(ti,3,'Y')@Matrix.Rotation(x*3,3,'Z'),(.86,.70,.50),.012)
# ears: a board ring facing forward and out, hollow, with a block in it
for sx in(1,-1):
    EO=[(2.655,1.41),(2.70,1.462),(2.765,1.468),(2.82,1.43),(2.848,1.36),(2.848,1.27),(2.835,1.20),(2.80,1.145),(2.745,1.14),(2.70,1.19)];EI=[(2.70,1.375),(2.722,1.412),(2.758,1.415),(2.792,1.392),(2.808,1.35),(2.806,1.285),(2.798,1.262),(2.776,1.237),(2.738,1.242),(2.710,1.275)]
    ex=lambda y:(.318+(y-2.655)*.72);T=lambda q,d=0:W((sx*(ex(q[0])+d*.55),q[0]-d*.83+0,q[1]));en=V((sx*.81,-.585,0)).normalized();O=[T(q) for q in EO];I_=[T(q) for q in EI];ec=sum(I_,V((0,0,0)))/10
    for i in range(10):
        j=(i+1)%10;q=ori([O[i],O[j],I_[j],I_[i]],en);y=(O[j]-O[i]).normalized();ou=rr(0,3);b.tint=facecol(0,0);b.add('pine',q,[(0,1,2,3)],[((p-ec).dot(y.cross(en))+ou,(p-ec).dot(y)+ou) for p in q],False)
        D=-en*.42;q=ori([I_[i],I_[j],I_[j]+D,I_[i]+D],ec-(I_[i]+I_[j])/2);b.tint=mul(facecol(0,0),.72);b.add('pine',q,[(0,1,2,3)],[((p-ec).dot(en)+ou,(p-ec).dot(y)+ou) for p in q],False)
        D=-en*.13;q=ori([O[i],O[j],O[j]+D,O[i]+D],(O[i]+O[j])/2-ec);b.tint=mul(facecol(0,0),.9);b.add('pine',q,[(0,1,2,3)],[((p-ec).dot(en)+ou,(p-ec).dot(y)+ou) for p in q],False)
        q=ori([O[i]-en*.13,O[j]-en*.13,ec-en*.42],-en);b.tint=mul(facecol(0,0),.7);b.add('pine',q,[(0,1,2)],[(p.y,p.z) for p in q],False)
    b.tint=(.10,.07,.05);b.add('pine',ori([p-en*.42 for p in I_],en),[tuple(range(10))],[(p.y,p.z) for p in I_],False)
    TB=[(2.752,1.375),(2.785,1.36),(2.795,1.325),(2.785,1.285),(2.755,1.268),(2.738,1.30),(2.735,1.345)];TB=[(y-.012,z) for y,z in TB];t0=[T(q)-en*.08 for q in TB];t1=[p-en*.34 for p in t0];b.tint=facecol(0,0);b.add('pine',ori(t0,en),[tuple(range(7))],[(p.y,p.z) for p in ori(t0,en)],False)
    for i in range(7):q=ori([t0[i],t0[(i+1)%7],t1[(i+1)%7],t1[i]],t0[i]-sum(t0,V((0,0,0)))/7);b.tint=mul(facecol(0,0),.85);b.add('pine',q,[(0,1,2,3)],[(p.x,p.z) for p in q],False)
# ---- arms and hands. sx=-1 is her right
FG={-1:[(-.268,-.262,1.205,0),(-.190,-.166,1.238,-.008),(-.118,-.092,1.222,0),(-.048,-.028,1.10,.030)],1:[(.043,-.008,1.170,.010),(.112,.056,1.222,0),(.196,.143,1.250,-.008),(.272,.243,1.240,0)]}
for sx in(-1,1):
    s=sx;U=(0,0,1)
    limb([((s*.345,2.775,1.03),.075,.09),((s*.352,2.77,.955),.112,.150),((s*.345,2.752,.86),.115,.152),((s*.322,2.700,.62),.108,.142),((s*.285,2.660,.455),.100,.130)],11,(0,-1,0),ph=.5,k_=.97)
    limb([((s*.275,2.675,.375),.060,.075),((s*.262,2.655,.385),.112,.108),((s*.235,2.560,.440),.142,.130),((s*.165,2.335,.590),.153,.135),((s*.126,1.990,.803),.122,.095)],8,U,capA=(1,0,.2),capB=(1,0,0),ph=.5)
    # palm: a bowl of boards that widens to the knuckles
    kn=[(s*x,1.655+dy,.902) for x,dy in((.006,.012),(.075,-.004),(.155,-.008),(.232,-.004),(.312,.022))]
    R0=[W(p) for p in((s*.0,2.045,.700),(s*.055,2.03,.690),(s*.110,2.03,.688),(s*.170,2.035,.698),(s*.240,2.05,.752))];R1=[W(p) for p in((s*.0,1.86,.762),(s*.070,1.83,.745),(s*.150,1.83,.742),(s*.230,1.84,.752),(s*.318,1.885,.806))]
    R2=[W(p) for p in((s*.0,1.735,.812),(s*.072,1.725,.802),(s*.152,1.722,.800),(s*.232,1.727,.806),(s*.318,1.765,.835))];R3=[W(p) for p in((s*.0,1.683,.842),(s*.074,1.672,.832),(s*.155,1.668,.832),(s*.234,1.672,.836),(s*.316,1.70,.855))];R4=[W(p) for p in kn]
    cen=W((s*.15,1.86,1.0))
    for A_,B_,kk in((R0,R1,.95),(R1,R2,.95),(R2,R3,.9),(R3,R4,1.02)):
        for j in range(4):
            a,c,d,e=A_[j],A_[j+1],B_[j+1],B_[j];nn=(d-a).cross(e-c).normalized();nn=nn if nn.dot((a+c+d+e)/4-cen)>0 else -nn;w=(d-e).length;q=max(1,round(w/.115)) if not LOD else 1
            for t in range(q):g=.012 if not LOD else 0;o=nn*rr(0,.012);board('pine',a.lerp(c,(t+g)/q)+o,a.lerp(c,(t+1-g)/q)+o,e.lerp(d,(t+1-g)/q)+o,e.lerp(d,(t+g)/q)+o,nn,wt(kk))
            b.tint=(.05,.035,.022);b.add('dark',ori([p-nn*.02 for p in(a,c,d,e)],nn),[(0,1,2,3)],None,False);b.tint=wt(.75);b.add('pine',ori([p-nn*.045 for p in(a,c,d,e)],-nn),[(0,1,2,3)],[(p.x,p.y) for p in(a,c,d,e)],False)
    # outer edge of the bowl up to the thumb, and the floor people stand on
    for q in(((s*.240,2.05,.752),(s*.318,1.885,.806),(s*.345,1.90,.885),(s*.262,2.06,.880)),((s*.318,1.885,.806),(s*.318,1.765,.835),(s*.330,1.80,.905),(s*.345,1.90,.885)),((s*.318,1.765,.835),(s*.316,1.70,.855),(s*.312,1.677,.902),(s*.330,1.80,.905))):q=[W(p) for p in q];face_boards(q,sum(q,V((0,0,0)))/4-cen,V((0,-1,.3)),.12)
    q=[W(p) for p in((s*.0,2.09,.862),(s*.262,2.07,.862),(s*.340,1.89,.880),(s*.312,1.70,.885),(s*.0,1.69,.885))];face_boards(q,V((0,0,1)),V((1,0,0)),.14,k_=.95)
    for x0,x1,zt,dy in FG[s]:
        w=.0265;C_=lambda y,z:W((x0+(x1-x0)*(z-.88)/(zt-.88),y+dy,z));zz=lambda t:.88+(zt-.88)*t
        fr=[(C_(1.688,zz(-.02)),w*.92,.036,(0,-.25,1)),(C_(1.652,zz(.12)),w,.036,(0,-.22,1)),(C_(1.634,zz(.38)),w,.036,(0,-.04,1)),(C_(1.636,zz(.68)),w*.99,.035,(0,.10,1)),(C_(1.652,zz(.90)),w*.93,.032,(0,.22,1))]
        R=[]
        for c,a_,b_,ax in fr:R.append(ring(c,ax,a_*K,b_*K,8,(0,-1,0),.5,.86))
        planks(R,.12);tip=R[-1];ax=V((0,.22,1)).normalized();x=V((1,0,0));top=[p+ax*.13-(p-fr[-1][0])*.20 for p in tip];lid=[p+ax*.035-(p-fr[-1][0])*.10 for p in tip]
        # the end: sides stand up round a pale nail
        nf=[j for j in range(8) if (tip[j]-fr[-1][0]).y+(tip[(j+1)%8]-fr[-1][0]).y<-.06]
        for j in range(8):
            jj=(j+1)%8;h=.30 if j in nf else 1.;q=[tip[j],tip[jj],tip[jj].lerp(top[jj],h),tip[j].lerp(top[j],h)];n_=((tip[j]+tip[jj])/2-fr[-1][0]);n_=n_-ax*n_.dot(ax);board('pine',*q,n_.normalized(),wt(1.04),False);b.tint=wt(.7);b.add('pine',ori([t-n_.normalized()*.012 for t in q],-n_),[(0,1,2,3)],[(t.x,t.z) for t in q],False)
        cc=fr[-1][0];q=lid;b.tint=wt(1.0);b.add('pine',ori(q,ax),[tuple(range(8))],[(p.x,p.y) for p in q],False)
        a_,b_=W((0,0,0)),0;nl=[cc+x*(u*w*K)+V((0,-.095,0))*(1-.35*v)+ax*(v*.20-.02) for u,v in((-.62,0),(.62,0),(.66,.55),(.45,.86),(0,.98),(-.45,.86),(-.66,.55))];b.tint=(.86,.71,.52);b.add('pine',ori(nl,V((0,-1,.3))),[tuple(range(7))],[(p.x,p.z) for p in nl],False)
    th=[((s*.318,1.905,.862),.036,.040,(s*.1,-.5,.8)),((s*.350,1.862,.920),.030,.036,(s*.1,-.55,.8)),((s*.366,1.806,1.000),.027,.034,(s*.1,-.5,.85)),((s*.368,1.800,1.006),.037,.042,(s*.1,-.45,.85)),((s*.378,1.758,1.075),.037,.041,(s*.05,-.42,.9)),((s*.384,1.738,1.118),.026,.030,(0,-.4,.9))]
    R=[ring(W(p),ax,a_*K,b_*K,7,(s*.8,-.3,-.3),.5) for p,a_,b_,ax in th];planks(R,.12,capB=True)
# shoulders: rounded offcuts nailed on like roof tiles. A tile: arched, its lower end cut straight
def tile(p,up,n,w,h,lift,tint):  # p: middle of the lower end
    s=up.cross(n).normalized();ar=rr(.04,.26)*w;P=[];U=[];ou,ov=rr(0,3),rr(0,3);k=4 if not LOD and not LT else 2
    for z_ in(0,1):
        for i in range(k+1):t=-1+2*i/k;x=t*w/2;a=ar*(1-t*t);P.append(p+s*x+up*(z_*h)+n*(lift*(1-z_)+a+.014*(1-z_)));U.append((x+ou,z_*h+ov))
    F_=[(i,i+1,k+2+i,k+1+i) for i in range(k)];nf=sum(((P[f[1]]-P[f[0]]).cross(P[f[2]]-P[f[0]]) for f in F_),V((0,0,0)));N_=None
    b.tint=tint;b.add('pine',P,F_ if nf.dot(n)>0 else [f[::-1] for f in F_],U,True)
    if LOD:return
    th=.020;Q=P[:k+1]+[q-n*(th+ar*(1-(-1+2*i/k)**2)*.55) for i,q in enumerate(P[:k+1])];G=[(i,i+1,k+2+i,k+1+i) for i in range(k)];nf=sum(((Q[f[1]]-Q[f[0]]).cross(Q[f[2]]-Q[f[0]]) for f in G),V((0,0,0)));b.tint=mul(tint,1.10);b.add('pine',Q,G if nf.dot(-up)>0 else [f[::-1] for f in G],[(q.dot(s)+ou,q.dot(n)+ov) for q in Q],False)
    for i,sg_ in(() if LT else ((0,-1),(k,1))):e=[P[i],P[k+1+i],P[k+1+i]-n*.03,P[i]-n*.03];b.tint=mul(tint,.6);b.add('pine',ori(e,s*sg_),[(0,1,2,3)],[(0,ov),(0,h+ov),(.03,h+ov),(.03,ov)],False)
    if random.random()<.8:o=p+up*(h*rr(.28,.42))+n*(lift*.68+ar+.016)+s*rr(-.03,.03);r=.0065;b.tint=(.60,.59,.57);screw(o,s,up,r)
TP=[(.60,.41,.265),(.68,.48,.31),(.55,.40,.28),(.72,.54,.38),(.50,.34,.22),(.62,.48,.35),(.46,.34,.25)]
def tt(k=1):c=random.choice(TP);q=rr(.74,1.10)*k*.84;return tuple(x*q for x in c)
if LOD<2:
    for sx in(-1,1):
        for r in range(6 if not LOD else 3):
            t=(r+.0)/(5 if not LOD else 2);z=.875+t*.185;k=(1,1.02,1.0,.90,.70,.42)[r if not LOD else r*2];n_=int(2*pi*.135*K*k/(.19 if not LOD else .5))
            for i in range(n_):
                a=2*pi*(i+.5*(r%2))/n_+rr(-.05,.05);ca,sa=math.cos(a),math.sin(a)
                if ca<-.55:continue
                p=W((sx*(.352+.124*k*ca),2.77+.160*k*sa,z+rr(-.006,.006)));n=V((sx*ca,sa*.9,.10+t*1.1)).normalized();up=(V((-sx*ca*t*1.2,-sa*t*1.2,1)));up=(up-n*up.dot(n)).normalized();tile(p,up,n,rr(.16,.23) if not LOD else .5,.30 if not LOD else .5,.035,mul(tt(),(.95,.9,.9,.85,.8,.8)[r]))
# ---- body. z: half width, front y, back y
BD=[(-.5,.33,2.74,3.55),(-.44,.43,2.60,3.57),(-.3,.52,2.44,3.60),(-.05,.51,2.38,3.55),(.2,.475,2.38,3.42),(.45,.425,2.46,3.28),(.7,.375,2.54,3.14),(.9,.335,2.575,3.02),(1.05,.26,2.60,2.92),(1.2,.20,2.62,2.86)]
def bd(z):
    z=min(max(z,-.5),1.2)
    for p,q in zip(BD,BD[1:]):
        if z<=q[0]:t=(z-p[0])/(q[0]-p[0]);return[p[i]+(q[i]-p[i])*t for i in(1,2,3)]
def bp(z,t,o=0):  # t=0 is the front
    w,y0,y1=bd(z);c=(y0+y1)/2+.05;d=(c-y0) if math.cos(t)>0 else (y1-c);return W((math.sin(t)*(w+o),c-math.cos(t)*(d+o),z))
ns=(28,16,10)[LOD];b.tint=((.016,.012,.009),(.16,.115,.08),(.40,.30,.20))[LOD];G=[[bp(z,2*pi*i/ns,-.012) for z in np.linspace(-.35,1.2,(10,7,5)[LOD])] for i in range(ns+1)];
for i in range(ns):
    if not LOD and abs(2*pi*(i+.5)/ns-pi)<1.15:continue  # open behind: the way in from the door
    b.grid('dark',G[i:i+2],flip=False);b.grid('dark',G[i:i+2],flip=True)
nr=(37,14,0)[LOD]
for r in range(nr):
    z=-.475+r*(1.605/nr);n_=int(2*pi*.44*K/(.205 if not LOD else .55)*(bd(z)[0]+.02)/.44)
    for i in range(n_):
        t=2*pi*(i+.5*(r%2))/n_+rr(-.012,.012);ta=(t+pi)%(2*pi)-pi
        if abs(ta)>1.95:continue
        if z<.66 and z>.36 and abs(ta)<.30:continue  # the way in from the stairs to the hands
        p=bp(z+rr(-.007,.007),t,.004);q=bp(z+.05,t,.004);s=(bp(z,t+.02)-bp(z,t-.02)).normalized();up=(q-p).normalized();n=s.cross(up);n=n if n.dot(p-W((0,2.98,z)))>0 else -n
        if z<.12 and not LOD:up=(up+s*rr(-.35,.35)).normalized()  # the low ones are nailed on every which way
        tile(p,up,n,(rr(.17,.245) if not LOD else .64),(.33 if not LOD else .66),rr(.03,.055),tt((.92 if z<.8 else .98)))
# ---- legs: knees far apart, thigh and shin folded, feet turned out
for s in(-1,1):
    cx=.385
    limb([((s*cx,1.880,.270),.118,.105,(0,1,0)),((s*(cx+.002),1.915,.275),.150,.165,(0,1,.02)),((s*cx,1.985,.270),.168,.214,(0,1,-.05)),((s*(cx-.002),2.120,.250),.172,.242,(0,1,-.22)),((s*(cx-.012),2.330,.190),.170,.245,(0,1,-.35)),((s*(cx-.035),2.600,.085),.165,.240,(0,1,-.42)),((s*(cx-.075),2.900,-.05),.150,.225,(0,1,-.42))],12,(0,0,1),capA=(0,0,1),ph=.5,sq=.88)
    limb([((s*(cx+.003),1.958,.228),.148,.142,(0,.8,-.6)),((s*(cx+.003),1.985,.190),.156,.176,(0,.8,-.6)),((s*(cx+.005),2.145,.045),.168,.200,(0,.8,-.6)),((s*(cx),2.36,-.115),.166,.196,(0,.8,-.6)),((s*(cx-.005),2.56,-.265),.146,.160,(0,.75,-.65)),((s*(cx-.01),2.70,-.385),.125,.125,(0,.6,-.8))],11,(0,-.6,-.8),capA=True,ph=.5,sq=.9)
    # foot: boards fan from the ankle down to a thick sole
    be=s*.42;fx=lambda u,v:(s*cx+u*math.cos(be)*s*1.-v*math.sin(-be)*1.,2.56+v*math.cos(be)+u*s*math.sin(be)*s*1.)
    def ft(u,v,z):  # u: outward, v: back from the ankle
        x=u*math.cos(.42)-v*math.sin(.42);y=v*math.cos(.42)+u*math.sin(.42);return W((s*(cx+x),2.60+y,z))
    OL=[(-.215,-.24),(-.10,-.30),(.03,-.315),(.15,-.29),(.235,-.22),(.255,-.05),(.235,.13),(.16,.27),(.02,.315),(-.12,.27),(-.205,.12),(-.23,-.05)]
    IN=[(-.105,-.08),(-.05,-.115),(.01,-.125),(.07,-.115),(.115,-.075),(.13,0),(.12,.075),(.08,.125),(.01,.14),(-.055,.125),(-.105,.07),(-.12,0)]
    r0=[ft(u,v,-.497) for u,v in OL];r1=[ft(u,v,-.415) for u,v in OL];r2=[ft(u*.96,v*.96,-.408) for u,v in OL];r3=[ft(u*1.08,v*1.08,-.325) for u,v in IN]
    planks([r0,r1],.22);planks([r2,r3],.15)
    for i in range(5):  # toes, each two or three boards with a rounded notch
        u=-.172+.090*i;v=-.300+(.02,.0,-.004,.004,.035)[i];w=(.043,.034,.033,.032,.030)[i];l=(.20,.18,.17,.16,.14)[i]
        q=[ft(u+a,v+b_,z) for z in(-.497,-.425) for a,b_ in((-w,.06),(w,.06),(w*.95,-l*.55),(w*.4,-l*.72),(-w*.4,-l*.72),(-w*.95,-l*.55))];planks([q[:6],q[6:]],.2,capB=ft(0,-1,0)-ft(0,0,0))
# ---- hair of branches
def ltube(m,pts,r,n,cap=False):
    P=[];U=[];up=None;l=0;k=len(pts);ou,ov=rr(0,3),rr(0,3);N_=[]
    for i,p in enumerate(pts):
        t=(pts[min(i+1,k-1)]-pts[max(i-1,0)]).normalized();up=t.orthogonal().normalized() if up is None else (up-t*up.dot(t)).normalized();sd=t.cross(up);l+=(p-pts[i-1]).length if i else 0
        for j in range(n+1):d=up*math.cos(2*pi*j/n)+sd*math.sin(2*pi*j/n);P.append(p+d*r[i]);N_.append(d);U.append((ou+j/n*2*pi*max(r)*1.0,ov+l))
    F_=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(k-1) for j in range(n)];raw=b.raw;b.raw=True;b.add(m,P,F_,U,True,N_);b.raw=raw
BK=[(.22,.175,.14),(.31,.255,.21),(.38,.315,.26),(.26,.195,.15),(.44,.37,.31),(.19,.15,.12)]
def stick(pts,r,k=1,knob=True):
    c=mul(random.choice(BK),rr(.8,1.25)*k*1.02);b.tint=c;n=(6,4,3)[LOD] if not LT else 4;pts=[V(p) for p in pts]
    if LOD==2:pts=[pts[0],pts[-1]]
    if LT and len(pts)>3:pts=[pts[0],pts[2],pts[3]]
    m=len(pts);R=[r*(1-.38*i/(m-1))*(rr(.92,1.1) if not LOD else 1) for i in range(m)];ltube('twig',pts,R,n)
    if LOD:return
    for p,d,q in((pts[-1],pts[-1]-pts[-2],R[-1]),(pts[0],pts[0]-pts[1],R[0])):  # sawn ends, pale
        d.normalize();u=d.orthogonal().normalized();v=d.cross(u);b.tint=mul((.66,.52,.36),rr(.7,1.1));b.add('pine',ori([p+u*math.cos(2*pi*i/5)*q*.98+v*math.sin(2*pi*i/5)*q*.98+d*rr(-.4,.4)*q*.0 for i in range(5)],d),[(0,1,2,3,4)],None,False)
    if knob and random.random()<.16 and m>2:p=pts[1];d=(pts[2]-pts[1]).normalized();u=(d.orthogonal()+V((rr(-.5,.5),rr(-.5,.5),0))*.7).normalized();b.tint=c;ltube('twig',[p,p+(u+d*.8)*rr(.05,.16)],[r*.5,r*.3],4)
# back of the hair: z, half width, middle y, back y
HR=[(-.5,.60,3.12,3.86),(-.3,.57,3.12,3.72),(0,.53,3.10,3.56),(.3,.49,3.06,3.42),(.55,.455,3.00,3.33),(.8,.42,2.94,3.22),(1.05,.425,2.85,3.12),(1.25,.415,2.80,3.03),(1.40,.375,2.74,2.95)]
def hs(z,t,o=0):  # t=0: back
    z=min(max(z,-.5),1.4)
    for p,q in zip(HR,HR[1:]):
        if z<=q[0]:k=(z-p[0])/(q[0]-p[0]);w,c,y=[p[i]+(q[i]-p[i])*k for i in(1,2,3)];break
    return W((math.sin(t)*(w+o),c+math.cos(t)*(y-c+o),z))
OP=lambda x,y,z:x<-.12 and z<.0 and abs((y-3.36))<.098*math.sqrt(max(0,1-max(0,(z+.20)/.20)**2))  # the hidden door to the stairs, her right side
nh=(1000,330,60)[LOD];b.tint=(.014,.011,.009)
G=[[hs(z,t,-.035) for z in np.linspace(-.37,1.4,(33,7,4)[LOD])] for t in np.linspace(-1.75,1.75,(60,10,6)[LOD])]
def grid2(m,G):
    for i in range(len(G)-1):
        for j in range(len(G[0])-1):
            q=[G[i][j],G[i+1][j],G[i+1][j+1],G[i][j+1]];c=sum(q,V((0,0,0)))/4;u=c/K+V((0,2.68,-.5))
            if OP(u.x,u.y,u.z) and not LOD:continue
            o=c-W((0,3.0,u.z));o.z=0;b.add(m,ori(q,o),[(0,1,2,3)],None,False);b.add(m,ori(q,-o),[(0,1,2,3)],None,False)
grid2('dark',G)
for i in range(nh):
    f=(i+rr(0,1))/nh;z=-.28+1.62*f**.92;t=1.62*(2*((i*.6180339+rr(0,.02))%1)-1);L=rr(.20,.40)*(1.15 if z<.4 else .9)
    if not LOD and t<0 and z<.36:
        while L>.06 and any(OP(q.x,q.y,q.z) for f_ in(.35,.7,1) for q in[hs(max(-.495,z-L*f_),t,.02)/K+V((0,2.68,-.5))]):L*=.85
    if z>.85:t*=.93
    if z>1.0:t*=1.28
    if t<0 and z<.25 and abs(t)>1.38:t*=.85
    lift=rr(0,.030);out=rr(.006,.055)*(1.7 if z-L<-.25 else 1);dt=rr(-.17,.17);z2=max(-.495,z-L);m1=z+(z2-z)*.35;m2=z+(z2-z)*.7
    P=[hs(z,t,lift),hs(m1,t+dt*.35,lift+.010+rr(-.006,.006)),hs(m2,t+dt*.7,lift+.016+rr(-.006,.006)),hs(z2,t+dt,lift+out)];u=P[2]/K+V((0,2.68,-.5));u2=P[3]/K+V((0,2.68,-.5));u1=P[0]/K+V((0,2.68,-.5))
    if OP(u.x,u.y,u.z) or OP(u2.x,u2.y,u2.z) or OP(u1.x,u1.y,u1.z):continue
    stick(P if not LOD else [P[0],P[2],P[3]],rr(.025,.045) if not LOD else (.055 if LOD==1 else .17))
# a few that lean out at the hem
if not LOD:
    for i in range(70):t=rr(-1.5,1.5);z=rr(-.15,.1);P=[hs(z,t,.01),hs(z-.18,t+rr(-.05,.05),.05),hs(-.492,t+rr(-.12,.12),rr(.08,.24))];u=P[1]/K+V((0,2.68,-.5));OP(u.x,u.y,u.z) or stick(P,rr(.018,.034))
# steps behind the door
if not LOD:
    for i in range(5):b.bx('pine',W((-.27+.05*i,3.34-.02*i,-.45+.075*i)),(.34,.75,.05),tint=wt(.45))
    for i in range(210):  # the passage inside is lined with branches too
        k=i/210;a=rr(-2.1,1.5);z=rr(-.3,.12);y=3.36+.17*math.sin(a);x=-.52+.34*math.cos(a);p=W((x,y,z));q=W((x+rr(-.02,.02),y+rr(-.03,.03),max(-.49,z-rr(.18,.3))));stick([p,p.lerp(q,.5),q],rr(.024,.038),.55)
if not LOD:  # a frame of short branches round the door, two layers
    n_=0
    for i in range(4000):
        if n_>150:break
        t=rr(-1.72,-.9);z=rr(-.40,.16);p=hs(z,t,.0)/K+V((0,2.68,-.5))
        if OP(p.x,p.y,p.z):continue
        near=min((p.y-3.36)**2+(p.z-min(p.z,-.08))**2*.0+0 if 0 else 9 if not any(OP(*(hs(z+dz,t+dt,.0)/K+V((0,2.68,-.5)))) for dz,dt in((-.11,0),(0,.16),(0,-.16),(-.06,.1),(-.06,-.1))) else 0,9)
        if near:continue
        up_=OP(*(hs(z-.11,t,.0)/K+V((0,2.68,-.5))));L=rr(.10,.17) if up_ else rr(.16,.30);z1=z+L*(.9 if up_ else .5);z0=max(-.495,z-(.012 if up_ else L*.5));dt=rr(-.05,.05)
        q=[hs(z1,t+dt,rr(.0,.02)),hs((z0+z1)/2,t+dt*.4,rr(.012,.03)),hs(z0,t,rr(.012,.035))]
        if OP(*(q[2]/K+V((0,2.68,-.5)))):continue
        stick(q,rr(.024,.040));n_+=1
# head: a: over the top from brow to nape, about the ear line
hc=(0,2.70,1.27)
def hp(t,a,o=0):
    ct=math.cos(t);r=(.325+o);return W((math.sin(t)*r*1.02,hc[1]-math.sin(a)*(.335+o)*ct**.75-0,hc[2]+math.cos(a)*(.338+o)*ct**.75))
ng=(14,8,5)[LOD];G=[[hp(t,a,-.02) for a in np.linspace(.62,-2.0,(12,7,4)[LOD])] for t in np.linspace(-1.40,1.40,ng)];b.tint=(.014,.011,.009)
for i in range(ng-1):
    for j in range(len(G[0])-1):q=[G[i][j],G[i+1][j],G[i+1][j+1],G[i][j+1]];b.add('dark',ori(q,sum(q,V((0,0,0)))/4-W(hc)),[(0,1,2,3)],None,False);b.add('dark',ori(q,W(hc)-sum(q,V((0,0,0)))/4),[(0,1,2,3)],None,False)
line=lambda t:.80+.06*math.cos(t*1.6)-.10*abs(t)  # the hair starts here
n1=(430,130,26)[LOD]
for i in range(n1):
    f=(i+rr(0,1))/n1;t=1.38*(2*((i*.6180339)%1)-1);a0=line(t)-.04-(2.35*(1-f));L=rr(.45,.85);lift=rr(-.004,.016);dt=rr(-.07,.07);out=rr(.012,.045)
    P=[hp(t,a0,lift),hp(t+dt*.5,a0-L*.5,lift+.012),hp(t+dt,a0-L,lift+out)];stick(P,rr(.022,.038) if not LOD else (.05 if LOD==1 else .15))
# the front rows stand up like a crown, from the true hairline
HL=[FP['A%d'%k] for k in(6,5,4,3,2,1)];HL=[V((-p.x,p.y,p.z)) for p in HL[::-1]][::-1] and ([p for p in HL]+[FP['A0']]+[V((-p.x,p.y,p.z)) for p in HL[::-1]]);SL=[0]
for p,q in zip(HL,HL[1:]):SL.append(SL[-1]+(q-p).length)
def hl(f):
    d=f*SL[-1]
    for i in range(len(HL)-1):
        if d<=SL[i+1]+1e-9:return HL[i].lerp(HL[i+1],(d-SL[i])/(SL[i+1]-SL[i]))
for row,(n2,back,el) in enumerate((((74,24,9)[LOD],0,1.0),((70,20,0)[LOD],.22,.75),((60,14,0)[LOD],.46,.5))):
    for i in range(n2):
        f=(i+rr(.1,.9))/n2;p=hl(f);mid_=1-abs(2*f-1);p=p+V((0,back*(.5+.5*mid_),(.12*back+.02)*mid_+.0*row-(.18*back)*(1-mid_)))+V((-p.x*.03,.02,-.03));side=p.x/1.2
        u=V((side*rr(.35,.75),rr(.35,1.0)+.55*(1-mid_),(el+rr(-.22,.22))*(.25+.75*min(1,mid_*1.7)))).normalized();L=rr(.42,.80)*(1-.12*row);q=p+u*L;stick([p,p.lerp(q,.5)+V((rr(-.02,.02),rr(-.015,.03),rr(0,.02))),q],rr(.022,.036) if not LOD else (.045 if LOD==1 else .10))
# locks: down past the face in front of the ear, over the shoulder; and one behind the arm
def lock(path,wd,n,s,lo=.16,hi=.30,rad=(.014,.027)):
    P=[V(p) for p in path];S=[0]
    for p,q in zip(P,P[1:]):S.append(S[-1]+(q-p).length)
    def at(d):
        d=min(max(d,0),S[-1])
        for i in range(len(P)-1):
            if d<=S[i+1]:return P[i].lerp(P[i+1],(d-S[i])/(S[i+1]-S[i]))
        return P[-1]
    for i in range(n):
        d=S[-1]*(i/n)*.93;L=rr(lo,hi);u=rr(-1,1);w=wd*(1-.35*d/S[-1]);h=rr(-.004,.016);o=lambda q,k:W((s*(q.x+h*.8),q.y+u*w*k-h*.6,q.z));stick([o(at(d),1),o(at(d+L*.5),1+rr(-.1,.1)),o(at(d+L),1+rr(-.15,.15))],rr(*rad) if not LOD else (.045 if LOD==1 else .09))
for s in(-1,1):
    lock([(.255,2.475,1.49),(.300,2.555,1.42),(.330,2.625,1.27),(.345,2.650,1.12),(.375,2.630,1.02),(.385,2.590,.90),(.360,2.560,.74),(.335,2.535,.60)],.052,(150,34,6)[LOD],s)
    lock([(.36,2.92,1.10),(.425,2.95,.92),(.445,2.925,.72),(.440,2.90,.52),(.452,2.885,.36)],.055,(90,26,4)[LOD],s)
    lock([(.262,2.470,1.505),(.285,2.60,1.530),(.285,2.70,1.525),(.290,2.80,1.490),(.32,2.92,1.36),(.36,2.97,1.18)],.055,(130,36,6)[LOD],s)
    lock([(.300,2.535,1.44),(.336,2.615,1.38),(.342,2.65,1.25),(.362,2.71,1.13),(.395,2.80,1.07),(.43,2.90,.98)],.036,(90,26,4)[LOD],s)
    if not LOD:  # loose ones over the temple
        for i in range(7):y=rr(2.44,2.53);p=V((.262+(y-2.45)*.55,y,rr(1.42,1.47)));L=rr(.12,.24);q=p+V((.03,rr(.01,.05),-L));stick([W((s*p.x,p.y,p.z)),W((s*(p.x+.026),(p.y+q.y)/2-.005,(p.z+q.z)/2)),W((s*(q.x+.005),q.y,q.z))],rr(.009,.015),1.1)
# rope curtain over the way in, on a stick
if not LOD:
    p,q=W((-.125,2.500,.700)),W((.125,2.500,.690));b.tint=(.55,.42,.29);ltube('twig',[p,p.lerp(q,.5),q],[.03]*3,7)
    for i in range(34):x=p.lerp(q,(i+.5)/34);L=rr(.28,.62);b.tint=mul((.66,.58,.44),rr(.7,1.1));ltube('rope',[x+V((0,-.035,.02)),x+V((rr(-.02,.02),-.05,-L*.5)),x+V((rr(-.05,.05),-.03,-L))],[.010,.012,.009],4)
# handrail: a post and wires from the hands to the chest, as on the playa
if LOD<2:
    for s in(-1,1):
        t=W((s*.23,2.02,1.135));b.rod('wire',W((s*.23,2.02,.87)),t,.009,5,tint=(.10,.10,.10))
        for z0,z1 in((1.13,.80),(1.03,.70),(.95,.62)):b.rod('wire',W((s*.23,2.02,z0)),W((s*.20,2.50,z1)),.0035,3,tint=(.13,.13,.13))
# boulder
import mathutils.noise as mn
b.tint=(.36,.31,.265);G=[];NB=(29,11,7)[LOD];NC=(11,5,4)[LOD]
for i in range(NB):
    a=2*pi*(i%(NB-1))/(NB-1);row=[]
    for j in range(NC):e=(pi/2)*j/(NC-1);d=V((math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)));k=1+.22*mn.noise(d*1.7+V((3,1,2)))+.07*mn.noise(d*4.5)+.035*mn.noise(d*10);row.append(W((-.62,1.93,-.51))+V((d.x*.66*k,d.y*.52*k,d.z*.66*k)))
    G.append(row)
b.grid('stone',G)
hdone(b,'rose-wonders')
