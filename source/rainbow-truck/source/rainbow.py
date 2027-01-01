# The rainbow truck: a small flatbed lorry between two cloth rainbows, clouds at their feet. Metres, +x forward, +y left, +z up.
# Shape read off one photograph of the right side. The left side is a mirror of it; front, back, cab inside and the roof deck are in no photo and stay plain.
from kit import *
from mathutils.geometry import tessellate_polygon
ss=lambda a,b,x:min(1,max(0,(x-a)/(b-a)))
YE=(.87,.645,.30); YD=(.71,.52,.24); BK=(.014,.014,.016); D1=(.10,.095,.09)
M.update(rbwcloth=mat('rbwcloth',tex='rbwcloth_c.png',nor='rbwcloth_n.jpg',rough=.72),rbwcloud=mat('rbwcloud',tex='rbwcloud_c.png',rough=.42),rbwblk=mat('rbwblk',(1,1,1),.93,0,nor='canvas_n.jpg'),rbwhem=mat('rbwhem',(1,1,1),.8,0,nor='canvas_n.jpg'),
 rbwled=mat('rbwled',(.9,.85,.75),.3,0,emit=(1,1,1)),rbwlamp=mat('rbwlamp',(.85,.86,.86),.12,.1,emit=(1,1,1)),rbwamb=mat('rbwamb',(.55,.17,.03),.35,0,emit=(1,.4,.05)),rbwpaint=mat('rbwpaint',tex='rbwpaint_c.jpg',nor='rbwpaint_n.jpg',rough=.55),rbwply=mat('rbwply',tex='wood_c.jpg',nor='wood_n.jpg',rough=.75),rbwcush=mat('rbwcush',(1,1,1),.8,0,nor='canvas_n.jpg'),rbwrub=mat('rbwrub',(1,1,1),.9,0))
CX,CZ,R=-.13,.765,4.145; ED=np.load('out/rbw_edges.npy'); th2x=lambda d:(178-d)/173*1400; rad=lambda row:R+.15-row*.003819
rng=np.random.default_rng(5); ph=rng.uniform(0,6.28,(3,6))
RIB=[153,133,114,94,75,55,36,17]
def hole(rings): # flat shape with holes -> triangles
    V2=[V((p[0],p[1],0)) for r in rings for p in r]; return V2,tessellate_polygon([[V((p[0],p[1],0)) for p in r] for r in rings])
def plate(b,m,rings,y,out,uv=None): # out = -1 faces -y, +1 faces +y
    P_,F=hole(rings); vs=[V((p.x,y,p.y)) for p in P_]; fs=[]
    for f in F:
        n=(vs[f[1]]-vs[f[0]]).cross(vs[f[2]]-vs[f[0]]); fs.append(tuple(f) if n.y*out>0 else tuple(f[::-1]))
    b.add(m,vs,fs,[uv(p.x,p.z) for p in vs] if uv else [(p.x*2,p.z*2) for p in vs],smooth=False)
def wall(b,m,r,y0,y1,out=True,uv=None): # edge strip of a flat shape
    n=len(r); c=np.mean(r,0); P_=[[V((p[0],y,p[1])) for y in(y0,y1)] for p in r]; A=sum(r[i][0]*r[(i+1)%n][1]-r[(i+1)%n][0]*r[i][1] for i in range(n)); fl=(A>0)==(y1>y0)
    b.grid(m,P_,[[(i*.05,0),(i*.05,.3)] for i in range(n)],close_u=True,flip=fl if out else not fl,smooth=False)
# ================================================================ the two rainbows
b=H(); NT=232; TH=np.linspace(177.2,4.6,NT); NR=12
def prof(d): x=th2x(d); return rad(np.interp(x,ED[:,0],ED[:,1])),rad(np.interp(x,ED[:,0],ED[:,2]))
def bil(d,t): # how far the cloth stands off the frame: pulled tight at the ribs, loose between them
    i=min(abs(d-r) for r in RIB); q=math.sin(math.pi*min(1,i/10)/2); return .004+.020*q*math.sin(math.pi*min(1,max(0,t)))+.005*math.sin(d*.9+ph[0][0]+t*3)*q+.003*math.sin(d*2.3+ph[0][1]-t*5)
