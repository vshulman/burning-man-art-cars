# RetroMan: two round LED panels either side of an electric utility cart. +x forward
from vic import *
random.seed(9); b=B2(); R=1.52; CX=-.22; CZ=1.76; PY=.80; TH=.17
M['pacbk']=mat('pacbk',(1,1,1),.5,0); M['pac']=mat('pac',(.72,.72,.69),.78,0,emit=(1,1,1)); BK=(.13,.13,.135); AL=(.75,.75,.76)
for s in(-1,1):
    # face: rings of a disc, uv in disc coordinates with x forward
    N=72; rs=np.linspace(0,R-.035,9)[1:]; P=[];UV=[]
    for r in rs: P.append([V((CX+math.cos(a)*r,s*(PY+TH/2+.004),CZ+math.sin(a)*r)) for a in np.linspace(0,2*pi,N,False)]); UV.append([(.5+.5*math.cos(a)*r/R,.5+.5*math.sin(a)*r/R) for a in np.linspace(0,2*pi,N,False)])
    vs=[V((CX,s*(PY+TH/2+.004),CZ))]+[v for p in P for v in p]; uv=[(.5,.5)]+[u for p in UV for u in p]; fs=[(0,1+j,1+(j+1)%N) for j in range(N)]+[(1+i*N+j,1+(i+1)*N+j,1+(i+1)*N+(j+1)%N,1+i*N+(j+1)%N) for i in range(len(rs)-1) for j in range(N)]
    if s>0: fs=[f[::-1] for f in fs]
    b.add('pac',vs,fs,uv,smooth=False)
    c=(CX,s*PY,CZ); b.tint=BK
    b.lathe('steel',c,(0,s,0),[(-TH/2,R-.05),(-TH/2,R+.01),(-TH/2+.02,R+.03),(TH/2-.0,R+.03),(TH/2+.022,R+.012),(TH/2+.022,R-.045),(TH/2,R-.05)],96)
    b.tint=(.86,.85,.80); b.lathe('pacbk',c,(0,s,0),[(-TH/2+.02,(R-.04)*k_) for k_ in(1,.9,.8,.7,.6,.5,.4,.3,.2,.1,0)],48); b.tint=AL
    y=s*(PY-TH/2-.02)
    for q in(-1,0,1): h=math.sqrt(R*R-(q*.78)**2)*.97; b.box('alu',(CX+q*.78,y,CZ),(.05,.04,2*h),bev=.004); b.box('alu',(CX,y-s*.03,CZ+q*.72),(2*math.sqrt(R*R-(q*.72)**2)*.97,.04,.05),bev=.004)
    b.tint=(.16,.16,.16)
    for k,rr_ in((20,R-.16),(12,R*.55)):
        for i in range(k): a=2*pi*(i+.3)/k; b.rivet('steel',(CX+math.cos(a)*rr_,s*(PY-TH/2+.018),CZ+math.sin(a)*rr_),(0,-s,0),.014)
    b.tint=(.30,.30,.30)
    for i in range(36): a=2*pi*(i+.5)/36; b.rivet('steel',(CX+math.cos(a)*(R-.018),s*(PY+TH/2+.023),CZ+math.sin(a)*(R-.018)),(0,s,0),.010)
    b.tube('black',[(CX-1.1,y-s*.03,CZ+.72),(CX-.4,y-s*.04,CZ+.55),(CX+.4,y-s*.04,CZ+.70),(CX+1.1,y-s*.03,CZ+.72)],.012,5) # wiring loom
    for i in range(6): b.box('dark',(CX-.9+i*.36,y-s*.035,CZ-.35),(.20,.05,.11),bev=.008)
# boxed frame between the panels
b.tint=AL; Y=PY-.13
for x in(-.95,.55):
    for z in(1.05,2.55): b.box('alu',(x,0,z),(.05,2*Y,.05),bev=.004)
    for s in(-1,1): b.box('alu',(x,s*Y,1.55),(.05,.05,2.05),bev=.004)
