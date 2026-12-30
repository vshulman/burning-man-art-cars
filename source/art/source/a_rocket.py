from artlib import *
b=A();b.tint=(.93,.95,.97)
P=[(12.2,0),(12.12,.25),(11.95,.46),(11.65,.68),(11.25,.88),(10.7,1.07),(10.05,1.23),(9.3,1.33),(8.6,1.36),(7.9,1.33),(7.1,1.25),(6.3,1.11),(5.5,.93),(4.7,.72),(4.0,.53),(3.4,.38),(2.9,.27)]
C=cat(P,3)
def rad(h):return float(np.interp(h,[c[0] for c in C][::-1],[c[1] for c in C][::-1]))
b.lathe('alu',(0,0,0),(0,0,1),[(h,r) for h,r in C[::-1]],48,ref=(1,0,0))
# seams with rows of rivets
for h in(11.55,10.35,8.15,5.55,4.45):
    b.tint=(.3,.3,.32);b.torus('stl',(0,0,h),(0,0,1),rad(h)+.002,.012,48,4)
    b.tint=(.8,.8,.8)
    for i in range(64):
        t=2*pi*i/64
        for q in(-.07,.07):
            r=rad(h+q);b.rivet('chr',(math.cos(t)*r,math.sin(t)*r,h+q),(math.cos(t),math.sin(t),.1),.014)
for i in range(6):
    t=2*pi*(i+.5)/6;b.tint=(.35,.35,.37);b.tube('stl',[(math.cos(t)*(rad(h)+.001),math.sin(t)*(rad(h)+.001),h) for h in np.linspace(3.2,11.5,26)],.008,4)
# nozzle
b.tint=(.10,.10,.10);b.lathe('blk',(0,0,0),(0,0,1),[(2.15,.05),(2.15,.19),(2.22,.20),(2.3,.13),(2.62,.11),(2.68,.24),(2.78,.27),(2.95,.27),(2.95,0)],16)
for i in range(6):t=i*pi/3;b.rod('blk',(math.cos(t)*.17,math.sin(t)*.17,2.2),(math.cos(t)*.24,math.sin(t)*.24,2.75),.018,5)
# three hollow legs: two flat sides that meet in a ridge on the outside
O=cat([(.90,6.05),(1.16,6.08),(1.42,5.85),(1.63,5.35),(1.75,4.6),(1.78,3.7),(1.73,2.5),(1.62,1.2),(1.5,0)],4)
I=cat([(.93,5.75),(.86,5.35),(.76,4.95),(.66,4.5),(.70,4.12),(.93,3.75),(1.04,3.1),(1.06,1.5),(1.02,0)],4)
for k in range(3):
    t=2*pi*k/3+pi/2+.35;u=V((math.cos(t),math.sin(t),0));w=V((-math.sin(t),math.cos(t),0));z=V((0,0,1));G=[[],[]];BK=[]
    for o,i in zip(O,I):
        p=u*o[0]+z*o[1];q=u*i[0]+z*i[1];d=(p-q);m=q+d*.45;h=.25
        for s,g in((1,G[0]),(-1,G[1])):g.append([p,m+w*s*h*.86,q+w*s*h])
        BK.append([q+w*h,q-w*h])
    b.tint=(.90,.92,.94);b.grid('alu',G[0],flip=False,smooth=False);b.grid('alu',G[1],flip=True,smooth=False);b.grid('alu',BK,smooth=False)
    b.tint=(.3,.3,.32)
    for j in(8,16,24):
        for g in G:b.tube('stl',[x+u*.002 for x in g[j]],.009,4)
    b.tint=(.8,.8,.8)
    for g,sg in zip(G,(1,-1)):
        for j in range(1,len(g),1):b.rivet('chr',g[j][1]+w*sg*.004,w*sg,.013)
