# Dream Slide, close-up. The net of bars is traced from the maker's side view, its widths and the whole folded mane are measured in 3D from eight photographs (ba2.py, strands.py)
from herolib import *
import json
from strands import S as ST,X as MP
rr=random.uniform;random.seed(5);b=H();PX=211.;W3=lambda v:V([float(c) for c in v])
RU=(.50,.225,.18);DK=(.55,.45,.40);WH=(.68,.68,.67)
N={ # name: x, y in the picture, half width in metres
'o1':(228,292,0),'o2':(110,478,0),'o3':(28,578,0),'o4':(20,598,0),'o5':(38,668,0),'o6':(72,710,0),'o7':(95,714,0),'o8':(126,731,0),'o9':(163,731,0),'o10':(187,712,0),'o11':(212,676,0),'o12':(300,614,0),'o13':(386,602,0),'o14':(400,650,0),'o15':(393,712,0),'o16':(388,765,0),'o17':(334,900,0),'o18':(262,1040,0),'o19':(212,1195,0),'o20':(210,1290,0),
'p1':(330,232,0),'p2':(412,232,0),'p3':(515,258,0),'p4':(592,318,0),'p5':(650,382,0),'p6':(746,549,0),'p7':(789,755,0),'p8':(799,960,0),'p9':(784,1172,0),'p10':(772,1290,0),
'a1':(258,266,.24),'E1':(245,322,.47),'E2':(300,310,.58),'E3':(326,335,.63),'E4':(295,378,.63),'E5':(238,377,.50),'a3':(200,357,.20),'a4':(193,400,.36),'a5':(203,468,.42),'a6':(275,432,.55),'a7':(252,493,.47),'a8':(145,482,.28),'a9':(152,538,.35),'a11':(142,600,.36),'a12':(183,570,.40),'a13':(192,617,.34),'a14':(162,630,.33),
'N1':(34,582,.16),'N2':(62,582,.30),'N3':(72,612,.36),'N4':(62,655,.32),'N5':(42,648,.20),'b2':(74,700,.18),'b3':(97,684,.30),'b5':(130,676,.27),'b6':(200,670,.22),'b7':(160,712,.20),'b11':(235,640,.22),
'j1':(302,538,.50),'j2':(328,565,.44),'j3':(334,583,.28),'j4':(365,537,.53),'j5':(410,573,.36),'j6':(450,512,.58),'j7':(466,556,.50),'k1':(302,470,.56),'k2':(335,405,.63),'k3':(355,250,.36),'k6':(403,282,.50),'k7':(425,375,.64),'k8':(498,382,.64),'k9':(507,487,.62),'k10':(562,374,.56),
'm1':(525,566,.66),'m2':(588,552,.70),'m3':(685,615,.58),'m4':(610,450,.60),'m5':(697,504,.42),'m9':(760,690,.36),'m11':(715,803,.68),'m12':(590,735,.86),'m13':(512,732,.82),'m14':(470,642,.58),'m15':(497,656,.70),'m20':(425,793,.52),'m21':(450,886,.80),'m22':(568,912,1.00),'m23':(712,1002,.86),'m24':(782,888,.40),'m26':(380,1035,.84),'m27':(535,1108,1.10),'m28':(686,1210,.98),'m29':(777,1095,.44),'m31':(368,1215,.98),'m32':(265,1115,.62),'m33':(340,955,.42),'g2':(262,1298,.68),'g3':(365,1312,1.02),'g4':(535,1312,1.18),'g5':(665,1310,1.06),'g6':(742,1300,.62)}
ED='''o1 a1 o1 a3 a1 E1 a1 E2 a1 k3 a1 p1 E1 E2 E2 E3 E3 E4 E4 E5 E5 E1 a3 E1 a3 a4 a3 E5 a4 E5 a4 a5 E5 a5 E5 a6 E4 a6 a5 a6 a5 a7 a6 a7 a4 a8 a4 o2 a8 o2 a8 a5 a8 a9 a5 a9 a9 a7 a9 N2 a8 N2 o2 N2 a9 a12 a7 a12 a9 a11 a11 a12 a12 a13 a11 a13 a11 a14 a13 a14 a11 N2 a11 N3 a11 N4 a14 N4 N1 N2 N2 N3 N3 N4 N4 N5 N5 N1 N4 b3 b3 a14 N4 b2 b2 b3 b3 b5 b5 a14 b5 b6 a14 b6 a13 b6 a13 b11 b6 b11 b5 b7 b6 b7 a13 j1 a12 j1 a7 j1 a7 k1 k1 j1 a6 k1 k1 j4 j1 j4 j1 j2 j2 j4 j4 j5 j2 j5 a13 j2 j2 b11 j2 j3 j3 b11 j3 j5 j5 j6 j4 j6 j5 j7 j6 j7 j6 k9 j7 k9 j7 o13 j7 o14 k1 k2 a6 k2 E4 k2 E3 k2 k2 j4 k2 j6 k2 k7 E3 k7 E3 k6 E2 k6 E2 k3 k3 k6 k6 k7 k6 p2 k6 p3 k3 p2 k6 k8 k6 k10 k7 k8 k7 j6 k7 k9 k8 k9 k8 k10 k9 k10 k10 p3 k10 p4 k10 p5 k10 m1 k9 m1 k10 m2 k10 m4 k10 m5 m4 m2 m4 m3 m4 m5 m1 m2 m2 m3 m3 m5 m5 p5 m5 p6 m5 m9 m3 m9 m3 m11 m3 m12 m2 m12 m2 m13 m1 m13 m12 m13 j7 m1 j7 m14 m1 m14 m14 m15 m1 m15 m13 m15 m14 o14 m14 m20 m15 m20 m13 m20 o15 m20 o16 m20 m20 m21 m13 m21 m12 m21 m12 m22 m12 m11 m11 m22 m9 m11 m9 p6 m9 p7 m9 m24 m11 m24 m11 m23 m23 m24 m22 m23 m21 m22 m20 o17 m20 m33 m33 o17 m21 m33 m21 m26 m33 m26 m22 m26 m22 m27 m26 m27 m23 m27 m23 m28 m23 m29 m24 m29 m24 p7 m24 p8 m29 p8 m28 m29 m27 m28 m27 m31 m26 m31 m26 m32 m31 m32 m33 m32 m33 o18 m32 o18 m32 o19 m32 g2 o19 g2 m31 g2 m31 g3 m31 g4 m27 g4 m28 g4 m28 g5 m28 g6 m29 g6 m29 p9 g6 p9 g2 g3 g3 g4 g4 g5 g5 g6'''.split()
OUT=[f'o{i}' for i in range(1,21)]+['g2','g3','g4','g5','g6','p10','p9','p8','p7','p6','p5','p4','p3','p2','p1']
nm=list(N);ix={n:i for i,n in enumerate(nm)};from mathutils import Vector as V2
e=[(ix[a],ix[c]) for a,c in zip(ED[::2],ED[1::2])]+[(ix[a],ix[c]) for a,c in zip(OUT,OUT[1:]+OUT[:1])]
vv,ee,ff,ov,_,_=delaunay_2d_cdt([V2((N[n][0],N[n][1])) for n in nm],e,[],0,1e-4)
print('line steiner',[(round(vv[i].x),round(vv[i].y)) for i in range(len(vv)) if not ov[i]]);print('line verts',len(nm),'->',len(vv),'faces',len(ff))
def inside(p):
    c=False;Q=[N[n] for n in OUT]
    for i in range(len(Q)):
        (x0,y0,_),(x1,y1,_)=Q[i],Q[i-1]
        if(y0>p[1])!=(y1>p[1]) and p[0]<(x1-x0)*(p[1]-y0)/(y1-y0)+x0:c=not c
    return c
