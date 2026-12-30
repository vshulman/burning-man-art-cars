from artlib import *
from mathutils.geometry import delaunay_2d_cdt
# Dream Slide (2024). The network of bars is traced from the maker's side view (pixels of that picture, 211 to the metre), widths from the front view. Faces -y, its left is +x
b=A();random.seed(5);EX=[];DX=[];PX=211.
P2=lambda x,y,l:V((l,(x-500)/PX,max(0,(1312-y)/PX)))
RU=(.23,.095,.045);WH=(.80,.80,.79)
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
Q=[P2(v.x,v.y,lat(i)) for i,v in enumerate(vv)];T=[f for f in ff if len(f)==3 and inside(sum((Vector((vv[i].x,vv[i].y)) for i in f),Vector((0,0)))/3)] if 0 else [f for f in ff if inside(((sum(vv[i].x for i in f))/len(f),(sum(vv[i].y for i in f))/len(f)))]
EYE={ix['E1'],ix['E2'],ix['E3'],ix['E4'],ix['E5']};NOS={ix[k] for k in('N1','N2','N3','N4','N5')};orig=lambda f:{ov[i][0] if ov[i] else -1 for i in f}
def led(vs,fs,uv,ex,t):b.tint=t;b.add('led',[V(v) for v in vs],fs,uv,False);EX.extend(ex)
def dic(vs,n):  # a pane of coated film: its own thickness, flat coordinates for the ripples
    u=(vs[1]-vs[0]).normalized();v=n.cross(u);h=random.random();o=V((rr(0,9),rr(0,9),0));b.tint=(.6,.9,.5);b.add('dic',vs,[tuple(range(len(vs)))],[((p-vs[0]).dot(u)*.1+o.x*.1,(p-vs[0]).dot(v)*.1+o.y*.1) for p in vs],False)
    for p in vs:DX.append((h,min(1,p.z/6.2),0,1))
edges={}
def shell(s):
    R=[V((q.x*s,q.y,q.z)) for q in Q]
    for f in T:
        vs=[R[i] for i in f];n=(vs[1]-vs[0]).cross(vs[2]-vs[0])
        if n.length<1e-6:continue
        n.normalize();c=sum(vs,V((0,0,0)))/3
        # outward: away from the middle line of the neck or the head
        ax=V((0,c.y,c.z));hd=c.z>3.05 and c.y<-.15
        mid=V((0,.0+(.25 if c.z>1.5 else 0),c.z)) if not hd else V((0,max(-2.0,min(-.4,c.y+.12)),float(np.interp(c.y,[-2.2,-1.6,-1.0,-.3],[3.15,3.45,3.95,4.2]))))
        if n.dot(c-mid)<0:n=-n;vs=vs[::-1];f=f[::-1]
        o=orig(f)
        if o and o<=EYE:led([p+n*.05 for p in vs],[(0,1,2)],[(p.y*.15,p.z*.15) for p in vs],[(.5,.33,.5,1)]*3,WH)
        elif o and o<=NOS:led([p+n*.02 for p in vs],[(0,1,2)],[(p.y*.15,p.z*.15) for p in vs],[(.5,.33,.5,1)]*3,WH)
        else:dic([p-n*.006 for p in vs],n)
        for i in range(3):
            k=(round(vs[i].x,3),round(vs[i].y,3),round(vs[i].z,3));k2=(round(vs[(i+1)%3].x,3),round(vs[(i+1)%3].y,3),round(vs[(i+1)%3].z,3));edges.setdefault(tuple(sorted((k,k2))),[]).append(n)
for s in(1,-1):shell(s)
def bar(p,q,n,w,h,t=None,k='rust',bolts=True):
    p,q=V(p),V(q);d=(q-p).normalized();n=(n-d*n.dot(d)).normalized();s=d.cross(n)
    t=t or tuple(c*rr(.75,1.2) for c in RU)
    if FAR:b.tint=t;s=s*w*.6;n=n*h*.5;b.add(k,[p-s+n,q-s+n,q+s+n,p+s+n],[(0,1,2,3)] if (d.cross(s)).dot(n)>0 else [(3,2,1,0)],[(0,0),(0,1),(.1,1),(.1,0)],False);return
    t=t or tuple(c*rr(.75,1.2) for c in RU);m=(p+q)/2
    b.bx(k,m,(w,(q-p).length+w*.5,h),Matrix((s,d,n)).transposed(),t)
    if bolts and not FAR:
        L=(q-p).length;c=max(2,int(L/.17))
        for i in range(c):
            o=p+d*(L*(i+.5)/c)+n*(h*.5+.002);b.tint=(.42,.36,.30);u=.009;b.add('stl',[o+s*u,o+d*u,o-s*u,o-d*u],[(0,1,2,3)] if s.cross(d).dot(n)>0 else [(3,2,1,0)],[(0,0)]*4,False)
