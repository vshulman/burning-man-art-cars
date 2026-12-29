from lib2 import *
random.seed(5)
M['woof']=mat('woof',(1,1,1),.9,0); M['heart']=mat('heart',(.9,.9,.9),.3,0,emit=(1,.12,.5)); M['led']=mat('led',(.012,.012,.013),.55,0,emit=(0,0,0)); M['cloth']=mat('cloth',(1,1,1),.95,0,nor='canvas_n.jpg'); M['graf']=mat('graf',tex='graf_c.jpg',rough=.6)
X=lambda p:(672-p)/100; Z=lambda p:(915-p)/100
CRM=(.80,.72,.56); GR=(.36,.37,.39); DK=(.05,.05,.053); RSTY=(.30,.17,.12)
b=B2()
# ---- bus shell, UK double-decker with the roof cut off
b.tint=CRM
W=1.18
def side(m,x0,x1,z0,z1,sy,o=0,uv=None): 
    v=[(x0,sy*(W+o),z0),(x1,sy*(W+o),z0),(x1,sy*(W+o),z1),(x0,sy*(W+o),z1)]; b.add(m,v,[(0,1,2,3) if sy*(x1-x0)<0 else (3,2,1,0)],uv or [(p[0]*.35,p[2]*.35) for p in v],smooth=False)
b.box('paint',(-.25,0,1.15),(8.3,2.3,1.5),bev=.06); b.box('paint',(-.30,0,2.95),(9.1,2.34,1.0),bev=.10); b.tint=DK; b.box('dark',(-.3,0,2.25),(8.0,2.1,.9))
b.tint=(.85,.8,.75)
for sy in(-1,1): side('graf',-3.30,-4.55,.45,1.55,sy,.0,[(.02,.02),(.48,.02),(.48,.48),(.02,.48)]); side('graf',3.15,1.95,.95,1.45,sy,.0,[(.52,.02),(.98,.02),(.98,.3),(.52,.3)]); side('graf',4.2,3.2,2.55,3.35,sy,.01,[(.02,.52),(.6,.52),(.6,.98),(.02,.98)])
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
b.tint=(1,1,1); b.box('dark',(3.75,0,1.6),(1.0,2.37,1.75),bev=.02)
for sy in(-1,1):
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
b.tint=(.8,.75,.7); b.box('wood',(-.3,0,3.47),(9.1,2.9,.06)); b.tint=(1,1,1)
for sy in(-1,1):
    b.tube('steel',[(4.2,sy*1.45,3.86),(-4.8,sy*1.45,3.86)],.02,6); b.tube('steel',[(4.2,sy*1.45,3.68),(-4.8,sy*1.45,3.68)],.014,5)
    for i in range(11): b.tube('steel',[(4.2-i*.9,sy*1.45,3.46),(4.2-i*.9,sy*1.45,3.86)],.018,5)
