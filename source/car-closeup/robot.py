from lib2 import *
random.seed(5)
M['woof']=mat('woof',tex='rhart_c.jpg',rough=.86); M['rhspk']=mat('rhspk',tex='rhart_c.jpg',rough=.8); M['rhflw']=mat('rhflw',tex='rhart_c.jpg',rough=.56,metal=.25); M['rhhorn']=mat('rhhorn',tex='rhart_c.jpg',rough=.7); M['rhcase']=mat('rhcase',tex='rhart_c.jpg',rough=.75); M['rhply']=mat('rhply',tex='wood_c.jpg',nor='wood_n.jpg',rough=.85); M['rhin']=mat('rhin',(1,1,1),.8,0,nor='paint_n.jpg'); M['rhled']=mat('rhled',(.9,.9,.9),.5,0); M['heart']=mat('heart',(.9,.9,.9),.3,0,emit=(1,.12,.5)); M['led']=mat('led',(.012,.012,.013),.55,0,emit=(0,0,0)); M['cloth']=mat('cloth',(1,1,1),.95,0,nor='canvas_n.jpg'); M['graf']=mat('graf',tex='rhart_c.jpg',rough=.6); M['graf_side']=mat('graf_side',tex='rhside_c.jpg',rough=.62); M['graf_rear']=mat('graf_rear',tex='rhrear_c.jpg',rough=.6)
X=lambda p:(672-p)/100; Z=lambda p:(915-p)/100
CRM=(.80,.72,.56); GR=(.36,.37,.39); DK=(.05,.05,.053); RSTY=(.30,.17,.12)
b=B2()
AT=lambda x,y:(x/1024,1-y/1024)   # a spot in the picture graf_c
def sheet(m,f,us,zs,holes,uv,flip=False,lowf=None): # a flat or bent painted sheet with rounded openings: f(u,z) gives the place in space
    def rnd_(u,w_):
        u0,u1,z0,z1,r_=w_[:5]; d_=min(u-u0,u1-u); k=r_-math.sqrt(max(0,r_*r_-(r_-d_)**2)) if d_<r_ else 0; return z0+k,z1-k
    B_=sorted({*us,*[p for w_ in holes for q in(0,.15,.4,1) for p in(w_[0]+w_[4]*q,w_[1]-w_[4]*q)]}); B_=[u for u in B_ if us[0]<=u<=us[-1]]
    for u0,u1 in zip(B_,B_[1:]):
        if u1-u0<1e-5: continue
        um=(u0+u1)/2; seg=[[zs[0]]*2]
        for w_ in sorted(holes,key=lambda q:q[2]):
            if w_[0]<um<w_[1]: p,q=rnd_(u0,w_),rnd_(u1,w_); seg+=[[p[0],q[0]],[p[1],q[1]]]
        seg.append([zs[-1]]*2)
        for a_,c_ in zip(seg[::2],seg[1::2]):
            v=[(u0,a_[0]),(u1,a_[1]),(u1,c_[1]),(u0,c_[0])]; b.add(m,[f(*p) for p in v],[(3,2,1,0) if flip else (0,1,2,3)],[uv(*p) for p in v],smooth=False)
def hoop(w_,o,k=6): # outline of a rounded opening, grown by o
    x0,x1,z0,z1,r_=w_[:5]; r_=r_+o; c=[(x1+o-r_,z0-o+r_,-pi/2),(x1+o-r_,z1+o-r_,0),(x0-o+r_,z1+o-r_,pi/2),(x0-o+r_,z0-o+r_,pi)]; return [(cx+r_*math.cos(a+j*pi/2/(k-1)),cz+r_*math.sin(a+j*pi/2/(k-1))) for cx,cz,a in c for j in range(k)]
# ---- bus shell: chassis, painted front with a split screen, open entry on the speaker side, a cab you can sit in
W=1.18; GRY=(.34,.35,.34); INR=(.46,.45,.38)
b.tint=DK; b.box('dark',(-.95,.06,1.9),(7.5,1.98,1.9)); b.box('dark',(0,0,.62),(8.5,1.7,.3)); b.tint=(.5,.45,.4); b.box('rust',(4.0,0,.55),(.7,2.0,.10))
Fx=4.43
def FP(y,z): # the front bends round at both edges and leans back a little above the screen
    k=max(0,abs(y)-1.03); a=min(k/.17,1)*pi/2; s_=1 if y>0 else -1; r=.17; return (Fx-r*(1-math.cos(a))-.05*max(0,z-2.6)-(.03*max(0,.9-z)), (y if k==0 else s_*(1.03+r*math.sin(a))), z)
fu=lambda y,z:(.5+(y+1.2)/2.4*.5,1-(3.44-z)*213/640)
SCR=(-1.03,1.03,1.44,2.50,.13); DST=(-.50,.46,2.74,3.00,.05); b.tint=(1,1,1)
ys=[-1.2,-1.17,-1.13,-1.08,-1.03,-.5,0,.5,1.03,1.08,1.13,1.17,1.2]
sheet('graf_rear',FP,ys,(.42,3.42),[SCR,DST],fu); sheet('rhin',lambda y,z:(FP(y,z)[0]-.03,FP(y,z)[1]*.985,z),ys,(.95,3.3),[SCR],lambda y,z:(y,z),flip=True)
b.grid('graf_rear',[[FP(y,3.42) for y in ys],[(FP(y,3.42)[0]-.12,y*.94,3.47) for y in ys]],[[fu(y,3.40) for y in ys]]*2,flip=True)
for w_,wd in((SCR,.045),(DST,.022)): # black rubber round the glass
    b.tint=(.55,.55,.55); G_=[[(FP(y,z)[0]+o,FP(y,z)[1],z) for y,z in hoop(w_,g)] for g,o in((wd,.002),(wd*.7,.016),(-.006,.012),(-.006,-.05))]; b.grid('rubber',G_,close_v=True,flip=False)
b.tint=(1,1,1)
for y0,y1 in((-1.02,-.02),(.02,1.02)): b.add('glass',[(Fx-.012,y0,1.45),(Fx-.012,y1,1.45),(Fx-.012,y1,2.49),(Fx-.012,y0,2.49)],[(0,1,2,3)],smooth=False)
b.tint=(.5,.5,.5); b.box('rubber',(Fx-.01,0,1.97),(.035,.045,1.06),bev=.01); b.tint=(.10,.09,.085); b.box('dark',(Fx-.06,-.02,2.87),(.02,.94,.24),bev=.004)
b.tint=(.5,.5,.5)
for s_ in(-1,1): # wipers hang from the top edge, as in the photo
    b.tube('steel',[(Fx+.02,s_*.52,2.50),(Fx+.05,s_*.20,2.10)],.008,5); b.tube('rubber',[(Fx+.045,s_*.205,2.34),(Fx+.045,s_*.195,1.84)],.010,5); b.lathe('steel',(Fx+.0,s_*.52,2.52),(1,0,0),[(0,.03),(.035,.03),(.045,.02),(.045,0)],10)
