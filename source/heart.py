from lib2 import *
random.seed(5)
M['woof']=mat('woof',(1,1,1),.9,0); M['heart']=mat('heart',(.9,.9,.9),.3,0,emit=(1,.12,.5)); M['led']=mat('led',(.012,.012,.013),.55,0,emit=(0,0,0)); M['cloth']=mat('cloth',(1,1,1),.95,0,nor='canvas_n.jpg'); M['graf']=mat('graf',tex='graf_c.jpg',rough=.6); M['graf_side']=mat('graf_side',tex='graf_side.jpg',rough=.62); M['graf_rear']=mat('graf_rear',tex='graf_rear.jpg',rough=.6)
X=lambda p:(672-p)/100; Z=lambda p:(915-p)/100
CRM=(.80,.72,.56); GR=(.36,.37,.39); DK=(.05,.05,.053); RSTY=(.30,.17,.12)
b=B2()
# ---- bus shell, UK double-decker with the roof cut off
b.tint=CRM
W=1.18
def side(m,x0,x1,z0,z1,sy,o=0,uv=None): 
    v=[(x0,sy*(W+o),z0),(x1,sy*(W+o),z0),(x1,sy*(W+o),z1),(x0,sy*(W+o),z1)]; b.add(m,v,[(0,1,2,3) if sy*(x1-x0)<0 else (3,2,1,0)],uv or [(p[0]*.35,p[2]*.35) for p in v],smooth=False)
b.box('paint',(-.05,.015,1.0),(7.9,2.27,1.1),bev=.06); b.box('paint',(-.02,.015,2.95),(8.5,2.31,1.0),bev=.10); b.tint=DK; b.box('dark',(-.1,.06,2.0),(8.2,1.98,1.0))
b.tint=(.85,.8,.75)
for sy in(1,): side('graf',-3.30,-4.55,.45,1.55,sy,.0,[(.02,.02),(.48,.02),(.48,.48),(.02,.48)]); side('graf',3.15,1.95,.95,1.45,sy,.0,[(.52,.02),(.98,.02),(.98,.3),(.52,.3)]); side('graf',4.2,3.2,2.55,3.35,sy,.01,[(.02,.52),(.6,.52),(.6,.98),(.02,.98)])
# front: big flat windscreen, corner posts, destination box, bumper
b.tint=CRM
b.box('paint',(4.15,0,.85),(.5,2.3,.95),bev=.10); b.box('paint',(4.2,0,3.0),(.35,2.34,.9),bev=.12)
for y in(-1.1,0,1.1): b.box('paint',(4.32,y,1.95),(.09,.09,1.4),bev=.02)
b.add('glass',[(4.33,-1.06,1.3),(4.33,1.06,1.3),(4.33,1.06,2.55),(4.33,-1.06,2.55)],[(0,1,2,3)],smooth=False)
b.tint=(.6,.6,.6); b.box('alu',(4.45,0,.48),(.14,2.36,.24),bev=.05); b.tint=(1,1,1)
for y in(-.8,.8): b.lathe('chrome',(4.40,y,.92),(1,0,0),[(0,.14),(.04,.14),(.045,.12),(.02,.11)],22); b.lathe('glow',(4.41,y,.92),(1,0,0),[(0,.115),(.02,.10),(.03,0)],20); empty('head_'+('L' if y>0 else 'R'),(4.5,y,.92))
b.tint=(.55,.05,.04); b.box('paint',(4.43,0,1.10),(.03,1.0,.10)); 
b.tint=(1,1,1); f=bpy.data.curves.new('t','FONT'); f.body='ROBOT HEART'; f.size=.3; f.align_x='CENTER'; f.extrude=.01; o=bpy.data.objects.new('t',f); sc.collection.objects.link(o); bpy.context.view_layer.update(); me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
b.tint=(.06,.05,.05); b.add('paint',[(4.385+v.co.z,v.co.x*.86,2.9+v.co.y) for v in me.vertices],[tuple(p.vertices) for p in me.polygons],smooth=False); bpy.data.objects.remove(o)
# entry and cab
b.tint=(1,1,1); b.box('dark',(3.75,.05,1.6),(1.0,2.27,1.75),bev=.02)
for sy in(1,):
    for x in(4.25,3.72,3.28): b.tube('steel',[(x,sy*1.21,.35),(x,sy*1.21,2.6)],.022,6)
    b.box('alu',(3.75,sy*1.2,.42),(1.05,.22,.05)); b.tube('alu',[(3.5,sy*1.22,.6),(3.5,sy*1.22,1.9)],.016,6)
    b.tint=(.5,.55,.55); b.box('alu',(3.98,sy*1.19,1.5),(.46,.03,1.95),bev=.02); b.tint=(1,1,1)
    # cash machine and boxes behind the speakers
    b.tint=(.55,.62,.68); b.box('paint',(-4.18,sy*1.25,1.62),(.34,.16,.62),bev=.03); b.tint=(1,1,1); b.box('dark',(-4.18,sy*1.34,1.76),(.22,.02,.16)); b.box('alu',(-3.6,sy*1.22,1.62),(.30,.10,.34),bev=.02); b.box('dark',(-3.55,sy*1.2,2.15),(.42,.06,.45))
    b.tint=(.6,.08,.10); b.box('paint',(-4.2,sy*1.2,2.18),(.40,.04,.22)); b.tint=(1,1,1)
    for i in range(6): b.box('dark',(-4.62,sy*1.19,.75+i*.06),(.34,.03,.028))
    # cables
    for i in range(5): C=cat([(-3.4,sy*1.22,2.5-.05*i),(-3.9,sy*1.28,2.25-.07*i),(-4.5,sy*1.25,2.55)],6); b.tube('dark',[V(c) for c in C],.012,5)