for sd in(-1,1):
    b.tint=(1,1,1); G_=[];U=[];Bk=[];O_=[];I_=[];IL=[]
    for d in TH:
        ro,ri=prof(d); c,s_=math.cos(math.radians(d)),math.sin(math.radians(d)); g=[];u=[];bk=[]; ux=th2x(d)/1400
        for j in range(NR+1):
            t=j/NR; r=ro+(ri-ro)*t; g.append(V((CX+c*r,sd*(1.005+bil(d,t)),CZ+s_*r))); row=(R+.15-r)/.003819; u.append((ux,1-(row-26)/336))
        for j in range(5): r=ro+(ri-ro)*j/4; bk.append(V((CX+c*r,sd*(.965-.5*bil(d,j/4)),CZ+s_*r)))
        G_.append(g);U.append(u);Bk.append(bk); q=lambda r,y:V((CX+c*r,sd*y,CZ+s_*r)); w=.006*math.sin(d*1.7+ph[1][0])+.004*math.sin(d*4.1)
        O_.append([g[0],q(ro+.006,.985),q(ro+.004,.94+w),q(ro-.004,.88+w)]); I_.append([g[-1],q(ri-.005,.985),q(ri-.002,.955+w)])
    b.grid('rbwcloth',G_,U,flip=sd<0)
    b.tint=BK; b.grid('rbwblk',Bk,[[(i*.11,j*.6) for j in range(5)] for i in range(NT)],flip=sd>0)
    b.tint=(.52,.51,.54); b.grid('rbwhem',O_,[[(i*.11,j*.1) for j in range(4)] for i in range(NT)],flip=sd>0); b.tint=(.60,.59,.63); b.grid('rbwhem',I_,[[(i*.11,j*.1) for j in range(3)] for i in range(NT)],flip=sd<0)
    # frame: two hoops and a rib every twenty degrees
    b.tint=BK
    for k in(0,1): b.tube('dark',[V((CX+math.cos(math.radians(d))*(prof(d)[k]+(-.05,.05)[k]),sd*.925,CZ+math.sin(math.radians(d))*(prof(d)[k]+(-.05,.05)[k]))) for d in TH[::6]],.02,6)
    for r in RIB+[172,8]: p,q=prof(r); c,s_=math.cos(math.radians(r)),math.sin(math.radians(r)); b.tube('dark',[V((CX+c*a,sd*.925,CZ+s_*a)) for a in(p-.05,q+.05)],.018,6)
b.tint=BK
for r in(172,153,8): p,q=prof(r); a=(p+q)/2; c,s_=math.cos(math.radians(r)),math.sin(math.radians(r)); b.tube('dark',[V((CX+c*a,y,CZ+s_*a)) for y in(-.925,.925)],.022,6)
for sd in(-1,1): # held by the chassis: hidden behind the clouds in the photo
    b.bar((-2.75,sd*.42,.66),(-3.75,sd*.9,.80),.05,m='dark'); b.bar((2.35,sd*.42,.60),(3.45,sd*.9,.80),.05,m='dark')
b.make('rainbow')
# ================================================================ clouds
CL=pickle.load(open('out/rbw_clouds.pkl','rb')); b=H(); SZ=2.0
LED=dict(rear=(((240,745,445,815),),((470,60,620,110),(480,790,545,840),(785,820,845,860),(180,170,215,215),(70,440,100,480))),front=(((420,100,640,175),(680,790,890,850)),((160,90,345,350),(680,130,735,165),(985,265,1030,305),(1060,555,1095,590),(610,825,660,875))))
import sys; sys.path.insert(0,'/tmp/r')
S_=123.5; an=math.atan(.095); wp=lambda p:np.array([((p[0]-1087)*math.cos(an)+(p[1]-660)*math.sin(an))/S_,-(-(p[0]-1087)*math.sin(an)+(p[1]-660)*math.cos(an))/S_])
px_=lambda q:(1087+q[0]*S_*math.cos(an)+q[1]*S_*math.sin(an),660+q[0]*S_*math.sin(an)-q[1]*S_*math.cos(an))
def walk(r,st,off): # points every st metres along a ring, moved off metres outwards
    r=np.array(r); n=len(r); A=sum(r[i][0]*r[(i+1)%n][1]-r[(i+1)%n][0]*r[i][1] for i in range(n)); sg=1 if A>0 else -1; out=[];k=0.
    for i in range(n):
        a,c=r[i],r[(i+1)%n]; L=np.hypot(*(c-a)); d=(c-a)/max(L,1e-9); nn=np.array([d[1],-d[0]])*sg
        while k<L: out.append((a+d*k+nn*off,nn)); k+=st
        k-=L
    return out
for i,n in enumerate(('rear','front')):
    c=CL[n]; inn,out,ce=c['inner'],c['outer'],c['c']; cr=((525,410),(1395,495))[i]
    uv=lambda x,z:((((x-ce[0])/SZ+.5)+i)/2,(z-ce[1])/SZ+.5)
    for sd in(-1,1):
        Y=lambda a:sd*a
        mid=np.array([p*.5+q*.5 for p,q in zip(out,[min(inn,key=lambda e:np.hypot(*(e-o))) for o in out])])
        b.tint=(1,1,1); plate(b,'rbwcloud',[mid],Y(1.105),sd,uv)
        b.tint=(.62,.61,.60) if n=='front' else (.16,.155,.15); wall(b,'rbwhem',out,Y(1.03),Y(1.105)); b.tint=BK; plate(b,'rbwblk',[out],Y(1.03),-sd)
        b.tint=(.024,.024,.026); plate(b,'rbwrub',[out,inn],Y(1.150),sd); wall(b,'rbwrub',out,Y(1.125),Y(1.150)); wall(b,'rbwrub',inn,Y(1.118),Y(1.150),out=False)
        b.tint=(.5,.5,.5); plate(b,'rbwrub',[out,mid],Y(1.122),-sd)
        b.tint=(1,1,1)
        for ring_,off,ys,box in((inn,-.008,(1.110,1.118),LED[n][0]),(out,.007,(1.112,1.124),LED[n][1])):
            for p,nn in walk(ring_,.042,off):
                q=px_(p); q=((q[0]-cr[0])*5,(q[1]-cr[1])*5)
                if any(a<=q[0]<=c_ and e<=q[1]<=f for a,e,c_,f in box): b.box('rbwled',(p[0],Y(sum(ys)/2),p[1]),(.011,.012,.011),None,.003)
