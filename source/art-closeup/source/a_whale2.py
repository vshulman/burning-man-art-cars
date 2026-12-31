from artlib import *
import wh_shape as w
# The Space Whale from further away: same shape and glass as the close-up (wh_shape.py, wh_art.py), two glass colours per plate, thinner cages
from PIL import Image
b=A();random.seed(8);rn=random.Random(3);v3=lambda p:V((float(p[0]),float(p[1]),float(p[2])));G2=[]
COL=(np.asarray(Image.open('wh/col.png').convert('RGB'),np.float32)/255)**2.2;SD=np.asarray(Image.open('wh/sdf.png'))[...,0]<126
def two(U):  # the two main glass colours of a plate
    U=np.array(U);q=[]
    for i in range(9):
        for j in range(9-i):
            k=np.array([(i+.35)/9.2,(j+.35)/9.2]);x=U[0]*(1-k.sum())+U[1]*k[0]+U[2]*k[1];x=(x*2047).astype(int)
            if SD[x[1],x[0]]:q.append(COL[x[1],x[0]])
    if len(q)<3:return (.03,.03,.035),(.05,.05,.06)
    q=np.array(q);m=q.mean(0);d=q-m;ax=np.linalg.svd(d,full_matrices=False)[2][0];s=d@ax;hi=s>np.median(s);A_,B_=(q[hi].mean(0),q[~hi].mean(0)) if hi.any() and (~hi).any() else (m,m)
    f=lambda c:tuple(float(x) for x in np.clip(c.mean()+(c-c.mean())*1.12,0,1));return f(A_),f(B_)
def plate(P,U,*a):
    P=[v3(p) for p in P]
    if (P[1]-P[0]).cross(P[2]-P[0]).length<1e-3:return
    A_,B_=two(U);b.tint=A_;ou,ov=rr(0,1),rr(0,1);u=(P[1]-P[0]).normalized();v=(P[1]-P[0]).cross(P[2]-P[0]).normalized().cross(u);b.add('stain',P,[(0,1,2)],[((p-P[0]).dot(u)*.42+ou,(p-P[0]).dot(v)*.42+ov) for p in P],False);G2.extend([B_]*3)
    for i in range(3):EDG.add(tuple(sorted((tuple(round(x,3) for x in P[i]),tuple(round(x,3) for x in P[(i+1)%3])))))
EDG=set()
def core(*a):pass
def glowc(*a):pass
for P,U,sph in w.body():
    for sd in(1,-1):
        Q=[np.array([p[0],sd*p[1],p[2]]) for p in P];s=sum(x[0] for x in sph)/3;c=w.at(s)[0];n=np.cross(Q[1]-Q[0],Q[2]-Q[0]);o=(0,1,2) if n@(sum(Q)/3-c)>0 else (0,2,1);Q=[Q[i] for i in o];plate(Q,[U[i] for i in o]);core(Q,glowc(s,1-sph[0][1]/pi))
for sd,T in w.flukes():
    for P,U,_ in T:plate(P,U,.004,.006);core(P,(.12,.14,.42),.02)
for P,U,_ in w.flipper():plate(P,U,.004,.006);core(P,(.2,.22,.25),.02)
# back fin: two small dark plates standing up
s=8.55;p,u,r,_,t=w.at(s);p,u,t=v3(p),v3(u),v3(t);a=p+u*r*.96
for sd in(1,-1):
    f=[a-t*.42+V((0,sd*.10,0)),a+t*.34+V((0,sd*.05,0)),a+u*.62+t*.50];f=f if (f[1]-f[0]).cross(f[2]-f[0])[1]*sd>0 else [f[1],f[0],f[2]];uu=w.uvb(8.6,.9,1);plate([np.array(x) for x in f],[(uu[0]+x,uu[1]+y) for x,y in((0,0),(.045,0),(.02,.045))])
if not FAR:
    for p,q in EDG:
        if math.dist(p,q)>.12:b.rod('stl',V(p),V(q),.011,3,(.30,.29,.27))
TH=3 if FAR else 4
def tube(a,c,r=.0225,tint=None):
    a,c=v3(a),v3(c)
    if (a-c).length<.05 or (not FAR and rn.random()<.30):return
    k_=rn.uniform(.75,1.15);b.rod('stl',a,c,r*(1.9 if FAR else 1.35),TH,(.235*k_,.225*k_,.215*k_))
def ball(*a):pass
def cage(C,ns,inner=.5,r=.0225,jit=.12,open_=0,flat=None,foot=False):  # C: rings (centre, radius sideways, radius upwards, direction). A tube of tubes
    if FAR:C=C[::2]+([C[-1]] if len(C)%2==0 else []);ns=[6 if q[1]>.6 else 5 if q[1]>.3 else 4 for q in C];inner=0;jit*=.7
    G=[]
    for i,(c,ra,rb,d) in enumerate(C):
        ns=[max(4,int(x*.72)) for x in ns] if i==0 and not FAR else ns;d=w.nz(d);a=w.nz(np.cross(d,[0,0,1.]) if abs(d[2])<.95 else np.array([0,1.,0]));e=np.cross(a,d);n=ns[i];o=rn.random()*.5+.5*(i%2);g=[]
        for j in range(n):
            x=2*pi*(j+o+rn.uniform(-jit,jit)*1.4)/n;q=np.array(c)+a*math.cos(x)*ra+e*math.sin(x)*rb+d*rn.uniform(-jit,jit)*max(.25,min(ra,rb))*1.1
            if q[2]<.05:q[2]=.05
            if foot and i==len(C)-1:q[2]=.03
            g.append((x%(2*pi),q))
        g.sort(key=lambda z:z[0]);G.append([q for _,q in g])
    for g in G:
        for q in g:ball(q)
    E_=set()
    for i in range(len(G)):
        A=G[i]
        if len(A)>2:
            for j in range(len(A)):E_.add(((i,j),(i,(j+1)%len(A))))
        if i==len(G)-1:break
        B_=G[i+1];
        # walk round both rings at once
        k0=min(range(len(B_)),key=lambda k:np.linalg.norm(B_[k]-A[0]));a=c=0
        while a<len(A) or c<len(B_):
            pa,pb=A[a%len(A)],B_[(k0+c)%len(B_)];E_.add(((i,a%len(A)),(i+1,(k0+c)%len(B_))))
            if c>=len(B_) or (a<len(A) and np.linalg.norm(A[(a+1)%len(A)]-pb)<=np.linalg.norm(pa-B_[(k0+c+1)%len(B_)])):a+=1
            else:c+=1
        for j in range(len(A)):
            if rn.random()<inner:E_.add(((i,j),(i+1,rn.randrange(len(B_)))))
    for p,q in E_:tube(G[p[0]][p[1]],G[q[0]][q[1]],r)
    return G