b.tint=(.62,.64,.62)
for y in(-.72,.72): b.lathe('chrome',(Fx-.01,y,.94),(1,0,0),[(0,.15),(.035,.15),(.045,.135),(.03,.118)],26); b.lathe('glow',(Fx,y,.94),(1,0,0),[(0,.118),(.022,.10),(.034,.05),(.036,0)],22); empty('head_'+('L' if y>0 else 'R'),(4.5,y,.92))
b.tint=(.55,.36,.32); b.box('rust',(Fx-.03,.05,.53),(.07,1.55,.17),bev=.01); b.tint=(.10,.09,.09); b.box('dark',(Fx+.008,.05,.53),(.01,1.40,.09),bev=.002)
b.tint=(.5,.42,.38); b.tube('steel',[(Fx,.05,.52),(Fx+.05,.05,.52),(Fx+.07,.12,.50),(Fx+.05,.19,.52),(Fx,.19,.52)],.016,6)
for y in(-1.02,1.02): b.tint=(.45,.06,.05); b.box('red',(Fx-.03,y*.93,1.27),(.03,.13,.09),bev=.01)
# mirror on a rusty arm
b.tint=(.62,.40,.30); b.tube('rust',[(4.38,1.2,2.45),(4.62,1.36,2.40),(4.62,1.36,2.05)],.012,5); b.tint=(.3,.3,.3); b.box('matte',(4.63,1.36,2.02),(.05,.17,.28),bev=.02); b.tint=(1,1,1); b.box('chrome',(4.603,1.36,2.02),(.004,.14,.25),bev=.001)
# speaker side: panel with the painted name, worn panels behind the boxes, drips over the wheel arch
def side(m,x0,x1,z0,z1,R,o=0): b.add(m,[(x0,W+.02+o,z0),(x1,W+.02+o,z0),(x1,W+.02+o,z1),(x0,W+.02+o,z1)],[(3,2,1,0)] if x0<x1 else [(0,1,2,3)],[AT(R[0],R[3]),AT(R[2],R[3]),AT(R[2],R[1]),AT(R[0],R[1])],smooth=False)
b.tint=(1,1,1); side('graf',4.26,3.02,2.60,3.44,(2,714,298,970),.02); side('graf',3.06,2.10,.95,1.47,(316,528,708,690)); side('graf',-3.20,-4.56,.45,3.42,(2,2,298,694))
b.tint=(.62,.42,.34); b.box('rust',(3.66,W+.02,2.60),(1.22,.07,.05),bev=.008); b.box('rust',(4.28,W+.0,1.9),(.06,.08,3.0),bev=.008); b.box('rust',(3.06,W+.02,1.7),(.05,.06,1.8),bev=.008)
for z in(.45,): b.box('rust',(3.67,W-.05,z),(1.20,.26,.05),bev=.008)
# entry: two steps, yellowed rail, folded door leaf
b.tint=(.42,.40,.37); b.box('matte',(3.66,.92,.55),(1.14,.52,.04)); b.box('matte',(3.66,.78,.75),(1.14,.28,.36)); b.tint=(.62,.58,.48); b.tube('steel',[(3.22,1.16,.62),(3.22,1.10,1.9),(3.22,.9,2.0)],.016,6)
b.tint=(.55,.57,.55); b.box('alu',(3.14,1.10,1.52),(.05,.26,1.92),bev=.012); b.tint=(1,1,1); b.add('glass',[(3.10,1.0,1.1),(3.10,1.2,1.1),(3.10,1.2,2.3),(3.10,1.0,2.3)],[(0,1,2,3)],smooth=False)
# ---- inside of the cab: floor, dusty cream walls, ceiling, the wall behind the driver with a narrow window
b.tint=(.34,.32,.29); b.box('matte',(3.60,-.12,.93),(1.60,1.72,.05)); b.tint=INR
b.add('rhin',[(2.86,-1.16,.95),(2.86,.98,.95),(2.86,.98,2.62),(2.86,-1.16,2.62)],[(0,1,2,3)],smooth=False); b.add('rhin',[(2.86,-1.16,2.60),(4.38,-1.16,2.60),(4.38,1.16,2.60),(2.86,1.16,2.60)],[(3,2,1,0)],smooth=False)
CW=(3.50,4.27,1.38,2.27,.12); sheet('rhin',lambda x,z:(x,-1.155,z),[2.86,3.2,3.9,4.38],(.95,2.62),[CW],lambda x,z:(x,z),flip=True)
b.tint=(.30,.30,.28); b.box('matte',(2.875,-.10,1.95),(.02,.94,.60),bev=.006); b.tint=(1,1,1); 
for z in(2.28,1.62): b.tint=(.40,.40,.37); b.box('alu',(2.89,-.1,z),(.03,1.0,.03),bev=.006)
b.tint=(.45,.43,.38)
for x in(3.3,3.85): b.box('matte',(x,0,2.585),(.05,2.3,.03),bev=.006)
b.tint=(.22,.20,.19); b.box('leather',(4.02,0,2.50),(.28,2.1,.03),bev=.012)          # sun blind shelf
# dash: a sloped board with the clocks in front of the driver, a shelf of things behind the glass
b.tint=(.62,.62,.58); P_=[(4.36,1.43),(4.10,1.45),(4.00,1.40),(3.97,1.24),(4.05,1.02),(4.05,.95)]; b.grid('matte',[[(x,y,z) for x,z in P_] for y in(-1.15,1.05)],flip=True,smooth=False)
b.add('matte',[(x,1.05,z) for x,z in P_]+[(4.36,1.05,.95)],[(6,5,4,3,2,1,0)],smooth=False)
b.tint=(1,1,1); q_=lambda y,t:(4.012-.035*t-.0,y,1.415-.155*t)
b.add('rhcase',[(3.992,-.98,1.405),(3.992,-.28,1.405),(3.962,-.28,1.245),(3.962,-.98,1.245)],[(0,1,2,3)],[AT(314,836),AT(610,836),AT(610,950),AT(314,950)],smooth=False)
rs_=random.Random(4)
for i,(y,c,h,r) in enumerate(((.20,(.30,.55,.45),.20,.03),(.34,(.75,.72,.66),.12,.045),(.55,(.25,.45,.55),.22,.028),(.72,(.55,.22,.18),.10,.05),(.92,(.70,.66,.50),.16,.035),(-.06,(.62,.60,.56),.10,.04))): b.tint=c; b.lathe('rhin',(4.22+rs_.uniform(-.05,.05),y,1.45),(0,0,1),[(0,r),(h*.68,r),(h*.82,r*.45),(h,r*.42),(h,0)],10)
b.tint=(.80,.78,.70); b.box('rhin',(4.2,.05,1.452),(.20,.28,.008),Matrix.Rotation(.3,3,'Z'),.002); b.tint=(.74,.70,.60); b.box('rhin',(4.16,-.42,1.462),(.18,.24,.025),Matrix.Rotation(-.2,3,'Z'),.003)
b.tint=(.10,.10,.10); b.box('matte',(4.05,.42,1.20),(.05,.30,.12),bev=.01); b.tube('rubber',[(4.03,.42,1.16),(3.9,.5,1.0),(3.95,.62,1.1)],.006,5)
st=empty('steer',(3.75,-.62,1.60)); w=B2(); ax=V((-.35,0,.93)).normalized(); w.torus('black',(0,0,0),ax,.25,.016,34,8); w.lathe('black',(0,0,0),ax,[(-.03,.06),(.02,.055),(.03,.03),(.03,0)],16); q=ax.orthogonal().normalized(); z=ax.cross(q)
for i in range(2): a=i*pi; w.tube('black',[(q*math.cos(a)+z*math.sin(a))*.04,(q*math.cos(a)+z*math.sin(a))*.25-ax*.0],[.018,.011],7)
w.tube('black',[z*.04,z*.25],[.018,.011],7)
w.make('steer',parent=st); b.tint=(1,1,1); b.tube('black',[(3.75,-.62,1.58),(3.98,-.62,1.0)],.035,9); b.tint=(1,.9,.8); b.box('leather',(3.28,-.62,1.28),(.48,.50,.13),bev=.05); b.box('leather',(3.02,-.62,1.66),(.12,.48,.66),bev=.05); b.tint=(.3,.3,.3); b.box('matte',(3.28,-.62,1.08),(.34,.34,.28),bev=.02); empty('seat',(3.35,-.62,2.02))
b.tint=(.35,.34,.32); b.tube('steel',[(3.55,-.30,.95),(3.50,-.28,1.5)],.010,6); b.tint=(.05,.05,.05); b.lathe('matte',(3.50,-.28,1.5),(-.1,.05,1),[(-.02,.012),(.0,.024),(.03,.024),(.045,0)],10)
# behind the boxes: cash machine, cables, meter, louvres
b.tint=(.34,.38,.42); b.box('matte',(-4.12,1.28,1.98),(.36,.16,.66),bev=.03); b.tint=(.62,.66,.66); b.box('matte',(-4.12,1.365,2.06),(.27,.02,.40),bev=.01); b.tint=(1,1,1); b.box('dark',(-4.12,1.378,2.16),(.17,.01,.12),bev=.003); b.tint=(.2,.2,.2)
for i in range(3): b.box('matte',(-4.16+i*.045,1.38,1.99),(.03,.012,.03),bev=.003)
b.tint=(.5,.5,.48); b.box('alu',(-3.62,1.25,1.62),(.30,.10,.30),bev=.02); b.tint=DK; b.box('matte',(-3.55,1.25,1.20),(.20,.12,.34),bev=.02)
for i in range(6): b.tint=(.16,.15,.14); b.box('matte',(-4.38,W+.045,.72+i*.06),(.34,.03,.028))
b.tint=(1,1,1)
for i in range(6): C=cat([(-3.4,1.24,2.66-.03*i),(-3.8+.05*i,1.30,2.44-.07*i),(-4.5,1.27,2.66)],6); b.tube('dark',[V(c) for c in C],.011,5)
for i in range(3): C=cat([(-3.62+.05*i,1.26,1.48),(-3.66+.08*i,1.33,1.0-.08*i),(-3.44,1.25,.62)],6); b.tube('dark',[V(c) for c in C],.010,5)
# ---- woofer wall: ten 15-inch pairs in worn black boxes, every cone with its own dust
WK=[]
def face(x,y,z,sy,r,c,R,prof,rot,n=28): # a driver whose picture is laid on from the front
    ro=[];uv=[]
    for h,q in prof: ro.append([V((x+r*q*math.cos(2*pi*j/n),y+sy*h,z+r*q*math.sin(2*pi*j/n))) for j in range(n)]); uv.append([AT(c[0]+R*q*math.cos(2*pi*j/n+rot),c[1]-R*q*math.sin(2*pi*j/n+rot)) for j in range(n)])
    b.grid('rhspk',ro[:6],uv[:6],close_v=True,flip=sy>0); b.grid('woof',ro[5:],uv[5:],close_v=True,flip=sy>0)