st=empty('steer',(3.75,-.62,1.75)); w=B2(); ax=V((-.35,0,.93)).normalized(); w.torus('black',(0,0,0),ax,.26,.017,30,7); w.lathe('black',(0,0,0),ax,[(-.03,.05),(.02,.045),(.025,0)],14); q=ax.orthogonal().normalized(); z=ax.cross(q)
for i in range(3): a=i*2*pi/3; w.tube('black',[(0,0,0),(q*math.cos(a)+z*math.sin(a))*.26],.012,5)
w.make('steer',parent=st); b.tube('black',[(3.75,-.62,1.75),(3.95,-.62,1.2)],.03,7); b.box('leather',(3.3,-.62,1.25),(.5,.5,.14),bev=.05); b.box('leather',(3.06,-.62,1.6),(.12,.5,.65),bev=.05); b.box('dark',(4.12,0,1.28),(.3,2.0,.12)); empty('seat',(3.35,-.62,2.02))
# ---- woofer wall
def woofer(x,y,z,sy,r=.285):
    b.tint=(1,1,1); n=(0,sy,0); p=(x,y,z); b.lathe('steel',p,n,[(.0,r*1.06),(.018,r*1.06),(.022,r*.97)],34); b.tint=(.10,.10,.105); b.lathe('rubber',p,n,[(.018,r*.97),(.034,r*.90),(.012,r*.82)],34); b.tint=(.24,.24,.25); b.lathe('woof',p,n,[(.012,r*.835),(-.09,r*.36)],34); b.tint=(.62,.62,.62); b.lathe('woof',p,n,[(-.09,r*.36),(-.045,r*.24),(-.03,.0)],24)
    b.tint=(1,1,1)
    for i in range(8): t=i*pi/4+.2; b.rivet('steel',(x+math.cos(t)*r*1.02,y+sy*.018,z+math.sin(t)*r*1.02),n,.011)
