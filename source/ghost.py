# The ghost: two pixel-stepped light boxes either side of a cart. +x forward
from vic import *
random.seed(3); b=B2(); q_=.205; W=14; X0=-7*q_; Z0=.17; PY=.86; TH=.20
M['gho']=mat('gho',(.80,.80,.78),.72,0,emit=(1,1,1)); BK=(.08,.08,.085)
S=["00000111100000","00011111111000","00111111111100","01111111111110","01111111111110","01111111111110"]+["11111111111111"]*6+["11011100111011","10001100110001"]
on=lambda c,r: 0<=c<W and 0<=r<14 and S[13-r][c]=='1'
for s in(-1,1):
    yo=s*(PY+TH/2); yi=s*(PY-TH/2)
    def f(m,vs,uv,n):
        a=(V(vs[1])-V(vs[0])).cross(V(vs[2])-V(vs[1])); b.add(m,vs,[(0,1,2,3) if a.dot(V(n))>0 else (3,2,1,0)],uv,smooth=False)
    for r in range(14):
        for c in range(W):
            if not on(c,r): continue
            x,z=X0+c*q_,Z0+r*q_; u=lambda i,j:((c+i)/14,(r+j)/14); k=.002
            b.tint=(1,1,1); f('gho',[(x,yo,z),(x+q_,yo,z),(x+q_,yo,z+q_),(x,yo,z+q_)],[u(k,k),u(1-k,k),u(1-k,1-k),u(k,1-k)],(0,s,0))
            for d,(p0,p1,n) in enumerate((((x,z),(x+q_,z),(0,0,-1)),((x+q_,z),(x+q_,z+q_),(1,0,0)),((x,z+q_),(x+q_,z+q_),(0,0,1)),((x,z),(x,z+q_),(-1,0,0)))):
                if on(c+(d==1)-(d==3),r+(d==2)-(d==0)): continue
                b.tint=(1,1,1); f('gho',[(p0[0],yi,p0[1]),(p1[0],yi,p1[1]),(p1[0],yo,p1[1]),(p0[0],yo,p0[1])],[u(.5,.5)]*4,n)
            b.tint=(.50,.50,.49); f('matte',[(x,yi,z),(x+q_,yi,z),(x+q_,yi,z+q_),(x,yi,z+q_)],None,(0,-s,0))
    b.tint=(.35,.35,.35); b.box('dark',(0,s*(PY+TH/2+.0015),Z0+q_*7),(q_*14,.004,.009),bev=.001)
    b.tint=(.42,.29,.17)
    for x in(-1.0,0,1.0): b.box('wood',(x,s*(PY-TH/2-.03),1.55),(.07,.05,2.3 if x==0 else 1.9),bev=.005)
    for z in(.72,1.62): b.box('wood',(0,s*(PY-TH/2-.06),z),(2.6,.05,.08),bev=.005)
