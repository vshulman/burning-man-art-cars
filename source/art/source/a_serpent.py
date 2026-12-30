from artlib import *
import json
b=A();random.seed(5)
P=[(3.4,-5.6,4.5),(1.7,-5.4,4.0),(-.2,-5,3.65),(-2.3,-4.3,3.45),(-4.7,-3.5,3.1),(-7.3,-2.2,2.75),(-9.1,.3,2.4),(-8.5,2.8,2.7),(-6,4,3.9),(-3,4.2,5.0),(0,4,4.9),(3,3.8,3.7),(5.8,4.1,2.6),(8.7,3.8,2.35),(11.1,2.0,2.0),(12.0,-.9,1.15),(10.9,-3.4,.50),(7.9,-4.5,.36),(4.8,-3.5,.34),(3.4,-.6,.32),(4.1,1.3,.31),(5.7,2.4,.28),(7.6,2.2,.22)]
c=cat(P,30);L=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]);LT=L[-1];print('length',LT)
at=lambda s:V([float(np.interp(s,L,c[:,k])) for k in range(3)])
ST=(.60,.585,.555);DK=(.07,.066,.062);N=46 if FAR else 92
b.tint=DK;b.tube('blk',[at(s) for s in np.linspace(0,LT,130)],[.085-.05*i/129 for i in range(130)],6)
FL=[]
for i in range(N):
    s=(i+.5)/N*LT;k=i/N;p=at(s);t=(at(min(LT,s+.2))-at(max(0,s-.2))).normalized()  # t runs from the head to the tail
    X=frame(p,-t,(0,0,1));z=(1.0 if k>.05 else .85)*(1-.62*max(0,k-.45)/.55);l=LT/N*.90;w=.40*z;h=.40*z
    b.X=X;g=rr(.85,1.12);b.tint=tuple(x*g for x in ST)
    # one folded plate over the spine: wider at its back end, so each one tucks under the next
    def ring(x,q):return[V((x,-w*q*.86,-h*.80)),V((x,-w*q,-h*.1)),V((x,-w*q*.66,h*.62)),V((x,w*q*.66,h*.62)),V((x,w*q,-h*.1)),V((x,w*q*.86,-h*.80))]
    r0,r1=ring(l*.5,.80),ring(-l*.5,1.08);b.grid('stl',[r0,r1],smooth=False);b.grid('stl',[[v*.985 for v in r0],[v*.985 for v in r1]],flip=True,smooth=False)
    b.tint=(.8,.8,.8)
    for q in(-1,1):b.rivet('chr',(0,q*w*.94,0),(0,q,0),.035*z)
    horn=.13<k<.42
    if horn:  # the crest: a pair of curled horns
        H=1.0*sm(.13,.19,k)*(1-sm(.36,.42,k))+.001
        for q in(-1,1):
            b.tint=tuple(x*g for x in ST);G=[]
            for j in range(7):
                f=j/6;x=-l*.35-.50*H*f*f*z+.10*math.sin(f*pi);y=q*w*(.62+.55*f);zz=h*.45+H*.62*f*z;ww=.17*z*(1-f)**.7+.008;G.append([V((x-ww,y,zz-ww*.3)),V((x,y+q*.03,zz)),V((x+ww,y,zz+ww*.3))])
            b.grid('stl',G,flip=q<0);b.grid('stl',[[v-V((0,q*.02,0)) for v in r] for r in G],flip=q>0)
    if k<.92:
        b.tint=DK;b.lathe('blk',(0,0,h*.60),(0,0,1),[(0,.13*z),(.13*z,.15*z),(.13*z,.12*z),(.03*z,.10*z)],8)
        if i%2==0 and len(FL)<41:q=X@V((0,0,h*.62+.1*z));FL.append([round(v,3) for v in q]+[round(.55*z,3)])
    b.X=None
# arched legs, straight posts, feet
def leg(s,sd,sp,fw=0,r=.05):
    p=at(s);t=(at(min(LT,s+.2))-at(max(0,s-.2)));t.z=0;t.normalize();n=V((-t.y,t.x,0))*sd;g=V((p.x,p.y,0))+n*sp+t*fw;b.tint=DK;b.tube('blk',[p+(g-p)*f*V((1,1,1)).x*0+V(((g.x-p.x)*math.sin(f*pi/2)**.8,(g.y-p.y)*math.sin(f*pi/2)**.8,-p.z*(1-math.cos(f*pi/2)))) for f in np.linspace(0,1,9)],r,6);b.bx('blk',(g.x,g.y,.03),(.3,.3,.05))