def lat(i):
    o=ov[i]
    if o:return N[nm[o[0]]][2]
    p=vv[i];w=[(1/((N[n][0]-p.x)**2+(N[n][1]-p.y)**2+1),N[n][2]) for n in nm];w.sort(reverse=True);w=w[:4];return sum(a*c for a,c in w)/sum(a for a,_ in w)

# where the photographs put a joint elsewhere than the side view and the old guess, it moves; joints nobody measured follow their neighbours
MV={k:MP[k]-np.array([-N[k][2],(N[k][0]-500)/PX,(1312-N[k][1])/PX]) for k in N if k in MP and k!='p5'}
def pos(i):
    p=vv[i];l=lat(i);o=nm[ov[i][0]] if ov[i] else None;q=np.array([-l,(p.x-500)/PX,(1312-p.y)/PX])
    if o in MV:d=MV[o]
    else:
        w=[(1/((N[k][0]-p.x)**2+(N[k][1]-p.y)**2+400),m) for k,m in MV.items()];w.sort(key=lambda a:-a[0]);w=w[:4];d=sum(a*m for a,m in w)/sum(a for a,_ in w)
    q=q+d
    if l<.02:q[0]=0
    q[0]=min(q[0],0);return V((-q[0],q[1],max(0,q[2]) if q[2]>.05 else 0))