# round and rounded-square windows
def win(t,h,rx,rz,m='port',fr=.05):
    r=rad(h);n=V((math.cos(t),math.sin(t),0));sl=(rad(h-.1)-rad(h+.1))/.2;n=(n+V((0,0,sl))).normalized();u=V((-math.sin(t),math.cos(t),0));v=n.cross(u);c=V((math.cos(t)*r,math.sin(t)*r,h));N=18
    e=[c+n*.03+u*rx*math.copysign(abs(math.cos(a))**.75,math.cos(a))+v*rz*math.copysign(abs(math.sin(a))**.75,math.sin(a)) for a in[2*pi*i/N for i in range(N)]]
    b.tint=(1,1,1);b.add(m,[c+n*.035]+e,[(0,i+1,(i+1)%N+1) for i in range(N)],[(.5,.5)]+[(.5+.5*math.cos(2*pi*i/N),.5+.5*math.sin(2*pi*i/N)) for i in range(N)]);b.tint=(.75,.75,.75);b.tube('chr',e,fr,8,closed=True)
f=-pi/2
for dt in(0,2.1,4.2):win(f+dt+.05,11.0,.13,.17)
for dt,h,r in((-.55,9.75,.085),(.0,9.45,.11),(.75,8.3,.05),(1.6,9.6,.11),(2.4,9.75,.085),(3.2,9.45,.11),(4.0,7.6,.07),(-.9,5.25,.05),(3.6,5.3,.05)):win(f+dt,h,r,r,fr=.03)
# the hatch: open, a black teardrop, its door swung up like a canopy
td=f-.62
def tear(t0,off,sc_=1):
    out=[]
    for a in[2*pi*i/22 for i in range(22)]:
        x=.46*sc_*math.sin(a)*(1-.30*(1-math.cos(a))/2*1.2);h=6.95+.92*sc_*math.cos(a);r=rad(h)+off;t=t0+x/max(rad(h),.4);out.append(V((math.cos(t)*r,math.sin(t)*r,h)))
    return out
rg=[tear(td,.02,k) for k in(1,.75,.5,.25,.02)];b.tint=(.06,.05,.045);b.grid('blk',rg,close_v=True,flip=False);b.grid('blk',rg,close_v=True,flip=True);e=rg[0];b.tint=(.6,.6,.6);b.tube('chr',e,.025,6,closed=True)
n=V((math.cos(td),math.sin(td),0));hg=V((math.cos(td)*rad(7.85),math.sin(td)*rad(7.85),7.85));sd=V((-math.sin(td),math.cos(td),0));Rm=Matrix.Rotation(-1.75,3,sd)
D=tear(td,.03,.97);D=[hg+Rm@(p-hg) for p in D];c=sum(D,V())/22;nn=Rm@n;b.tint=(.9,.92,.95)
F=[(0,(i+1)%22+1,i+1) for i in range(22)];b.add('alu',[c+nn*.10]+D,F);b.add('alu',[c+nn*.02]+[p-nn*.05 for p in D],[x[::-1] for x in F]);b.tube('alu',[p-nn*.02 for p in D],.03,5,closed=True)
# aluminium ladder up to the hatch
foot=n*2.75;top=n*(rad(6.1)+.08)+V((0,0,6.35));b.tint=(.85,.85,.85)
for s in(-.21,.21):b.bar('alu',foot+sd*s,top+sd*s,.035,.07)
for i in range(20):p=foot.lerp(top,(i+.6)/20.5);b.rod('alu',p-sd*.21,p+sd*.21,.016,5)
# scaffold tower with stairs, as it stood on the playa: 2 bays wide, 1 deep, to the right of the rocket
b.tint=(.62,.61,.57);X=[4.4,5.85,8.6];Y=[-.75,.85];LV=[0,1.95,3.9,5.85,7.55]
def pole(a,c,r=.024,n=6):b.rod('stl',a,c,r,n)
for x in X:
    H=7.55+1.1 if x<8 else 5.85+1.1
    for y in Y:
        pole((x,y,0),(x,y,H));b.bx('stl',(x,y,.02),(.16,.16,.04))
        for h in np.arange(.45,H-.1,.98):b.bx('stl',(x,y,h),(.08,.08,.06))
for h in(.45,1.43,2.41,3.4,4.38,5.36,6.34,7.32,8.3):
    for y in Y:
        pole((X[0],y,h),(X[1],y,h))
        if h<6.7:pole((X[1],y,h),(X[2],y,h))
    for x in X:
        if h<6.7 or x<8:pole((x,Y[0],h),(x,Y[1],h))