def leg(K,ns,n=1,**k):
    P=path(K,n);N_=[ns[min(len(ns)-1,i//n)] for i in range(len(P))];g=cage(P,N_,1.1,.027,.24,foot=True);
    if FAR:return
    h=cage([(c,a*.52,q*.52,d) for c,a,q,d in P],[max(3,x//2) for x in N_],.9,.024,.3,foot=True)
    for i in range(len(g)):
        for q in g[i]:
            z=min(h[i],key=lambda p:np.linalg.norm(p-q));tube(q,z,.022)
            if i<len(g)-1 and rn.random()<.55:tube(q,rn.choice(h[i+1]),.024)
            if i<len(g)-2 and rn.random()<.28:tube(q,min(g[i+2],key=lambda p:np.linalg.norm(p-q)),.024)
def path(K,n=1):  # points (x,y photo, sideways, r side, r up)
    q=w.cat(K,n);P=[w.W(a[0],a[1],a[2]) for a in q];return [(P[i],q[i][3],q[i][4],P[min(i+1,len(P)-1)]-P[max(i-1,0)]) for i in range(len(P))]
# the leg on the far side: the other flipper, reaching out to the ground
leg([(824,662,.50,.55,.45),(798,738,1.36,.46,.38),(780,792,1.98,.36,.31),(762,850,2.62,.32,.28),(746,908,3.22,.35,.30),(734,957,3.72,.50,.42)],[8,7,7,7,7,9])
# a thinner one behind it (seen in the front photo of 2017 and between the legs in 2016)
leg([(856,672,.30,.36,.30),(864,790,.88,.25,.24),(870,852,1.34,.22,.21),(877,908,1.76,.23,.22),(882,957,2.10,.33,.30)],[6,5,5,5,7])
# the calf: its head pushes against the mother's throat, it stands on its own two flippers and its belly
OF=-.62
calf=[(692,622,OF-.25,.30,.24),(712,648,OF-.30,.52,.46),(742,690,OF-.32,.72,.66),(775,738,OF-.30,.86,.78),(815,785,OF-.26,.96,.86),(862,826,OF-.22,1.0,.92),(915,858,OF-.18,.98,.88),(970,878,OF-.15,.86,.78),(1025,889,OF-.12,.70,.64),(1080,888,OF-.10,.52,.48),(1125,872,OF-.08,.36,.36),(1160,849,OF-.06,.24,.26),(1182,826,OF-.05,.17,.19)]
cage(path(calf,2)[:-1]+path(calf[-1:]*2)[:1],[7,9,10,11,12,13,13,13,13,13,13,13,13,12,12,11,10,10,9,8,7,7,6,6,5][:len(path(calf,2))],.42,.0245,.17)
leg([(752,706,OF-.36,.42,.36),(750,745,OF-.74,.50,.44),(744,795,OF-.95,.46,.42),(738,860,OF-1.12,.41,.37),(729,915,OF-1.28,.46,.42),(714,957,OF-1.44,.72,.60)],[10,9,8,8,9,11])
leg([(800,684,OF+.40,.42,.38),(804,790,OF+.55,.40,.36),(808,855,OF+.68,.35,.31),(808,910,OF+.78,.36,.32),(808,957,OF+.88,.50,.42)],[8,7,7,7,9])
# its tail: two flat blades of tubes
ro=w.W(1182,826,OF-.05);af=w.nz(np.array([.83,0,.56]));nr=w.nz(np.array([-.56,0,.83]))
for sd in(-1,1):
    R_=[(a,l,t_) for a,l,t_ in((.10,-.12,.95),(.42,.10,1.22),(.78,.48,1.52),(1.12,.98,1.80),(1.38,1.52,2.02))];G=[]
    for i,(a,l,t_) in enumerate(R_):
        n=3 if i<4 else 2;g=[]
        for z in((1,-1) if i<4 else(0,)):
            for k in range(n):g.append(ro+w.Y*sd*a+af*(l+(t_-l)*k/(n-1))+nr*z*.055*(1 if 0<k<n-1 or i<2 else .5))
        G.append(g)
        for q in g:ball(q,.036)
    for i in range(len(G)):
        g=G[i];m=len(g)//2 if i<4 else 0
        for j in range(len(g)):
            for k in range(j+1,len(g)):
                if np.linalg.norm(g[j]-g[k])<.62:tube(g[j],g[k],.018)
        if i<len(G)-1:
            for j,q in enumerate(g):
                for k,z in enumerate(G[i+1]):
                    if np.linalg.norm(q-z)<.72 or (i==3):tube(q,z,.018)
np.save('out/whale_b'+FAR+'.npy',np.array(G2,np.float32));done(b,'space-whale')