def woofer(x,y,z,sy,r=.285):
    k=random.random(); k2=random.random(); b.tint=tuple(.78+.34*k2 for _ in range(3)); c,R=(((440,128),126),((700,128),126))[k>.45]; rot=random.uniform(0,2*pi)
    face(x,y,z,sy,r,c,R,[(.0,1.045),(.020,1.035),(.022,.91),(.034,.875),(.030,.82),(.012,.785),(-.030,.60),(-.085,.34),(-.060,.325),(-.040,.20),(-.033,.02)],rot)
RO=lambda R,a,c_:[AT(R[0]+(R[2]-R[0])*a,R[1]+(R[3]-R[1])*c_)]
LID=(316,708,708,820)
def board(v,R,t): b.tint=t; b.add('rhcase',v,[(0,1,2,3)],[AT(R[0],R[3]),AT(R[2],R[3]),AT(R[2],R[1]),AT(R[0],R[1])],smooth=False)
def lidR(w): a=random.uniform(0,392-250*w/1.3); return (316+a,710,316+a+250*w/1.3,818)
def cab(x0,x1,z0,z1,sy,lid):
    cx=(x0+x1)/2; w=abs(x1-x0)-.03; y=sy*1.62; t_=random.uniform(.85,1.15); DB=(.105*t_,.108*t_,.112*t_); b.tint=DB; b.box('matte',(cx,sy*1.35,(z0+z1)/2),(w,.36,z1-z0-.03),bev=.025); b.box('matte',(cx,sy*1.50,z0+.02),(w,.24,.02)); b.box('matte',(cx,sy*1.50,z1-.02),(w,.24,.02))
    for x in(cx-w/2+.012,cx+w/2-.012): b.box('matte',(x,sy*1.50,(z0+z1)/2),(.024,.24,z1-z0-.04),bev=.006)
    for d in(-1,1):
        px,pz=cx+d*w*.245,(z0+z1)/2+.02; hw,hh=w*.248,(z1-z0)/2-.02; I=[];O=[]
        for k in range(32):
            t=k*2*pi/32; c_,s_=math.cos(t),math.sin(t); q=min(hw/max(abs(c_),1e-6),hh/max(abs(s_),1e-6)); I.append(V((px+c_*.27,y-sy*.03,pz+s_*.27))); O.append(V((px+c_*q,y-sy*.03,pz+s_*q)))
        b.tint=DB; b.grid('matte',[I,O],close_v=True,flip=sy<0,smooth=False)
    b.tint=(.15*t_,.15*t_,.15*t_)
    for x in(cx-w/2+.02,cx+w/2-.02): b.box('matte',(x,sy*1.64,(z0+z1)/2),(.035,.07,z1-z0-.03),bev=.010)
    for z in(z0+.02,z1-.02): b.box('matte',(cx,sy*1.64,z),(w,.07,.04),bev=.010)
    b.tint=(.02,.02,.02); b.box('dark',(cx,sy*1.60,z0+.075),(w-.08,.01,.075),bev=.002); b.tint=(.20,.20,.20)
    for i in range(7): b.box('matte',(cx-w/2+.05+i*(w-.10)/6,sy*1.625,z0+.075),(.018,.06,.08),bev=.004)
    for d in(-1,1): woofer(cx+d*w*.245,sy*1.605,(z0+z1)/2+.035,sy)
    if lid: # worn slanted lids
        s=lid; za=z1 if s>0 else z0; zb=za+s*.36; L_=(1.5,1.5,1.48) if s>0 else (.62,.62,.63)
        v=[(cx-w/2,sy*1.66,za),(cx+w/2,sy*1.66,za),(cx+w/2,sy*1.34,zb),(cx-w/2,sy*1.34,zb)]; v=v if sy*s<0 else [v[1],v[0],v[3],v[2]]; board(v,lidR(w),L_)
        b.tint=DB; e=[(cx-w/2,sy*1.66,za),(cx-w/2,sy*1.34,zb),(cx-w/2,sy*1.18,zb),(cx-w/2,sy*1.18,za)]; f=[(cx+w/2,q[1],q[2]) for q in e]; b.add('matte',e+f,[(0,1,2,3) if sy*s>0 else (3,2,1,0),(7,6,5,4) if sy*s>0 else (4,5,6,7),(1,5,6,2) if sy*s>0 else (2,6,5,1)],smooth=False)
        b.tint=(.24,.24,.24); b.box('matte',(cx,sy*1.655,za),(w+.01,.03,.03),bev=.008)
    b.tint=(.34,.33,.31)
    for x in(cx-w/2+.02,cx+w/2-.02):
        for z in(z0+.05,z1-.05): b.rivet('steel',(x,sy*1.676,z),(0,sy,0),.010)
for sy in(1,):
    e=[3.37,2.16,.90,-.40,-1.81,-3.23]
    for i in range(5): cab(e[i],e[i+1],1.48,2.27,sy,1)
    e=[2.16,.90,-.40,-1.81,-3.23]
    for i in range(4): cab(e[i],e[i+1],.62,1.41,sy,-1)
    b.tint=(.52,.36,.27)
    for i in range(4): b.box('rhply',((e[i]+e[i+1])/2,1.655,1.445),(abs(e[i+1]-e[i])-.06,.05,.055),bev=.006)   # scuffed wooden rail between the rows
    # the screen: fifteen dark grey panels side by side, leaning out
    y0,y1=1.36,1.72; x0,x1=X(355),X(1130); za,zb=2.66,3.50; n=15; b.tint=(1,1,1)
    for i in range(n):
        a,c=x0+(x1-x0)*i/n-.004,x0+(x1-x0)*(i+1)/n+.004; o=random.uniform(-.006,.006); v=[(a,sy*(y0+o),za),(c,sy*(y0+o),za),(c,sy*(y1+o),zb),(a,sy*(y1+o),zb)]; u=lambda k:(x0-k)/.84; b.add('rhled',v,[(0,1,2,3)],[(u(a),0),(u(c),0),(u(c),1),(u(a),1)],smooth=False)
    b.tint=(.09,.09,.09); b.add('matte',[(x0,sy*y0,za),(x0,sy*y1,zb),(x0,sy*1.15,zb),(x0,sy*1.15,za),(x1,sy*y0,za),(x1,sy*y1,zb),(x1,sy*1.15,zb),(x1,sy*1.15,za)],[(3,2,1,0),(4,5,6,7),(2,6,5,1),(4,7,3,0)],smooth=False)
    b.tint=(.5,.38,.32); b.tube('rust',[(x0,sy*(y0-.01),za-.02),(x1,sy*(y0-.01),za-.02)],.02,6); b.tube('rust',[(x0,sy*(y1-.02),zb+.02),(x1,sy*(y1-.02),zb+.02)],.02,6); b.tint=(1,1,1)
