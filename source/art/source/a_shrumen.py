from artlib import *
b=A();EX=[];S=[(0,-1.6,5.5,1.0),(-4.6,1.0,4.9,.86),(4.7,.4,4.5,.80),(-1.9,4.4,4.0,.66),(2.3,3.8,3.8,.58)]  # x,y,height open,size
def folded(kind,k,x,y,pA,pB,N,J,dA,dB,seg0=0):
    """rows of diamonds, each folded in down its middle. pA, pB: outline (radius, height) when wide and when tall"""
    def at(P,u):
        i=min(int(u*(len(P)-1)),len(P)-2);f=u*(len(P)-1)-i;a,c=P[i],P[i+1];return a[0]+(c[0]-a[0])*f,a[1]+(c[1]-a[1])*f
    def pt(P,u,d):
        r,z=at(P,u);r1,z1=at(P,max(0,u-.02));r2,z2=at(P,min(1,u+.02));l=math.hypot(r2-r1,z2-z1) or 1;return max(.02,r+(z2-z1)/l*d),z-(r2-r1)/l*d
    vs=[];uv=[];fs=[]
    def vt(j,i,out,sub=0):
        u=max(0,min(1,j/J));th=2*pi*i/N;a=pt(pA,u,dA if out else -dA);c=pt(pB,u,dB if out else -dB);vs.append(V((x+math.cos(th)*a[0],y+math.sin(th)*a[0],a[1])));uv.append(((c[0]-a[0])/8+.5,(c[1]-a[1])/8+.5));return len(vs)-1
    for j in range(0,J):
        for i in range(N):
            c=i+.5*(j%2)
            # a diamond from row j-1 to j+1: its rim corners stick out, the middle is folded in
            lo,hi=max(0,j-1),min(J,j+1);a0=vt(lo,c,True);a1=vt(j,c+.5,True);a2=vt(hi,c,True);a3=vt(j,c-.5,True);m0=vt(j-.45 if j else 0,c,False);m1=vt(j+.45 if j<J else J,c,False)
            for f in((a0,a1,m0),(m0,a1,m1),(m1,a1,a2),(a0,m0,a3),(m0,m1,a3),(m1,a2,a3)):
                p,q,r=[vs[t] for t in f]
                if (q-p).cross(r-p).length>1e-6:fs.append(f)
    nv=[];nu=[];nf=[]
    for f in fs:nf.append(tuple(range(len(nv),len(nv)+3)));nv+=[vs[t] for t in f];nu+=[uv[t] for t in f]
    zt=max(p[1] for p in pA);b.tint=(.60,.55,.46);b.add('glow',nv,nf,nu,False);EX.extend([(k/255,(.5 if kind=='cap' else 1.),min(1,v.z/6)) for v in nv])
cen=[]
for k,(x,y,h,s) in enumerate(S):
    cz=h-1.0*s;R=1.85*s;q=s*1.0
    # stem: swells near the foot, narrow under the cap
    st=[(.36*s,.0),(.60*s,.35*q),(.72*s,1.0*q),(.70*s,1.6*q),(.58*s,cz*.62),(.46*s,cz*.82),(.42*s,cz+.35*s)]
    st=[tuple(p) for p in cat(st,4)];
    folded('stem',k,x,y,st,st,8 if not FAR else 6,(15 if s>.7 else 12) if not FAR else 7,.12*s,.12*s)
    # cap: a flat wheel when open, a tall bulb when it closes
    A_=[(.42*s,cz),(1.1*s,cz-.02*s),(R*.88,cz+.10*s),(R,cz+.42*s),(R*.93,cz+.74*s),(1.15*s,cz+.96*s),(.55*s,cz+1.0*s),(.08*s,cz+.95*s)]
    B_=[(.42*s,cz-.15*s),(.95*s,cz-.10*s),(1.28*s,cz+.18*s),(1.42*s,cz+.62*s),(1.36*s,cz+1.10*s),(1.05*s,cz+1.62*s),(.58*s,cz+2.0*s),(.08*s,cz+2.22*s)]
    folded('cap',k,x,y,[tuple(p) for p in cat(A_,4)],[tuple(p) for p in cat(B_,4)],16 if not FAR else 10,9 if not FAR else 5,.21*s,.13*s);cen.append([x,-y,h,s])
    if not FAR:
        b.tint=(.34,.29,.22)
        # foot pad to press
        a=math.atan2(y-1.4,x-0) if k else -1.2;b.lathe('plain',(x+math.cos(a)*1.9*s,y+math.sin(a)*1.9*s,0),(0,0,1),[(0,.42),(.03,.42),(.045,.36),(.045,0)],22)
for x,y,r,h in((1.9,.9,.62,.55),(2.9,2.0,.55,.60),(-1.5,1.2,.60,.52)):  # benches
    b.tint=(.52,.45,.34);b.lathe('plk',(x,y,0),(0,0,1),[(0,r),(h,r),(h,r+.05),(h+.05,r+.05),(h+.05,0)],9)
import json;json.dump(cen,open('out/shrumen.json','w'));print(cen)
np.save(f'out/shrumen-lumen{FAR}_ex.npy',np.array(EX));done(b,'shrumen-lumen')