def cab(x0,x1,z0,z1,sy,lid):
    cx=(x0+x1)/2; w=abs(x1-x0)-.03; y=sy*1.62; b.tint=DK; b.box('matte',(cx,sy*1.35,(z0+z1)/2),(w,.36,z1-z0-.03),bev=.025); b.box('matte',(cx,sy*1.50,z0+.02),(w,.24,.02)); b.box('matte',(cx,sy*1.50,z1-.02),(w,.24,.02))
    for x in(cx-w/2+.012,cx+w/2-.012): b.box('matte',(x,sy*1.50,(z0+z1)/2),(.024,.24,z1-z0-.04),bev=.006)
    for d in(-1,1):
        px,pz=cx+d*w*.245,(z0+z1)/2; hw,hh=w*.248,(z1-z0)/2-.02; I=[];O=[]
        for k in range(32):
            t=k*2*pi/32; c_,s_=math.cos(t),math.sin(t); q=min(hw/max(abs(c_),1e-6),hh/max(abs(s_),1e-6)); I.append(V((px+c_*.27,y-sy*.0,pz+s_*.27))); O.append(V((px+c_*q,y,pz+s_*q)))
        b.grid('matte',[I,O],close_v=True,flip=sy<0,smooth=False)
    b.tint=(.07,.07,.075)
    for x in(cx-w/2+.03,cx,cx+w/2-.03): b.box('matte',(x,sy*1.645,(z0+z1)/2),(.045,.05,z1-z0-.05),bev=.012)
    for z in(z0+.04,z1-.04): b.box('matte',(cx,sy*1.645,z),(w,.05,.05),bev=.012)
    for d in(-1,1): woofer(cx+d*w*.245,sy*1.635,(z0+z1)/2,sy)
    for i in range(16): b.box('dark',(cx-w/2+.06+i*w/16.5,sy*1.655,z0+.04),(.03,.02,.03),bev=.004)
    if lid: # dusty slanted lids
        b.tint=(.42,.41,.39) if lid>0 else (.12,.115,.11); s=lid; za=z1 if s>0 else z0; zb=za+s*.40
        v=[(cx-w/2,sy*1.62,za),(cx+w/2,sy*1.62,za),(cx+w/2,sy*1.30,zb),(cx-w/2,sy*1.30,zb),(cx-w/2,sy*1.18,za),(cx+w/2,sy*1.18,za),(cx+w/2,sy*1.18,zb),(cx-w/2,sy*1.18,zb)]
        b.add('matte',v,[f if sy*s<0 else f[::-1] for f in((0,1,2,3),(3,2,6,7),(1,5,6,2),(0,3,7,4))],smooth=False)
for sy in(1,):
    e=[3.37,2.16,.90,-.40,-1.81,-3.23]
    for i in range(5): cab(e[i],e[i+1],1.46,2.24,sy,1)
    e=[2.16,.90,-.40,-1.81,-3.23]
    for i in range(4): cab(e[i],e[i+1],.52,1.40,sy,-1)
    # video band, leaning out
    y0,y1=1.34,1.70; x0,x1=X(275),X(1130); za,zb=2.64,3.46; n=24; b.tint=(1,1,1)
    P=[[V((x0+(x1-x0)*i/n,sy*(y0+(y1-y0)*j),za+(zb-za)*j)) for j in(0,1)] for i in range(n+1)]; b.grid('led',P,[[(i/n*8.55/.82,j) for j in(0,1)] for i in range(n+1)],flip=sy>0)
    b.tint=DK; b.add('matte',[(x0,sy*y0,za),(x0,sy*y1,zb),(x0,sy*1.15,zb),(x0,sy*1.15,za),(x1,sy*y0,za),(x1,sy*y1,zb),(x1,sy*1.15,zb),(x1,sy*1.15,za)],[(0,1,2,3),(7,6,5,4),(1,5,6,2),(0,3,7,4)] if sy<0 else [(3,2,1,0),(4,5,6,7),(2,6,5,1),(4,7,3,0)],smooth=False)
    b.tint=(1,1,1)
    for z,y in((za,y0),(zb,y1)): b.tube('black',[(x0,sy*y,z),(x1,sy*y,z)],.018,6)
# ---- roof deck
b.tint=(.8,.75,.7); b.box('wood',(-.3,-.16,3.47),(9.1,3.22,.06)); b.tint=(1,1,1)
for sy in(1,):
    b.tube('steel',[(4.2,sy*1.45,3.86),(-4.8,sy*1.45,3.86)],.02,6); b.tube('steel',[(4.2,sy*1.45,3.68),(-4.8,sy*1.45,3.68)],.014,5)
    for i in range(11): b.tube('steel',[(4.2-i*.9,sy*1.45,3.46),(4.2-i*.9,sy*1.45,3.86)],.018,5)