# ---- roof deck
b.tint=(1,.94,.84); b.box('rhply',(-.3,-.02,3.49),(9.1,3.44,.05),bev=.006); b.tint=(.62,.44,.36)
for sy in(1,):
    b.tube('rust',[(4.2,sy*1.45,3.86),(-4.8,sy*1.45,3.86)],.02,6); b.tube('rust',[(4.2,sy*1.45,3.68),(-4.8,sy*1.45,3.68)],.014,5)
    for i in range(11): b.tube('rust',[(4.2-i*.9,sy*1.45,3.46),(4.2-i*.9,sy*1.45,3.86)],.018,5)
RL=(.72,.50,.40); b.tint=RL; YR=-1.75
for x0,x1,zt in((4.22,-2.02,4.72),(-2.10,-4.82,4.55)):
    for z in(zt,(zt+3.5)/2,3.56): b.tube('rust',[(x0,YR,z),(x1,YR,z)],.021,6)
    n=max(2,round((x0-x1)/1.13))
    for i in range(n+1): x=x0+(x1-x0)*i/n; b.tube('rust',[(x,YR,3.46),(x,YR,zt)],.021,6)
b.tint=(1,1,1)
for x,zt in((4.22,4.72),(-4.82,4.55)):
    b.tint=RL
    for z in(zt,(zt+3.5)/2): b.tube('rust',[(x,YR,z),(x,.2,z)],.02,6)
    b.tube('rust',[(x,.2,3.46),(x,.2,zt)],.02,6); b.tint=(.62,.44,.36); b.tube('rust',[(x,.2,3.86),(x,1.45,3.86)],.02,6)
# scaffold cube
R_='rust'; b.tint=(.66,.42,.34); x0,x1=1.95,-1.15; Zt=5.72
C=[(x0,1.05),(x1,1.05),(x1,-1.05),(x0,-1.05)]
for x,y in C:
    b.tube(R_,[(x,y,3.5),(x,y,Zt)],.032,8); b.tube(R_,[(x+(.5 if x>0 else -.5)*1.0,y,3.5),(x,y,4.1)],.022,6)
for z in(Zt,Zt-.17,5.1): b.tube(R_,[(x,y,z) for x,y in C],.030,8,closed=True)
for x in(.9,-.1): b.tube(R_,[(x,-1.05,Zt),(x,1.05,Zt)],.026,7)
for sy in(-1,1): b.tube(R_,[(x0,sy*1.05,5.1),(1.2,sy*1.05,Zt)],.02,6); b.tube(R_,[(x1,sy*1.05,5.1),(-.4,sy*1.05,Zt)],.02,6)
for x in(1.95,-1.15):
    for y in(-1.05,1.05):
        pass; b.tint=(.66,.42,.34)
# dj table and gear
b.tint=(.80,.66,.52); b.box('rhply',(.40,.55,4.30),(2.3,.70,.06),bev=.01); b.tint=(.66,.42,.34)
for x in(-.65,1.45):
    for y in(.26,.84): b.tube('rust',[(x,y,3.5),(x,y,4.28)],.02,6)
b.tube('rust',[(-.65,.84,3.75),(1.45,.84,3.75)],.016,5); b.tint=(1,1,1)
for i in range(4):
    b.tint=(.07,.07,.075) if i!=1 else (.10,.10,.11); b.box('matte',(-.33+i*.48,.55,4.37),(.42,.40,.08),bev=.010); b.tint=(1,1,1)
    if i in(0,3): b.lathe('chrome',(-.37+i*.48,.55,4.412),(0,0,1),[(0,.13),(.012,.13),(.014,.05),(.014,0)],22); b.tube('steel',[(-.19+i*.48,.69,4.43),(-.20+i*.48,.50,4.43)],.006,5)
    else: [b.lathe('steel',(-.47+i*.48+.065*c,.42+.07*d,4.41),(0,0,1),[(0,.012),(.018,.010),(.018,0)],7) for c in range(5) for d in range(4)]
for x,rz in((1.95,.12),(-1.25,-.12)): # monitors on the deck, facing in
    b.X=T((x,.60,4.08),rz=rz); b.tint=(.09,.09,.092); b.box('matte',(0,0,0),(.58,.62,1.12),bev=.025); b.X=None
    s_=-1 if x>0 else 1; b.tint=(1,1,1)
    for z_,r_,c_,R_2 in((3.86,.20,(440,128),126),(4.36,.10,(928,96),94)):
        ro=[];uv=[]
        for h,q in((.0,1.04),(.030,1.0),(.030,.88),(.022,.78),(.004,.34),(.016,.02)): ro.append([V((x+s_*(.292+h),.60+r_*q*math.cos(2*pi*j/20),z_+r_*q*math.sin(2*pi*j/20))) for j in range(20)]); uv.append([AT(c_[0]+R_2*q*math.cos(2*pi*j/20),c_[1]-R_2*q*math.sin(2*pi*j/20)) for j in range(20)])
        b.grid('rhspk',ro,uv,close_v=True,flip=s_<0)
    b.tint=(.62,.72,.78); b.box('matte',(x-.05,.915,4.10),(.03,.006,1.0),bev=.001)
for x in(-.30,1.05): b.tint=(.10,.10,.10); b.tube('matte',[(x,.98,3.52),(x,.98,4.62),(x+.30,.80,4.86)],.010,5); b.lathe('matte',(x+.30,.80,4.86),(.8,-.5,.3),[(-.02,.012),(.05,.016),(.06,.026),(.10,.024),(.115,0)],9); [b.tube('matte',[(x,.98,3.6),(x+.2*math.cos(a),.98+.2*math.sin(a),3.52)],.008,4) for a in(.5,2.6,4.7)]
b.tint=(.66,.68,.66); b.box('alu',(-2.7,.62,3.98),(1.15,.62,.50),bev=.03); b.tint=(.30,.30,.30)
for z in(3.86,4.10): b.box('matte',(-2.7,.935,z),(1.15,.012,.03),bev=.003)
for x in(-3.1,-2.7,-2.3): b.tint=(.45,.45,.43); b.box('steel',(x,.94,4.10),(.09,.02,.08),bev=.005)
b.tint=(.72,.62,.22); b.box('matte',(-2.9,.937,3.98),(.16,.004,.05),bev=.001); b.tint=(.66,.42,.34)
for x in(-3.1,-2.3): b.tube('rust',[(x,.62,3.5),(x,.62,3.74)],.03,6)
b.tint=(1,1,1)
# ---- horn stacks of 2014 and later: pale fibreglass, four across and three high, set in an arc on a black steel tray
def mouth(w,h,d,cx,cz,big): # one horn in its own frame: x across, y out, z up. Flares curve, the throat is a dark oval
    n=24; ro=[];uv=[]; S_=[]
    for k in range(n):
        t=2*pi*k/n; c_,s_=math.cos(t),math.sin(t); q=1/max(abs(c_),abs(s_)); S_.append((c_*q,s_*q,c_,s_))
    L_=5 if big else 3
    for i in range(L_+1):
        f=i/L_; g=(1-f)**1.55; rw=w/2*.95*g+(.050 if big else .085)*(1-g); rh=h/2*.94*g+(.105 if big else .040)*(1-g); m_=f**2.6; ro.append([V((cx+((1-m_)*a+m_*c)*rw,-d*(f**.85),cz+((1-m_)*b_+m_*e)*rh)) for a,b_,c,e in S_]); uv.append([AT(869+140*((1-m_)*a+m_*c)*g,669-140*((1-m_)*b_+m_*e)*g) for a,b_,c,e in S_])
    k=random.uniform(.90,1.04); b.tint=(k,k*.99,k*.965); b.grid('rhhorn',ro,uv,close_v=True,flip=True)
    O=[V((cx+a*w/2,0,cz+b_*h/2)) for a,b_,c,e in S_]; b.grid('rhhorn',[O,ro[0]],[[AT(869+143*a,669-143*b_) for a,b_,c,e in S_],uv[0]],close_v=True,flip=True,smooth=False)
    b.tint=(.10,.10,.105); b.add('matte',ro[-1]+[V((cx,-d-.03,cz))],[((k_+1)%n,k_,n) for k_ in range(n)])
    if big: b.tint=(.34,.34,.34); b.lathe('matte',(cx,-d+.005,cz-.02),(0,1,0),[(0,.034),(.012,.030),(.022,.014),(.024,0)],9)
