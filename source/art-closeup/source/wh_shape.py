# The Space Whale: shape shared by all its versions. Side view traced from the playa photo of 2016 (1500 px wide), front from the photo of its head
import numpy as np,math,random
S=.0160;pi=math.pi
W=lambda x,y,yy=0:np.array([(x-800)*S,yy,(960-y)*S],float)
nz=lambda v:v/max(1e-12,np.linalg.norm(v))
def cat(K,n):
    K=np.array(K,float);o=[]
    for i in range(len(K)-1):
        a,b,c,d=K[max(i-1,0)],K[i],K[i+1],K[min(i+2,len(K)-1)]
        for k in range(n):t=k/n;o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o.append(K[-1]);return np.array(o)
BODY=[(433,651,4,1),(435,652,19,1.12),(445,653,29,1.18),(470,655,36,1.2),(505,657,44,1.2),(560,661,62,1.12),(630,662,79,1.05),(705,660,90,1.02),(780,645,93,1.02),(845,607,99,1.0),(898,556,100,1.0),(932,495,93,1.0),(953,430,76,.98),(967,365,60,.95),(979,300,45,.92),(990,245,33,.9),(999,200,23,.9),(1006,170,15,1.1)]
B_=cat(BODY,24);C_=np.array([W(a[0],a[1]) for a in B_]);AL=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(C_,axis=0),axis=1))]);LEN=AL[-1]
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(min(1,max(0,(x-a)/(b-a))))
Y=np.array([0,1,0.])
def at(s):  # centre, back direction, half height, width factor
    q=[np.interp(s,AL,B_[:,k]) for k in range(4)];p=W(q[0],q[1]);e=.12;f=lambda z:np.array([np.interp(z,AL,C_[:,k]) for k in range(3)])
    t=nz(f(min(LEN,s+e))-f(max(0,s-e)));u=-np.cross(Y,t);return p,nz(u),q[2]*S,q[3],t
def pt(s,ph,sd=1):  # ph: 0 back, pi belly
    p,u,r,w,t=at(s);h=1-sm(4.2,6.6,s);c,n=math.cos(ph),math.sin(ph);e=2+.75*h;k=(abs(c)**e+abs(n)**e)**(-1/e)
    wd=w*(1+.10*h*sm(-.2,.5,-c)-.10*h*sm(.1,.9,c));k*=1-.05*h*math.exp(-((ph-1.62)/.13)**2)
    return p+u*(c*k*r)+Y*(sd*n*k*r*wd)
def hc(s):  # half way round, in metres
    P=[pt(s,pi*i/24) for i in range(25)];return sum(np.linalg.norm(P[i+1]-P[i]) for i in range(24))
rg=random.Random(5)
# rings: places along the body and round it. Every ring has a corner on the back and one on the belly
RI=[];s=.02
while s<LEN-.12:
    r=at(s)[2];RI.append(s);s+=(.27+.24*r/1.6)*(1+rg.uniform(-.1,.1))
RI.append(LEN)
RP=[]
for i,s in enumerate(RI):
    r=at(s)[2];m=8 if r>.95 else 7 if r>.72 else 6 if r>.55 else 5 if r>.4 else 4 if r>.24 else 3
    a=[pi*k/m for k in range(m+1)] if i%2==0 else [0]+[pi*(k+.5)/m for k in range(m)]+[pi]
    if i%2:a=[0]+a[2:-2]+[pi] if m>4 and False else a
    RP.append([x if x in(0,pi) else x+rg.uniform(-.13,.13)*pi/m for x in a])
SPL=min(RI,key=lambda s:abs(s-LEN*.5))
SJ=[[s if i in(0,len(RI)-1) or s==SPL else s+rg.uniform(-.27,.27)*min(RI[i+1]-s,s-RI[i-1]) for _ in RP[i]] for i,s in enumerate(RI)]  # nobody welded this in straight rings
TRI=[]  # triangles of (ring, place), one half
for i in range(len(RI)-1):
    A,B=RP[i],RP[i+1];a=b=0
    while a<len(A)-1 or b<len(B)-1:
        d=lambda x,y:np.linalg.norm(pt(SJ[i][x],A[x])-pt(SJ[i+1][y],B[y]))
        if b==len(B)-1 or (a<len(A)-1 and d(a+1,b)<=d(a,b+1)):TRI.append(((i,a),(i+1,b),(i,a+1)));a+=1
        else:TRI.append(((i,a),(i+1,b),(i+1,b+1)));b+=1