for s in(-1,1): b.box('alu',(-.2,s*Y,2.55),(1.55,.05,.05),bev=.004)
b.tube('alu',[(-.95,-Y,1.05),(-.95,Y,2.55)],.018,6); b.tube('alu',[(-.95,Y,1.05),(-.95,-Y,2.55)],.018,6)
# the cart: chassis, bed, seat, dash, bonnet
b.tint=(.10,.10,.11); b.box('steel',(.05,0,.42),(3.2,.52,.09)); b.box('steel',(-1.15,0,.36),(.09,1.1,.09)); b.box('steel',(1.18,0,.36),(.09,1.1,.09))
b.tint=(.13,.13,.14); b.box('matte',(-.72,0,.60),(1.65,1.22,.07)); b.box('matte',(.55,0,.55),(1.0,1.22,.05))
b.tint=(.20,.20,.21); b.box('matte',(1.38,0,.76),(.55,1.14,.42),bev=.09); b.box('matte',(1.06,0,1.02),(.16,1.10,.34),bev=.04); b.tint=(1,1,1)
b.box('leather',(.16,0,.92),(.50,1.12,.15),bev=.05); b.box('leather',(-.10,0,1.26),(.13,1.12,.55),bev=.05); b.tint=(.09,.09,.09); b.box('matte',(.14,0,.72),(.52,1.1,.28))
b.tint=(.35,.35,.36); 
for i in range(3): b.box('dark',(-.62-i*.34,-.28,.77),(.27,.42,.26),bev=.02)
b.tint=(.16,.32,.42); b.box('matte',(-.95,.32,.80),(.66,.40,.34),bev=.04); b.tint=(.9,.9,.88); b.box('matte',(-.95,.32,.995),(.68,.42,.05),bev=.02) # cool box
b.tint=BK; b.tube('steel',[(-1.52,-.55,.62),(-1.52,-.55,1.25),(-1.52,.55,1.25),(-1.52,.55,.62)],.022,7); b.tube('steel',[(-1.52,-.55,.95),(-1.52,.55,.95)],.018,6)
for s in(-1,1): b.box('red',(-1.62,s*.45,.50),(.03,.13,.08),bev=.006); b.lathe('glow',(1.665,s*.40,.80),(1,0,0),[(0,.07),(.025,.055),(.035,0)],16); empty('head_'+('L' if s>0 else 'R'),(1.72,s*.40,.80))
b.box('steel',(-1.60,0,.50),(.05,1.15,.10))
b.tube('steel',[(-.95,-Y,2.55),(-.95,-Y,4.0)],.008,5); b.lathe('glow',(-.95,-Y,4.0),(0,0,1),[(0,.0),(.01,.022),(.05,.022),(.06,0)],10)
# shaggy yellow bumper: a padded roll covered in overlapping locks
C=[V((1.72+.16*math.cos(t*1.2),t*.62,.62)) for t in np.linspace(-1,1,15)]
b.tint=(.42,.25,.03); b.tube('cloth',[tuple(c) for c in C],.20,14)
for k in range(2600):
    t=random.uniform(-1.03,1.03); a=random.uniform(-2.0,2.35); n=V((math.cos(a),0,math.sin(a))); o=V((1.72+.16*math.cos(t*1.2),t*.62,.62))+n*.19; L=rr(.10,.20); f=(n*.55+V((rr(-.25,.25),rr(-.45,.45),-1.0))).normalized(); e1=n.cross(f).normalized()*rr(.006,.013)
    k_=rr(.55,1.2); b.tint=(.98*k_,.62*k_,.07*k_); m=o+f*L*.5+n*.035; fl=(2*e1).cross(m-o).dot(n)>0; b.add('cloth',[o-e1,o+e1,m+e1*.8,m-e1*.8,o+f*L+n*.01],[(0,1,2,3),(3,2,4)] if fl else [(3,2,1,0),(4,2,3)],smooth=True)
for k in range(700):
    sd=rr(0,1)<.5 and -1 or 1; a=rr(0,6.283); r=.19*math.sqrt(rr(0,1)); o=V((1.72+.16*math.cos(1.2)+math.cos(a)*r,sd*.625,.62+math.sin(a)*r)); n=V((0,sd,0)); f=(n*.8+V((rr(-.4,.4),0,-.9))).normalized(); L=rr(.09,.17); e1=n.cross(f).normalized()*rr(.006,.013); m=o+f*L*.5+n*.02; k_=rr(.55,1.2); b.tint=(.98*k_,.62*k_,.07*k_); fl=(2*e1).cross(m-o).dot(n)>0; b.add('cloth',[o-e1,o+e1,m+e1*.8,m-e1*.8,o+f*L],[(0,1,2,3),(3,2,4)] if fl else [(3,2,1,0),(4,2,3)],smooth=True)
b.tint=(1,1,1)
for s in(-1,1): b.lathe('black',(1.955,s*.17,.72),(1,0,.15),[(0,.036),(.015,.032),(.022,0)],14)
st=empty('steer',(.88,.30,1.24)); w=B2(); ax=V((-.75,0,.66)).normalized(); w.torus('black',(0,0,0),ax,.17,.016,24,7); q=ax.orthogonal().normalized(); z=ax.cross(q)
for i in range(3): a=i*2*pi/3; w.tube('black',[(0,0,0),(q*math.cos(a)+z*math.sin(a))*.17],.011,5)
w.make('steer',parent=st); b.tube('black',[(.88,.30,1.24),(1.1,.30,1.02)],.022,7); empty('seat',(.18,.30,1.62)); b.make('body')
for n,(x,y) in {'FL':(1.18,.66),'FR':(1.18,-.66),'RL':(-1.15,.62),'RR':(-1.15,-.62)}.items(): wheel(n,x,y,.27,.19,rim=(.92,.80,.58))
finish_('retro')
