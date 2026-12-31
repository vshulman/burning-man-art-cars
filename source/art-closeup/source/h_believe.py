from herolib import *
from a_believe_out import LET,dep,HT
b=H();from mathutils import noise as NZ
def cloud(p,t):
    n=NZ.noise(V((p.x*.75,p.y*.9,p.z*.6)))*1.5+NZ.noise(V((p.x*2.3+7,p.y*2.1,p.z*1.3)))*.6;o=max(0,min(1,n*1.1));g=max(0,min(1,-n*1.2));w=max(0,1-p.z/.5)*.5
    c=[t[i]*(1-o-g)+t[i]*(1.12,1.0,.88)[i]*o+t[i]*(.90,.96,1.04)[i]*g for i in range(3)];return tuple(c[i]*(1-w*.4)+(.95,1.1,1.25)[i]*w*.4 for i in range(3))
b.pv=(1,1,1,1) if LOD==0 else (1,0,0,1);T=6.9;MEAN=(.33,.202,.101);RW=.05
BIRD=[(.375,-.015),(.27,.052),(.165,.06),(.105,.165),(.02,.30),(-.08,.395),(-.205,.445),(-.115,.31),(-.075,.17),(-.095,.06),(-.215,.06),(-.375,.135),(-.345,.005),(-.375,-.125),(-.215,-.05),(-.085,-.06),(-.07,-.17),(-.115,-.31),(-.205,-.445),(-.08,-.395),(.02,-.30),(.115,-.165),(.185,-.065)]
if os.environ.get('LITE'):BIRD=[(.375,-.015),(.165,.06),(.02,.30),(-.085,.40),(-.205,.445),(-.108,.29),(-.10,.06),(-.215,.06),(-.375,.135),(-.375,-.125),(-.215,-.05),(-.09,-.06),(-.108,-.29),(-.205,-.445),(-.085,-.40),(.02,-.30),(.185,-.065)]  # phones: fewer corners, same outline
PLUG=.62;R2=random.Random(5);side_open=lambda s:False
def pip(P,L):  # which places lie inside these loops
    r=np.zeros(len(P),bool);x,y=P[:,0],P[:,1]
    for l in L:
        l=np.array(l)
        for (x0,y0),(x1,y1) in zip(l,np.roll(l,-1,0)):
            if y0==y1:continue
            r^=((y0>y)!=(y1>y))&(x<(x1-x0)*(y-y0)/(y1-y0)+x0)
    return r
area=lambda l:sum(l[i-1][0]*l[i][1]-l[i][0]*l[i-1][1] for i in range(len(l)))/2
def inset(l,w):  # w towards the left of the direction of travel
    o=[];k=len(l)
    for i in range(k):
        p,a,c=V(l[i]),V(l[i-1]),V(l[(i+1)%k]);d=(p-a).normalized();e=(c-p).normalized();n,m=V((-d.y,d.x)),V((-e.y,e.x));h=n+m;q=h.dot(h);o.append(tuple(p+h*min(2/q,4)*w) if q>1e-6 else tuple(p+n*w))
    return o
def clean(l,e=.012):
    o=[]
    for p in l:
        if not o or math.hypot(p[0]-o[-1][0],p[1]-o[-1][1])>e:o.append(tuple(map(float,p)))
    if math.hypot(o[0][0]-o[-1][0],o[0][1]-o[-1][1])<e:o.pop()
    return o