RL=(.62,.42,.34); b.tint=RL; YR=-1.75
for x0,x1,zt in((4.22,-2.02,4.72),(-2.10,-4.82,4.55)):
    for z in(zt,(zt+3.5)/2,3.56): b.tube('steel',[(x0,YR,z),(x1,YR,z)],.021,6)
    n=max(2,round((x0-x1)/1.13))
    for i in range(n+1): x=x0+(x1-x0)*i/n; b.tube('steel',[(x,YR,3.46),(x,YR,zt)],.021,6)
b.tint=(1,1,1)
for x,zt in((4.22,4.72),(-4.82,4.55)):
    b.tint=RL
    for z in(zt,(zt+3.5)/2): b.tube('steel',[(x,YR,z),(x,.2,z)],.02,6)
    b.tube('steel',[(x,.2,3.46),(x,.2,zt)],.02,6); b.tint=(1,1,1); b.tube('steel',[(x,.2,3.86),(x,1.45,3.86)],.02,6)
# scaffold cube
R_='steel'; b.tint=(.75,.5,.4); x0,x1=1.95,-1.15; Zt=5.72
C=[(x0,1.05),(x1,1.05),(x1,-1.05),(x0,-1.05)]
for x,y in C:
    b.tube(R_,[(x,y,3.5),(x,y,Zt)],.032,8); b.tube(R_,[(x+(.5 if x>0 else -.5)*1.0,y,3.5),(x,y,4.1)],.022,6)
for z in(Zt,Zt-.17,5.1): b.tube(R_,[(x,y,z) for x,y in C],.030,8,closed=True)
for x in(.9,-.1): b.tube(R_,[(x,-1.05,Zt),(x,1.05,Zt)],.026,7)
for sy in(-1,1): b.tube(R_,[(x0,sy*1.05,5.1),(1.2,sy*1.05,Zt)],.02,6); b.tube(R_,[(x1,sy*1.05,5.1),(-.4,sy*1.05,Zt)],.02,6)
for x in(1.95,-1.15):
    for y in(-1.05,1.05):
        b.X=T((x+(.22 if x>0 else -.22),y*1.05,5.18),rz=(0 if x>0 else pi),ry=.4); b.tint=(1,1,1); b.box('dark',(0,0,0),(.34,.44,.56),bev=.03); b.lathe('black',(.17,0,-.06),(1,0,0),[(0,.16),(.01,.15),(-.03,.05),(-.02,0)],18); b.X=None; b.tint=(.75,.5,.4)
# dj table and gear
b.tint=(.8,.8,.8); b.box('wood',(.35,.55,4.35),(2.0,.65,.06)); b.tint=(1,1,1)
for x in(-.55,1.25):
    for y in(.28,.82): b.tube('steel',[(x,y,3.5),(x,y,4.33)],.018,5)
for i in range(4): b.box('dark',(-.35+i*.46,.55,4.42),(.40,.38,.08),bev=.012); b.lathe('chrome',(-.35+i*.46-.06,.55,4.465),(0,0,1),[(0,.12),(.012,.12),(.014,0)],22)
b.box('dark',(-2.6,.5,4.05),(1.0,.6,.42),bev=.03); b.box('dark',(-2.9,.5,4.4),(.5,.5,.3),bev=.03); b.box('alu',(-2.3,.5,4.42),(.42,.5,.26),bev=.02)
b.tube('steel',[(-1.9,.8,3.5),(-1.9,.8,4.1)],.02,5)
# ---- horn stacks hung off both ends
def horn(x,y,z,w,h,d,sy,t):
    b.tint=t; f=[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]; k=[(a*.22,c*.30) for a,c in f]; V0=[(x+a,y,z+c) for a,c in f]; V1=[(x+a*.93,y,z+c*.90) for a,c in f]; V2=[(x+a,y-sy*d,z+c) for a,c in k]
    b.add('matte',V0+V1,[(i,(i+1)%4,(i+1)%4+4,i+4) if sy<0 else (i+4,(i+1)%4+4,(i+1)%4,i) for i in range(4)],smooth=False)
    b.add('matte',V1+V2,[(i,(i+1)%4,(i+1)%4+4,i+4) if sy<0 else (i+4,(i+1)%4+4,(i+1)%4,i) for i in range(4)],smooth=False); b.add('dark',V2,[(0,1,2,3) if sy<0 else (3,2,1,0)],smooth=False)