def boxy(w,h,d,flipz): # one cabinet: big horn, small horn, tapered pale shell, driver at the back
    hs=h*.25; hb=h-hs; zb=h/2-hb/2 if not flipz else -h/2+hb/2; zs=-h/2+hs/2 if not flipz else h/2-hs/2
    mouth(w-.016,hb-.012,d*.62,0,zb,True); mouth(w-.016,hs-.012,d*.40,0,zs,False)
    b.tint=(.80,.78,.72); F_=[(-w/2+.006,-h/2+.006),(w/2-.006,-h/2+.006),(w/2-.006,h/2-.006),(-w/2+.006,h/2-.006)]; P0=[(x,0,z) for x,z in F_]; P1=[(x*.72,-d,z*.80) for x,z in F_]
    u0=[AT(869+x/w*280,669-z/h*280) for x,z in F_]; b.grid('rhhorn',[P0,P1],[u0,[AT(869+x/w*200,669-z/h*200) for x,z in F_]],close_v=True,smooth=False,flip=False); b.add('rhhorn',P1,[(0,1,2,3)],u0,smooth=False)
    b.tint=(.16,.16,.17); b.lathe('matte',(0,-d,zb*.6),(0,-1,0),[(0,.11),(.05,.12),(.09,.12),(.10,.09),(.13,.085),(.13,0)],14)
def stack(cx,z0,s): # s=+1 front, -1 back
    w,h,d=.545,.84,.62; yw=.115; R_=w/yw; cy=.48
    TR=(.15,.14,.14)
    for r in range(3):
        for c in range(4):
            a=(c-1.5)*yw; e=(r-1)*-.045; M_=T((cx+R_*math.sin(a),cy+R_*(math.cos(a)-1)+.28-.03*abs(r-1),z0+h*(r+.5)+.03*r))@Matrix.Rotation(-a,4,'Z')@Matrix.Rotation(-e,4,'X'); b.X=M_@Matrix.Scale(.985,4); boxy(w,h,d,r==1); b.X=None
    # tray, truss behind, arms back to the bus
    b.tint=(.24,.20,.19); b.box('rust',(cx,cy-.02,z0-.05),(2.25,.10,.09),bev=.008); b.box('rust',(cx,cy-.50,z0-.05),(2.1,.09,.09),bev=.008); H=3*h+.06
    for x in(-.95,-.32,.32,.95): b.box('rust',(cx+x,cy-.26,z0-.05),(.07,.60,.07),bev=.006)
    b.tint=(.42,.43,.44)
    for x in(-.78,0,.78):
        for y in(-.44,-.74): b.tube('alu',[(cx+x,cy+y,z0),(cx+x,cy+y,z0+H-.05)],.020,6)
        for i in range(6): z=z0+.05+i*H/6.2; b.tube('alu',[(cx+x,cy-.44 if i%2 else cy-.74,z),(cx+x,cy-.74 if i%2 else cy-.44,z+H/6.2)],.010,4)
    for z in(z0+.02,z0+H/2,z0+H-.06): b.tube('alu',[(cx-.98,cy-.74,z),(cx+.98,cy-.74,z)],.018,6)
    b.tint=(.62,.40,.32); xb=s*4.34 if s>0 else -4.62; yA=1.14
    b.tube('rust',[(cx+s*.75,cy+.0,z0-.08),(xb,yA,.55)],.038,8); b.tube('rust',[(cx-s*.25,cy,z0-.08),(xb,yA,1.75)],.032,8); b.tube('rust',[(xb,yA,z0+.05),(cx+s*.9,cy-.02,z0-.07)],.032,8); b.tube('rust',[(xb,cy-.6,z0+.05),(cx+s*.9,cy-.5,z0-.07)],.032,8); b.tube('rust',[(xb,cy-.60,3.52),(cx,cy-.74,z0+H-.3)],.022,6); b.tube('rust',[(xb,yA,3.52),(cx-s*.8,cy-.44,z0+H*.72)],.022,6)
    for x in(-.55,.55): b.tint=(.55,.55,.53); b.box('alu',(cx+x,cy+.05,z0+H+.03),(.20,.16,.05),bev=.01)
    b.tint=(.04,.04,.04)
    for i in range(4): C=cat([(cx-.6+i*.4,cy-.76,z0+H*.5),(cx-.5+i*.3,cy-.82,z0+.3),(cx-s*(1.0-.05*i),cy-.7,z0-.02-.05*i),(xb,cy-.3,z0+.2)],6); b.tube('dark',[V(c) for c in C],.011,5)
random.seed(11); stack(5.72,2.84,1); stack(-6.02,2.84,-1)
def column(cx,z0,n,w,rz): # slim line of black boxes, each with two drivers set in a V
    for i in range(n):
        b.X=T((cx,1.10-.012*(i-2)**2,z0+i*.37),rz=rz,rx=.05*(2-i)*.6); b.tint=(.10,.105,.11); D=.46
        b.box('matte',(0,-D/2-.03,.18),(w,D-.06,.355),bev=.012); V_=[(-w/2,0),(-w/2+.05,0),(-.02,-.13),(.02,-.13),(w/2-.05,0),(w/2,0)]
        b.tint=(.15,.155,.16); b.grid('matte',[[(x,y+.012,z) for x,y in V_] for z in(.012,.345)],smooth=False,flip=False); b.tint=(.12,.12,.125)
        for z in(.008,.349): b.add('matte',[(x,y+.012,z) for x,y in V_],[(0,1,2,3,4,5) if z<.1 else (5,4,3,2,1,0)],smooth=False)
        for s_ in(-1,1):
            nx=V((-s_*.13,(w/2-.07),0)).normalized(); tx=V((nx.y,-nx.x,0)); o=V((s_*(w/4-.01),-.052,.18)); r_=.135; ro=[];uv=[]; b.tint=(1.15,1.15,1.15)
            for h_,q in((-.012,1.04),(.026,1.0),(.026,.88),(.018,.78),(-.008,.34),(.008,.02)): ro.append([o+nx*(h_+.014)+(tx*math.cos(2*pi*j/18)+V((0,0,1))*math.sin(2*pi*j/18))*r_*q for j in range(18)]); uv.append([AT(928+94*q*math.cos(2*pi*j/18),96-94*q*math.sin(2*pi*j/18)) for j in range(18)])
            b.grid('rhspk',ro,uv,close_v=True,flip=True)
        b.X=None
    b.tint=(.5,.36,.30); b.box('rust',(cx,.88,z0-.02),(w+.1,.55,.05),bev=.008)
