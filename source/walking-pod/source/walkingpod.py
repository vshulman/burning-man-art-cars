# Walking Pod (Scott Parenteau, 2012), as filmed on the playa: rusted steel, dull gold windows. +x forward, +y left, metres.
# Dome: a rhombicuboctahedron with every square raised to a point. Below it a bowl one panel wide that runs front to back.
# Twelve Jansen legs in four groups of three. Every moving part is its own object, leg<i>_<part>, posed at phase 0; walkingpod.js moves them.
from vic import *
from jan import leg,SC
random.seed(12); np.random.seed(12)
def add(n,**k): M[n]=mat(n,**k)
add('wpdskin',tex='steel_c.jpg',rough=.55,metal=.55,nor='steel_n.jpg'); add('wpdleg',tex='rust_c.jpg',rough=.7,metal=.25,nor='rust_n.jpg'); add('wpdwin',col=(.40,.335,.205),rough=.40,metal=.35)
add('wpdtrim',col=(.50,.46,.38),rough=.6,metal=.3); add('wpdblack',col=(.05,.045,.04),rough=.55,metal=.4); add('wpdlens',col=(.62,.64,.50),rough=.12,metal=0,emit=(1,1,1))
S=.90; h=S/2; q2=h*(1+2**.5); RS=h*2.798; ZB=1.72; ZC=ZB+h+.035; HIP=.36; ZA=91.83*SC
LY=[.585,.975,1.365]; PW=.18
b=B2(); P0=V((0,0,ZC))
def tri(m,a,c,d,col,out,uvs=None):
    f=(0,1,2) if (c-a).cross(d-a).dot(out)>0 else(2,1,0); b.tint=col; b.add(m,[P0+a,P0+c,P0+d],[f],uvs or [((v.x+v.y)*.6,v.z*.6) for v in(a,c,d)],False); b.tint=(1,1,1)
def strip(a,c,w,m,col,out=.006,t=.010): # flat bar along an edge
    n=((a+c)/2).normalized(); d=(c-a).normalized(); s=n.cross(d).normalized(); n=d.cross(s); b.tint=col; b.box(m,P0+(a+c)/2+n*out,((c-a).length,w,t),Matrix((d,s,n)).transposed(),.002); b.tint=(1,1,1)
def Rz(v,k): a=k*pi/4; return V((v[0]*math.cos(a)-v[1]*math.sin(a),v[0]*math.sin(a)+v[1]*math.cos(a),v[2]))
def dk(): k=rr(.80,1.12); return (.68*k,.59*k,.47*k)   # brushed steel gone bronze-brown
RUST=(1.55,1.15,.72); CREAM=(1.0,.96,.86); GOLD=(1,1,1)
seams=[]
def panel(k,win): # an upright square panel: top, bottom, right, left triangles round a raised centre
    c=[Rz((q2,s*h,z*h),k) for s,z in((-1,-1),(1,-1),(1,1),(-1,1))]; E=Rz((RS,0,0),k); n=Rz((1,0,0),k)
    for i,nm in enumerate('blTr'):  # bottom, left (+y), top, right
        a,d=c[i],c[(i+1)%4]; g=nm in win
        uv=[(rr(0,9)+0,0)]*0 or None
        if g:
            u0=rr(0,20); s=(d-a).normalized() if nm in 'bT' else Rz((0,1,0),k); uv=[((v-a).dot(Rz((0,1,0),k))+u0,v.z) for v in(a,d,E)]
        tri('wpdwin' if g else 'wpdskin',a,d,E,GOLD if g else dk(),n,uv)
    for i in range(4):
        pale=(('blTr'[i] in win) or ('blTr'[i-1] in win)); strip(c[i],E,.030 if pale else .016,'wpdtrim' if pale else 'wpdskin',CREAM if pale else (.42,.36,.28))
    seams.extend([(c[1],c[2]),(c[2],c[3]),(c[0],c[1])]+[(c[3],c[0])])
panel(0,'blTr'); panel(1,'br'); panel(7,'bl')
for k in(2,3,4,5,6): panel(k,'b')
top=[]
for k in(0,2,4,6): # sloping squares above and the triangles between them
    c=[Rz(v,k) for v in((q2,-h,h),(q2,h,h),(h,h,q2),(h,-h,q2))]; n=Rz((.7,0,.7),k); E=n.normalized()*RS
    for i in range(4): tri('wpdskin',c[i],c[(i+1)%4],E,dk(),n); strip(c[i],E,.014,'wpdskin',(.40,.34,.27))
    d=Rz((h,q2,h),k); tri('wpdskin',c[1],d,c[2],dk(),Rz((.6,.6,.6),k)); seams.extend([(c[1],c[2]),(c[2],d),(c[2],c[3])]); top.append(c[2])
