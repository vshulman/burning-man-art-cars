from artlib import *
random.seed(3);b=A();RED=(.52,.018,.040);S=1.12
# the cloth: rings from the ground up over the shoulders, pulled tight to a neck, then the hood with its open face. Folds run down from the neck
K=[(0,1.30,.95,.55),(.25,1.48,1.10,.55),(.60,1.55,1.12,.55),(1.0,1.42,1.0,.55),(1.35,1.18,.82,.52),(1.62,.86,.64,.50),(1.80,.60,.52,.46),(1.95,.47,.47,.42),(2.2,.46,.48,.38),(2.5,.47,.50,.34),(2.75,.41,.44,.34),(2.92,.27,.30,.36),(3.0,.02,.02,.38)]
Q0=cat(K,24);ZZ=list(np.linspace(0,1.5,10))+[1.6,1.68,1.78,1.9,2.05,2.2,2.35,2.47,2.56,2.62,2.655,2.68,2.74,2.82,2.9,2.96,3.0];ZZ=ZZ if not FAR else [0,.3,.8,1.2,1.5,1.7,1.95,2.3,2.56,2.67,2.8,2.95,3];Q=[min(Q0,key=lambda q:abs(q[0]-z)) for z in ZZ];n=72 if not FAR else 18;random.seed(5);ph=[(random.randint(3,17),rr(0,6),rr(.3,1)) for _ in range(9)]
def rp(q,t):
    z,w,d,y=q;f=sum(a*(1-abs(math.sin((k*t+p+z*.5)/2))*2) for k,p,a in ph)/5;am=.075*sm(.2,1.5,z)*(1-sm(2.0,2.5,z)*.75)+.008;front=math.cos(t)
    r=1+am*f/max(w,.3);return V((math.sin(t)*w*r,y-math.cos(t)*d*r,z))*S
hw=lambda z:.36*max(0,1-((z-2.22)/.45)**2)**.5 if z>2.22 else .36*max(0,1-((z-2.22)/.70)**2)**.8  # half width of the face opening
G=[]
for q in Q:
    row=[];z,w,d,y=q;o=hw(z) if 1.53<z<2.67 else 0;t0=math.asin(min(.95,o/max(w,.05))) if o>0 else 0
    for i in range(n+1):
        u=i/n;t=t0+(2*pi-2*t0)*u;p=rp(q,t);
        if o>0:e=min(u,1-u);p.y+=-.07*math.exp(-(e*22)**2)*S  # the rim of the hood stands forward
        row.append(p)
    G.append(row)
for i in range(len(G)-1):
    b.tint=tuple(x*(1-.10*(i%2)*0) for x in RED);g=[G[i],G[i+1]]
b.tint=RED;b.grid('plain',G,flip=True);chk=G
# inside of the hood: darker, with the bent rods of the frame showing
b.tint=(.16,.010,.016);I=[[p.lerp(V((0,.38*S,p.z)),.07) for p in r] for r in G if 1.45*S<r[0].z<2.85*S];b.grid('plain',I,flip=False)
if not FAR:
    for r in I[::3]:b.tint=(.02,.018,.016);b.tube('blk',[p.lerp(V((0,.38*S,p.z)),.06) for p in r[4:-4:4]],.012,4,cap=False)
    m=len(I)
    for k in range(6,n-4,7):
        for s in(1,-1):
            q=[I[i][(k+s*i)%n].lerp(V((0,.38*S,I[i][0].z)),.07) for i in range(0,m,2)];b.tint=(.02,.018,.016);b.tube('blk',q,.008,3,cap=False)
# the lap: a red base, a seat of long pink fur, a chaise at one end that comes out towards you
def pil(x0,x1,y0,y1,z0,z1,r,col,m='plain'):
    P=[];nx=6;c=V(((x0+x1)/2,(y0+y1)/2,0));a,d=(x1-x0)/2,(y1-y0)/2
    def rg(z,k):return[V((c.x+math.copysign(abs(math.cos(t))**.55,math.cos(t))*(a-k),c.y+math.copysign(abs(math.sin(t))**.55,math.sin(t))*(d-k),z)) for t in np.linspace(0,2*pi,25)]
    b.tint=col;b.grid(m,[rg(z0,0),rg(z1-r,0),rg(z1-r*.3,r*.3),rg(z1,r),rg(z1,a if a<d else d)],flip=True)
pil(-1.42,1.30,-1.35,.2,0,.42,.06,(.44,.05,.030))
FU=[];b_=[(-1.5,.55,-1.42,.15,.36,.66),(.35,1.32,-2.12,.15,.10,.86)]
for x0,x1,y0,y1,z0,z1 in b_:pil(x0,x1,y0,y1,z0,z1,.16,(.55,.10,.22))
def fur(p,nn,l):
    g=V((rr(-.35,.35),rr(-.35,.35),-.55));d=(nn*.8+g).normalized();s=d.cross(V((rr(-1,1),rr(-1,1),.2))).normalized();w=rr(.016,.030);wh=random.random()<.42;c0=(.50,.05,.17) if not wh else (.62,.16,.28);c1=(.70,.16,.34) if not wh else (.86,.66,.66);tip=p+d*l+V((0,0,-l*.35));o=len(b.p.get('plain',[[]])[0])
    for sg in(1,-1):
        b.tint=c0;b.add('plain',[p-s*w,p+s*w,p+d*l*.6+s*w*.6],[(0,1,2)[::sg]],None,False);k=len(b.t['plain']);b.t['plain'][k-1]=tuple((a+c)/2 for a,c in zip(c0,c1));b.tint=c1;b.add('plain',[p-s*w,p+d*l*.6+s*w*.6,tip],[(0,1,2)[::sg]],None,False);k=len(b.t['plain']);b.t['plain'][k-3]=c0;b.t['plain'][k-2]=tuple((a+c)/2 for a,c in zip(c0,c1))
nf=2300 if not FAR else 0
for i in range(nf):
    x0,x1,y0,y1,z0,z1=b_[i%2] if i%5 else b_[1];a,d=(x1-x0)/2,(y1-y0)/2;c=V(((x0+x1)/2,(y0+y1)/2,0))
    if random.random()<.45:p=V((rr(x0+.08,x1-.08),rr(y0+.08,y1-.1),z1-.01));nn=V((rr(-.3,.3),rr(-.6,.1),.8))
    else:
        t=rr(-pi,0) if random.random()<.8 else rr(0,2*pi);p=V((c.x+math.copysign(abs(math.cos(t))**.55,math.cos(t))*a*.99,c.y+math.copysign(abs(math.sin(t))**.55,math.sin(t))*d*.99,rr(z0+.05,z1-.05)));nn=V((math.cos(t),math.sin(t),.25))
    fur(p,nn.normalized(),rr(.10,.19))
done(b,'red-hood')