for i in range(4):
    for y in Y:
        a=(X[0],y,.45+i*1.96);c=(X[1],y,.45+(i+1)*1.96);pole(a,c) if i%2 else pole((a[0],y,c[2]),(c[0],y,a[2]))
    if i<3:pole((X[2],Y[1],.45+i*1.96),(X[1],Y[1],.45+(i+1)*1.96))
def stairs(x0,h0,x1,h1,y):
    n=9
    for s in(-.33,.33):b.bar('stl',(x0,y+s,h0),(x1,y+s,h1),.04,.14);pole((x0,y+s,h0+1),(x1,y+s,h1+1),.02,5)
    for i in range(n):k=(i+.5)/n;b.bx('stl',(x0+(x1-x0)*k,y,h0+(h1-h0)*k+.05),(.24,.64,.035))
stairs(8.3,.1,6.1,1.95,-.35);stairs(6.1,1.95,8.3,3.9,.45);stairs(8.3,3.9,6.1,5.85,-.35);stairs(6.1,5.85,5.0,7.45,.45)
for x,h,w in((5.9,1.95,.8),(8.45,3.9,.5),(5.9,5.85,.8)):b.bx('plk',(x,.05,h),(w,1.5,.05),tint=(.75,.7,.62))
b.bx('plk',(5.1,.05,7.55),(1.4,1.55,.05),tint=(.75,.7,.62))
b.tint=(.05,.05,.05);b.grid('plain',[[V((4.62+.95*i/6,-.83+.05*math.sin(i*1.9+j*.4),1.1+7.3*j/14)) for j in range(15)] for i in range(7)]);b.grid('plain',[[V((4.62+.95*i/6,-.82+.05*math.sin(i*1.9+j*.4),1.1+7.3*j/14)) for j in range(15)] for i in range(7)],flip=True)
# the bridge to the top hatch
b.tint=(.78,.78,.76);hx=rad(7.6)+.02
for y in(-.36,.36):
    b.bar('alu',(hx,y,7.5),(4.4,y,7.5),.05,.14);pole((hx+.35,y,8.45),(4.4,y,8.45),.018,5)
    for i in range(6):x=hx+.35+(4.05-hx)*i/5;pole((x,y,7.5),(x,y,8.45),.014,4);pole((x,y,7.5),(min(4.4,x+.55),y,8.45),.01,4) if i<5 else None
b.bx('alu',((hx+4.4)/2,0,7.55),(4.4-hx,.7,.04))
b.bx('pnt',(hx+.03,-.62,8.45),(.1,.55,1.8),tint=(.8,.82,.84));b.bx('blk',(hx-.06,0,8.45),(.2,.62,1.7),tint=(.3,.25,.22))
b.tint=(.6,.6,.6);pole((5.3,-.6,7.6),(5.3,-.6,11.6),.03,6);b.tint=(1,1,1);b.lathe('red',(5.3,-.6,11.6),(0,0,1),[(0,0),(0,.05),(.14,.05),(.2,0)],8)
b.tint=(.1,.1,.1)
for k,y in enumerate((-.4,.1,.4)):b.tube('blk',[(hx+.1+(4.3-hx)*i/12,y,7.45-(.9+.5*k)*4*(i/12)*(1-i/12)) for i in range(13)],.016,4)
b.tint=(.35,.35,.35);b.rod('stl',(8.6,-.75,5.9),(12.6,-1.6,0),.008,4);b.rod('stl',(8.6,.85,5.9),(12.6,1.8,0),.008,4)
for p in((12.6,-1.6),(12.6,1.8)):b.bx('pnt',(p[0]-.9,p[1]*.93,1.35),(.3,.02,.34),tint=(.8,.05,.03))
b.bx('pnt',(-1.9,-1.9,.25),(1.0,.35,.5),tint=(.85,.62,.05));b.bx('pnt',(1.7,-2.1,.25),(1.6,.35,.5),tint=(.85,.62,.05))
done(b,'raygun-gothic-rocketship')
