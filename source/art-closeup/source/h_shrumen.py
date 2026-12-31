from herolib import *
from lib import cat
import json
b=H();S=[(0,-1.6,5.5,1.0),(-4.6,1.0,4.9,.86),(4.7,.4,4.5,.80),(-1.9,4.4,4.0,.66),(2.3,3.8,3.8,.58)]  # x,y,height open,size
def folded(kind,k,x,y,pA,pB,N,J,dA,dB,zt):
    """rows of folded panels, like a paper magic ball: every row is a ring of upright ridges, between two ridges the sheet goes in to a point.
    The rows stand half a panel apart, so that the tips of one reach into the notches of the next. pA, pB: outline (radius, height) when wide and when tall"""
    def prep(P):
        P=cat(P,8);s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(P,axis=0).T))]);return P,s/s[-1]
    A_,B_=prep(pA),prep(pB)
    def pt(Q,u,d):
        P,s=Q;f=lambda q:np.array([np.interp(q,s,P[:,0]),np.interp(q,s,P[:,1])]);p=f(u);t=f(min(1,u+.015))-f(max(0,u-.015));t=t/(np.hypot(*t) or 1);return max(.03,p[0]+t[1]*d),p[1]-t[0]*d
    def vt(u,c,q):  # q: how far out, 1 a ridge, -1 a notch
        u=max(0,min(1,u));th=2*pi*c/N;a=pt(A_,u,dA*q);d=pt(B_,u,dB*q);return V((x+math.cos(th)*a[0],y+math.sin(th)*a[0],a[1])),((d[0]-a[0])/8+.5,(d[1]-a[1])/8+.5),min(1,max(0,(d[1] if kind=='cap' else a[1])-zt[0])/(zt[1]-zt[0]))
    e=.36  # how far a tip reaches past the middle of its row's edge, in rows
    vs=[];uv=[];tn=[];pv=[];fs=[]
    md=.5 if kind=='cap' else 1.
    for j in range(J):
        T=lambda c:vt((j-e)/J,c,1.);B=lambda c:vt((j+1+e)/J,c,1.12) if j<J-1 or kind=='cap' else vt(1,c,1.);W=lambda c:vt((j+.5)/J,c,-1.)
        up=lambda c:vt((j-1+1+e)/J,c,1.12) if j else vt(0,c,.4);dn=lambda c:vt((j+1-e)/J,c,1.) if j<J-1 else vt(1,c,.2)
        for i in range(N):
            c=i+.5*(j%2);t0,t1,b0,b1,w,o,n=T(c),T(c+1),B(c),B(c+1),W(c+.5),up(c+.5),dn(c+.5)
            # u runs from the lower edge of the outline to the upper, so "T" is the lower tip here
            for tri,col in(((t0,t1,w,o),0),((b0,b1,w,n),1)):
                pass
            for P3,C3 in(((t0,w,b0),'TWB'),((t1,b1,w),'TBW'),((o,w,t0),'BWT'),((t1,w,o),'TWB'),((n,b0,w),'TBW'),((b1,n,w),'BTW')):
                if (P3[1][0]-P3[0][0]).cross(P3[2][0]-P3[0][0]).length<1e-5:continue
                nn=(P3[1][0]-P3[0][0]).cross(P3[2][0]-P3[0][0]);out=vt((j+.5)/J,c+.5,1.)[0]-w[0];o_=len(vs);fs.append((o_,o_+1,o_+2) if nn.dot(out)>0 else (o_,o_+2,o_+1))
                for p,ch in zip(P3,C3):vs.append(p[0]);uv.append(p[1]);tn.append({'T':(1,0,0),'B':(0,1,0),'W':(0,0,1)}[ch]);pv.append((k/255,md,p[2],1))
            if LOD==0:  # a clear plastic bolt on either side of each notch
                for t,bb in((t0,b0),(t1,b1)):
                    mix=lambda q:t[q]*.09+bb[q]*.09+w[q]*.82 if q!=1 else tuple(a_*.09+c_*.09+d_*.82 for a_,c_,d_ in zip(t[1],bb[1],w[1]))
                    p=mix(0);nn=(bb[0]-t[0]).cross(w[0]-t[0]).normalized();ax=V((p.x-x,p.y-y,0)).normalized()
                    if nn.dot(V((w[0].x-x,w[0].y-y,0)).normalized())<0:nn=-nn
                    if kind=='cap' and abs(nn.dot(ax))<.02:continue
                    u_=nn.orthogonal().normalized();w_=nn.cross(u_);r=.013;o_=len(vs);K=6
                    ring=[p+(u_*math.cos(2*pi*q/K)+w_*math.sin(2*pi*q/K))*r+nn*.003 for q in range(K)]+[p+nn*.012]
                    vs+=ring;uv+=[mix(1)]*(K+1);tn+=[(0,0,0)]*(K+1);pv+=[(k/255,md,mix(2),1)]*(K+1);fs+=[(o_+q,o_+(q+1)%K,o_+K) for q in range(K)]
    b.raw=True;b.pv=pv;b.tint=(1,1,1);b.add('glow',vs,fs,uv,False);b.t['glow'][-len(vs):]=tn;b.raw=False;b.pv=(1,1,1,1)