Q=[pos(i) for i in range(len(vv))];T=[f for f in ff if len(f)==3 and inside(sum((Vector((vv[i].x,vv[i].y)) for i in f),Vector((0,0)))/3)] if 0 else [f for f in ff if inside(((sum(vv[i].x for i in f))/len(f),(sum(vv[i].y for i in f))/len(f)))]
EYE={ix['E1'],ix['E2'],ix['E3'],ix['E4'],ix['E5']};NOS={ix[k] for k in('N1','N2','N3','N4','N5')};orig=lambda f:{ov[i][0] if ov[i] else -1 for i in f}

P2=lambda x,y,l:V((l,(x-500)/PX,max(0,(1312-y)/PX)))
def ob(k,vs,fs,uv,pk,t,nrm=None,smooth=False):
    b.raw=True;b.tint=t;b.pv=pk;b.add(k,[V(v) for v in vs],fs,uv,smooth,nrm);b.pv=(1,1,1,1);b.raw=False
def pane(vs,n,h):  # coated film: its own thickness, flat coordinates for the ripples
    u=(vs[1]-vs[0]).normalized();v=n.cross(u);o=V((rr(0,9),rr(0,9),0));t=(.6,.9,.5)
    if LOD==0:
        c=sum(vs,V((0,0,0)))/3;q=[x for i in range(3) for x in(vs[i],(vs[i]+vs[(i+1)%3])/2)]+[c]
    ob('dic',vs,[(0,1,2)],[((p-vs[0]).dot(u)*.1+o.x*.1,(p-vs[0]).dot(v)*.1+o.y*.1) for p in vs],[(h,min(1,p.z/6.2),0,1) for p in vs],t)
def flat(p,q,n,w,k='cor',t=None,h=.007,two=True):  # a flat steel strip seen from both sides
    p,q=V(p),V(q);L=(q-p).length
    if L<.01:return
    d=(q-p)/L;n=(n-d*n.dot(d)).normalized();s=d.cross(n)*w/2;b.tint=t or tuple(c*rr(.80,1.15) for c in(RU if k=='cor' else DK));o=rr(0,3);U=[(o,o),(o,o+L),(o+w,o+L),(o+w,o)];b.raw=LOD>0
    A,B_=n*h/2,n*-h/2;a=[p-s+A,q-s+A,q+s+A,p+s+A];c=[p-s+B_,q-s+B_,q+s+B_,p+s+B_];f=(0,1,2,3) if (a[1]-a[0]).cross(a[2]-a[0]).dot(n)>0 else (3,2,1,0)
    b.add(k,a,[f],U,False)
    if two:b.add(k,c,[f[::-1]],U,False)
    if LOD==0 and h>.012:
        for x,y,z in((0,1,-s),(2,3,s)):
            v=[a[x],a[y],c[y],c[x]];m=(v[1]-v[0]).cross(v[2]-v[0]).dot(z);b.add(k,v,[(0,1,2,3) if m>0 else (3,2,1,0)],[(0,0),(0,L),(h,L),(h,0)],False)
    b.raw=False
def bolt(p,n,r=.0085,t=(1.15,1.05,.95),k='stl'):
    if LOD:return
    n=n.normalized();u=n.orthogonal().normalized();w=n.cross(u);b.tint=t;b.raw=True;R=[p+(u*math.cos(a)+w*math.sin(a))*r for a in(0,1.257,2.513,3.77,5.027)];b.add(k,R+[p+n*r*.55],[(i,(i+1)%5,5) for i in range(5)],[(0,0)]*6,True,[(x-p).normalized()*.8+n*.6 for x in R]+[n]);b.raw=False
