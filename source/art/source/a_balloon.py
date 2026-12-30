from artlib import *
b=A();EX=[];N=24;R=8.6;Z0=12.2;HH=20.0  # mouth height, envelope height
PR=[(1.35,0),(2.35,1.6),(3.9,4.1),(5.7,7.1),(7.3,10.1),(8.3,12.8),(8.6,14.9),(8.25,16.9),(7.1,18.5),(5.1,19.5),(2.6,19.95),(0.05,20.0)];P=cat(PR,8);L=[0]
for a,c in zip(P,P[1:]):L.append(L[-1]+math.dist(a,c))
def at(s):
    s=max(0,min(L[-1],s));i=next(k for k in range(1,len(L)) if s<=L[k]+1e-9);t=(s-L[i-1])/(L[i]-L[i-1]);return[P[i-1][k]+(P[i][k]-P[i-1][k])*t for k in(0,1)]
COL=[(.62,.035,.02),(.70,.20,.02),(.72,.42,.03),(.20,.36,.03),(.02,.17,.27),(.018,.018,.022)];ST=1.72;TOP=L[-1]-3.3;BOT=1.9
def pt(g,s,u):r,z=at(s);a=2*pi*(g+u)/N;q=1+.030*math.sin(pi*u)-.012;return V((math.cos(a)*r*q,math.sin(a)*r*q,Z0+z))
def patch(g,s0,s1,c,nu=3):
    n=max(1,round((s1-s0)/.8));nu=nu if not FAR else 1;n=n if not FAR else 1;b.tint=mul(c,rr(.94,1.06));vs=[pt(g,s0+(s1-s0)*j/n,i/nu) for j in range(n+1) for i in range(nu+1)];F=[(j*(nu+1)+i,j*(nu+1)+i+1,(j+1)*(nu+1)+i+1,(j+1)*(nu+1)+i) for j in range(n) for i in range(nu)];b.add('glow',vs,F,[(i/nu,j/n) for j in range(n+1) for i in range(nu+1)]);EX.extend([(0,.75,min(1,(v.z-Z0)/HH)) for v in vs])
for g in range(N):
    patch(g,0,BOT,COL[5]);k0=-20;k=0
    ks=[BOT]+[x for x in((j+(-g*.5)%1)*ST for j in range(0,30)) if BOT+.05<x<TOP-.05]+[TOP]
    for s0,s1 in zip(ks,ks[1:]):m=int(math.floor((s0+s1)/2/ST-(-g*.5)%1+1e-6));patch(g,s0,s1,COL[-int(m-math.floor(-g*.5))%6] )
    patch(g,TOP,TOP+.12,COL[5],1);patch(g,TOP+.12,L[-1]-.05,COL[(g//2+2)%6])
# scoop: a dark cloth that hangs down on the windward side
b.tint=(.02,.02,.024);S=[[V((math.cos(a)*1.35,math.sin(a)*1.35,Z0)),V((math.cos(a)*1.05,math.sin(a)*1.05,Z0-1.7*max(0,math.cos((a-pi)*.62)))) ] for a in np.linspace(pi*.35,pi*1.65,13)]
vs=[p for r in S for p in r];F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(12)];b.add('plain',vs,F,None);b.add('plain',vs,[f[::-1] for f in F],None)
# basket with burners, on wires
BZ=8.6;b.bx('plk',(0,0,BZ+.62),(1.75,1.3,1.2),tint=(.30,.19,.10));b.bx('plain',(0,0,BZ+1.2),(1.85,1.4,.12),tint=(.09,.05,.03));b.bx('plain',(0,0,BZ+.05),(1.8,1.35,.12),tint=(.09,.05,.03))
if not FAR:
    for z in np.arange(.15,1.15,.13):b.bx('plk',(0,0,BZ+z),(1.79,1.34,.05),tint=(.36,.24,.13))
for x in(-.8,.8):
    for y in(-.58,.58):b.rod('stl',(x,y,BZ+1.2),(x*.8,y*.8,BZ+2.45),.025,5,tint=(.3,.3,.3))
b.bx('stl',(0,0,BZ+2.45),(1.35,.98,.05),tint=(.3,.3,.3))
for x in(-.3,.3):b.tint=(.5,.5,.5);b.lathe('stl',(x,0,BZ+2.45),(0,0,1),[(0,.17),(.30,.20),(.30,.15),(.05,.10)],12)
for i in range(12):a=2*pi*i/12;b.rod('stl',(math.copysign(.6,math.cos(a)),math.copysign(.45,math.sin(a)),BZ+2.45),(math.cos(a)*1.35,math.sin(a)*1.35,Z0+.05),.008 if not FAR else .031,3,tint=(.12,.12,.12))
AN=[]
for a in(.5,2.4,4.0,5.4):  # tethers to the ground
    d=30;p=[V((math.cos(a)*(1+(d-1)*t),math.sin(a)*(1+(d-1)*t),(BZ+2.4)*(1-t)-1.1*4*t*(1-t)*.6+.05)) for t in np.linspace(0,1,9)];b.tint=(.18,.16,.13);b.tube('rub',p,.018 if not FAR else .035,4 if not FAR else 3,cap=False);AN.append(p[-1]);b.bx('plk',p[-1]+V((0,0,.12)),(.5,.5,.3),tint=(.4,.3,.2))
np.save(f'out/looners-balloon{FAR}_ex.npy',np.array(EX));done(b,'looners-balloon')