def stack(cx,z0,W_,rows,tilt,lift):
    H=sum(rows); b.X=T((cx,0,z0))@Matrix.Rotation(tilt,4,'Y'); 
    for sy in(1,):
        z=0
        for h in rows:
            for c in range(3): horn((c-1)*W_/3,sy*1.05,z+h/2,W_/3,h,.55,sy,(.40,.41,.43) if (c+int(z*7))%3 else (.46,.46,.47))
            z+=h
    b.tint=(.22,.22,.235); b.box('matte',(0,-.15,H/2),(W_-.02,1.25,H),bev=.02)
    for sy in(1,):
        for x in(-W_/2,W_/2): b.box('matte',(x,sy*.78,H/2),(.03,.60,H),bev=.008)
        for z in(0,H): b.box('matte',(0,sy*.78,z),(W_,.60,.03),bev=.008)
    b.tint=(.75,.5,.4)
    for x in(-W_/2-.03,W_/2+.03):
        for y in(-1.06,1.06): b.tube('steel',[(x,y,-.06),(x,y,H+.05)],.022,6)
    for z in(-.06,H+.05): b.tube('steel',[(-W_/2,-1.06,z),(W_/2,-1.06,z),(W_/2,1.06,z),(-W_/2,1.06,z)],.022,6,closed=True)
    b.tint=(1,1,1); b.box('alu',(0,.6,H+.32),(.22,.10,.16),bev=.02); b.box('glow',(0,.655,H+.32),(.18,.01,.12),bev=.002); b.tube('black',[(0,.6,H),(0,.6,H+.25)],.012,5); b.X=None
    b.tint=(.75,.5,.4)
    s=1 if cx>0 else -1
    for y in(-1.0,1.0): b.tube('steel',[(cx+s*W_*.35,y,z0),(s*4.35,y,.55)],.035,7); b.tube('steel',[(cx-s*W_*.45,y,z0+H*.75),(s*4.2,y,3.9)],.028,7); b.tube('steel',[(cx-s*W_*.1,y,z0),(s*4.45,y,1.7)],.028,7)
stack(5.55,2.60,1.50,[.72,.36,.72,.62],-.05,0); stack(-6.42,2.85,2.12,[.88,.98,.32,.88],.0,0)
def column(cx,z0,n,w):
    for sy in(1,):
        for i in range(n):
            b.X=T((cx,sy*1.10,z0+i*.36),rx=-sy*(.10-.05*i)); b.tint=DK; b.box('matte',(0,-sy*.18,.17),(w,.42,.34),bev=.02); horn(0,sy*.05,.17,w*.94,.30,.22,sy,(.08,.08,.085)); b.X=None
column(3.80,3.50,4,.84); column(-4.42,3.50,5,.80)
# ---- pillows
def pillow(x,y,z,w,h,rz,rx,t):
    b.X=T((x,y,z),rz=rz,rx=rx); b.tint=t; P=[];Q=[]
    for i in range(15):
        u=i/14*2-1; R=[];S=[]
        for j in range(15):
            v=j/14*2-1; k=((1-u*u)*(1-v*v))**.42*.26*(1+.10*math.sin(u*9+v*5+x)); q=1-.10*(1-abs(u))*abs(v)**3-.0; e=1+.03*(abs(u*v)**3); R.append(V((u*w/2*e*(1-.10*(1-v*v)*abs(u)**6),k,v*h/2*e*(1-.10*(1-u*u)*abs(v)**6)))); S.append(V((R[-1].x,-k,R[-1].z)))
        P.append(R);Q.append(S)
    b.grid('cloth',P,[[(q.x,q.z) for q in r] for r in P],flip=False); b.grid('cloth',Q,[[(q.x,q.z) for q in r] for r in Q],flip=True); b.X=None