edges={};HB={}
key=lambda p:(round(p.x,3),round(p.y,3),round(p.z,3))
def plate(vs,n,c0,lift):  # white eyes and nostrils: folded to a low point, wires inside
    return
def shell(s):
    R=[V((q.x*s,q.y,q.z)) for q in Q];G={}
    for f in T:
        vs=[R[i] for i in f];n=(vs[1]-vs[0]).cross(vs[2]-vs[0])
        if n.length<1e-6:continue
        n.normalize();c=sum(vs,V((0,0,0)))/3;hd=c.z>3.05 and c.y<-.15
        mid=V((0,(.25 if c.z>1.5 else 0),c.z)) if not hd else V((0,max(-2.0,min(-.4,c.y+.12)),float(np.interp(c.y,[-2.2,-1.6,-1.0,-.3],[3.15,3.45,3.95,4.2]))))
        if n.dot(c-mid)<0:n=-n;vs=vs[::-1];f=f[::-1]
        o=orig(f);w='E' if o and o<=EYE else 'N' if o and o<=NOS else ''
        if w:G.setdefault(w,[]).append((f,n))
        else:
            r=random.random();h=(rr(.05,.95) if r<.62 else rr(.10,.30)) if hd else (rr(.36,1.0) if r<.36 else rr(.04,.26));pane([p-n*.006 for p in vs],n,h)
        for i in range(3):
            a,e_=f[i],f[(i+1)%3]
            if w and any(a in g and e_ in g and g!=f and orig(g) and orig(g)<=(EYE if w=='E' else NOS) for g in T for g in(tuple(g),)if set(g)!=set(f)):continue
            edges.setdefault(tuple(sorted((key(vs[i]),key(vs[(i+1)%3])))),[]).append(n)
    for w,L in G.items():
        ids=[ix[k] for k in(('E1','E2','E3','E4','E5') if w=='E' else ('N1','N2','N3','N4','N5'))];P=[R[i] for i in ids];n=sum((q[1] for q in L),V((0,0,0))).normalized();c=sum(P,V((0,0,0)))/5;top=c+n*(.085 if w=='E' else .07)
        for i in range(5):
            q=[P[i].lerp(c,.06)+n*.018,P[(i+1)%5].lerp(c,.06)+n*.018,top];m=(q[1]-q[0]).cross(q[2]-q[0])
            if m.dot(n)<0:q=[q[1],q[0],q[2]]
            ob('led',q,[(0,1,2)],[(p.y*.15,p.z*.15) for p in q],[(.62,.33,.5,1)]*2+[(.12,.33,.5,1)],WH);flat(P[i]+n*.012,P[(i+1)%5]+n*.012,n,.030,h=.016)
            if LOD==0:flat(P[i].lerp(c,.1)+n*.012,top-n*.006,n,.006,'dark',h=.003)
for s in(1,-1):shell(s)
for (p,q),ns in edges.items():
    p,q=V(p),V(q)
    if p.z<.01 and q.z<.01:n=V(((p+q).x,(p+q).y,0)).normalized()
    else:n=sum(ns,V((0,0,0)))
    if n.length<.05:n=ns[0].copy()
    n.normalize();head=(p.z+q.z)/2>3.0 and (p.y+q.y)/2<-.45;w=.050 if head else .080;L=(q-p).length
    if LOD==2 and L<.16:continue
    d=(q-p)/L;flat(p,q,n,w*(1,1,1.15)[LOD],h=.010 if LOD else .014)
    if LOD==0:
        # the edge of the angle iron that stands inwards, and the two rows of screws that hold the film
        if not head:flat(p-n*.028,q-n*.028,d.cross(n),.042,h=.006)
        s=d.cross(n);c=max(2,int(L/.155))
        for i in range(c):
            for g in(-1,1):
                if head and (i+(g>0))%2:continue
                bolt(p+d*(L*(i+(.35 if g<0 else .65))/c)+n*.0072+s*(g*w*.30),n,.0075 if head else .0090)
    for z in(p,q):HB.setdefault(key(z),[]).append((n,w))