b.make('clouds')
# ================================================================ lorry: frame, axles, tank
b=H(); b.tint=D1
for s in(1,-1):
    b.box('steel',(-.1,s*.38,.66),(5.25,.065,.17)); 
    for x in(1.70,-1.80): # leaf springs
        for k in range(4): b.tube('steel',[V((x+u*(.52-.09*k),s*.47,.44+.10*u*u-.022*k)) for u in np.linspace(-1,1,7)],.016,4)
        b.bar((x-.5,s*.44,.56),(x-.5,s*.44,.66),.05,m='steel'); b.bar((x+.5,s*.44,.56),(x+.5,s*.44,.66),.05,m='steel')
for x in(-2.6,-1.3,-.3,.7,1.9): b.box('steel',(x,0,.66),(.08,.74,.12))
b.tube('steel',[(-1.80,-.75,.385),(-1.80,.75,.385)],.055,10); b.lathe('steel',(-1.80,0,.385),(1,0,0),[(-.17,0),(-.17,.07),(-.10,.15),(.0,.18),(.10,.14),(.2,.06),(.2,0)],16); b.tube('steel',[(1.70,-.74,.385),(1.70,.74,.385)],.045,8); b.tube('steel',[(-1.62,0,.42),(.8,0,.60)],.04,8)
b.box('dark',(1.35,0,.62),(1.0,.55,.40)) # underside of the engine
b.tube('rust',[(.9,.30,.50),(-.9,.30,.46),(-1.2,.62,.52),(-2.3,.62,.50)],.035,8); b.tint=(.5,.4,.33); b.tube('rust',[(-.1,.30,.48),(-.7,.30,.465)],.085,12)
# black tank with straps
b.tint=(.05,.052,.055); pr=[(a*.5,c) for a,c in((-.42,-.14),(-.42,.14),(-.34,.21),(.34,.21),(.42,.14),(.42,-.14),(.34,-.21),(-.34,-.21))]
for x0,x1 in((-.43,.69),): L=[[V((x,-.73+p*1.0,.50+q)) for p,q in pr] for x in(x0,x0+.02,x1-.02,x1)]; L[0]=[V((x0,-.73+p*.93,.50+q*.93)) for p,q in pr]; L[-1]=[V((x1,-.73+p*.93,.50+q*.93)) for p,q in pr]; b.grid('rbwpaint',L,close_v=True,smooth=False,flip=True); b.fan('rbwpaint',L[0],(.1,-.73,.5)); b.fan('rbwpaint',L[-1],(.1,-.73,.5))
b.tint=(.12,.11,.10)
for x in(-.26,.44): b.tube('steel',[V((x,-.73+p*1.04,.50+q*1.04)) for p,q in pr],.011,4,closed=True); b.bar((x,-.55,.72),(x,-.40,.72),.05,.03,m='steel'); b.lathe('steel',(x,-.92,.27),(0,0,-1),[(0,.0),(0,.025),(.05,.025),(.05,0)],8)
b.tint=(.2,.2,.2); b.lathe('steel',(.02,-.86,.71),(0,-.25,1),[(0,.055),(.03,.055),(.035,.045),(.035,0)],14)
# round air filter
b.tint=(.17,.165,.155); b.lathe('matte',(1.00,-.60,.56),(0,-1,0),[(0,0),(0,.13),(.26,.13),(.28,.145),(.30,.14),(.30,.118),(.285,.11),(.295,.085),(.283,.075),(.293,.05),(.283,.04),(.30,.03),(.30,0)],24)
# generator hanging in its yellow frame
b.tint=(.028,.028,.030); b.box('rbwrub',(-.80,-.74,.455),(.44,.42,.38),None,.05); b.tint=(.06,.06,.065); b.box('rbwrub',(-.80,-.955,.53),(.33,.02,.13),None,.015); b.tint=(.02,.02,.02)
for k in range(5): b.box('rbwrub',(-.80,-.962,.335+k*.022),(.30,.012,.008),None,.002)
b.tint=(.10,.10,.10); b.tube('rbwrub',[(-.95,-.80,.64),(-.93,-.80,.69),(-.67,-.80,.69),(-.65,-.80,.64)],.014,6); b.tint=(.35,.02,.02); b.box('rbwrub',(-1.00,-.958,.56),(.03,.012,.05)); b.tint=(.4,.4,.38); b.lathe('steel',(-.90,-.965,.53),(0,-1,0),[(0,.022),(.008,.022),(.008,0)],10); b.lathe('steel',(-.72,-.965,.55),(0,-1,0),[(0,.018),(.008,.018),(.008,0)],10)
b.tint=YD
for x in(-1.20,-.49):
    for y in(-.96,-.52): b.tube('rbwpaint',[(x,y,.80),(x,y,.19)],.014,6)
    b.tube('rbwpaint',[(x,-.97,.20),(x,-.50,.20)],.014,6)