column(4.02,3.55,5,.66,.05); column(-4.36,3.55,5,.66,-.05)
# ---- pillows
def pillow(x,y,z,w,h,rz,rx,t):
    b.X=T((x,y,z),rz=rz,rx=rx); b.tint=t; P=[];Q=[]
    for i in range(15):
        u=i/14*2-1; R=[];S=[]
        for j in range(15):
            v=j/14*2-1; k=((1-u*u)*(1-v*v))**.42*.26*(1+.10*math.sin(u*9+v*5+x)); q=1-.10*(1-abs(u))*abs(v)**3-.0; e=1+.03*(abs(u*v)**3); R.append(V((u*w/2*e*(1-.10*(1-v*v)*abs(u)**6),k,v*h/2*e*(1-.10*(1-u*u)*abs(v)**6)))); S.append(V((R[-1].x,-k,R[-1].z)))
        P.append(R);Q.append(S)
    b.grid('cloth',P,[[(q.x,q.z) for q in r] for r in P],flip=False); b.grid('cloth',Q,[[(q.x,q.z) for q in r] for r in Q],flip=True); b.X=None
PK=(.80,.46,.46);PE=(.88,.60,.48);GY=(.46,.49,.55);RD=(.50,.14,.16)
for i,(x,y,z,w,h,rz,rx,t) in enumerate([(-5.35,1.25,1.45,1.25,1.7,.1,.12,GY),(-6.55,1.15,1.40,1.35,1.7,-.2,.1,PK),(-5.95,.85,1.75,1.2,1.4,.1,0,PE),(-7.05,.6,1.65,1.1,1.6,-.7,.1,PE),(-5.0,1.05,1.2,.9,1.5,.3,.05,PE),(-5.9,.2,2.0,1.4,1.3,.0,0,RD),(-7.0,-.4,1.6,1.1,1.6,.9,0,PK)]): pillow(x,y,z,w,h,rz,rx,t); b.tint=(1,1,1); b.tube('dark',[(x,y,z+h/2),(x*.99,y*.9,2.76)],.012,5)
# ---- the heart: two lobes of faceted ribs meeting on a mast
def hc(t): # outline, t 0 bottom to 1 top notch, one side
    q=[(0,-1.52),(.42,-1.18),(.92,-.72),(1.42,-.10),(1.70,.52),(1.62,1.05),(1.28,1.42),(.80,1.52),(.36,1.36),(.03,1.02)]; i=min(int(t*9),8); f=t*9-i; return (q[i][0]*(1-f)+q[i+1][0]*f,q[i][1]*(1-f)+q[i+1][1]*f)
hx,hz=.0,7.28; nR=5; pts={}; HT=[]
for s in(-1,1):
    for a in range(-nR,nR+1):
        ph=a/nR*pi/2
        for i in range(10):
            x,z=hc(i/9); cx=.0; w=x; pts[s,a,i]=V((hx+s*w*math.cos(ph)*1.0,w*math.sin(ph)*.62,hz+z*(1-.0*abs(a)/nR)))