def near(x,y,z=None):d=[(math.hypot(q[0]-x,q[1]-y)+(abs(q[2]-z) if z else 0)) for q in c];return float(L[int(np.argmin(d))])
for x,y,z in((-4.7,-3.5,3.1),(-7.3,-2.2,2.7),(-9.1,.6,2.4),(3,3.8,3.7),(8.7,3.8,2.35)):
    s=near(x,y,z)
    for sd in(-1,1):leg(s,sd,1.35,.35*sd,.055)
for x,y,z in((-6.0,4.0,3.9),(11.1,2,2.0)):
    s=near(x,y,z)
    for sd in(-1,1):leg(s,sd,1.1)
for dx in(-.45,.45):  # hydraulic mast that carries the neck
    p=at(near(-.2,-5,3.6));b.tint=DK;b.rod('blk',(p.x+dx,p.y,0),(p.x+dx*.5,p.y,p.z-.1),.085,8)
b.bx('blk',(-.2,-5,.06),(2.2,1.6,.10),tint=DK);b.tint=(.7,.7,.7);b.rod('chr',(.3,-5,1.2),at(near(1.7,-5.4,4.0)),.055,8);b.rod('blk',(.2,-5,.3),(.3,-5,1.6),.09,8,DK)
for i in range(0 if FAR else 16):  # hoses that hang from the neck
    s=rr(.4,7.5);p,q=at(s),at(s+rr(.7,1.6));d=rr(.25,.75);y=rr(-.2,.2);b.tint=(.12,.10,.10);b.tube('blk',[p.lerp(q,f)+V((y*math.sin(f*pi),y*math.sin(f*pi),-d*math.sin(f*pi)-.12)) for f in np.linspace(0,1,8)],.014,4)
# the skull. Local: x forward along the jaw, z up
J=at(0);yaw=-.18
def jaw(pitch):return Matrix.Translation(J)@Matrix.Rotation(yaw,4,'Z')@Matrix.Rotation(-pitch,4,'Y')
def horn(m,p,d,cv,l,r,n=7,sd=6):
    p,d,cv=V(p),V(d).normalized(),V(cv);b.tube(m,[p+d*l*f+cv*l*f*f for f in np.linspace(0,1,n)],[r*(1-f)**.75+.004 for f in np.linspace(0,1,n)],sd,cap=False)
b.X=jaw(.95);LU=3.55
prof=[(0,.34,.10,.42),(.5,.46,.02,.62),(1.2,.60,.02,.66),(1.9,.56,.02,.56),(2.6,.42,.03,.42),(3.2,.26,.05,.30),(3.55,.13,.06,.18)]  # x, half width, bottom, top
U=cat(prof,3)
for q in(-1,1):
    b.tint=(.56,.50,.42);A1=[[V((x,q*w,z0)),V((x,q*w*1.06,z0+(z1-z0)*.45)),V((x,q*w*.62,z1)),V((x,q*w*.16,z1+.05))] for x,w,z0,z1 in U]
    b.grid('stl',A1,flip=q>0,smooth=False);b.grid('stl',[[v*1.0-V((0,q*.02,.015)) for v in r] for r in A1],flip=q<0,smooth=False)
    b.tint=(.10,.09,.085);b.tube('blk',[(x,q*w*1.04,z0-.02) for x,w,z0,z1 in U],.055,6)
    horn('blk',(-.1,q*.2,.55),(.25,q*.12,1),(1.0,0,-.7),1.0,.10);b.tube('blk',cat([(-.1,q*.22,.5),(.35,q*.30,1.02),(1.1,q*.34,.98),(1.8,q*.30,.72),(2.4,q*.22,.52)],4),.055,6)
    # slotted yellow eye
    e=V((1.95,q*.555,.40));N_=16;b.tint=(1,.62,.05);nn=V((.10,q,.30)).normalized();ux=V((1,0,0));ux=(ux-nn*ux.dot(nn)).normalized();uz=nn.cross(ux);R_=[e+nn*.05+ux*math.cos(a)*.27+uz*math.sin(a)*.15 for a in np.linspace(0,2*pi,N_+1)[:-1]];b.add('eye',[e+nn*.09]+R_,[(0,j+1,(j+1)%N_+1) if nn.dot((R_[0]-e).cross(R_[1]-e))>0 else(0,(j+1)%N_+1,j+1) for j in range(N_)]);b.tint=(.08,.07,.07);b.tube('blk',R_,.025,5,closed=True)
    for j in range(5):b.bar('blk',e+nn*.10+ux*(-.18+j*.09)-uz*.13,e+nn*.10+ux*(-.18+j*.09)+uz*.13,.022,.02)
    b.tint=(.55,.52,.47)
    for j in range(15):x=.55+j*.19;w=float(np.interp(x,U[:,0],U[:,1]));horn('tth',(x,q*w,-.02),(.12,0,-1),(-.45,0,.05),.34 if j%3 else .44,.045,5,5)
    b.tint=(.09,.08,.08);horn('blk',(3.42,q*.13,.10),(.75,q*.10,.12),(-.25,0,-1.05),1.15,.095,9,7);b.tint=(.4,.38,.36)
    for j in range(7):x=.5+j*.42;w=float(np.interp(x,U[:,0],U[:,1]));b.tube('stl',[(x,q*w,.0),(x+.04,q*w*.6,.22),(x+.05,0,.28)],.02,4)