for y in(-.96,-.52): b.tube('rbwpaint',[(-1.21,y,.20),(-.48,y,.20)],.015,6)
b.box('rbwpaint',(-.845,-.74,.215),(.70,.44,.012)); b.tint=(.22,.05,.06); b.tube('rbwrub',[(-1.19,-.965,.62),(-.9,-.975,.645),(-.49,-.965,.60)],.008,5)
# tail: cross member, lamps, mudflaps, hanging wires
b.tint=(.085,.07,.06); b.box('steel',(-2.62,0,.63),(.34,1.72,.20)); b.box('steel',(-2.78,0,.58),(.06,1.90,.09)); b.tint=(.05,.05,.05)
for s in(1,-1):
    b.tint=(.045,.045,.045); b.grid('rbwrub',[[V((-2.235-.035*t*t-.0,s*y,.74-.65*t)) for y in(.62,1.0)] for t in np.linspace(0,1,7)]); b.grid('rbwrub',[[V((-2.243-.035*t*t,s*y,.74-.65*t)) for y in(1.0,.62)] for t in np.linspace(0,1,7)])
    b.tint=(1,1,1); b.box('red',(-2.815,s*.72,.585),(.012,.16,.055))
b.tint=(.04,.04,.04); b.tube('rbwrub',[(-2.62,-.93,.74),(-2.60,-.95,.45),(-2.66,-.95,.22),(-2.78,-.95,.17),(-2.84,-.95,.30),(-2.85,-.96,.62),(-2.87,-.97,1.05)],.006,5); b.tint=(.7,.7,.7); b.tube('rbwrub',[(-2.90,-.99,1.22),(-2.95,-.99,1.05),(-2.88,-.99,.86)],.004,4)
for z in(1.17,1.24): b.box('rbwrub',(-2.875,-.985,z),(.05,.035,.055))
# ================================================================ yellow bed
b.tint=YD; b.box('rbwpaint',(-.885,0,1.125),(3.86,1.94,.05)); b.tint=(.10,.09,.08); b.box('steel',(-.885,0,1.06),(3.7,1.7,.08))
for x in np.linspace(-2.6,.9,8): b.box('steel',(x,0,.93),(.06,1.9,.18))
SX_=[(-2.765,.05),(-2.15,.03),(-2.105,.03),(-1.52,.035),(-.905,.05),(-.54,.03),(-.245,.03),(-.195,.03),(.38,.035),(.985,.04)]
for s in(1,-1):
    y=.975*s; b.tint=YE
    b.box('rbwpaint',(-.885,y,1.00),(3.84,.016,.34)); b.box('rbwpaint',(-.885,y+s*.012,1.172),(3.86,.046,.034),None,.008)
    for z,h in((1.062,.026),(.915,.028)): b.box('rbwpaint',(-.885,y+s*.014,z),(3.84,.022,h),None,.006)
    for x,w_ in SX_: b.box('rbwpaint',(x,y+s*.012,1.035),(w_,.024,.25),None,.006)
    b.box('rbwpaint',(-.885,y+s*.006,.832),(3.84,.02,.105),None,.006)
    for i in range(127): # raised pattern of the tread plate
        for j in range(3):
            x=-2.78+i*.030+(j%2)*.015; z=.800+j*.030; q=.35*(1 if (i+j)%2 else -1); a=V((math.cos(q+.785),0,math.sin(q+.785)))*.014; e=V((-math.sin(q+.785),0,math.cos(q+.785)))*.0045; c=V((x,y+s*.0165,z)); k=V((0,s*.0028,0)); f=[(0,1,4),(1,2,4),(2,3,4),(3,0,4)]; vs=[c+a,c+e,c-a,c-e,c+k]
            n_=(vs[1]-vs[0]).cross(vs[4]-vs[0]); b.add('rbwpaint',vs,f if n_.y*s>0 else [q_[::-1] for q_ in f],[(p.x*.8,p.z*.8) for p in vs],smooth=False)
    b.tint=YD
    for x in(-2.125,-.22,.965): b.tube('rbwpaint',[(x,s*1.006,1.165),(x+.01,s*1.012,.80),(x+.015,s*1.012,.34)],.011,6); b.box('rbwpaint',(x,s*1.002,1.09),(.035,.03,.05)); b.box('rbwpaint',(x,s*1.002,.90),(.03,.03,.04))
    b.box('rbwpaint',(-.905,s*1.004,.88),(.05,.02,.04)); b.tint=(.30,.24,.13)
    for x,z in((-2.45,.985),(-.68,.985)): b.lathe('steel',(x,y+s*.008,z),(0,s,0),[(0,.010),(.006,.010),(.006,0)],8)
    for dx in(-.03,.03):
        for dz in(-.02,.02): b.lathe('steel',(-1.44+dx,y+s*.014,.835+dz),(0,s,0),[(0,.005),(.005,.005),(.005,0)],6)
    b.tint=(.07,.06,.05)
    for x in(-2.71,.83): b.lathe('rbwrub',(x,y+s*.012,.835),(0,s,0),[(0,.052),(.018,.052),(.022,.046),(.016,.040)],18); b.tint=(1,1,1); b.lathe('rbwamb',(x,y+s*.026,.835),(0,s,0),[(-.004,.041),(.006,.036),(.012,.02),(.014,0)],16); b.tint=(.07,.06,.05)