# atlas, in parts of 0..1. Body: two bands one above the other, then the tail blades and the flipper
HB=800/2048;BS=[RI[len(RI)//2]]
SC=max(SPL,LEN-SPL)*1.004
def uvb(s,ph,band):return((s-(SPL if band else 0))/SC*.996+.002,(band+.004+.992*(1-ph/pi))*HB)  # belly at the low v of each band
def body():
    o=[]
    for t in TRI:
        band=int(min(RI[q[0]] for q in t)>=SPL-1e-6);sph=[(SJ[i][j],RP[i][j]) for i,j in t]
        o.append(([pt(*q) for q in sph],[uvb(*q,band) for q in sph],sph))
    return o
# blades: rows of (front edge, back edge, normal, place along)
def blade(rows,th,x0,x1,nc):  # gives triangles for the upper side; both sides use the same picture
    v0,v1=1600/2048+.004,1-.002;n=len(rows)-1;L=[0]
    for i in range(n):L.append(L[-1]+np.linalg.norm((rows[i+1][0]+rows[i+1][1]-rows[i][0]-rows[i][1])/2))
    o=[]
    for sg in(1,-1):
        G=[];U=[]
        for i,(a,c,nr) in enumerate(rows):
            ks=[k/nc for k in range(nc+1)] if i%2==0 else [0]+[(k+.5)/nc for k in range(nc)]+[1]
            cw=np.linalg.norm(c-a);G.append([a+(c-a)*k+nr*sg*th*min(1,cw/.6)*(math.sin(pi*min(1,k*.9+.1)**.7) if 0<k<1 else 0) for k in ks]);U.append([(x0+(x1-x0)*L[i]/L[-1],v0+(v1-v0)*k) for k in ks])
        for i in range(n):
            a=b=0;A,B=G[i],G[i+1]
            while a<len(A)-1 or b<len(B)-1:
                if b==len(B)-1 or (a<len(A)-1 and np.linalg.norm(A[a+1]-B[b])<=np.linalg.norm(A[a]-B[b+1])):t=((A[a],B[b],A[a+1]),(U[i][a],U[i+1][b],U[i][a+1]));a+=1
                else:t=((A[a],B[b],B[b+1]),(U[i][a],U[i+1][b],U[i+1][b+1]));b+=1
                nn=np.cross(t[0][1]-t[0][0],t[0][2]-t[0][0])
                if np.linalg.norm(nn)<1e-4:continue
                q=list(zip(*t)) if nn@rows[i][2]*sg>0 else list(zip(*t))[::-1];o.append(([x for x,_ in q],[y for _,y in q],sg))
    return o
XF=850/2048
def flukes():
    ro=W(1003,176);af=nz(np.array([.94,0,.34]));nr=nz(np.array([-.34,0,.94]));o=[]
    # half span, front edge, back edge along the tail (photo: pointed tips, a notch in the middle, curved front edge)
    K=cat([(0,-.30,1.15),(.45,.02,1.62),(.95,.50,2.12),(1.5,1.08,2.55),(2.05,1.78,2.92),(2.5,2.52,3.22),(2.8,3.30,3.52)],1)
    for s in(-1,1):o.append((s,blade([(ro+Y*s*(a+.02)+af*l,ro+Y*s*(a+.02)+af*t,nr) for a,l,t in K],.10,.004,XF-.004,3)))
    return o
def flipper():
    a0=W(842,618,-1.15);a1=W(1232,692,-3.9);d=a1-a0;ch=nz(np.cross([0,0,1.],d));nn=np.cross(nz(d),ch);nn=nn*(1 if nn[2]>0 else -1);R=[]
    for k,w,o in cat([(0,.42,0),(.12,.56,.03),(.25,.62,.06),(.38,.60,.10),(.5,.55,.10),(.62,.47,.10),(.74,.40,.06),(.86,.30,.02),(.95,.18,0),(1.0,.05,-.05)],1):
        p=a0+d*k+np.array([0,0,o+.25*math.sin(k*pi)]);R.append((p+ch*w,p-ch*w,nn))
    return blade(R,.12,XF+.004,.996,3)
if __name__=='__main__':
    b=body();print('length',LEN,'split',SPL,'rings',len(RI),'half panels',len(b),'half way round',max(hc(s) for s in RI),'edge',np.mean([np.linalg.norm(p[0]-p[1]) for p,_,_ in b]),'fluke',len(flukes()[0][1]),'flipper',len(flipper()))