def led(p,q):
    d=q-p; n=max(1,int(d.length/.13))
    for k in range(n):
        c=p+d*((k+.5)/n); o=V((rr(-1,1),rr(-1,1),rr(-1,1))).normalized()*.024; r=.017; c=c+o; u=(c.x*.5+c.z*.35)%1
        vs=[c+V(v)*r for v in((1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(0,0,1),(0,0,-1))]; b.add('heart',vs,[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(1,0,5),(2,1,5),(3,2,5),(0,3,5)],[(u,c.z*.2)]*6)
b.tint=(.80,.62,.52)
for s in(-1,1):
    for a in range(-nR,nR+1):
        main=a==0; 
        if a%2 and abs(a)!=nR: pass
        for i in range(9):
            p,q=pts[s,a,i],pts[s,a,i+1]; b.tube('alu' if main else 'rust',[p,q],.024 if main else .013,7 if main else 5); led(p,q)
    for i in range(1,9):
        for a in range(-nR,nR): p,q=pts[s,a,i],pts[s,a+1,i]; b.tube('rust',[p,q],.010,5); (i%2==0) and led(p,q)
        if i%2==0: b.tube('steel',[pts[s,0,i],(hx,0,hz+.1)],.008,4)
b.tint=(.8,.75,.72); b.tube('alu',[(hx,0,4.4),(hx,0,hz+1.02)],.05,12)
for sx,sy in((1,1),(1,-1),(-1,1),(-1,-1)): b.tint=(.66,.42,.34); b.tube('rust',[(hx+sx*.9,sy*.8,Zt),(hx,0,6.35)],.018,6); b.tube('rust',[(hx+sx*1.3,sy*1.0,Zt),(hx+sx*.92,0,hz-.72)],.013,5)
# ---- the side without speakers, after photos 21 and 22: one painted skin with the real window layout and open wheel arches
U=lambda x,z:((x+4.76)/9.18,(z-.20)/3.26); YS=-1.20
WIN=[(-3.80,-3.36,1.50,2.18,.10,'red'),(-3.19,-2.32,1.50,2.24,.12,'c'),(-2.17,-1.76,1.52,2.24,.10,'half'),(-.52,.36,1.50,2.24,.12,'c'),(2.42,3.36,1.50,2.26,.12,'c'),(3.50,4.27,1.38,2.27,.12,'cab')]
ARCH=[(-2.6,.62),(2.55,.62)]
def rnd(x,w): # lower and upper edge of a rounded window at x
    x0,x1,z0,z1,r_=w[:5]; d_=min(x-x0,x1-x); k=r_-math.sqrt(max(0,r_*r_-(r_-d_)**2)) if d_<r_ else 0; return z0+k,z1-k
def skin(xa,xb,zlo,zhi):
    B_=sorted({xa,xb,*[p for w in WIN for q in(0,.15,.4,1) for p in(w[0]+w[4]*q,w[1]-w[4]*q)],*[cx+R_*math.cos(k*pi/14) for cx,R_ in ARCH for k in range(15)]}); B_=[x for x in B_ if xa<=x<=xb]
    for x0,x1 in zip(B_,B_[1:]):
        if x1-x0<1e-5: continue
        xm=(x0+x1)/2; lo=[zlo,zlo]
        for cx,R_ in ARCH:
            if abs(xm-cx)<R_: lo=[max(zlo,.50+math.sqrt(max(0,R_*R_-(x-cx)**2))) for x in(x0,x1)]
        seg=[lo]; 
        for w in WIN:
            if w[0]<xm<w[1]: p,q=rnd(x0,w),rnd(x1,w); seg+=[[p[0],q[0]],[p[1],q[1]]]
        seg.append([zhi,zhi])
        for a_,c_ in zip(seg[::2],seg[1::2]):
            v=[(x0,a_[0]),(x1,a_[1]),(x1,c_[1]),(x0,c_[0])]; b.add('graf_side',[(x,YS,z) for x,z in v],[(0,1,2,3)],[U(*p) for p in v],smooth=False)
b.tint=(1,1,1); skin(-4.28,4.40,.36,3.42)
b.tint=(.045,.04,.045)
for cx,R_ in ARCH: # inside of the arches, lip
    A_=[(cx+R_*math.cos(k*pi/14),.50+R_*math.sin(k*pi/14)) for k in range(15)]; b.grid('dark',[[(x,YS,z),(x,-.72,z)] for x,z in A_],smooth=False); b.tube('rubber',[(x,YS-.012,z) for x,z in A_],.024,6)
def ring(w,o): # outline of a rounded window, grown by o
    x0,x1,z0,z1,r_=w[:5]; r_=r_+o; c=[(x1+o-r_,z0-o+r_,-pi/2),(x1+o-r_,z1+o-r_,0),(x0-o+r_,z1+o-r_,pi/2),(x0-o+r_,z0-o+r_,pi)]; return [(cx+r_*math.cos(a+k*pi/10),cz+r_*math.sin(a+k*pi/10)) for cx,cz,a in c for k in range(6)]
for w in WIN:
    kd=w[5]; I,O=ring(w,-.004),ring(w,.045); n_=len(I); b.tint=(.62,.05,.06) if kd=='red' else (.74,.71,.65)
    G_=[[(x,YS-.004,z) for x,z in O],[(x,YS-.026,z) for x,z in ring(w,.034)],[(x,YS-.026,z) for x,z in ring(w,.008)],[(x,YS+.05,z) for x,z in I]]; b.grid('paint' if kd=='red' else 'alu',G_,close_v=True,flip=False,smooth=False)
    b.tint=(1,1,1); b.add('glass',[(x,YS+.022,z) for x,z in I],[tuple(range(n_))],smooth=False); cx=(w[0]+w[1])/2; cz=(w[2]+w[3])/2; ww=w[1]-w[0]; hh=w[3]-w[2]
    if kd in('c','half'): # pale curtains hang behind these
        P_=[]; m_=28
        for i in range(m_+1): x=w[0]-.03+(ww+.06)*i/m_; y=YS+.105+.016*math.sin(i*1.9)+.008*math.sin(i*4.3); P_.append([(x,y,w[2]-.03),(x,y+.01*math.sin(i),(w[3]-.24) if kd=='half' else w[3]+.03)])
        b.tint=(.58,.58,.52); b.grid('cloth',P_); b.tint=(1,1,1)
    if kd=='half': b.tint=(.40,.39,.37); b.box('alu',(cx,YS+.012,w[3]-.24),(ww,.03,.028),bev=.004)
    if kd=='cab':
        b.tint=(.45,.44,.42); b.box('alu',(cx+.04,YS+.012,cz+.05),(.03,.03,hh-.10),bev=.004); b.box('alu',(cx,YS+.012,w[2]+.30),(ww,.03,.03),bev=.004)
b.tint=(.16,.16,.15); b.box('dark',(-.8,YS+.24,1.9),(7.2,.02,1.0),bev=.002)
# skirt edge and side marker boxes
b.tint=(.50,.40,.36); b.box('alu',(-3.72,YS,.37),(.98,.05,.05),bev=.01); b.box('alu',(-.02,YS,.37),(3.86,.05,.05),bev=.01); b.box('alu',(3.79,YS,.37),(1.20,.05,.05),bev=.01)
# rusty frame: rail along the body, angled brackets under the deck, posts at both ends
RU=(.86,.60,.46); b.tint=RU; b.box('rust',(-.12,YS-.045,2.62),(9.1,.07,.07),bev=.008); b.box('rust',(-.3,-1.74,3.42),(9.14,.06,.10),bev=.01)
for x in(-4.62,-3.42,-1.52,-.12,1.32,3.08,4.24):
    b.box('rust',(x,YS-.04,2.98),(.075,.07,.86),bev=.008); b.box('rust',(x,-1.46,3.40),(.07,.58,.06),bev=.008); p,q=V((x,YS-.07,2.52)),V((x,-1.72,3.38)); t=(q-p).normalized(); n=V((1,0,0)).cross(t); b.box('rust',(p+q)/2,(.07,.07,(q-p).length),Matrix((V((1,0,0)),n,t)).transposed(),.008)
for x in np.arange(-4.6,4.3,.74): b.box('rust',(x,-1.46,3.415),(.035,.56,.035),bev=.004)
for x,z0 in((4.44,.42),(-4.62,1.60)): b.box('rust',(x,YS-.05,(z0+3.42)/2),(.085,.085,3.42-z0),bev=.008)
b.tint=(.55,.53,.50); b.lathe('alu',(-2.86,YS,2.42),(0,-1,0),[(0,.05),(.10,.05),(.11,.035),(.02,.03)],12); b.tint=(.34,.31,.26); b.box('matte',(-3.02,YS-.006,2.42),(.62,.02,.20),bev=.004)
# ---- back end after photo 23: rounded engine box, set-back upper body with a wide window, square lamps at both edges. The closed engine cover has no photo, so it stays a plain panel
q3=lambda y,z:((.5-y/2.46)*.5,1-(3.44-z)*213/640)
def shell(prof,z0,z1,nz=1): # wall following a plan outline [(x,y)], from the bus's left round to its right
    for (xa,ya),(xb,yb) in zip(prof,prof[1:]): v=[(xa,ya,z0),(xb,yb,z0),(xb,yb,z1),(xa,ya,z1)]; b.add('graf_rear',v,[(0,1,2,3)] if (V(v[1])-V(v[0])).cross(V(v[3])-V(v[0])).dot(V(((xa+xb)/2+4.0,(ya+yb)/2*.9,0)))>0 else [(3,2,1,0)],[q3(p[1]+(p[0]+4.76)*(.25 if p[1]>0 else -.25)*0,p[2]) for p in v],smooth=False)
def plan(xb,w_,r_,xf,n=7): return [(xf,w_)]+[(xb+r_-r_*math.sin(k/n*pi/2),w_-r_+r_*math.cos(k/n*pi/2)) for k in range(n+1)]+[(xb+r_-r_*math.cos(k/n*pi/2),-(w_-r_)-r_*math.sin(k/n*pi/2)) for k in range(n+1)]+[(xf,-w_)]
b.tint=(1,1,1); E_=plan(-4.76,1.205,.17,-4.2); shell(E_,.50,1.50)
T0=[(x,y,1.50) for x,y in E_]; T1=[(x*.985 if x<-4.3 else x,y*.965,1.57) for x,y in E_]; T2=[(-4.2,y*.93,1.60) for x,y in E_]; b.grid('graf_rear',[T0,T1,T2],[[q3(p[1],p[2]) for p in t] for t in(T0,T1,T2)],flip=False)
UB=plan(-4.28,1.19,.12,-4.05); shell(UB,1.58,1.74); shell(UB,2.52,3.42); 
for s_ in(1,-1): Q=[p for p in UB if p[1]*s_>.0]; Q=(Q+[(-4.28,.62)]) if s_>0 else ([(-4.28,-.62)]+Q); shell(Q,1.74,2.52)
RW=[(.62,-.62,1.74,2.52)]; b.tint=(.16,.15,.15); 
for y in(-.60,.60): b.box('rubber',(-4.285,y,2.13),(.03,.05,.80),bev=.01)
for z in(1.76,2.50): b.box('rubber',(-4.285,0,z),(.03,1.25,.05),bev=.01)
b.tint=(1,1,1); b.add('glass',[(-4.27,.60,1.76),(-4.27,-.60,1.76),(-4.27,-.60,2.50),(-4.27,.60,2.50)],[(0,1,2,3)],smooth=False)
b.tint=(.42,.10,.13); 
for y in(-.80,.80): b.box('paint',(-4.765,y,1.02),(.02,.035,.98),bev=.004)
b.box('paint',(-4.765,0,1.50),(.02,1.6,.035),bev=.004); b.tint=(.20,.17,.16); b.box('dark',(-4.764,0,.56),(.012,1.56,.03),bev=.002)
b.tint=(.74,.60,.52); b.box('graf_rear',(-4.80,0,.41),(.16,2.22,.17),bev=.02); b.tint=(1,1,1)
for y in(-.985,.985):
    b.tint=(.80,.80,.78); b.box('paint',(-4.768,y,.86),(.03,.19,.44),bev=.012)
    for k,(m_,t_) in enumerate((('red',(1,1,1)),('red',(1,1,1)),('dark',(1,1,1)))): b.tint=t_; b.box(m_,(-4.792,y,.725+k*.135),(.03,.145,.115),bev=.012)
b.tint=(1,1,1)
# engine-box side: pale mesh grille (photo 21)
b.tint=(1,1,1); b.add('graf_side',[(-4.62,YS-.007,.50),(-4.20,YS-.007,.50),(-4.20,YS-.007,1.50),(-4.62,YS-.007,1.50)],[(0,1,2,3)],[U(-4.62,.5),U(-4.2,.5),U(-4.2,1.5),U(-4.62,1.5)],smooth=False)
b.tint=(.10,.10,.10); b.box('dark',(-4.40,YS-.012,1.05),(.40,.02,.54),bev=.004); b.tint=(.80,.76,.70)
for i in range(11): b.box('alu',(-4.59+i*.038,YS-.026,1.05),(.012,.012,.54),bev=.001)
for i in range(14): b.box('alu',(-4.40,YS-.030,.79+i*.040),(.40,.012,.012),bev=.001)
for x in(-4.61,-4.19): b.box('alu',(x,YS-.02,1.05),(.03,.04,.58),bev=.006)
for z in(.77,1.33): b.box('alu',(-4.40,YS-.02,z),(.44,.04,.03),bev=.006)
b.tint=(1,1,1)
# ---- the sheet-metal flowers bolted to this side (photo 21), their own part so the page can hide them
fl=B2(); fx=lambda p:(float(np.interp(p,[70,480,1460,1895],[-4.76,-2.6,2.55,4.42]))); fz=lambda p:(1160-p)/196
CO=[(1.08,1.11,1.19),(1.18,1.22,1.31),(.97,.99,1.05)]; BIG=[0]
PT=((318,270,646,508),(666,270,994,508))
def petal(c,a,L,wd,cup,lift,tint,loop=False,eng=False):
    u=V((math.cos(a),0,math.sin(a))); t=V((-u.z,0,u.x)); G=[];UV=[]; nu,nv=(14,8) if L>.6 else (9,6) if L>.25 else (6,4); R_=PT[eng]; tw=rr(-.10,.10)
    for i in range(nu+1):
        k=i/nu; w_=wd*max(.0,math.sin(pi*(.07+.93*k)**1.35))**.58 if k<1 else 0; r=[];q=[]
        for j in range(nv+1):
            e=j/nv*2-1; bow=cup*(e*e-.35)*w_*.75+.13*L*math.sin(pi*k)*(1-.3*e*e)+tw*e*w_; rim=-.018*(abs(e)>.99)*(k>.1)
            r.append(c+u*L*(.08+.92*k)+t*w_*e+V((0,-1,0))*(lift*k+bow+rim)); q.append(AT(R_[0]+(R_[2]-R_[0])*k,R_[1]+(R_[3]-R_[1])*(.5+.5*e*w_/max(wd,1e-4))))
        G.append(r);UV.append(q)
    fl.tint=tint
    if loop:
        E=[g[0] for g in G[1:]]+[g[-1] for g in G[1:-1][::-1]]; I=[p.lerp(c+u*L*.58+V((0,-1,0))*lift*.6,.34)+V((0,-.012,0)) for p in E]; n_=len(E); fl.grid('rhflw',[E,I],[[AT(R_[0]+(R_[2]-R_[0])*(i%7)/7,R_[1]+20+60*f) for i in range(n_)] for f in(0,1)],close_v=True); return
    fl.grid('rhflw',G,UV,flip=True)
def flower(px,py,r,kind,a0=.3,o=.16):
    c=V((fx(px),YS-o-rr(0,.05),fz(py))); r=r/196; t=CO[random.randrange(3)]; v_=lambda:rr(.88,1.10)
    def k(): q=v_(); return tuple(q*p for p in t)
    if kind=='five': [petal(c,a0+i*2*pi/5,r,r*.35,.62,.10*r,k(),eng=(r>.2 and i==(1 if r>.6 else random.randrange(5)))) for i in range(5)]
    else:
        n=kind; [petal(c,a0+i*2*pi/n,r,r*.20,.3,.06*r,k(),True) for i in range(n)]; [petal(c+V((0,-.03,0)),a0+(i+.5)*2*pi/n,r*.68,r*.17,.5,.20*r,k()) for i in range(n)]; [petal(c+V((0,-.06,0)),a0+i*2*pi/6,r*.38,r*.13,.5,.22*r,k()) for i in range(6)]
    z_=.05 if kind=='five' else .11; fl.tint=t if kind=='five' else (1.05,1.0,.9); fl.lathe('matte',c+V((0,-.04,0)),(0,-1,0),[(0,r*z_),(.025,r*z_),(.030,r*z_*.72),(.020,r*z_*.66),(.020,r*z_*.3),(.045,r*z_*.22),(.045,0)],14); fl.tint=(.55,.50,.46); fl.tube('rust',[c,(c.x,YS,c.z)],.016,6)
for f in((1310,710,150,'five',.35,.30),(1348,528,78,'five',.9,.2),(1530,775,80,'five',.2),(1585,895,50,'five',.5),(1435,690,48,'five',.0),(1072,585,52,'five',.6),(1172,650,52,'five',.1),(395,935,78,'five',.4),(655,835,74,'five',.9),(865,900,82,'five',.2),(1225,895,86,'five',.55,.22),(1245,995,48,'five',.1),(455,830,46,'five',.3),(1005,800,40,'five',.8),
    (785,780,100,11,.1,.26),(1118,820,96,11,.3,.26),(1036,918,92,8,.0,.22),(985,1040,56,8,.2),(895,985,56,8,.4),(1325,938,58,9,.1),(318,1040,52,8,.3)): flower(*f)
def leaf(c,a,L,wd,tint,tw=0): # plain blade of pale sheet metal, twisted like a fan
    u=V((math.cos(a),0,math.sin(a))); t=V((-u.z,0,u.x)); fl.tint=tint; fl.grid('matte',[[c+u*L*k+t*wd*w_*e+V((0,-1,0))*(.02*k+tw*wd*e) for e in(-1,1)] for k,w_ in((.22,.55),(.6,1),(.92,1),(1,.7))],flip=True,smooth=False)
fl.tint=(.70,.68,.64)
def daisy(px,py,r,o=.12): c=V((fx(px),YS-o,fz(py))); r/=196; [leaf(c,i*pi/4+.2,r,r*.17,(.86,.84,.78)) for i in range(8)]; fl.lathe('alu',c,(0,-1,0),[(0,r*.3),(.03,r*.25),(.04,0)],10)
for p in((585,540,17),(592,562,17),(763,541,16),(814,530,17),(858,634,18),(588,625,16),(905,545,14),(912,512,14),(690,585,15),(1000,655,16),(860,693,15),(1070,495,14)): daisy(*p)
for p in((645,955,50),(742,935,48)): # fan-blade flowers
    c=V((fx(p[0]),YS-.16,fz(p[1]))); r=p[2]/196; [leaf(c,i*pi/5,r,r*.16,(.74,.72,.67),.35) for i in range(10)]; fl.lathe('alu',c,(0,-1,0),[(0,r*.34),(.05,r*.34),(.06,r*.2),(.08,0)],16)
fl.tint=(.86,.83,.76) # wire stems
for q in([(590,560),(560,610),(505,660),(480,720)],[(763,555),(700,560),(660,600),(650,690),(600,760)],[(814,545),(800,590),(740,600),(735,660)],[(858,650),(880,690),(830,720)],[(905,560),(880,600),(858,634)],[(1000,670),(1030,700),(1010,740)],[(1070,510),(1095,530),(1090,560)],[(555,880),(480,900),(440,960),(470,1010)]): fl.tube('matte',[V(c) for c in cat([(fx(x),YS-.09-.03*(i%2),fz(y)) for i,(x,y) in enumerate(q)],6)],.007,4)
for (x0,y0),(x1,y1) in(((590,485),(480,700)),((850,480),(812,690)),((1095,480),(1165,760)),((1410,560),(1510,720))): fl.tint=(.95,.80,.66); fl.tube('rust',[(fx(x0),YS-.42,fz(y0)),(fx(x1),YS-.10,fz(y1))],.024,7) # pipes they hang from
fl.make('flowers')
b.make('body')
for n,(x,y) in {'FL':(2.55,1.02),'FR':(2.55,-1.02),'RL':(-2.6,1.0),'RR':(-2.6,-1.0)}.items(): wheel(n,x,y,.50,.30,rim=(.74,.72,.68) if y>0 else (.80,.56,.50))
bpy.context.view_layer.update()
print('TRIS',sum(len(p.vertices)-2 for o in sc.objects if o.type=='MESH' for p in o.data.polygons))
bpy.ops.wm.save_as_mainfile(filepath='/root/work/out/robot_raw.blend')