def sheet(loops,place,norm,tints,seams=(),bends=(),side=False,org=(0,0),out=.006):
    """one steel sheet full of birds, drawn flat. place(p,h): where it is in the world, h out of the sheet. A plain strip runs round its edges"""
    loops=[l if (area(l)>0)==(i==0) else l[::-1] for i,l in enumerate(loops)];ins=[inset(l,RW) for l in loops];P=[];E=[]
    def ring(l,closed=True):
        o=len(P);P.extend(V(p) for p in l);k=len(l);E.extend((o+i,o+(i+1)%k) for i in range(k if closed else k-1))
    for l in loops+ins:ring(l)
    A0=np.array([p for l in loops for p in l]);lo=A0.min(0);hi=A0.max(0);g=.003
    for s in seams:
        if lo[1]+.1<s<hi[1]-.1:
            for q in(s-g,s+g)[:2 if LOD==0 else 1]:ring([(lo[0]-.01,q),(hi[0]+.01,q)],False)
    for s in bends:ring([(lo[0]-.01,s),(hi[0]+.01,s)],False)
    n0=len(P)
    if LOD==0:
        ii,jj=np.meshgrid(np.arange(math.floor(lo[0]*T+org[0])-1,math.ceil(hi[0]*T+org[0])+1),np.arange(math.floor(lo[1]*T+org[1])-1,math.ceil(hi[1]*T+org[1])+1));C=np.stack([ii.ravel(),jj.ravel()],1).astype(float)
        B=np.array(BIRD)+.5;W=(C[:,None,:]+B[None]-np.array(org))/T;keep=pip(W.reshape(-1,2),ins).reshape(len(C),-1).mean(1)>.45
        for w in W[keep]:ring(w.tolist())
        kept={(int(i),int(j)) for i,j in C[keep]}
    # the seams, bends and birds may cross each other: the triangulation sorts that out
    v,e,f,*_=delaunay_2d_cdt(P,E,[],0,1e-5,False);v=np.array([tuple(p) for p in v]);f=np.array([t for t in f if len(t)==3]);c=v[f].mean(1);d1=v[f[:,1]]-v[f[:,0]];d2=v[f[:,2]]-v[f[:,0]];ar=np.abs(d1[:,0]*d2[:,1]-d1[:,1]*d2[:,0])/2;ok=pip(c,loops)&(ar>1e-8);inn=pip(c,ins)
    if LOD==0:
        uc=(c*T+np.array(org))%1-.5;cl=np.floor(c*T+np.array(org)).astype(int);ok&=~(inn&pip(uc,[BIRD])&np.array([(int(i),int(j)) in kept for i,j in cl]))
    if LOD==0 and not side_open(side):
        tri=[(0,1,2),(0,2,3)];bv=[(.03,.03),(.97,.03),(.97,.97),(.03,.97)];W_=[];F_=[]
        for i,j in sorted(kept):
            if R2.random()<PLUG:
                o=len(W_);q=[((i+x-org[0])/T,(j+y-org[1])/T) for x,y in bv];W_+=[place(p,-.004) for p in q];nn=norm(q[0])
                for t in tri:
                    a_,b_,c_=(W_[o+k] for k in t);F_.append(tuple(o+k for k in(t if (b_-a_).cross(c_-a_).dot(nn)>0 else t[::-1])))
        if F_:b.tint=(1,1,1);b.add('plug',W_,F_,[(p.x,p.z) for p in W_],False)
    sq=np.zeros(len(c),int)
    for s in seams:sq+=(c[:,1]>s)
    gr=np.zeros(len(c),bool)
    if LOD==0:
        for s in seams:gr|=np.abs(c[:,1]-s)<g
    for k in range(len(seams)+1):
        for kind in(0,1,2):  # plate, strip, seam
            sel=ok&(sq==k)&((~gr&inn) if kind==0 else (~gr&~inn) if kind==1 else gr)
            if not sel.any():continue
            F=f[sel];u,iv=np.unique(F,return_inverse=True);iv=iv.reshape(-1,3);h=out if kind==1 and LOD<2 else 0;t=tints[k%len(tints)]
            t=tuple(x*(1.06 if kind==1 else .22 if kind==2 else 1) for x in t);t=(t[0]*(.93 if kind==1 else 1),t[1],t[2]*(1.12 if kind==1 else 1))
            q=v[u];N=[norm(p) for p in q];W=[place(p,h) for p in q];m='cortside' if side else 'corten'
            if LOD and kind==0:m='birds';b.tint=tuple(x*y for x,y in zip(t,MEAN));U=[(p[0]*T+org[0],p[1]*T+org[1]) for p in q]
            else:b.tint=t;U=[(p[0]+org[0]*.37,p[1]+org[1]*.61) for p in q]
            if LOD:b.pv=(1,1 if side else 0,0,1)
            G=[]
            for tr in iv:
                w=[W[i] for i in tr];nn=(w[1]-w[0]).cross(w[2]-w[0]);G.append(tuple(int(i) for i in tr) if nn.dot(N[tr[0]])>0 else tuple(int(i) for i in tr[::-1]))
            mm=MEAN if LOD and kind==0 else (1,1,1);b.tf=(lambda p,t=t:tuple(x*y for x,y in zip(cloud(p,t),mm))) if kind<2 else None;b.raw=bool(os.environ.get('LITE'));b.add(m,W,G,U,True,N);b.raw=False;b.tf=None
    if LOD==0:  # the small step at the inner edge of the strip, and the thickness of the plate outside
        b.tint=tuple(x*.55 for x in tints[0])
        for l,h0,h1 in [(l,0,out) for l in ins]+[(l,-.004,out) for l in loops]:
            for i in range(len(l)):
                a,c_=l[i-1],l[i];b.add('cortrim',[place(a,h0),place(c_,h0),place(c_,h1),place(a,h1)],[(0,1,2,3)],[(0,0),(.1,0),(.1,.01),(0,.01)],False)
R=random.Random(12)
def hue(red=0):
    v=R.uniform(.90,1.10);g=R.uniform(-.05,.07);t=(1.0*v,(.98+g)*v,(.95+g*2)*v);r=(.92,.56,.47);return tuple(x*(1-red)+y*red for x,y in zip(t,r))
