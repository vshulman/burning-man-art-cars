# Acme Muffineering cupcake cars (Lisa Pongrace, Greg Solberg and friends, since 2004): six of the ones in one playa photo. +x forward, +z up, metres.
# About 4 ft across the tin; proportions from a straight side view: tin top 1.08, tin foot .80, tin height .56, fur 1.50 across.
from lib2 import *
from mathutils import noise
random.seed(12); W1=(1,1,1)
M.update(cuptin=mat('cuptin',tex='cuptin_c.jpg',rough=.42,metal=.55),cupvin=mat('cupvin',tex='cupvin_c.jpg',nor='cupvin_n.jpg',rough=.33),cuppile=mat('cuppile',tex='cuppile_c.jpg',nor='cuppile_n.jpg',rough=.95),cupfur=mat('cupfur',(1,1,1),.8,0),cupcloth=mat('cupcloth',(1,1,1),.82,0),cupface=mat('cupface',(1,1,1),.6,0),cupwire=mat('cupwire',(.8,.8,.78),.4,0,emit=(1,.42,.12)))
lin=lambda *c:tuple((x/255/12.92 if x/255<=.04045 else ((x/255+.055)/1.055)**2.4) for x in c)
UP=.045; HX=-.10 # the driver sits a little behind the middle
class Cup:
    def __init__(s,k): s.b=B2(); s.k=k; s.o=V((random.uniform(0,50),7*k,3))
    def nz(s,p,f): return noise.noise(V(p)*f+s.o)
    def tin(s):
        b=s.b; n=44; R=lambda t:.445+.130*t; b.tint=rr(.92,1.05),rr(.92,1.05),rr(.92,1.03); b.tint=tuple(min(1,x) for x in b.tint); P=[];U=[]
        for i in range(4*n):
            a=2*pi*i/(4*n); q=(i%4); w=(0,.5,1,.5)[q]; r=[]; u=[]
            for t in(0,.5,1): d=.030+.022*t; rad=R(t)-d+2*d*w-.0; r.append(V((rad*math.cos(a),rad*math.sin(a),.014+.648*t+(.012*w if t==1 else 0)))); u.append((i/(4*n)*3+.13*s.k,t*.5+.21*s.k))
            P.append(r); U.append(u)
        P2=[]; U2=[]
        for i in range(2*n): P2+=[P[2*i]]; U2+=[U[2*i]]
        P2.append(P2[0]); U2.append([(x+3,y) for x,y in U2[0]]); b.grid('cuptin',P2,U2,flip=False,smooth=False)
        b.tint=(.10,.10,.10); b.lathe('dark',(0,0,.030),(0,0,1),[(0,0),(0,.39),(.02,.39),(.02,0)],24)
        b.tint=(.35,.35,.36)
        for x,y in((.21,.17),(.21,-.17),(-.21,.17),(-.21,-.17)): b.tint=(.05,.05,.05); b.lathe('rubber',(x,y-.03,.10),(0,1,0),[(0,.05),(0,.085),(.01,.10),(.05,.10),(.06,.085),(.06,.05)],16); b.tint=(.4,.4,.4); b.lathe('steel',(x,y-.02,.10),(0,1,0),[(0,0),(0,.05),(.04,.05),(.04,0)],12)
    def shell(s,m,prof,tint,lump=.02,lf=2.2,droop=0,seg=48,uvk=2.2,tintv=.06): # rings from the hole outwards and down; prof (radius,height)
        b=s.b; n=seg; pr=cat([(r,z) for r,z in prof],3); pr=[(r,z+UP) for r,z in pr]; s.S=[]; U=[]; G=[]; L=0; last=None
        for j,(r,z) in enumerate(pr):
            w=min(1,max(0,(r-.2)/.45)); ox=HX*(1-w)**1.3; row=[]; u=[]
            if last: L+=math.hypot(r-last[0],z-last[1])
            last=(r,z)
            for i in range(n+1):
                a=2*pi*(i%n)/n; c,s_=math.cos(a),math.sin(a); d=s.nz((c*r,s_*r,z),lf)*lump; f=min(1,j/2); dz=-droop*max(0,s.nz((c*1.2,s_*1.2,9),1.7))*max(0,(r-.45)/.3) if droop else 0
                row.append(V((ox+c*(r+d*f),s_*(r+d*f),z+d*.8*f+dz))); u.append((i/n*2*pi*.6*uvk/2,L*uvk))
            G.append(row); U.append(u)
        b.tint=tint; b.grid(m,G,U,flip=True); s.G=G; return G
    def at(s,ang,t): # a point on the last shell: t 0 hole .. 1 end ; returns position and outward normal
        G=s.G; n=len(G[0])-1; j=min(len(G)-2,max(0,int(t*(len(G)-1)))); f=t*(len(G)-1)-j; i=ang/(2*pi)%1*n; i0=int(i); g=i-i0
        q=lambda jj,ii:G[jj][ii%n]; P=(q(j,i0)*(1-g)+q(j,i0+1)*g)*(1-f)+(q(j+1,i0)*(1-g)+q(j+1,i0+1)*g)*f
        du=q(j,i0+1)-q(j,i0); dv=q(j+1,i0)-q(j,i0); N=du.cross(dv); N=N.normalized() if N.length>1e-9 else V((0,0,1)); N=-N if N.dot(P-V((0,0,.75)))<0 else N; return P,N
    def tufts(s,num,t0,t1,ln,w,col,dark,hang=.7): # hair: bent three-sided locks that stand out and hang down
        vs=[];fs=[];cols=[];b=s.b; groups={}
        for k in range(num):
            t=t0+(t1-t0)*(k+.5)/num if False else random.uniform(t0,t1); a=random.uniform(0,2*pi); P,N=s.at(a,t); out=(N+V((0,0,-hang))+V((rr(-.45,.45),rr(-.45,.45),rr(-.3,.3)))).normalized(); l=ln*rr(.7,1.25); tip=P+N*l*.45+out*l*.75; mid=P+N*l*.42+out*l*.22; sd=out.cross(N); sd=sd.normalized() if sd.length>1e-6 else V((1,0,0)); up=sd.cross(out).normalized(); ww=w*rr(.7,1.3)
            q=random.random(); tq=round(q*5)/5; c=tuple(dark[i]+(col[i]-dark[i])*tq for i in range(3)); A=[P-N*.01+sd*ww,P-N*.01-sd*ww,P-N*.01+up*ww*.8]; Bm=[mid+sd*ww*.75,mid-sd*ww*.75,mid+up*ww*.6]; g=groups.setdefault(c,([],[])); o=len(g[0]); g[0].extend(A+Bm+[tip])
            for i in range(3): j=(i+1)%3; g[1].append((o+i,o+j,o+3+j,o+3+i)); g[1].append((o+3+i,o+3+j,o+6))
        for c,(v,f) in groups.items():
            b.tint=c; # faces outward
            ff=[]
            for q in f:
                ctr=sum((v[i] for i in q),V((0,0,0)))/len(q); o=7*(q[0]//7); ax=(v[o]+v[o+1]+v[o+2])/3; ax2=v[o+6]; e=(ax2-ax); h=max(0,min(1,(ctr-ax).dot(e)/e.length_squared)); nn=(v[q[1]]-v[q[0]]).cross(v[q[2]]-v[q[0]]); ff.append(q if nn.dot(ctr-ax-e*h)>0 else tuple(reversed(q)))
            b.add('cupfur',v,ff,[(0,0)]*len(v))
    def ball(s,m,P,N,r,tint,sq=.75,n=12,wr=0): # stuffed ball or button sitting on the surface
        s.b.tint=tint; pr=[(-.25*r,.80*r),(0,.97*r),(.25*r*sq,r),(.55*r*sq,.86*r),(.85*r*sq,.52*r),(.98*r*sq,.2*r),(r*sq,0)]; s.b.lathe(m,P,N,pr,n)
    def head(s,skin,shirt,hair=None,glass=True,z=1.35):
        b=s.b; c=V((HX-.02,0,z)); b.tint=shirt; b.lathe('cupcloth',(HX-.02,0,1.045),(0,0,1),[(0,.222),(.07,.218),(.115,.16),(.145,.075),(.15,0)],16)
        b.tint=skin; b.lathe('cupface',(HX-.03,0,1.145),(.08,0,1),[(0,.062),(.12,.055)],12)
        G=[]
        for i in range(11):
            ph=pi*i/10; r=math.sin(ph); h=math.cos(ph); row=[]
            for j in range(18):
                a=2*pi*j/18; x,y=math.cos(a)*r,math.sin(a)*r; k=1-.22*max(0,-h)**1.2; fx=.098 if x>0 else .108; px=x*fx*k+(.012*max(0,-h) if x>0 else 0); nose=.024*max(0,1-abs(a if a<pi else a-2*pi)/.35)*max(0,1-abs(h+.12)/.22); row.append(c+V((px+nose,y*.078*k,h*.122)))
            G.append(row)
        b.grid('cupface',G,close_v=True,flip=True)
        if hair:
            b.tint=hair; b.lathe('cuppile',c+V((-.018,0,-.05)),(0,0,1),[(0,.088),(.05,.100),(.12,.095),(.17,.05),(.18,0)],14)
        if glass:
            b.tint=(.012,.012,.014)
            for y in(-1,1): b.grid('dark',[[c+V((.092+q,y*(.036+dy),.012+dz)) for dy,dz in((-.030,.020),(.034,.022),(.036,-.006),(.016,-.024),(-.014,-.022),(-.030,-.004))] for q in(-.004,.012)],close_v=True,flip=y<0); b.add('dark',[c+V((.104,y*(.036+dy),.012+dz)) for dy,dz in((-.030,.020),(.034,.022),(.036,-.006),(.016,-.024),(-.014,-.022),(-.030,-.004))],[tuple(range(6)) if y<0 else tuple(range(5,-1,-1))]); b.tube('dark',[c+V((.100,y*.068,.026)),c+V((.0,y*.083,.022))],.004,5)
            b.tube('dark',[c+V((.103,-.012,.024)),c+V((.103,.012,.024))],.004,5)
            b.tint=tuple(x*.55 for x in skin); b.tube('cupface',[c+V((.090,-.022,-.066)),c+V((.097,0,-.064)),c+V((.090,.022,-.066))],.0045,5)
        return c+V((-.012,0,.045))
    def brim(s,m,c,r,tint,wav=.02,th=.008,cr=.092,ch=.10,crown=None): # wide hat: brim and crown
        b=s.b; f=lambda a:wav*math.sin(2*a+.6)+wav*.4*math.sin(3*a); n=24; R=[(cr*.98,.02,0),(cr*1.25,.012,.2),(r*.85,-.006,.8),(r,-.014,1),(r,-.014-th,1),(cr,-.0,0)]
        b.tint=tint; b.grid(m,[[c+V((math.cos(a)*q,math.sin(a)*q*.94,h+f(a)*k)) for a in np.linspace(0,2*pi,n,endpoint=False)] for q,h,k in R],close_v=True,flip=False)
        if crown is not False: b.tint=crown or tint; b.lathe(m,c+V((0,0,.005)),(0,0,1),[(0,cr*1.02),(ch*.6,cr*.98),(ch*.92,cr*.80),(ch,cr*.4),(ch,0)],20)
cups=[]
def spots(c,num,t0,t1,gap,seed): # scattered by hand: random places that keep a distance
    q=random.Random(seed); o=[]
    for _ in range(6000):
        a,t=q.uniform(0,2*pi),q.uniform(t0,t1); P,N=c.at(a,t)
        if all((P-x[0]).length>gap for x in o): o.append((P,N))
        if len(o)==num: break
    return o
SK=[lin(214,160,130),lin(228,178,150),lin(222,170,142),lin(232,184,158),lin(206,152,120),lin(224,174,146)]
FURP=[(.60,.85),(.685,.83),(.745,.775),(.755,.70),(.725,.61),(.64,.545),(.50,.535)]
DOME=[(.225,1.06),(.245,1.115),(.34,1.13),(.48,1.075),(.61,.985),(.70,.895),(.738,.825),(.722,.780),(.62,.79)]
WHOLE=[(.225,1.06),(.25,1.12),(.34,1.135),(.49,1.085),(.63,.99),(.715,.885),(.745,.77),(.725,.65),(.66,.565),(.50,.545)]
# 0 ---------------- chocolate, shaggy brown cake, white loops of icing, patent leather cap
c=Cup(0); c.tin(); c.shell('cuppile',FURP,lin(44,28,18),.02,3); c.tufts(3900,.34,.98,.088,.0050,lin(84,53,34),lin(36,22,14),1.25); c.shell('cupvin',DOME,lin(54,27,28),.022,3.2,droop=.09,uvk=1.5)
b=c.b; pts=[]
for k in range(5):
    t=.20+.118*k; P,N=c.at(.05*(-1)**k+.12,t); r=.100; e=V((0,1,0)); f=N.cross(e).normalized(); e=f.cross(N).normalized(); b.tint=lin(240,238,232); b.tube('cupcloth',[P+N*(.024+.012*math.sin(a+.5))+e*math.cos(a)*r+f*math.sin(a)*r for a in np.linspace(0,2*pi,22,endpoint=False)],.0205,8,closed=True)
h=c.head(SK[0],lin(150,140,100)); c.brim('cupcloth',h,.185,lin(226,220,204),.022,crown=lin(226,220,204)); b.tint=lin(46,28,27); q=h+V((-.01,0,.085)); b.lathe('cupvin',q,(-.10,0,1),[(-.005,.10),(0,.135),(.03,.158),(.075,.150),(.11,.10),(.122,.04),(.124,0)],22); b.lathe('cupvin',q+V((-.012,0,.12)),(-.1,0,1),[(0,.022),(.02,.026),(.036,.012),(.038,0)],10)
cups.append(c)
# 1 ---------------- blueberry muffin, golden plush, stuffed denim berries, straw hat with a berry
c=Cup(1); c.tin(); c.shell('cuppile',WHOLE,lin(218,172,106),.045,2.4,uvk=3); c.tufts(2300,.06,.98,.030,.0075,lin(234,194,130),lin(206,158,92),.35)
for a,t in((.35,.36),(-.5,.52),(1.2,.50),(2.1,.36),(2.7,.62),(3.6,.42),(4.5,.60),(5.2,.38),(.45,.78),(1.75,.80),(3.2,.82),(5.75,.80),(4.2,.30),(5.0,.84)): P,N=c.at(a,t); c.ball('cupcloth',P+N*.012,N,.078*rr(.9,1.08),lin(62,104,144),.72,16)
h=c.head(SK[1],lin(60,40,60)); c.brim('cupcloth',h,.205,lin(206,164,104),.014,crown=lin(206,164,104)); c.ball('cupcloth',h+V((0,0,.115)),V((0,0,1)),.115,lin(64,108,150),.95,18); cups.append(c)
# 2 ---------------- pink frosting with pastel marshmallows on cream plush, soft pink hat
c=Cup(2); c.tin(); c.shell('cuppile',FURP,lin(228,216,196),.02,3,uvk=3); c.tufts(700,.34,.97,.018,.010,lin(236,226,208),lin(206,192,170),.4); c.shell('cupcloth',DOME,lin(226,176,206),.03,3,droop=.12)
PA=[lin(170,176,220),lin(232,150,180),lin(200,172,214),lin(236,226,170),lin(176,214,206)]
for k,(P,N) in enumerate(spots(c,24,.16,.70,.15,4)): e=V((rr(-1,1),rr(-1,1),rr(-.2,.2))); e=(e-N*e.dot(N)).normalized(); c.b.tint=PA[k%5]; l=.082; c.b.lathe('cupcloth',P+N*.022-e*l/2,e,[(0,0),(.002,.020),(.008,.025),(l-.008,.025),(l-.002,.020),(l,0)],10)
h=c.head(SK[2],lin(120,30,40),hair=lin(70,50,36)); c.b.tint=lin(228,150,186); c.brim('cuppile',h,.165,lin(232,170,200),.012,th=.03,crown=lin(236,196,214)); cups.append(c)
# 3 ---------------- chocolate chip muffin, curly tan, crinkled dark chips, brown cowboy hat
c=Cup(3); c.tin(); c.shell('cuppile',WHOLE,lin(176,122,74),.05,2.6,uvk=2.4); c.tufts(1300,.08,.97,.020,.012,lin(192,138,88),lin(160,108,64),.2)
for a,t in((.1,.40),(.75,.60),(1.6,.42),(2.3,.68),(3.1,.38),(3.9,.62),(4.7,.44),(5.5,.66),(1.2,.84),(4.35,.84),(5.05,.28),(2.75,.86),(6.1,.82)):
    P,N=c.at(a,t); c.b.tint=lin(40,32,32); e=N.orthogonal().normalized(); f=N.cross(e); G=[]
    for r,z in((.080,-.02),(.084,.012),(.066,.040),(.036,.054),(.0,.058)): G.append([P+N*(z+.008*math.sin(i*2.6+a*9+r*60))+(e*math.cos(2*pi*i/12)+f*math.sin(2*pi*i/12))*r*(1+.14*math.sin(i*3.7+a*5)) for i in range(12)])
    c.b.grid('cupvin',G,close_v=True,flip=False)
h=c.head(SK[3],lin(70,46,90),hair=lin(110,40,70)); c.brim('cupcloth',h,.20,lin(112,70,42),.045,cr=.095,ch=.125,crown=lin(104,64,38)); cups.append(c)
# 4 ---------------- lime frosting with purple and green spots on cream plush, black hat
c=Cup(4); c.tin(); c.shell('cuppile',FURP,lin(226,216,194),.02,3,uvk=3); c.tufts(700,.34,.97,.018,.010,lin(236,228,208),lin(204,192,168),.4); c.shell('cupcloth',DOME,lin(150,196,82),.032,3.2,droop=.10)
for k,(P,N) in enumerate(spots(c,24,.16,.72,.15,5)): c.b.tint=(lin(128,70,140),lin(96,158,62),lin(150,96,160))[k%3]; c.b.lathe('cupcloth',P-N*.004,N,[(0,.050),(.014,.050),(.020,.040),(.022,0)],14)
h=c.head(SK[4],lin(40,40,44)); c.brim('cupcloth',h,.165,lin(38,40,42),.016,crown=lin(34,36,38)); cups.append(c)
# 5 ---------------- turquoise frosting with bright candies on cream plush, straw hat
c=Cup(5); c.tin(); c.shell('cuppile',FURP,lin(230,220,200),.02,3,uvk=3); c.tufts(700,.34,.97,.018,.010,lin(238,230,212),lin(206,194,172),.4); c.shell('cupcloth',DOME,lin(84,184,196),.03,3,droop=.16)
CA=[lin(230,60,60),lin(244,206,60),lin(238,238,232),lin(60,120,210),lin(80,180,90),lin(238,130,50),lin(222,90,160)]
for k,(P,N) in enumerate(spots(c,52,.12,.70,.085,6)): c.ball('cupvin',P+N*.008,N,.021,CA[k%7],1.2,9)
h=c.head(SK[5],lin(90,60,50),hair=lin(120,84,50)); c.brim('cupcloth',h,.165,lin(196,158,104),.022,crown=lin(190,150,98)); cups.append(c)
O=bpy.data.objects
for i,c in enumerate(cups):
    b=c.b; b.tint=W1; b.tube('cupwire',[V((math.cos(a)*.60,math.sin(a)*.62,.575)) for a in np.linspace(0,2*pi,40,endpoint=False)],.005,5,closed=True)
    if i: empty(f'cup_{i}',(-1.9*i,.5*(-1)**i,0)); b.make(f'cupc{i}',parent=O[f'cup_{i}'])
    else: b.make('body')
empty('steer',(.18,0,1.0)); empty('head_L',(.72,.12,.80)); empty('head_R',(.72,-.12,.80))
for n,x,y in(('FL',.27,.30),('FR',.27,-.30),('RL',-.27,.30),('RR',-.27,-.30)): empty('wheel_'+n,(x,y,.10))
t={}
for o in sc.objects:
    if o.type=='MESH': o.data.calc_loop_triangles(); k=o.name; t[k]=t.get(k,0)+len(o.data.loop_triangles)
print('TRIS',sum(t.values()),{k:v for k,v in t.items() if v>2000}); bpy.ops.wm.save_as_mainfile(filepath='out/cupcake_raw.blend')