b.tint=YE; b.box('rbwpaint',(1.065,0,.985),(.05,1.96,.42)); b.box('rbwpaint',(-2.83,0,1.00),(.03,1.94,.36))
for z in(1.17,1.06,.9): b.box('rbwpaint',(-2.85,0,z),(.02,1.94,.03))
b.tint=(.02,.02,.021); b.tube('rbwrub',[(-1.13,-.80,1.16),(-1.09,-.96,1.205),(-1.04,-1.012,1.19),(-1.02,-1.020,1.02),(-1.04,-1.022,.85),(-1.06,-1.015,.62),(-1.17,-1.0,.40),(-1.15,-.97,.27),(-.95,-.95,.24)],.013,6)
b.make('bed')
# ================================================================ lower room and roof deck
b=H(); b.tint=YE
for s in(1,-1):
    b.bar((-1.955,s*.93,1.15),(-1.955,s*.93,2.64),.05,m='rbwpaint'); b.bar((.995,s*.93,1.15),(.995,s*.93,2.64),.05,m='rbwpaint')
    b.box('rbwpaint',(-.11,s*.965,2.758),(3.86,.05,.062),None,.008); b.box('rbwpaint',(-.11,s*.935,2.672),(3.70,.03,.11),None,.006); b.box('rbwpaint',(-.48,s*.945,2.628),(2.97,.045,.022),None,.005)
    b.tint=(.45,.36,.18)
    for x in np.linspace(-1.9,1.65,14): b.lathe('steel',(x,s*.991,2.758),(0,s,0),[(0,.008),(.005,.007),(.006,0)],8)
    b.tint=YE
b.box('rbwpaint',(-2.02,0,2.74),(.04,1.9,.08)); b.box('rbwpaint',(1.80,0,2.745),(.04,1.9,.07)); b.tint=YD; b.box('rbwpaint',(-.11,0,2.765),(3.80,1.9,.03)); b.tint=(.16,.13,.08)
for x in np.linspace(-1.7,1.6,7): b.box('steel',(x,0,2.70),(.05,1.84,.09))
# inside wall, brown boards with a window gap at the back
b.tint=(.20,.125,.065)
def wallp(x0,x1,z0,z1,y=.885): b.box('rbwply',((x0+x1)/2,y,(z0+z1)/2),(x1-x0-.004,.018,z1-z0-.004),None,.003)
wallp(-1.93,-1.55,1.15,1.70); wallp(-1.93,-1.55,2.42,2.64); wallp(-1.55,-.70,1.15,2.64); wallp(-.70,.15,1.15,2.64); wallp(.15,.97,1.15,2.64)
b.tint=(.30,.22,.11); 
for x in(-1.55,-.70,.15): b.box('rbwply',(x,.868,1.9),(.05,.02,1.46),None,.004)
b.tint=(.19,.19,.20); G_=[[V((.985-.05*abs(math.sin(i*.55)),-.90+i*.046,1.48+(2.12-1.48)*t)) for t in np.linspace(0,1,5)] for i in range(14)]; b.grid('rbwcush',G_); b.grid('rbwcush',[r[::-1] for r in G_]) # grey curtain next to the cab
b.tint=(.115,.113,.118); L=[[V((.97+.075*math.cos(a)*(1+.10*math.sin(3*a+z*4)),-.86+.075*math.sin(a)*(1+.10*math.cos(4*a)),z)) for a in np.linspace(0,2*pi,13)[:-1]] for z in np.linspace(1.50,2.13,7)]; b.grid('rbwcush',L,close_v=True,flip=True)
b.tint=(.05,.045,.04); b.box('rbwply',(1.02,0,1.9),(.02,1.84,1.46))
# benches and cushions
def cush(c,sz,col,puff=.02):
    b.tint=col; x,y,z=[q/2 for q in sz]; n=10; P_=[]; K=[-1,-.985,-.94,-.82,-.5,0,.5,.82,.94,.985,1]
    for i in range(n+1):
        r=[]
        for j in range(n+1): u,v=K[i],K[j]; e=(1-u**10)*(1-v**10); r.append(V(c)+V((u*x*(1-.02*(1-e)),v*y*(1-.02*(1-e)),-z+2*z*max(0,e)**.3+puff*e-.004*math.sin(u*9+v*4)*e)))
        P_.append(r)
    b.grid('rbwcush',P_,flip=False)