b.X=jaw(.12)
low=cat([(0,.34,0),(.6,.50,-.05),(1.4,.54,-.10),(2.2,.42,-.06),(2.9,.24,.06),(3.3,.06,.18)],4)
for q in(-1,1):
    b.tint=(.10,.09,.085);b.tube('blk',[(x,q*w,z) for x,w,z in low],.07,6);b.tube('blk',[(x*.97,q*w*.72,z-.20+.05*x) for x,w,z in low],.045,5)
    b.tint=(.52,.48,.41);G=[[V((x,q*w*1.02,z+.05)),V((x*.97,q*w*.74,z-.20+.05*x))] for x,w,z in low];b.grid('stl',G,flip=q<0,smooth=False);b.grid('stl',G,flip=q>0,smooth=False)
    b.tint=(.55,.52,.47)
    for j in range(14):x=.5+j*.19;w=float(np.interp(x,low[:,0],low[:,1]));z=float(np.interp(x,low[:,0],low[:,2]));horn('tth',(x,q*w,z+.04),(.10,0,1),(-.40,0,0),.30 if j%3 else .40,.042,5,5)
    b.tint=(.09,.08,.08);horn('blk',(3.05,q*.14,.12),(.6,q*.08,.75),(-.5,0,.1),.62,.07,7,6)
    for j in range(6):x=.7+j*.4;w=float(np.interp(x,low[:,0],low[:,1]));z=float(np.interp(x,low[:,0],low[:,2]));b.rod('blk',(x,-w,z-.03),(x,w,z-.03),.022,4) if q>0 else None
fg=[list(jaw(.95)@V((4.02,q*.24,-.72))) for q in(-1,1)]
b.X=None
for q in fg:FL.append([round(v,3) for v in q]+[.42])
# the egg: four copper petals, closed
E=V((6.7,-.35,0));eg=[(0,0),(.02,.55),(.25,.86),(.7,1.10),(1.15,1.17),(1.7,1.06),(2.25,.80),(2.7,.45),(2.95,.16),(3.02,0)];C_=cat(eg,3)
for q in range(4):
    a0=q*pi/2+.3;g=rr(.85,1.15);b.tint=(.34*g,.095*g,.055*g);G=[]
    for h,r in C_:G.append([E+V((math.cos(a)*r*(1+.05*(j/9)),math.sin(a)*r*(1+.05*(j/9)),h)) for j,a in enumerate(np.linspace(a0-.12-.25*math.sin(h*1.05),a0+pi/2+.06-.25*math.sin(h*1.05),10))])
    b.grid('cop',G);b.tint=(.10,.04,.03);b.tube('cop',[r[-1] for r in G],.03,5)
FAR or json.dump(FL,open('out/serpent_fire.json','w'));print('flames',len(FL));done(b,'serpent-mother')