PK=(.72,.36,.36);PE=(.82,.50,.38);GY=(.40,.42,.48);RD=(.45,.08,.10)
for i,(x,y,z,w,h,rz,rx,t) in enumerate([(-5.35,1.25,1.45,1.25,1.7,.1,.12,GY),(-6.55,1.15,1.40,1.35,1.7,-.2,.1,PK),(-5.95,.85,1.75,1.2,1.4,.1,0,PE),(-7.05,.6,1.65,1.1,1.6,-.7,.1,PE),(-5.0,1.05,1.2,.9,1.5,.3,.05,PE),(-5.9,.2,2.0,1.4,1.3,.0,0,RD),(-7.0,-.4,1.6,1.1,1.6,.9,0,PK)]): pillow(x,y,z,w,h,rz,rx,t); b.tint=(1,1,1); b.tube('dark',[(x,y,z+h/2),(x*.99,y*.9,2.85)],.012,5)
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
b.tint=(1,1,1)
for s in(-1,1):
    for a in range(-nR,nR+1):
        main=a==0; 
        if a%2 and abs(a)!=nR: pass
        for i in range(9):
            p,q=pts[s,a,i],pts[s,a,i+1]; b.tube('alu' if main else 'steel',[p,q],.024 if main else .013,7 if main else 5); led(p,q)
    for i in range(1,9):
        for a in range(-nR,nR): p,q=pts[s,a,i],pts[s,a+1,i]; b.tube('steel',[p,q],.010,5); (i%2==0) and led(p,q)
        if i%2==0: b.tube('steel',[pts[s,0,i],(hx,0,hz+.1)],.008,4)
b.tint=(.8,.75,.72); b.tube('alu',[(hx,0,4.4),(hx,0,hz+1.02)],.05,12)
for sx,sy in((1,1),(1,-1),(-1,1),(-1,-1)): b.tube('steel',[(hx+sx*.9,sy*.8,Zt),(hx,0,6.35)],.018,6); b.tube('steel',[(hx+sx*1.3,sy*1.0,Zt),(hx+sx*.92,0,hz-.72)],.013,5)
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
    kd=w[5]; I,O=ring(w,-.004),ring(w,.045); n_=len(I); b.tint=(.62,.05,.06) if kd=='red' else (.50,.49,.46)
    G_=[[(x,YS-.004,z) for x,z in O],[(x,YS-.026,z) for x,z in ring(w,.034)],[(x,YS-.026,z) for x,z in ring(w,.008)],[(x,YS+.05,z) for x,z in I]]; b.grid('paint' if kd=='red' else 'alu',G_,close_v=True,flip=False,smooth=False)
    b.tint=(1,1,1); b.add('glass',[(x,YS+.022,z) for x,z in I],[tuple(range(n_))],smooth=False); cx=(w[0]+w[1])/2; cz=(w[2]+w[3])/2; ww=w[1]-w[0]; hh=w[3]-w[2]
    if kd in('c','half'): # pale curtains hang behind these
        P_=[]; m_=28
        for i in range(m_+1): x=w[0]-.03+(ww+.06)*i/m_; y=YS+.105+.016*math.sin(i*1.9)+.008*math.sin(i*4.3); P_.append([(x,y,w[2]-.03),(x,y+.01*math.sin(i),(w[3]-.24) if kd=='half' else w[3]+.03)])
        b.tint=(.46,.47,.43); b.grid('cloth',P_); b.tint=(1,1,1)
    if kd=='half': b.tint=(.40,.39,.37); b.box('alu',(cx,YS+.012,w[3]-.24),(ww,.03,.028),bev=.004)
    if kd=='cab':
        b.tint=(.45,.44,.42); b.box('alu',(cx+.04,YS+.012,cz+.05),(.03,.03,hh-.10),bev=.004); b.box('alu',(cx,YS+.012,w[2]+.30),(ww,.03,.03),bev=.004)