for(p,q),ns in edges.items():
    p,q=V(p),V(q)
    if p.z<.01 and q.z<.01:n=V(((p+q).x,(p+q).y,0)).normalized()
    else:n=sum(ns,V((0,0,0)))
    if n.length<.05:n=ns[0]
    head=(p.z+q.z)/2>3.0 and (p.y+q.y)/2<-.45;w=.050 if head else .078
    if FAR and (q-p).length<.16:continue
    bar(p,q,n.normalized(),w*(1 if not FAR else 1.15),.022)
# hubs where the bars meet
if not FAR:
    done_=set()
    for(p,q),ns in edges.items():
        for z in(p,q):
            if z in done_ or z[2]<.02:continue
            done_.add(z);n=sum(ns,V((0,0,0)))
            if n.length>.1:n.normalize();b.tint=RU;w=.050 if not(z[2]>3 and z[1]<-.45) else .034;b.lathe('rust',V(z)-n*.008,n,[(0,0),(0,w),(.020,w*.94),(.021,0)],8)
# horn: a twisted white spire
A0=V((0,-1.23,4.88));A1=V((0,-2.27,6.10));ax=(A1-A0);HL=ax.length;d=ax/HL;u=V((1,0,0));v=d.cross(u);nz=9 if not FAR else 4;m=4;P=[];uv=[];ex=[]
for i in range(nz+1):
    f=i/nz;R=.185*(1-f)**.85+.002
    for j in range(m):a=2*pi*j/m+f*2.4;P.append(A0+ax*f+(u*math.cos(a)+v*math.sin(a))*R);uv.append((f,.0));ex.append((abs(j%2)*.8+.1,.33,f,.95))
led(P,[(i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j) for i in range(nz) for j in range(m)],uv,ex,WH)
# ears: a white folded plate in front, bars around, a coloured pane behind
for s in(-1,1):
    E=[P2(355,248,.38),P2(312,150,.50),P2(327,92,.56),P2(375,112,.53),P2(397,188,.44),P2(403,280,.46)];E=[V((p.x*s,p.y,p.z)) for p in E];c=(E[1]+E[4])/2+V((.10*s,-.03,0))
    for i in range(5):
        q=[E[i],E[(i+1)%5],c];n=(q[1]-q[0]).cross(q[2]-q[0])
        if n.x*s<0:q=q[::-1]
        led(q,[(0,1,2)],[(.8,0)]*3,[(.5 if (p-c).length>.001 else .1,.33,.7,.9) for p in q],WH)
        bar(E[i],E[(i+1)%5],V((s,0,0)),.032,.018,bolts=False)
    k=P2(440,215,.36);k=V((k.x*s,k.y,k.z))
    for q in([E[4],E[5],k],[E[3],E[4],k]):
        n=(q[1]-q[0]).cross(q[2]-q[0]).normalized();dic(q if n.x*s>0 else q[::-1],n)
    for p,q in((E[5],k),(E[4],k),(E[0],E[5]),(E[4],E[5]),(E[3],k)):bar(p,q,V((s,.3,.2)),.032,.018,bolts=False)
# the mane: folded strands of white polycarbonate, a line of lamps along each fold. path of the fold, height above and below it, how far the edges tuck in
def sm(P,n):
    P=[np.array(p,float) for p in P];o=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for t in np.linspace(0,1,16)[:-1]:o.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    o.append(P[-1]);o=np.array(o);d_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))];q=np.linspace(0,d_[-1],n);return [V([float(np.interp(x,d_,o[:,k])) for k in range(3)]) for x in q]