E=V((0,0,q2+.05))
for i in range(4): tri('wpdskin',top[i],top[(i+1)%4],E,dk(),V((0,0,1)))
done=set()
for a,c in seams:
    key=tuple(sorted((tuple(round(x,3) for x in a),tuple(round(x,3) for x in c))))
    if key in done: continue
    done.add(key); strip(a,c,.026,'rust',RUST,.004)
# belt: a pale channel all round
for k in range(8):
    a,c=Rz((q2+.03,-h-.013,-h-.035),k),Rz((q2+.03,h+.013,-h-.035),k); n=Rz((1,0,0),k); d=(c-a).normalized(); b.tint=(1,.97,.88); b.box('wpdtrim',P0+(a+c)/2-n*.02,(.05,(c-a).length,.075),Matrix((n,d,Z_)).transposed(),.004); b.tint=(1,1,1)
f=[P0+Rz((q2,-h,-h-.05),k) for k in range(8)]; b.tint=(.3,.26,.2); b.add('wpdskin',f,[tuple(range(8))[::-1]],None,False)
# lamp in its rust-red triangle at the foot of the front panel
A,B_,C_=V((q2,-h,-h)),V((q2,h,-h)),V((RS,0,0)); nf=(B_-A).cross(C_-A).normalized(); mid=(A+B_)/2; up=(C_-mid).normalized()
t=[mid+V((0,-.195,0))+nf*.012,mid+V((0,.195,0))+nf*.012,mid+up*.285+nf*.012]; b.tint=(2.6,1.5,.75); b.add('rust',[P0+v for v in t],[(0,1,2)],None,False)
R=Matrix((nf,V((0,1,0)),nf.cross(V((0,1,0))))).transposed(); lp=P0+mid+up*.115
b.tint=(1,.98,.92); b.box('wpdtrim',lp+nf*.035,(.09,.185,.185),R,.006); b.tint=(.8,.78,.7); b.lathe('wpdtrim',lp+nf*.08,nf,[(0,.082),(.03,.082),(.032,.066),(.012,.062)],28); b.tint=(1,1,1); b.lathe('wpdlens',lp+nf*.09,nf,[(0,.063),(.012,.055),(.022,.036),(.026,0)],24)
empty('head_L',lp+nf*.14)
# ---------- bowl, one panel wide: front slope, bottom, back slope, each raised to a point; flat cheeks
def low(m):
    n=m
for s in(1,-1):
    c=[V((s*q2,-h,-h-.06)),V((s*q2,h,-h-.06)),V((s*h,h,-q2-.03)),V((s*h,-h,-q2-.03))]; n=V((s*.7,0,-.7)); E=n*RS*.985-Z_*.04
    for i in range(4): tri('wpdskin',c[i],c[(i+1)%4],E,(.62,.56,.40) if s>0 and i==3 else dk(),n); strip(c[i],E,.020,'wpdtrim',(.55,.50,.40)) if s>0 else strip(c[i],E,.014,'wpdskin',(.4,.34,.27))
c=[V((h,-h,-q2-.03)),V((h,h,-q2-.03)),V((-h,h,-q2-.03)),V((-h,-h,-q2-.03))]
for i in range(4): tri('wpdskin',c[i],c[(i+1)%4],V((0,0,-RS-.02)),dk(),V((0,0,-1)))
for s in(1,-1):
    v=[P0+V((x,s*h,z)) for x,z in((q2,-h-.06),(h,-q2-.03),(-h,-q2-.03),(-q2,-h-.06))]; b.tint=dk(); b.add('wpdskin',v,[(0,1,2,3) if s>0 else(3,2,1,0)],[(p.x*.6,p.z*.6) for p in v],False); b.tint=(1,1,1)