b.tint=(.10,.09,.09); b.box('dark',(0,YS+.24,1.9),(8.4,.02,1.0),bev=.002)
# skirt edge and side marker boxes
b.tint=(.50,.40,.36); b.box('alu',(-3.72,YS,.37),(.98,.05,.05),bev=.01); b.box('alu',(-.02,YS,.37),(3.86,.05,.05),bev=.01); b.box('alu',(3.79,YS,.37),(1.20,.05,.05),bev=.01)
# rusty frame: rail along the body, angled brackets under the deck, posts at both ends
RU=(.62,.40,.30); b.tint=RU; b.box('rust',(-.12,YS-.045,2.62),(9.1,.07,.07),bev=.008); b.box('rust',(-.3,-1.74,3.42),(9.14,.06,.10),bev=.01)
for x in(-4.62,-3.42,-1.52,-.12,1.32,3.08,4.24):
    b.box('rust',(x,YS-.04,2.98),(.075,.07,.86),bev=.008); b.box('rust',(x,-1.46,3.40),(.07,.58,.06),bev=.008); p,q=V((x,YS-.07,2.52)),V((x,-1.72,3.38)); t=(q-p).normalized(); n=V((1,0,0)).cross(t); b.box('rust',(p+q)/2,(.07,.07,(q-p).length),Matrix((V((1,0,0)),n,t)).transposed(),.008)
for x in np.arange(-4.6,4.3,.74): b.box('rust',(x,-1.46,3.415),(.035,.56,.035),bev=.004)
for x,z0 in((4.44,.42),(-4.62,1.60)): b.box('rust',(x,YS-.05,(z0+3.42)/2),(.085,.085,3.42-z0),bev=.008)
b.tint=(.55,.53,.50); b.lathe('alu',(-2.86,YS,2.42),(0,-1,0),[(0,.05),(.10,.05),(.11,.035),(.02,.03)],12); b.tint=(.10,.09,.08); b.box('dark',(-3.02,YS-.006,2.42),(.62,.02,.20),bev=.004)
# ---- back end after photo 23: rounded engine box, set-back upper body with a wide window, square lamps at both edges. The closed engine cover has no photo, so it stays a plain panel
q3=lambda y,z:(.5-y/2.46,(z-.44)/3.0)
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
CO=[(.50,.27,.145),(.56,.32,.18),(.43,.23,.125)]
def petal(c,a,L,wd,cup,lift,tint,loop=False):
    u=V((math.cos(a),0,math.sin(a))); t=V((-u.z,0,u.x)); G=[]; nu,nv=8,4
    for i in range(nu+1):
        k=i/nu; w_=wd*max(0,math.sin(pi*(.06+.94*k)**1.45))**.62 if k<1 else 0; r=[]
        for j in range(nv+1): e=j/nv*2-1; r.append(c+u*L*(.10+.90*k)+t*w_*e+V((0,-1,0))*(lift*k+cup*(e*e)*w_-.0*L+.10*L*math.sin(pi*k)))
        G.append(r)
    fl.tint=tint
    if loop: E=[g[0] for g in G]+[g[-1] for g in G[::-1]]; I=[p.lerp(c+u*L*.58+V((0,-1,0))*lift*.6,.30) for p in E]; fl.grid('copper_',[E,I],[[(p.x,p.z) for p in q] for q in(E,I)],close_v=True); return
    uv=[[(p.x,p.z) for p in g] for g in G]; fl.grid('copper_',G,uv,flip=True)
M['copper_']=mat('copper_',(1,1,1),.66,.15,nor='alu_n.jpg',ns=.25)
def flower(px,py,r,kind,a0=.3,o=.16):
    c=V((fx(px),YS-o-rr(0,.05),fz(py))); r=r/196; t=CO[random.randrange(3)]; k=lambda:tuple(q*rr(.86,1.10) for q in t)
    if kind=='five': [petal(c,a0+i*2*pi/5,r,r*.36,.55,.10*r,k()) for i in range(5)]
    else:
        n=kind; [petal(c,a0+i*2*pi/n,r,r*.20,.3,.06*r,k(),True) for i in range(n)]; [petal(c+V((0,-.03,0)),a0+(i+.5)*2*pi/n,r*.68,r*.17,.5,.20*r,k()) for i in range(n)]; [petal(c+V((0,-.06,0)),a0+i*2*pi/6,r*.38,r*.13,.5,.22*r,k()) for i in range(6)]
    z_=.05 if kind=='five' else .11; fl.tint=t if kind=='five' else (.62,.50,.36); fl.lathe('copper_',c+V((0,-.04,0)),(0,-1,0),[(0,r*z_),(.03,r*z_),(.045,r*z_*.5),(.03,0)],12); fl.tint=(.55,.50,.46); fl.tube('steel',[c,(c.x,YS,c.z)],.016,6)