RED=[0,.0,0,.75,0,.25,0]  # the second I is much redder than the rest
for li,(x0,loops) in enumerate(LET):
    L=[clean(l) for l in loops];rd=RED[li];SE=[1.22,2.44]
    dd=lambda z:(dep(z+.01)-dep(z-.01))/.02
    bz=[HT*i/(12,8,4)[LOD] for i in range(1,(12,8,4)[LOD])]
    bz=[z for z in bz if abs(z-SE[0])>.03 and abs(z-SE[1])>.03]
    for sg_ in(-1,1):  # front and back. Seen from outside the birds always fly to the right
        fx=-sg_  # front (towards -y): right is +x
        LL=[[(p[0]*fx,p[1]) for p in l] for l in L]
        sheet(LL,lambda p,h,s=sg_,f=fx:V((p[0]*f+x0,s*(dep(p[1])+h),p[1])),lambda p,s=sg_:V((0,s,-dd(p[1]))).normalized(),[hue(rd*(1 if k<2 else .8)) for k in range(3)],SE,bz,org=(R.randrange(9)+.5,R.random()))
    for l in L:
        l=l if (area(l)>0)==(l is L[0]) else l[::-1];k=len(l);ang=[]
        for i in range(k):
            d=(V(l[i])-V(l[i-1])).normalized();e=(V(l[(i+1)%k])-V(l[i])).normalized();ang.append(math.degrees(math.acos(max(-1,min(1,d.dot(e))))))
        st=[i for i in range(k) if ang[i]>24]
        for a,c in zip(st,st[1:]+[st[0]+k]):
            Q=[V(l[i%k]) for i in range(a,c+1)];top=all(p.y<.02 for p in Q)
            if top:  # stands on the ground: a plain floor, seen from inside through the birds
                if LOD==0:
                    b.tint=(.22,.22,.22);n=max(1,int(abs(Q[-1].x-Q[0].x)/.3));g=[V((Q[0].x+(Q[-1].x-Q[0].x)*i/n+x0,0,.09)) for i in range(n+1)];d=dep(0)-.01
                    for p,q in zip(g,g[1:]):
                        q4=[V((p.x,-d,.09)),V((p.x,d,.09)),V((q.x,d,.09)),V((q.x,-d,.09))];b.add('corten',q4 if q.x>p.x else q4[::-1],[(0,1,2,3)],[(p.x,0),(p.x,1),(q.x,1),(q.x,0)],False)
                continue
            dv=Q[-1]-Q[0];up=dv.y>0 if abs(dv.y)>.12 else dv.x>0
            nr=[(V((e.y,0,-e.x))) for e in [(Q[i+1]-Q[i]).normalized() for i in range(len(Q)-1)]]  # material lies on the left, so out is to the right
            if not up:Q=Q[::-1];nr=nr[::-1]
            s=[0]
            for p,q in zip(Q,Q[1:]):s.append(s[-1]+(q-p).length)
            vn=[nr[0]]+[((nr[i-1]+nr[i]).normalized()) for i in range(1,len(nr))]+[nr[-1]];s=np.array(s)
            def at(t):
                i=int(np.clip(np.searchsorted(s,t,side='right')-1,0,len(Q)-2));f=(t-s[i])/(s[i+1]-s[i]);return Q[i].lerp(Q[i+1],f),(vn[i].lerp(vn[i+1],f)).normalized()
            t3=V((Q[1].x-Q[0].x,0,Q[1].y-Q[0].y)).normalized();ry=t3.cross(nr[0]).y;ry=1 if ry>0 else -1
            zs=sorted(set([float(x) for x in s[1:-1]]+[i*s[-1]/max(1,round(s[-1]/(.35,.5,1.2)[LOD])) for i in range(1,max(1,round(s[-1]/(.35,.5,1.2)[LOD])))]));zz=[]
            for z in zs:
                if not zz or z-zz[-1]>.02:zz.append(z)
            edge=[0]+zz+[float(s[-1])]
            lp=[(dep(at(t)[0].y),t) for t in edge]+[(-dep(at(t)[0].y),t) for t in edge[::-1]]
            def place(p,h):
                q,n=at(p[1]);return V((q.x+x0,p[0]*ry,q.y))+n*h
            se=[1.22,2.44] if s[-1]>2.7 else [s[-1]/2] if s[-1]>1.6 else []
            zz=[z for z in zz if all(abs(z-q)>.02 for q in se)]
            sheet([lp],place,lambda p:at(p[1])[1],[hue(rd if s[-1]<2 or R.random()<.8 else .4) for _ in range(3)],se,zz,True,org=(.5,R.random()))
hdone(b,'believe')