# round porthole in the upper triangle of the front slope
E=V((.7,0,-.7))*RS*.985-Z_*.04; A,B_=V((q2,h,-h-.06)),V((q2,-h,-h-.06)); nf=(E-A).cross(B_-A).normalized(); nf=nf if nf.x>0 else -nf; mid=(A+B_)/2; dn=(E-mid).normalized(); lp=P0+mid+dn*.225
b.tint=(.50,.47,.40); b.lathe('wpdtrim',lp,nf,[(0,.128),(.045,.122),(.05,.108),(.03,.092),(.012,.090)],32); b.tint=(1.25,1.15,1.0); b.lathe('wpdwin',lp,nf,[(.014,.092),(.016,0)],32); b.tint=(1,1,1)
for i in range(8): a=i*pi/4+.2; u=V((0,1,0)); w=nf.cross(u); b.tint=(.6,.56,.48); b.rivet('wpdtrim',lp+(u*math.cos(a)+w*math.sin(a))*.115+nf*.047,nf,.007)
# ---------- frame: posts down from the belt, bent side rails, cross shafts, the two drive wheels per side and the two motors
def bar(p,q,w=.035,d=.035,m='wpdblack',col=(1.6,1.3,1.1),up=None):
    p,q=V(p),V(q); d_=(q-p).normalized(); u=V(up) if up else (V((0,1,0)) if abs(d_.y)<.9 else Z_); s=u.cross(d_).normalized(); u=d_.cross(s); b.tint=col; b.box(m,(p+q)/2,((q-p).length,w,d),Matrix((d_,s,u)).transposed(),.003); b.tint=(1,1,1)
BX,BZ=HIP+38*SC,ZA-7.8*SC
for s in(1,-1):
    for y in(.476,.78,1.17,1.485):
        y*=s
        for x in(1,-1):
            bar((x*BX,y,BZ),(x*HIP,y,ZA)); bar((x*HIP,y,ZA),(0,y,ZA+.10)); bar((x*BX,y,BZ),(x*HIP*1.1,y,BZ-.09)); bar((x*HIP*1.1,y,BZ-.09),(0,y,BZ-.15))
        bar((0,y,ZA+.10),(0,y,BZ-.15),.03,.03)
    for x in(1,-1): bar((x*.40,s*.78,ZA-.02),(x*.40,s*.78,ZB-.05),.05,.05); bar((x*.40,s*.50,ZA+.02),(x*.40,s*.50,ZB-.05),.04,.04); bar((x*.40,s*.52,ZB-.12),(x*.40,s*.80,ZA+.28),.025,.025)
for x in(1,-1):
    b.tint=(1.6,1.3,1.1)
    for s in(1,-1): b.tube('wpdblack',[(x*HIP,s*.45,ZA),(x*HIP,s*1.52,ZA)],.018,10)
    b.tube('wpdblack',[(x*BX,-1.52,BZ),(x*BX,1.52,BZ)],.019,10); b.tint=(1,1,1)
bar((0,-1.485,BZ-.15),(0,-.476,BZ-.15)); bar((0,1.485,BZ-.15),(0,.476,BZ-.15)); bar((0,-1.485,ZA+.1),(0,-.47,ZA+.1)); bar((0,1.485,ZA+.1),(0,.47,ZA+.1))
for s in(1,-1): # a dishwasher motor each side, chained to both cranks
    b.tint=(.62,.60,.56); a=V((.75,0,-.55)).normalized(); o=V((-.10,s*.68,ZA+.09)); b.lathe('paint',o,a,[(0,0),(0,.045),(.06,.05),(.06,.062),(.20,.062),(.20,.05),(.24,.045),(.24,0)],18); b.box('paint',o+a*.27,(.09,.10,.10),None,.012); b.tint=(.7,.7,.68); b.box('steel',(.02,s*.68,ZA+.01),(.12,.10,.10),None,.01); b.tint=(1,1,1)
    b.tint=(.30,.24,.17)
    for x in(1,-1):
        for z in(1,-1): b.tube('steel',[(x*HIP,s*.735,ZA+z*.232),(x*.02,s*.735,ZA+.03+z*.03)],.007,5)
    b.tint=(1,1,1)
empty('steer',(1.0,0,2.1)); b.make('body')
# ---------- moving parts
def arc(p,q,sag,n=7): # from p to q bending to the right by sag
    d=q-p; s=V((d.z,0,-d.x)).normalized(); return [p+d*(i/n)+s*sag*4*(i/n)*(1-i/n) for i in range(n)]
def prism(w,m,pts,y,wd,col,origin):
    pts=[V(p) for p in pts]; n=len(pts); area=sum(pts[i].x*pts[(i+1)%n].z-pts[(i+1)%n].x*pts[i].z for i in range(n)); pts=pts if area>0 else pts[::-1]
    A=[p+V((0,y-wd/2,0)) for p in pts]; B=[p+V((0,y+wd/2,0)) for p in pts]; u=rr(0,5); uv=[(p.x*1.1+u,p.z*1.1) for p in pts]; w.tint=col
    w.add(m,A,[tuple(range(n))],uv,False); w.add(m,B,[tuple(range(n))[::-1]],uv,False); l=0
    for i in range(n):
        j=(i+1)%n; e=(pts[j]-pts[i]).length; w.add(m,[A[i],B[i],B[j],A[j]],[(0,1,2,3)],[(u,l),(u+wd*1.1,l),(u+wd*1.1,l+e*1.1),(u,l+e*1.1)],False); l+=e*1.1
    for i in range(n): # the welded edges
        j=(i+1)%n
        if (pts[j]-pts[i]).length>.12:
            w.tint=tuple(c*1.5 for c in col)
            for Q in(A,B): w.tube(m,[Q[i],Q[j]],.005,4,cap=False)
    w.tint=(1,1,1)