for f in((1310,710,150,'five',.35,.30),(1348,528,78,'five',.9,.2),(1530,775,80,'five',.2),(1585,895,50,'five',.5),(1435,690,48,'five',.0),(1072,585,52,'five',.6),(1172,650,52,'five',.1),(395,935,78,'five',.4),(655,835,74,'five',.9),(865,900,82,'five',.2),(1225,895,86,'five',.55,.22),(1245,995,48,'five',.1),(455,830,46,'five',.3),(1005,800,40,'five',.8),
    (785,780,100,11,.1,.26),(1118,820,96,11,.3,.26),(1036,918,92,8,.0,.22),(985,1040,56,8,.2),(895,985,56,8,.4),(1325,938,58,9,.1),(318,1040,52,8,.3)): flower(*f)
fl.tint=(.70,.68,.64)
def daisy(px,py,r,o=.12): c=V((fx(px),YS-o,fz(py))); r/=196; [petal(c,i*pi/4+.2,r,r*.17,.2,.02,(.78,.75,.70)) for i in range(8)]; fl.lathe('alu',c,(0,-1,0),[(0,r*.3),(.03,r*.25),(.04,0)],10)
for p in((585,540,17),(592,562,17),(763,541,16),(814,530,17),(858,634,18),(588,625,16),(905,545,14),(912,512,14),(690,585,15),(1000,655,16),(860,693,15),(1070,495,14)): daisy(*p)
for p in((645,955,50),(742,935,48)): # fan-blade flowers
    c=V((fx(p[0]),YS-.16,fz(p[1]))); r=p[2]/196; [petal(c,i*pi/5,r,r*.15,.1,.02,(.62,.60,.57)) for i in range(10)]; fl.lathe('alu',c,(0,-1,0),[(0,r*.34),(.05,r*.34),(.06,r*.2),(.08,0)],16)
fl.tint=(.66,.64,.60) # wire stems
for q in([(590,560),(560,610),(505,660),(480,720)],[(763,555),(700,560),(660,600),(650,690),(600,760)],[(814,545),(800,590),(740,600),(735,660)],[(858,650),(880,690),(830,720)],[(905,560),(880,600),(858,634)],[(1000,670),(1030,700),(1010,740)],[(1070,510),(1095,530),(1090,560)],[(555,880),(480,900),(440,960),(470,1010)]): fl.tube('alu',[V(c) for c in cat([(fx(x),YS-.09-.03*(i%2),fz(y)) for i,(x,y) in enumerate(q)],6)],.007,4)
for (x0,y0),(x1,y1) in(((590,485),(480,700)),((850,480),(812,690)),((1095,480),(1165,760)),((1410,560),(1510,720))): fl.tint=(.70,.62,.56); fl.tube('steel',[(fx(x0),YS-.42,fz(y0)),(fx(x1),YS-.10,fz(y1))],.024,7) # pipes they hang from
fl.make('flowers')
b.make('body')
for n,(x,y) in {'FL':(2.55,1.02),'FR':(2.55,-1.02),'RL':(-2.6,1.0),'RR':(-2.6,-1.0)}.items(): wheel(n,x,y,.50,.30,rim=(.7,.68,.64) if y>0 else (.70,.47,.43))
bpy.context.view_layer.update()
print('TRIS',sum(len(p.vertices)-2 for o in sc.objects if o.type=='MESH' for p in o.data.polygons))
bpy.ops.wm.save_as_mainfile(filepath='/root/work/out/heart_raw.blend')