Y=PY-.18
b.tint=(.10,.10,.11); b.box('steel',(0,0,.42),(3.0,.6,.10)); b.box('steel',(-.95,0,.36),(.09,1.2,.09)); b.box('steel',(.95,0,.36),(.09,1.2,.09))
b.tint=(.45,.33,.21)
for i in range(9): k=rr(.75,1.1); b.tint=(.45*k,.33*k,.21*k); b.box('wood',(-1.28+i*.20,0,.62),(.19,2*Y,.045),bev=.004)
b.tint=(.13,.13,.14); b.box('matte',(.95,0,.55),(1.2,2*Y,.05)); b.tint=(1,1,1)
b.box('leather',(.30,0,.95),(.50,1.2,.15),bev=.05); b.box('leather',(.03,0,1.28),(.13,1.2,.52),bev=.05); b.tint=(.09,.09,.09); b.box('matte',(.28,0,.75),(.5,1.18,.28)); b.box('matte',(1.02,0,1.02),(.18,1.2,.34),bev=.04)
# wooden nose box with a warm lit grille
b.tint=(.36,.22,.12); b.box('wood',(1.62,0,.80),(.42,1.30,.66),bev=.015); b.tint=(1,1,1); b.box('win',(1.835,0,.86),(.012,1.06,.40),bev=.002); b.tint=(.16,.10,.06)
for i in range(9): b.box('wood',(1.85,-.52+i*.13,.86),(.02,.025,.44),bev=.003)
for z in(.66,.80,.94,1.06): b.box('wood',(1.855,0,z),(.02,1.12,.02),bev=.003)
b.tint=(1,1,1)
for s in(-1,1): b.lathe('glow',(1.84,s*.56,.56),(1,0,0),[(0,.065),(.025,.05),(.035,0)],16); empty('head_'+('L' if s>0 else 'R'),(1.9,s*.56,.56)); b.box('red',(-1.50,s*.52,.50),(.03,.12,.12),bev=.006)
b.tint=BK; b.box('steel',(-1.47,0,.50),(.05,1.32,.18))
# rear rails, steps, top deck rail
for s in(-1,1):
    b.tube('steel',[(-1.40,s*Y,.64),(-1.40,s*Y,1.62),(-.35,s*Y,1.62)],.022,7); b.tube('steel',[(-1.40,s*Y,1.14),(-.35,s*Y,1.14)],.016,6); b.tube('steel',[(-1.40,s*Y,1.62),(-1.40,s*.22,1.62),(-1.40,s*.22,.64)],.022,7)
b.tint=(.12,.12,.13); b.box('alu',(-1.58,0,.36),(.22,.5,.03)); b.tint=(.40,.29,.19); b.box('wood',(-.25,0,2.32),(1.3,2*Y,.05),bev=.005); b.tint=BK
for x in(-.88,.38): b.box('steel',(x,0,2.27),(.05,2*Y,.05),bev=.004); [b.box('steel',(x,s*(Y-.02),1.45),(.05,.05,1.65),bev=.004) for s in(-1,1)]
b.tube('steel',[(.36,-Y,2.35),(.36,-Y,2.98),(.36,Y,2.98),(.36,Y,2.35)],.022,7); b.tube('steel',[(-.88,-Y,2.35),(-.88,-Y,2.98),(-.88,Y,2.98),(-.88,Y,2.35)],.022,7)
b.tint=(1,1,1); b.tint=(.55,.12,.10); b.box('matte',(-.85,-.32,.80),(.55,.38,.32),bev=.04); b.tint=(.9,.9,.88); b.box('matte',(-.85,-.32,.985),(.57,.40,.05),bev=.02); b.tint=BK
b.box('matte',(-.75,.34,.98),(.42,.42,.66),bev=.02); b.lathe('dark',(-.965,.34,1.12),(-1,0,0),[(0,.15),(.01,.14),(-.03,.05),(-.01,0)],20); b.lathe('dark',(-.965,.34,.80),(-1,0,0),[(0,.10),(.01,.09),(-.02,.03),(-.01,0)],18); b.tint=(1,1,1)
st=empty('steer',(.86,.32,1.26)); w=B2(); ax=V((-.75,0,.66)).normalized(); w.torus('black',(0,0,0),ax,.17,.016,24,7); q=ax.orthogonal().normalized(); z=ax.cross(q)
for i in range(3): a=i*2*pi/3; w.tube('black',[(0,0,0),(q*math.cos(a)+z*math.sin(a))*.17],.011,5)
w.make('steer',parent=st); b.tube('black',[(.86,.32,1.26),(1.05,.32,1.05)],.022,7); empty('seat',(.32,.32,1.66)); b.make('body')
for n,(x,y) in {'FL':(.92,.88),'FR':(.92,-.88),'RL':(-.92,.88),'RR':(-.92,-.88)}.items():
    e=wheel(n,x,y,.26,.20,rim=(.10,.10,.11)); h=B2(); sd=1 if y>0 else -1
    for i in range(-3,4): # pixel pattern hub cap
        for j in range(-3,4):
            if i*i+j*j<=10 and (i+j)%2==0: h.tint=(.85,.85,.83); h.box('paint',(i*.044,sd*.104,j*.044),(.042,.012,.042),bev=.003)
    h.make('hub_'+n,parent=e)
finish_('ghost')