if LOD<2:
    for z,L in HB.items():
        if z[2]<.02 or len(L)<3:continue
        n=sum((a for a,_ in L),V((0,0,0)))
        if n.length<.1:continue
        n.normalize();w=max(a for _,a in L);b.tint=tuple(c*.95 for c in RU);b.raw=True;u=n.orthogonal().normalized();v=n.cross(u);z=V(z);k=(9,6)[LOD];r=w*.56;o_=rr(1,3);R=[z+n*.0085+(u*math.cos(2*pi*i/k)+v*math.sin(2*pi*i/k))*r for i in range(k)];b.add('cor',[z+n*.010]+R,[(0,i+1,(i+1)%k+1) for i in range(k)],[(o_,o_)]+[(o_+math.cos(2*pi*i/k)*r,o_+math.sin(2*pi*i/k)*r) for i in range(k)],False);b.raw=False
# the horn: white sheets wound round each other, seams and a few openings, a dark steel point
A0=V((0,-1.23,4.88));A1=V((0,-2.27,6.10));ax=(A1-A0);HL=ax.length;d=ax/HL;u=V((1,0,0));v=d.cross(u);nz=(26,9,4)[LOD];m=4
hp=lambda f,j:A0+ax*f+(u*math.cos(2*pi*j/m+f*3.3)+v*math.sin(2*pi*j/m+f*3.3))*((.195 if j%2 else .150)*(1-f)**.85*(1+.10*math.sin(f*5))+.002)
for j in range(m):
    P=[];U=[];K=[]
    for i in range(nz+1):
        f=.93*i/nz
        for g in(0,.5,1) if LOD==0 else (0,1):
            p=hp(f,j).lerp(hp(f,j+1),g)
            if g==.5:p+=(p-(A0+ax*f))*.10
            P.append(p);U.append((f,.0));K.append((.12+.5*abs(g-.5),.33,f,.95))
    k=3 if LOD==0 else 2;F=[(i*k+g,i*k+g+1,(i+1)*k+g+1,(i+1)*k+g) for i in range(nz) for g in range(k-1)];q=F[0];n=(P[q[1]]-P[q[0]]).cross(P[q[2]]-P[q[0]])
    if n.dot(P[q[0]]-A0)<0:F=[f[::-1] for f in F]
    if LOD==0 and j%2==0:F=[f for i,f in enumerate(F) if i//2 not in(5,12,19) or i%2]
    ob('led',P,F,U,K,WH,None,True)
    if LOD==0:b.tint=DK;b.tube('dark',[hp(.93*i/nz,j) for i in range(nz+1)],.0045,4)
b.tint=(.8,.7,.62);b.raw=True;b.lathe('dark',A0+ax*.925,d,[(0,.026),(.115,.001)],8);b.raw=False
if LOD==0:b.tint=(.8,.75,.7);b.tube('dark',[hp(0,j*.25)*1 for j in range(17)],.009,5)
# ears: a white folded plate in front, bars around, a coloured pane behind
for s in(-1,1):
    E=[P2(355,248,.38),P2(312,150,.50),P2(327,92,.56),P2(375,112,.53),P2(397,188,.44),P2(403,280,.46)];E=[V((p.x*s,p.y,p.z)) for p in E];c=(E[1]+E[4])/2+V((.10*s,-.03,0))
    for i in range(5):
        q=[E[i],E[(i+1)%5],c];n=(q[1]-q[0]).cross(q[2]-q[0])
        if n.x*s<0:q=q[::-1]
        ob('led',q,[(0,1,2)],[(.8,0)]*3,[(.5 if (p-c).length>.001 else .1,.33,.7,.9) for p in q],WH);flat(E[i],E[(i+1)%5],V((s,0,0)),.034,h=.016)
        if LOD==0:flat(E[i],c-V((s*.006,0,0)),V((s,0,0)),.008,'dark',h=.004)
    k=P2(440,215,.36);k=V((k.x*s,k.y,k.z))
    for q in([E[4],E[5],k],[E[3],E[4],k]):
        n=(q[1]-q[0]).cross(q[2]-q[0]).normalized();pane(q if n.x*s>0 else q[::-1],n if n.x*s>0 else -n,rr(.5,1))
    for p,q in((E[5],k),(E[4],k),(E[0],E[5]),(E[4],E[5]),(E[3],k)):flat(p,q,V((s,.3,.2)),.034,h=.016)
# the mane
def cr(P,t):  # smooth line through the ribs
    n=len(P)-1;i=min(int(t),n-1);x=t-i;a,c=P[i],P[i+1];p0=P[i-1] if i else a*2-c;p3=P[i+2] if i+2<=n else c*2-a;return .5*((2*a)+(c-p0)*x+(2*p0-5*a+4*c-p3)*x*x+(3*a-p0-3*c+p3)*x**3)
def yk(p):
    p=np.array(p,float)
    if p[1]>1.5:p[1]=1.5+(p[1]-1.5)*.74
    return V(p.tolist())
def strand(idx,t,r,l,tip,tb,heavy):
    t,r,l=[[yk(p) for p in q] for q in(t,r,l)];tip=yk(tip);tb=yk(tb) if tb is not None else None;J=len(r);nu,nv=((4,3),(2,1),(1,1))[LOD]
    d=[0]
    for i in range(1,J):d.append(d[-1]+(r[i]-r[i-1]).length)
    d.append(d[-1]+(tip-r[-1]).length);TL=d[-1]
    def frame(x):  # outwards, away from the two edges
        i=min(int(x),J-1);f=x-i;q=cr(r,min(x,J-1)) if x<=J-1 else r[-1].lerp(tip,f);tt=cr(t,min(x,J-1)) if x<=J-1 else t[-1].lerp(tip,f);ll=cr(l,min(x,J-1)) if x<=J-1 else l[-1].lerp(tb or tip,f);o=q-(tt+ll)/2
        if x>J-1:o=r[-1]-(t[-1]+l[-1])/2
        return tt,q,ll,o.normalized()
    for up in(1,0):
        for i in range(J):
            if i==J-1 and up and (t[-1]-tip).length<.02:continue
            P=[];U=[];K=[]
            for a in range(nu+1):
                x=i+a/nu;tt,q,ll,o=frame(x);e=tt if up else ll;s=(d[i]+(d[i+1]-d[i])*a/nu)/TL;w=e-q;g=min(.020 if up else .034,w.length*.45);q0=q+(w.normalized()*g if w.length>1e-6 else w)
                for c in range(nv+1):
                    v=c/nv;p=q0.lerp(e,v);n_=o+(tt-ll).normalized()*(.6 if up else -.6);bl=math.sin(pi*a/nu)**.8*(.35+.65*math.sin(pi*min(1,.12+.8*v)))*min(1,w.length/.3) if 0<a<nu else 0;P.append(p+n_.normalized()*.030*bl);U.append((idx/9,s));K.append((min(1,v*w.length/.40),.33,s,1))
            k=nv+1;F=[(a*k+c,a*k+c+1,(a+1)*k+c+1,(a+1)*k+c) for a in range(nu) for c in range(nv)];N_=[V((0,0,0)) for _ in P];FF=[]
            for f in F:
                n=(P[f[2]]-P[f[0]]).cross(P[f[3]]-P[f[1]])
                if n.length<1e-7:continue
                if n.dot(frame(i+.5)[3])<0:n=-n;f=f[::-1]
                FF.append(f)
                for z in f:N_[z]+=n
            N_=[(n.normalized() if n.length>1e-9 else frame(i+.5)[3]) for n in N_];ob('led',P,FF,U,K,tuple(c*rr(.93,1.03) for c in WH),N_,True)
    # steel: edges, the split fold with its lamps, ribs behind the sheets, heavy ends
    for i in range(J):
        nn=((4,2,1)[LOD]);pr=None
        for a in range(nn+1):
            c=frame(i+a/nn)
            if pr is not None:
                (t0,q0,l0,o0),(t1,q1,l1,o1)=pr,c;s0,s1=[(d[i]+(d[i+1]-d[i])*z/nn)/TL for z in(a-1,a)]
                if i<J-1:
                    flat(t0,t1,o0,(.026,.028,.034)[LOD],h=.014);flat(l0,l1,o0,(.026,.028,.034)[LOD],h=.014)
                w0,w1=(t0-l0).normalized(),(t1-l1).normalized()
                if (t1-l1).length<.02:w1=w0
                if LOD<2:flat(q0+w0*.012+o0*.004,q1+w1*.012+o1*.004,o0,.016,h=.014)
                if LOD==0:flat(q0-w0*.030-o0*.006,q1-w1*.030-o1*.006,o0,.014,h=.010)
                h_=(.007,.011,.02)[LOD];g=.010;q=[q0-w0*(g+h_),q1-w1*(g+h_),q1-w1*(g-h_),q0-w0*(g-h_)];f=(0,1,2,3) if (q[1]-q[0]).cross(q[2]-q[0]).dot(o0)>0 else (3,2,1,0);y=min(1,TL/8);ob('led',q,[f],[(idx/9,s0),(idx/9,s1),(idx/9,s1),(idx/9,s0)],[(s0,.41,y,1),(s1,.41,y,1),(s1,.41,y,1),(s0,.41,y,1)],(.7,.7,.7))
            pr=c
        tt,q,ll,o=frame(i);hv=i==heavy
        if LOD<2 or i%2==0:
            for e in(tt,ll):
                w=e-q;s=o-w*(o.dot(w)/w.length_squared);s.normalize();flat(q-s*.014+w*.05,e-s*.012,s,.052 if hv else .040,h=.012)
                if hv and LOD<2:flat(q+s*.010,e+s*.010,s,.038,h=.016)
                if LOD==0:
                    x=(r[min(i+1,J-1)]-r[max(i-1,0)]).normalized()
                    for f in(.10,.90):
                        for g in((-1,1) if hv else (1,)):bolt(q+w*f+x*(g*(.032 if hv else .012))+s*.004,s,.0075,(.5,.45,.42),'dark')
    b.tint=tuple(c*.8 for c in RU);sz=(.052,.044)
    for p,q in((t[-1],tip),(tip,tb or l[-1]))+(((l[-1],tb),) if tb else ()):
        if (p-q).length<.03:continue
        if p==l[-1] and tb:flat(p,q,frame(J-1)[3],.026,h=.014);continue
        if LOD<2:b.rbar('cor',p,q,sz[0],sz[1],None,frame(J-1)[3],.004)
        else:flat(p,q,frame(J-1)[3],.07)
        if LOD==0:
            n=frame(J-1)[3];L=(q-p).length
            for f in lin(.12,.88,max(2,int(L/.3))):bolt(p.lerp(q,f)+n*.024,n,.009)
for i,s in enumerate('ABCDEFGH'):
    t,r,l,tip,tb=ST[s];strand(8-i,t,r,l,tip,tb,{'A':7,'B':7}.get(s,-1))
# the three-sided post under the lowest strand with the maker's sign, strips along the ground
q=[V((-2.16,1.62,1.02)),V((-2.30,1.02,.70)),V((-1.72,1.30,.86)),V((-1.46,1.42,0)),V((-1.52,1.12,0)),V((-1.28,1.30,0))];c=sum(q,V((0,0,0)))/6
for f in((0,1,4,3),(1,2,5,4),(2,0,3,5)):
    v=[q[k] for k in f];n=(v[1]-v[0]).cross(v[2]-v[0]);v=v if n.dot(sum(v,V((0,0,0)))/4-c)>0 else v[::-1];b.tint=tuple(x*.9 for x in RU);b.add('cor',v,[(0,1,2,3)],[(0,0),(.5,0),(.5,1),(0,1)],False)
e0,e1=(q[0]+q[1])/2,(q[3]+q[4])/2;y=(e0-e1).normalized();x=(q[1]-q[0]);x=(x-y*x.dot(y)).normalized();n=x.cross(y);n=n if n.dot(e0.lerp(e1,.5)-c)>0 else -n;x=y.cross(n)
if LOD<2:
    o=e0.lerp(e1,.36)+n*.012;k=(30,12)[LOD];b.raw=True;b.tint=(.74,.76,.48);R=[o+x*(math.cos(2*pi*i/k)*.115)+y*(math.sin(2*pi*i/k)*.195) for i in range(k)];b.add('oval',[o]+R,[(0,i+1,(i+1)%k+1) for i in range(k)],None,False);b.raw=False
    if LOD==0:
        for tx,dy,sz in(('Dream',.085,.082),('Slide',.005,.082),('William Nemitoff',-.075,.026)):b.text('ink',tx,o+n*.003+y*dy,x,y,sz,.003,(.02,.02,.02))
for p,r_ in(((-1.42,1.28,.012),(-.62,1.05,.012)),((-1.42,1.28,.012),(-.80,-.30,.012)),((-2.05,-1.3,.012),(-.62,-.62,.012))):flat(p,r_,V((0,0,1)),.13,h=.02,two=False)
# inside: the ladder, the small floor at the top, the lamp in the head
if LOD<2:
    lt=lambda z:V((-.18,.62+.30*z/3,z));b.tint=RU
    for s in(-.22,.22):b.rbar('cor',lt(0)+V((s,0,0)),lt(2.72)+V((s,0,0)),.03,.05,tuple(c*.8 for c in RU))
    for i in range(10):z=.25+i*.25;b.tint=tuple(c*.8 for c in RU);b.tube('dark',[lt(z)-V((.22,0,0)),lt(z)+V((.22,0,0))],.013,6)
    b.rbox('cor',(-.2,1.0,2.66),(.5,.5,.03),None,tuple(c*.7 for c in RU))
c=V((0,-.02,4.02));na=(20,12,6)[LOD];P=[];F=[]
for i in range(na//2+1):
    for j in range(na):t=pi*i/(na//2);a=2*pi*j/na;P.append(c+V((math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t)))*.21)
ob('led',P,[(i*na+j,(i+1)*na+j,(i+1)*na+(j+1)%na,i*na+(j+1)%na) for i in range(na//2) for j in range(na)],[(0,0)]*len(P),[(.5,.75,.5,1)]*len(P),(.9,.9,.88),None,True)
# the slide: a deep plastic chute with thick rolled edges, in sections
SP=[V(p) for p in((-.62,1.08,2.42),(-1.08,1.00,2.28),(-1.48,.86,1.84),(-1.64,.56,1.38),(-1.58,.08,.98),(-1.42,-.50,.62),(-1.30,-1.05,.40),(-1.17,-1.32,.29),(-1.13,-1.50,.26))]
sp=lambda x:V(cr(SP,x));M_=len(SP)-1;ns=(60,14,7)[LOD];TAN=(.72,.50,.33)
sec=[(-.375,.40),(-.358,.33),(-.348,.22),(-.318,.13),(-.25,.055),(-.14,.013),(0,0),(.14,.013),(.25,.055),(.318,.13),(.348,.22),(.358,.33),(.375,.40)] if LOD<2 else [(-.37,.38),(-.30,.08),(0,0),(.30,.08),(.37,.38)]
fr=[];L_=[0]
for i in range(ns+1):
    x=M_*i/ns;p=sp(x);t=(sp(min(M_,x+.02))-sp(max(0,x-.02))).normalized();r=t.cross(V((0,0,1))).normalized();fr.append((p,t,r,r.cross(t),(1+.45*max(0,1-abs(x-1.2)/1.6))*(1-.28*max(0,(x-5)/3))))
    if i:L_.append(L_[-1]+(p-fr[i-1][0]).length)
at=lambda i,x,y:fr[i][0]+fr[i][2]*x+fr[i][3]*(y*fr[i][4]-.02);n=len(sec);P=[at(i,x,y) for i in range(ns+1) for x,y in sec];uv=[(j/n,L_[i]) for i in range(ns+1) for j in range(n)];F=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(ns) for j in range(n-1)];z=F[n//2];m_=(P[z[1]]-P[z[0]]).cross(P[z[2]]-P[z[0]]);F=F if m_.z>0 else [f[::-1] for f in F];b.raw=True;b.tint=TAN;b.add('pla',P,F,uv,True);b.tint=tuple(c*.75 for c in TAN);b.add('pla',[p-(fr[k//n][3]*max(.25,1-abs(sec[k%n][0])/.36)-fr[k//n][2]*(sec[k%n][0]/.375)).normalized()*.02 for k,p in enumerate(P)],[f[::-1] for f in F],uv,True);b.raw=False
if LOD<2:
    b.tint=tuple(c*1.05 for c in TAN);b.raw=True
    rim=[at(i,*sec[0]) for i in range(ns+1)]+[at(ns,x,y)+fr[ns][1]*(.05*math.sin(pi*(j+1)/(n-1))) for j,(x,y) in enumerate(sec[1:-1])]+[at(i,*sec[-1]) for i in range(ns,-1,-1)];b.tube('pla',rim,.036,(12,6,5)[LOD])
    if LOD==0:
        for i in(13,25,37,49):b.tint=tuple(c*.55 for c in TAN);b.tube('pla',[at(i,x,y+.003) for x,y in sec],.004,4)
    b.raw=False
hdone(b,'dream-slide')