for x in(4.2,-4.8): b.tube('steel',[(x,-1.45,3.86),(x,1.45,3.86)],.02,6)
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
for i,(x,y,z,w,h,rz,rx,t) in enumerate([(-5.35,1.25,1.45,1.25,1.7,.1,.12,GY),(-6.55,1.15,1.40,1.35,1.7,-.2,.1,PK),(-5.95,.85,1.75,1.2,1.4,.1,0,PE),(-7.05,.6,1.65,1.1,1.6,-.7,.1,PE),(-5.0,1.05,1.2,.9,1.5,.3,.05,PE),(-5.9,.2,2.0,1.4,1.3,.0,0,RD),(-7.0,-.4,1.6,1.1,1.6,.9,0,PK),(-5.4,-1.25,1.45,1.3,1.6,-.1,-.12,PE),(-6.5,-1.15,1.42,1.3,1.7,.2,-.1,GY),(-5.95,-.8,1.8,1.2,1.4,0,0,PK),(-5.0,-1.05,1.2,.9,1.5,.2,-.05,RD)]): pillow(x,y,z,w,h,rz,rx,t); b.tint=(1,1,1); b.tube('dark',[(x,y,z+h/2),(x*.99,y*.9,2.85)],.012,5)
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
# ---- the side without speakers: dusty pink panels, bus windows, rusty brackets under the deck
PINK=(.80,.47,.42); b.tint=PINK
def panel(x0,x1,z0,z1,t,o=.0,m='paint'): b.tint=t; b.box(m,((x0+x1)/2,-(1.165+o),(z0+z1)/2),(abs(x1-x0),.05,z1-z0),bev=.012)
xs=[4.15,3.05,1.62,.62,-.75,-2.15,-3.55,-4.35]
panel(4.35,-4.6,2.42,3.42,PINK); panel(1.75,-1.72,.52,1.52,(.76,.44,.40)); panel(4.35,3.35,.5,1.52,PINK); panel(-3.42,-4.6,.5,1.52,PINK); panel(3.4,1.7,1.12,1.52,PINK); panel(-1.7,-3.45,1.12,1.52,PINK)
b.tint=(.10,.09,.09); b.box('dark',(-.1,-1.10,1.97),(8.9,.06,.95)); b.box('dark',(0,-1.0,.42),(3.4,.3,.2))
for i in range(len(xs)-1):
    a,c=xs[i],xs[i+1]; panel(a+.09,a-.09,1.5,2.44,PINK); w=abs(a-c)-.18; cx=(a+c)/2
    b.tint=(.55,.55,.53); 
    for z in(1.55,2.38): b.box('alu',(cx,-1.185,z),(w,.03,.05),bev=.01)
    for x in(cx-w/2+.02,cx+w/2-.02): b.box('alu',(x,-1.185,1.965),(.045,.03,.86),bev=.01)
    b.tint=(1,1,1); b.add('glass',[(cx-w/2,-1.175,1.57),(cx+w/2,-1.175,1.57),(cx+w/2,-1.175,2.37),(cx-w/2,-1.175,2.37)],[(0,1,2,3)],smooth=False)
panel(-4.42,-4.6,1.5,2.44,PINK)
b.tint=(.42,.24,.16)
for z in(2.46,3.02): b.box('rust',(-.1,-1.205,z),(8.9,.035,.05),bev=.006)
for i in range(8): x=4.0-i*1.21; b.tube('rust',[(x,-1.19,2.95),(x,-1.43,3.42)],.024,6); b.tube('rust',[(x,-1.19,3.40),(x,-1.45,3.42)],.024,6)
b.box('rust',(-.3,-1.45,3.44),(9.1,.05,.08),bev=.008)
for x in(2.55,-2.6): # open arches
    for k in range(10): t0,t1=k*pi/10,(k+1)*pi/10; b.tint=(.14,.12,.12); b.tube('rubber',[(x+math.cos(t0)*.66,-1.19,.5+math.sin(t0)*.62),(x+math.cos(t1)*.66,-1.19,.5+math.sin(t1)*.62)],.028,6)
# ---- back end: pale paint over pink, wide rear window, square lamps at both edges, heavy bumper
b.tint=(.78,.72,.66); b.box('paint',(-4.60,0,2.86),(.10,2.30,1.05),bev=.04); b.tint=(.78,.55,.50); b.box('paint',(-4.60,0,1.42),(.10,2.30,1.0),bev=.04)
b.tint=(1,1,1); b.box('dark',(-4.56,0,2.20),(.06,2.0,.52))
b.tint=(.55,.5,.46); b.box('steel',(-4.72,0,.62),(.18,2.36,.24),bev=.03); b.tint=(1,1,1)
for y in(-1.0,1.0):
    for k in range(3): b.box('red' if k<2 else 'alu',(-4.665,y,1.12+k*.20),(.03,.20,.17),bev=.01)
b.make('body')
for n,(x,y) in {'FL':(2.55,1.02),'FR':(2.55,-1.02),'RL':(-2.6,1.0),'RR':(-2.6,-1.0)}.items(): wheel(n,x,y,.50,.30,rim=(.7,.68,.64))
bpy.context.view_layer.update()
print('TRIS',sum(len(p.vertices)-2 for o in sc.objects if o.type=='MESH' for p in o.data.polygons))
bpy.ops.wm.save_as_mainfile(filepath='/root/work/out/heart_raw.blend')