def oct_(x,y,r,h,a):  # eight-sided bench: painted boards, a gap at every corner, a top that sticks out
    P=[V((x+math.cos(a+i*pi/4)*r,y+math.sin(a+i*pi/4)*r,0)) for i in range(8)];Z=V((0,0,1))
    for i in range(8):
        p,q=P[i],P[(i+1)%8];d=(q-p).normalized();n=V((d.y,-d.x,0));l=(q-p).length;c=(p+q)/2;v=random.uniform(.88,1.05);b.rbox('ply',c+Z*(h/2),(l-.012,.02,h),Matrix((d,n,-Z*-1 if d.cross(n).z>0 else -Z)).transposed(),(1.02*v,1.12*v,1.32*v),.004)
        if LOD==0:
            for s_ in(-1,1):
                for z in(.08,h-.08):b.dome('frame',c+d*(l/2-.05)*s_+Z*z+n*.011,n,.006)
    if LOD==0:b.tint=(.35,.35,.35);b.lathe('frame',(x,y,0),(0,0,1),[(0,r-.06),(h,r-.06)],8)
    b.tint=(1.0,1.08,1.26);R_=r+.07;T=[(x+math.cos(a+i*pi/4)*R_,y+math.sin(a+i*pi/4)*R_) for i in range(8)];z0,z1=h,h+.045
    top=[V((*t,z1)) for t in T];b.add('ply',top,[tuple(range(8))],[(p.x,p.y) for p in top],False);bt=[V((*t,z0)) for t in T];b.add('ply',bt,[tuple(range(8))[::-1]],[(p.x,p.y) for p in bt],False)
    for i in range(8):
        k=(i+1)%8;b.add('ply',[bt[i],bt[k],top[k],top[i]],[(0,1,2,3)],[(0,0),(.7,0),(.7,.045),(0,.045)],False)
def pad(k,x,y,s,g=.03):  # the pad you stand on: a low dark plate with a ring of light
    r=.42*s+.06;n=sg(56);b.tint=(.85,.8,.72);b.lathe('frame',(x,y,g),(0,0,1),[(-g,r+.05),(0,r+.05),(.022,r+.045),(.03,r+.03),(.03,r+.012)],n);b.lathe("frame",(x,y,g),(0,0,1),[(.03,r-.022),(.034,r-.04),(.036,.05),(.036,0)],n)
    vs=[];fs=[];m=n
    for i in range(m):
        a=2*pi*i/m
        for rr,z in((r+.013,.029),(r+.004,.040),(r-.013,.040),(r-.023,.029)):vs.append(V((x+math.cos(a)*rr,y+math.sin(a)*rr,z+g)))
        for q in range(3):o=i*4+q;p=((i+1)%m)*4+q;fs.append((o,p,p+1,o+1))
    b.raw=True;b.pv=[(k/255,.8,.5,1)]*len(vs);b.tint=(0,.5,0);b.add('glow',vs,fs,[(.5,.5)]*len(vs));b.raw=False;b.pv=(1,1,1,1)
for k,(x,y,h,s) in enumerate(S):
    cz=h-1.0*s;R=1.85*s;NC,JC=((24,9),(24,9),(14,6))[LOD];NS,JS=((12,9),(12,9),(9,6))[LOD]
    st=[(.40*s,.0),(.56*s,.10*cz),(.70*s,.28*cz),(.72*s,.44*cz),(.63*s,.64*cz),(.50*s,.84*cz),(.44*s,cz+.30*s)]
    folded('stem',k,x,y,st,st,NS,JS,.085*s,.085*s,(0,cz+.1*s))
    A_=[(.46*s,cz+.02*s),(1.15*s,cz-.04*s),(R*.90,cz+.10*s),(R,cz+.42*s),(R*.92,cz+.74*s),(1.15*s,cz+.90*s),(.60*s,cz+.93*s),(.16*s,cz+.86*s)]
    B_=[(.50*s,cz+.02*s),(.95*s,cz-.26*s),(1.32*s,cz+.10*s),(1.44*s,cz+.62*s),(1.33*s,cz+1.18*s),(1.05*s,cz+1.72*s),(.70*s,cz+2.14*s),(.40*s,cz+2.42*s)]
    folded('cap',k,x,y,A_,B_,NC,JC,.115*s,.085*s,(cz-.3*s,cz+2.4*s))
    if LOD<2:a=math.atan2(y-1.4,x) if k else -1.2;pad(k,x+math.cos(a)*1.9*s,y+math.sin(a)*1.9*s,s)
for x,y,r,h,a in((1.9,.9,.62,.55,.2),(2.9,2.0,.55,.60,.5),(-1.5,1.2,.60,.52,.1)):oct_(x,y,r,h,a)
hdone(b,'shrumen-lumen')