def grow(P,k):
    c=sum(P,V((0,0,0)))/len(P); return [p+(p-c).normalized()*k for p in P]
SH=[]
for i in range(12):
    front=(i//3)%2==0; side=1 if i<6 else -1; g=i%3; ph=2*pi*g/3+(pi/3 if side<0 else 0)+(0 if front else pi/6); y=side*LY[g]; sx=1 if front else -1
    L=leg(ph); W={k:V((sx*(HIP-v[0]*SC),0,ZA+v[1]*SC)) for k,v in L.items()}
    k=rr(.85,1.15); r_=rr(-.12,.12); col=((.74+r_)*k,(1.10+r_*.4)*k,1.24*k)
    def part(nm): return B2(),nm
    def out(w,nm,o): e=empty(f'leg{i}_{nm}',o); 
    def mk(w,nm): w.make(f'leg{i}_{nm}')
    w=B2(); B,C,E,D,F,H=[W[c] for c in 'BCEDFH']; Bg,Cg,Eg=grow([B,C,E],.030); sg=1 if front else -1
    pts=arc(Bg,Cg,sg*.085)+[Cg]+arc(Eg,Bg,sg*.045); prism(w,'wpdleg',pts,y,PW,col,B)
    for p in(B,C,E): w.tint=(.8,.75,.7); w.tube('steel',[p+V((0,y-PW/2-.022,0)),p+V((0,y+PW/2+.022,0))],.016,8)
    mk(w,'U')
    w=B2(); Dg,Fg,Hg=grow([D,F,H],.024); pts=arc(Dg,Fg,sg*.03)+[Fg,Hg+V((sg*.02,0,0)),Hg-V((sg*.03,0,0))]+arc(Hg-V((sg*.03,0,0)),Dg,sg*.085)[1:]; prism(w,'wpdleg',pts,y,PW,tuple(c*rr(.85,1.05) for c in col),D)
    for p in(D,F): w.tint=(.8,.75,.7); w.tube('steel',[p+V((0,y-PW/2-.022,0)),p+V((0,y+PW/2+.022,0))],.016,8)
    mk(w,'L')
    def bars(nm,p,q,off,m='wpdleg'):
        w=B2(); d=(q-p).normalized(); R=Matrix((d,V((0,1,0)),d.cross(V((0,1,0))))).transposed(); w.tint=tuple(c*1.15 for c in col)
        for s in(1,-1): w.box(m,(p+q)/2+V((0,y+s*off,0)),((q-p).length+.03,.022,.034),R,.003)
        w.tint=(1,1,1); mk(w,nm)
    P=W['P']; bars('J',P,C,.030); bars('K',P,D,.056); bars('F',E,F,PW/2-.014); bars('D',B,D,PW/2-.040)
    w=B2(); O=V((sx*HIP,0,ZA)); d=(P-O).normalized(); R=Matrix((d,V((0,1,0)),d.cross(V((0,1,0))))).transposed(); w.tint=(1.6,1.4,1.2)
    for s in(1,-1): w.box('wpdblack',(P+O)/2+V((0,y+s*.080,0)),((P-O).length+.05,.016,.05),R,.003)
    w.tint=(.8,.75,.7); w.tube('steel',[P+V((0,y-.095,0)),P+V((0,y+.095,0))],.016,8)
    if g==0: # the big chain wheel sits beside the innermost leg
        w.tint=(1.0,.84,.70); w.lathe('steel',O+V((0,side*.735,0)),(0,side,0),[(-.006,0),(-.006,.225),(-.004,.24),(.004,.24),(.006,.225),(.006,0)],40); w.tint=(1.3,1.0,.6); w.torus('steel',O+V((0,side*.735,0)),(0,1,0),.236,.008,40,5)
        for j in range(5): a=j*2*pi/5; w.tint=(.25,.2,.17); w.lathe('steel',O+V((math.cos(a)*.13,side*.7425,math.sin(a)*.13)),(0,side,0),[(0,.03),(.001,0)],12)
    w.tint=(1,1,1); mk(w,'Q')
for n,x,yy in(('FL',.95,.975),('FR',.95,-.975),('RL',-.95,.975),('RR',-.95,-.975)): empty('wheel_'+n,(x,yy,.30))
finish_('walkingpod')