def bench(x0,x1,y0,y1,z1,z0=1.15,col=YE): b.tint=col; b.box('rbwpaint',((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(x1-x0,y1-y0,z1-z0),None,.008)
BR=(.155,.085,.055); PE=(.56,.30,.17)
bench(-1.92,-.62,-.72,-.22,1.42); cush((-1.27,-.47,1.445),(1.32,.53,.07),BR,.01)
bench(-.02,.12,-.72,.1,1.55); cush((-.27,-.45,1.27),(.50,.50,.22),PE); bench(.60,.97,-.74,-.2,1.47); cush((.42,-.44,1.58),(.92,.50,.13),PE); bench(.12,.60,-.60,-.2,1.47)
bench(-1.5,.9,.35,.84,1.42,col=YD); cush((-.3,.60,1.46),(2.38,.50,.09),BR,.012); cush((-.3,.80,1.72),(2.3,.10,.40),(.13,.075,.05),0)
b.tint=(.018,.026,.048); b.box('rbwrub',(-2.38,-.52,1.33),(.86,.62,.34),None,.03); b.tint=(.028,.038,.065); b.box('rbwrub',(-2.38,-.52,1.515),(.90,.66,.03),None,.01)
# handrails
b.tint=YE
for z in(1.81,1.65): b.tube('rbwpaint',[(-1.93,-.93,z+.012),(.33,-.93,z)],.013,6)
b.tube('rbwpaint',[(.33,-.93,1.82),(.33,-.93,1.15)],.014,6); b.tube('rbwpaint',[(-1.33,-.93,1.83),(-1.33,-.93,1.15)],.012,6)
b.tube('rbwpaint',[(.56,-.935,1.78),(.79,-.935,1.78),(.79,-.935,1.15)],.012,6); b.tube('rbwpaint',[(.56,-.935,1.64),(.80,-.935,1.64)],.011,6); b.tube('rbwpaint',[(.56,-.935,1.78),(.56,-.935,1.15)],.011,6)
# roof deck: yellow box with a brown top, loudspeakers, posts, boards
bench(-1.31,-.05,-.86,-.30,3.19,2.78); b.tint=(.28,.17,.11); b.box('rbwply',(-.68,-.58,3.205),(1.30,.60,.03)); cush((-.68,-.58,3.255),(1.28,.58,.06),BR,.008)
b.tint=(.5,.36,.2)
for k in range(3): b.bar((-.94+k*.06,-.16+k*.02,2.9),(-.80+k*.22,-.12,3.50-.02*k),.055,.02,m='rbwply')
b.box('rbwply',(-.60,-.11,3.47),(.66,.02,.07)); b.tint=(.33,.32,.33); b.box('rbwply',(-1.52,-.40,2.96),(.24,.3,.34)); b.tint=(.17,.11,.07); b.box('rbwply',(-1.78,-.45,2.90),(.25,.35,.24))
for x0,x1 in((-.02,.39),(.41,.82)):
    b.tint=(.030,.030,.032); b.box('rbwrub',((x0+x1)/2,-.42,3.13),(x1-x0,.46,.70),None,.012); b.tint=(.012,.012,.013); b.box('rbwrub',((x0+x1)/2,-.655,3.11),(x1-x0-.05,.012,.58),None,.004)
    b.tint=(.05,.05,.055)
    for z,r in((2.98,.145),(3.31,.07)): b.lathe('rbwrub',((x0+x1)/2,-.662,z),(0,-1,0),[(0,r),(.006,r),(.008,r*.92),(.002,r*.85),(-.0,r*.3),(.004,r*.2),(.006,0)],20)
b.tint=(1,1,1)
for x in(.21,.67): b.lathe('rbwlamp',(x,-.70,3.22),(0,-1,0),[(0,.014),(.008,.012),(.012,0)],10); 
b.tint=(.05,.05,.05); b.tube('dark',[(.0,-.69,3.235),(.82,-.69,3.235)],.008,5)
b.tint=(.30,.30,.31)
for x in(.93,1.03): b.tube('steel',[(x,-.52,2.78),(x,-.52,3.42)],.022,8)
b.tube('steel',[(.93,-.52,3.25),(1.03,-.52,3.25)],.012,6); b.tint=(.028,.028,.03); b.box('rbwrub',(1.30,-.25,3.00),(.40,.42,.44),None,.02); b.box('rbwrub',(1.66,-.82,2.825),(.17,.12,.07),None,.02)
b.tint=(.022,.022,.024)
for x0,x1,z0,z1 in((-.04,.82,2.78,3.52),(.93,1.50,2.78,3.34),(.82,.93,3.12,3.36)): b.box('rbwrub',((x0+x1)/2,.58,(z0+z1)/2),(x1-x0-.01,.46,z1-z0),None,.015)
# electric box and white cable under the front end of the beam
b.tint=(.30,.31,.33); b.box('matte',(1.345,-.945,2.655),(.17,.06,.10),None,.008); b.tint=(.07,.07,.07); b.tube('rbwrub',[(1.22,-.955,2.70),(1.22,-.96,2.60),(1.27,-.96,2.555),(1.36,-.96,2.575)],.007,5)
b.tint=(.62,.62,.60); b.tube('rbwrub',[V(p) for p in((1.40,-.965,2.61),(1.43,-.985,2.50),(1.47,-.99,2.36),(1.54,-.992,2.24),(1.63,-.992,2.20),(1.72,-.992,2.24),(1.765,-.99,2.36),(1.775,-.985,2.55),(1.79,-.985,2.73))],.007,6); b.bar((1.47,-.975,2.555),(1.63,-.975,2.60),.02,.012,m='rbwrub')
# four whips with black balls
for x,z,dx,y in((-2.02,5.33,-.06,-.80),(-.78,5.26,-.02,-.80),(-.09,5.21,-.01,-.80),(1.34,5.22,-.02,-.80)): b.tint=(.05,.05,.05); b.tube('steel',[(x+dx,y,2.79 if -2<x<1.7 else 3.2),(x,y,z)],[.007,.004],5); b.lathe('rbwrub',(x,y,z+.012),(0,0,1),[(-.026,0),(-.018,.018),(0,.026),(.018,.018),(.026,0)],10)
b.make('deck')
# ================================================================ cab under black cloth
b=H(); TP=[(1.00,2.60),(1.40,2.615),(1.76,2.60),(1.90,2.45),(2.02,2.28),(2.27,2.00),(2.47,1.60),(2.58,1.20),(2.62,.80),(2.62,.47)]
top=PchipInterpolator([p[0] for p in TP[:-1]],[p[1] for p in TP[:-1]]); fx=PchipInterpolator([p[1] for p in TP[::-1][:7]],[p[0] for p in TP[::-1][:7]])
def bot(x):
    a=abs(x-1.70); 
    if a<.475: return max(.47,.385+math.sqrt(.475**2-a*a))
    return .80 if x<1.13 else .47
xs=sorted(set([1.0,1.06,1.129,1.131,1.18]+[1.70+.475*math.sin(t) for t in np.linspace(-pi/2,pi/2,23)]+[1.2245,2.1755]+list(np.linspace(2.2,2.62,12))+[2.6]))
def fold(x,z): return .010*math.sin(x*9+z*1.3+1)+.006*math.sin(x*17-z*3)+.008*math.sin(z*5+x*3)*ss(1,1.3,x)
for s in(1,-1):
    P_=[];U=[]
    for x in xs:
        z0,z1=bot(x),float(top(min(x,2.6199))); z1=max(z1,z0+.02); r=[]
        for t in np.linspace(0,1,15): z=z0+(z1-z0)*t; r.append(V((x,s*(.955+fold(x*(1 if s<0 else 1.07),z)*(1-ss(.9,1,t)*.8)),z)))
        P_.append(r);U.append([(p.x*2.2,p.z*2.2) for p in r])
    b.tint=(.0125,.0135,.0185); b.grid('rbwblk',P_,U,flip=s<0); b.tint=(.02,.02,.02); b.grid('rbwblk',[[p-V((0,s*.012,0)) for p in r] for r in P_],U,flip=s>0)
# its front: the same cloth across, open at the windscreen (not seen in the photo)
pf=[V((x,0,float(top(x)))) for x in np.linspace(1.0,1.9,6)]+[V((float(fx(z)),0,z)) for z in(2.30,2.16,2.06,1.9,1.75,1.6,1.46,1.3,1.1,.9,.7,.55,.47)]
yy=[-.955,-.90,-.80,-.55,-.3,0,.3,.55,.80,.90,.955]; k0=next(i for i,p in enumerate(pf) if p.z<2.07); k1=next(i for i,p in enumerate(pf) if p.z<1.47)
F_=[[p+V((-.03*(1 if abs(y)>.93 else 0)+.006*math.sin(y*7+i),y,0)) for y in yy] for i,p in enumerate(pf)]; ms=lambda i,j:not(k0<=i<k1 and 2<=j<8)
b.tint=(.0125,.0135,.0185); b.grid('rbwblk',F_,[[(y*2.2,i*.25) for y in yy] for i in range(len(pf))],flip=False,mask=ms); b.tint=(.02,.02,.02); b.grid('rbwblk',[[p-V((.012,0,.006)) for p in r] for r in F_],flip=True,mask=ms)
A=F_[k0];C_=F_[k1]; b.tint=(.02,.02,.022); b.tube('rbwrub',[A[2],A[5],A[8],C_[8],C_[5],C_[2]],.016,6,closed=True); b.tube('rbwrub',[A[2].lerp(C_[2],.02)*.5+A[8].lerp(C_[8],.02)*.5,A[2].lerp(C_[2],.98)*.5+A[8].lerp(C_[8],.98)*.5],.008,5)
b.tint=(1,1,1); b.grid('glass',[[A[2]-V((.02,0,0)),A[8]-V((.02,0,0))],[C_[2]-V((.02,0,0)),C_[8]-V((.02,0,0))]])
# plain lamps, bumper and step
b.tint=(.05,.05,.05); b.box('matte',(2.50,0,.43),(.16,1.86,.17),None,.02)
for s in(1,-1):
    b.tint=(.06,.06,.06); b.lathe('matte',(2.60,s*.68,.76),(1,0,0),[(0,.11),(.045,.11),(.05,.10),(.035,.092)],20); b.tint=(1,1,1); b.lathe('rbwlamp',(2.625,s*.68,.76),(1,0,0),[(0,.092),(.010,.07),(.016,.035),(.018,0)],18)
    b.tint=(.05,.05,.05); b.tube('steel',[(2.10,s*.80,.36),(2.35,s*.84,.28),(2.40,s*.84,.38)],.014,6); b.box('steel',(2.42,s*.86,.30),(.10,.08,.14)); b.tube('steel',[(2.62,s*.90,.36),(2.70,s*.95,.24),(2.90,s*.95,.26)],.010,5)
    for x in(1.16,): b.box('rbwrub',(x,s*.78,.60),(.05,.34,.36))
    b.grid('rbwrub',[[V((1.70+.47*math.cos(t),s*y,.385+.47*math.sin(t))) for y in(.95,.58)] for t in np.linspace(.15,pi-.1,14)],flip=s<0)
# inside: floor, seats, dashboard
b.tint=(.06,.06,.06); b.box('dark',(1.75,0,.98),(1.4,1.84,.04)); b.tint=(.05,.05,.055); b.box('matte',(2.28,0,1.24),(.30,1.72,.20),None,.03); b.box('matte',(2.23,.42,1.365),(.17,.36,.06),None,.02)
for y in(.42,-.10,-.55): b.tint=(.07,.07,.08); b.box('rbwcush',(1.42,y,1.16),(.46,.40,.14),None,.04); b.box('rbwcush',(1.17,y,1.47),(.13,.40,.56),Matrix.Rotation(.12,3,'Y'),.04)
b.tint=(.09,.09,.09)
for y in(.34,.50): b.lathe('dark',(2.143,y,1.365),(-1,0,0),[(0,.032),(.006,.032),(.006,0)],14)
b.make('cab')
# steering wheel
st=empty('steer',(2.02,.42,1.42)); s=H(); s.tint=(.05,.05,.05); ax=V((-.50,0,.866)); s.lathe('rbwrub',(0,0,0),ax,[(.016*math.sin(a),.205+.014*math.cos(a)) for a in np.linspace(0,2*pi,9)],28); s.lathe('rbwrub',(0,0,0),ax,[(-.03,.03),(-.01,.05),(.015,.045),(.02,0)],14); u=V((.866,0,.5)); 
for a in(.5,2.64,4.71): d=u*math.sin(a)+V((0,1,0))*math.cos(a); s.bar(d*.03,d*.20,.03,.012,m='rbwrub',up=ax)
s.make('steer_w',parent=st); b=H(); b.tint=(.05,.05,.05); b.tube('dark',[V((2.02,.42,1.42))-ax*.02,V((2.02,.42,1.42))-ax*.42],.022,8); b.make('col')
# ================================================================ wheels
def whl(name,x,y,R_,W,rim,rear):
    e=empty('wheel_'+name,(x,y,R_)); w=H(); sd=1 if y>0 else -1; a=(0,sd,0); h=W/2
    w.tint=(3.2,3.0,2.7); w.lathe('rubber',(0,0,0),a,[(-h*.8,R_*.60),(-h,R_*.70),(-h*1.02,R_*.84),(-h*.86,R_*.965),(-h*.4,R_),(h*.4,R_),(h*.86,R_*.965),(h*1.02,R_*.84),(h*1.0,R_*.72),(h*.90,R_*.66),(h*.8,R_*.60)],40)
    for i in range(40):
        t=2*pi*i/40
        for q in(-1,1): w.box('rubber',(math.cos(t+q*.035)*R_*.990,q*W*.29,math.sin(t+q*.035)*R_*.990),(.018,W*.36,.036),Matrix.Rotation(-t,3,'Y')@Matrix.Rotation(q*.3,3,'X'),.003)
    w.tint=rim; rr_=R_*.62
    pr=[(h*.86,rr_),(h*.90,rr_*.97),(h*.84,rr_*.93),(h*.30,rr_*.88),(h*.05,rr_*.78),(h*.02,rr_*.55),(h*.10,rr_*.46),(h*.16,rr_*.44),(h*.85,rr_*.40),(h*.98,rr_*.34),(h*1.0,0)] if rear else [(h*.86,rr_),(h*.92,rr_*.97),(h*.84,rr_*.93),(h*.50,rr_*.90),(h*.55,rr_*.84),(h*.80,rr_*.62),(h*.86,rr_*.50),(h*.80,rr_*.42),(h*.74,rr_*.30),(h*.95,rr_*.27),(h*1.06,rr_*.20),(h*1.08,0)]
    w.lathe('rbwpaint',(0,0,0),a,pr,36); w.tint=(.01,.01,.01)
    for i in range(6): # slots
        t=i*pi/3+.3; c=V((math.cos(t),0,math.sin(t))); d=V((-math.sin(t),0,math.cos(t))); rs=rr_*(.70 if rear else .76); hh=h*(.05 if rear else .655); n=V((0,sd,0)); sl=.0 if rear else -1.0
        q=[c*(rs+.022*math.sin(k))+d*(.045*math.cos(k))+n*(hh+.006-(.022*math.sin(k))*(.9 if not rear else .1)) for k in np.linspace(0,2*pi,13)[:-1]]; w.fan('dark',q,(0,-sd*9,0))
    w.tint=(.30,.24,.18)
    for i in range(6): t=i*pi/3; w.lathe('steel',(math.cos(t)*rr_*(.56 if rear else .42),sd*h*(.03 if rear else .76),math.sin(t)*rr_*(.56 if rear else .42)),a,[(0,.015),(.022,.014),(.026,.008),(.026,0)],6)
    w.make('wheel_'+name,parent=e)
for n,x,y in(('FL',1.70,.80),('FR',1.70,-.80)): whl(n,x,y,.388,.215,(.66,.49,.20),False)
for n,x,y in(('RL',-1.80,.78),('RR',-1.80,-.78)): whl(n,x,y,.388,.235,(.40,.235,.145),True)
empty('head_L',(2.66,.68,.76)); empty('head_R',(2.66,-.68,.76))
print('TRIS',sum(len(p.vertices)-2 for o in sc.objects if o.type=='MESH' for p in o.data.polygons)); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('out/rainbow_raw.blend') if 'os' in globals() else __import__('os').path.abspath('out/rainbow_raw.blend'))