def strand(path,n,up,dn,tk,idx,out,skew=.0,tipcut=.55,taper=.85):
    if FAR:n=max(4,n*2//3)
    S=sm(path,n);tot=len(S);A_=[];B_=[];ON=[]
    for i,p in enumerate(S):
        t=(S[min(i+1,tot-1)]-S[max(i-1,0)]).normalized();o_=out(p,t);o_=(o_-t*o_.dot(t)).normalized();w=o_.cross(t)
        if w.z<0:w=-w
        f=i/(tot-1);k=1 if f<.82 else 1-(f-.82)/.18*(1-tipcut);k*=(taper+(1-taper)*min(1,f/.15))
        A_.append(p+w*up*k-o_*tk*k-t*skew*up);B_.append(p-w*dn*k-o_*tk*.7*k-t*skew*dn*.6);ON.append(o_)
    g=.022
    for i in range(tot-1):
        f=(i+.5)/(tot-1);
        for Y,s in((A_,1),(B_,-1)):
            a,c=S[i],S[i+1];da=(Y[i]-a).normalized()*g;dc=(Y[i+1]-c).normalized()*g;q=[a+da,c+dc,Y[i+1],Y[i]];nn=(q[1]-q[0]).cross(q[2]-q[0]);uvq=[((idx+.0)/9,i/(tot-1)),((idx)/9,(i+1)/(tot-1)),(idx/9,(i+1)/(tot-1)),(idx/9,i/(tot-1))];e_=[(0,.33,i/(tot-1),1),(0,.33,(i+1)/(tot-1),1),(1,.33,(i+1)/(tot-1),1),(1,.33,i/(tot-1),1)]
            if nn.dot(ON[i])<0:q,uvq,e_=q[::-1],uvq[::-1],e_[::-1]
            # split in two folds, as the real sheets are creased
            led(q,[(0,1,2),(0,2,3)],uvq,e_,tuple(x*rr(.95,1.03) for x in WH))
            if not FAR or i%2==0:bar(Y[i],Y[min(i+(2 if FAR else 1),tot-1)],ON[i],.030,.020,bolts=False)
        # the lamps sit in the gap along the fold
        a,c=S[i],S[i+1];w=(A_[i]-B_[i]).normalized()*(.011 if not FAR else .02);n_=ON[i];q=[a-w-n_*.01,c-w-n_*.01,c+w-n_*.01,a+w-n_*.01];nn=(q[1]-q[0]).cross(q[2]-q[0]);e_=[(i/(tot-1),.41,min(1,(c-a).length*tot/8),1),((i+1)/(tot-1),.41,min(1,(c-a).length*tot/8),1)];e_=[e_[0],e_[1],e_[1],e_[0]];uvq=[(idx/9,i/(tot-1)),(idx/9,(i+1)/(tot-1)),(idx/9,(i+1)/(tot-1)),(idx/9,i/(tot-1))]
        if nn.dot(n_)<0:q,e_,uvq=q[::-1],e_[::-1],uvq[::-1]
        led(q,[(0,1,2,3)],uvq,e_,(.7,.7,.7))
        if not FAR or i%2==0:
            for Y in(A_,B_):bar(S[i]-ON[i]*.03,Y[i]-ON[i]*.012,ON[i],.026,.022,bolts=False)
    for Y in(A_,B_):bar(S[-1],Y[-1],(S[-1]-S[-2]).normalized(),.05,.045,bolts=not FAR);bar(S[0],Y[0],ON[0],.03,.03,bolts=False)
back=lambda p,t:V((p.x*1.0,p.y-.15,0)) if p.y>.2 else V((p.x-.0,p.y*.25,0))
# four long ones wrap from the left, round the back and along the right side to their tips
strand([(.50,1.36,.52),(.12,1.80,.62),(-.62,1.98,.98),(-1.45,1.55,1.12),(-2.12,.70,.98),(-2.36,-.30,.74),(-2.16,-1.25,.55),(-1.74,-2.02,.50)],17,.38,.42,.17,8,back,tipcut=.95)
strand([(.52,1.42,1.38),(.12,1.86,1.46),(-.60,2.02,1.74),(-1.42,1.58,1.80),(-2.04,.80,1.62),(-2.26,-.12,1.36),(-2.12,-.95,1.17),(-1.86,-1.52,1.10)],16,.38,.42,.17,7,back,tipcut=.5)
strand([(.50,1.40,2.22),(.10,1.84,2.28),(-.58,1.98,2.50),(-1.34,1.56,2.52),(-1.92,.80,2.30),(-2.08,.05,2.02),(-1.98,-.55,1.86)],14,.37,.41,.17,6,back,tipcut=.35)
strand([(.44,1.32,2.82),(.08,1.76,2.90),(-.55,1.92,3.04),(-1.18,1.50,3.04),(-1.62,.90,2.88),(-1.70,.42,2.72)],10,.34,.38,.17,5,back,tipcut=.3)
strand([(.36,1.12,3.42),(.06,1.62,3.55),(-.45,1.86,3.66),(-.95,1.62,3.68)],7,.34,.38,.15,4,back,tipcut=.6)
# tufts on the crest sweep back and to the right
up_=lambda p,t:V((.75 if p.x>-.12 else -.85,.30,.55))
for i,(p,q) in enumerate((((.02,.70,4.38),(-.40,1.95,4.12)),((.02,.14,4.93),(-.36,1.93,4.62)),((.02,-.34,5.08),(-.28,1.70,5.20)),((.02,-.50,5.16),(-.08,.50,5.62)))):
    p,q=V(p),V(q);md=(p+q)/2+V((0,0,.12))
    for s in(1,-1):strand([p,md+V((s*.10,0,0)),q],6 if i==3 else 8,.17+.05*(i<3),.26,.06,3-i,lambda p,t,s=s:V((s,.05,.35)),tipcut=.9,taper=.35)
# posts under the strands, a ladder inside, the globe in the head
for x,y,z in((-1.55,1.42,.92),(-2.05,-.35,.52)):
    q=[V((x,y-.22,z)),V((x+.10,y+.24,z)),V((x+.22,y,z)),V((x+.02,y-.05,0)),V((x+.10,y+.09,0)),V((x+.14,y,0))];b.tint=RU;c=sum(q,V((0,0,0)))/6;fs=[(0,1,4,3),(1,2,5,4),(2,0,3,5)]
    for f in fs:
        n=(q[f[1]]-q[f[0]]).cross(q[f[2]]-q[f[0]]);g=f if n.dot((q[f[0]]+q[f[1]]+q[f[2]]+q[f[3]])/4-c)>0 else f[::-1];b.add('rust',[q[k] for k in g],[(0,1,2,3)],[(0,0),(.4,0),(.4,1),(0,1)],False)
    bar((x+.08,y,.03),(-.70,y*.55,.03),V((0,0,1)),.12,.02,bolts=False)
if not FAR:
    for s in(-.22,.22):b.rod('rust',(s-.25,.62,0),(s-.25,.92,3.0),.02,6,RU)
    for i in range(11):z=.25+i*.25;y=.62+.3*z/3;b.rod('rust',(-.47,y,z),(-.03,y,z),.013,5,RU)
    b.bx('rust',(-.45,1.0,2.92),(1.0,.75,.03),None,RU)
b.tint=(1,1,1)
c=V((0,-.02,4.02));na=14 if not FAR else 6;P=[];F=[]
for i in range(na//2+1):
    for j in range(na):t=pi*i/(na//2);a=2*pi*j/na;P.append(c+V((math.sin(t)*math.cos(a),math.sin(t)*math.sin(a),math.cos(t)))*.21)
led(P,[(i*na+j,(i+1)*na+j,(i+1)*na+(j+1)%na,i*na+(j+1)%na) for i in range(na//2) for j in range(na)],[(0,0)]*len(P),[(.5,.75,.5,1)]*len(P),(.9,.9,.88))
# the slide: a deep plastic chute, thick rolled edges
S=sm([(-.62,1.02,3.02),(-1.02,.72,2.90),(-1.42,.25,2.42),(-1.60,-.35,1.72),(-1.48,-.98,1.04),(-1.28,-1.50,.55),(-1.20,-1.86,.40),(-1.17,-2.12,.40)],22 if not FAR else 8);TAN=(.62,.42,.23)
sec=[(-.36,.40),(-.37,.34),(-.33,.30),(-.31,.16),(-.22,.04),(-.08,0),(.08,0),(.22,.04),(.31,.16),(.33,.30),(.37,.34),(.36,.40)] if not FAR else [(-.35,.38),(-.28,.08),(0,0),(.28,.08),(.35,.38)]
P=[];uv=[];n=len(sec);L_=0
for i,p in enumerate(S):
    t=(S[min(i+1,len(S)-1)]-S[max(i-1,0)]).normalized();r=t.cross(V((0,0,1))).normalized();u=r.cross(t);f=i/(len(S)-1);h=1+.35*max(0,1-f*5)
    if i:L_+=(p-S[i-1]).length
    for x,y in sec:P.append(p+r*x+u*(y*h-.02));uv.append((x,L_))
F=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(len(S)-1) for j in range(n-1)]
nn=(P[F[0][1]]-P[F[0][0]]);b.tint=TAN;mid=len(sec)//2;q=[P[k] for k in F[mid]];n_=(q[1]-q[0]).cross(q[2]-q[0]);inn=F if n_.z>0 else [f[::-1] for f in F]
b.add('pnt',P,inn,uv,True);b.tint=tuple(c*.8 for c in TAN);O=[p-V((0,0,.012)) for p in P];b.add('pnt',O,[f[::-1] for f in inn],uv,True)
if not FAR:
    b.tint=TAN
    for j in(0,n-1):b.tube('pnt',[P[i*n+j]-V((0,0,.01)) for i in range(len(S))],.030,7)
    b.tube('pnt',[P[(len(S)-1)*n+j] for j in range(n)],.026,7)
done(b,'dream-slide');np.save(f'out/dream-slide{FAR}_ex.npy',np.array(EX,np.float32));np.save(f'out/dream-slide{FAR}_dx.npy',np.array(DX,np.float32))
