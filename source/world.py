exec(open('lib.py').read())
M.update({'wood':mat('wood',tex='wood_c.jpg',nor='wood_n.jpg',rough=.8),'canvas':mat('canvas',tex='canvas_c.jpg',nor='canvas_n.jpg',rough=.9),
 'neon':mat('neon',(.6,.6,.6),.3,0,emit=(1,1,1)),'steel':mat('steel',(.35,.35,.36),.45,.8),'white':mat('white',(.72,.70,.66),.55),'dark':mat('dark',(.03,.035,.045),.15),'cloth':mat('cloth',(.8,.8,.8),.85),'light':mat('light',(1,.85,.6),.4,0,emit=(1,.75,.4))})
allo=[]
def fin(b,name):
    e=bpy.data.objects.new(name,None); sc.collection.objects.link(e); o=b.make(name,parent=e); allo.extend(o)
def beam(b,p,q,w=.12,h=None,m='wood'):
    p,q=V(p),V(q); d=q-p; R=d.to_track_quat('X','Z').to_matrix(); L_=d.length; h=h or w; c=(p+q)/2; ou=random.random()
    n0=len(b.p.setdefault(m,[[],[],[],[]])[0]); b.box(m,c,(L_,w,h),R,.008)
    vs=b.p[m][0]; inv=R.transposed(); b.p[m][2][n0:]=[((inv@(V(v)-c)).x*.35+ou,((inv@(V(v)-c)).y+(inv@(V(v)-c)).z)*.6+ou*3) for v in vs[n0:]]
# ------- the Man: lattice timber figure on a stepped pavilion
b=B(); z=0
for i,(r,h) in enumerate([(7.5,.5),(6.2,.5),(5.0,.5)]):
    n=12; b.lathe('wood',(0,0,z),(0,0,1),[(h,.01),(h,r),(0,r)],n); z+=h
for i in range(12):
    a=2*pi*i/12; x,y=math.cos(a),math.sin(a); beam(b,(x*4.4,y*4.4,z),(x*3.4,y*3.4,z+4.2),.2); beam(b,(x*4.4,y*4.4,z),(math.cos(a+.52)*3.4,math.sin(a+.52)*3.4,z+4.2),.1); a2=a+2*pi/12
    beam(b,(x*3.5,y*3.5,z+4.2),(math.cos(a2)*3.5,math.sin(a2)*3.5,z+4.2),.18); beam(b,(x*3.5,y*3.5,z+4.25),(0,0,z+5.4),.14)
    b.tube('light',[(x*3.55,y*3.55,z+4.05),(math.cos(a2)*3.55,math.sin(a2)*3.55,z+4.05)],.03,5)
z+=5.3
def limb(a,c,w0,w1,depth=.34):
    a,c=V(a),V(c); d=(c-a); s=V((0,1,0)).cross(d.normalized()).normalized(); s=s if abs(s.x)+abs(s.z)>.1 else V((1,0,0))
    n=max(3,int(d.length/.42)); R=[]
    for sx in(-1,1):
        for sy in(-1,1):
            p0=a+s*w0*sx+V((0,depth*sy,0)); p1=c+s*w1*sx+V((0,depth*sy*.8,0)); beam(b,p0,p1,.09); R.append((p0,p1))
        b.tube('neon',[a+s*w0*sx*1.05+V((0,depth*1.35,0)),c+s*w1*sx*1.05+V((0,depth*1.2,0))],.035,6); b.tube('neon',[a+s*w0*sx*1.05-V((0,depth*1.35,0)),c+s*w1*sx*1.05-V((0,depth*1.2,0))],.035,6)
    for i in range(n+1):
        t=i/n; Q=[p.lerp(q,t) for p,q in R]; beam(b,Q[0],Q[1],.05);beam(b,Q[2],Q[3],.05);beam(b,Q[0],Q[2],.05);beam(b,Q[1],Q[3],.05)
        if i<n:
            Q2=[p.lerp(q,(i+1)/n) for p,q in R]; k=i%2; beam(b,Q[0 if k else 2],Q2[2 if k else 0],.04); beam(b,Q[1 if k else 3],Q2[3 if k else 1],.04)
for sd in(1,-1):
    limb((sd*1.15,0,z),(sd*.62,0,z+5.2),.30,.42); limb((sd*1.35,0,z+9.3),(sd*2.15,0,z+4.6),.26,.18,.24)
limb((0,0,z+5.0),(0,0,z+9.6),.62,1.35,.42); limb((0,0,z+9.6),(0,0,z+10.3),.22,.20,.2)
hd=[(z+10.2,.10),(z+10.5,.42),(z+11.2,.62),(z+11.9,.55),(z+12.4,.12)]
for i in range(8):
    a=2*pi*i/8; b.tube('wood',[(math.cos(a)*r,math.sin(a)*r,h) for h,r in cat(hd,4)],.04,5)
    if i%2==0: b.tube('neon',[(math.cos(a)*r*1.06,math.sin(a)*r*1.06,h) for h,r in cat(hd,4)],.03,5)
for h,r in hd[1:4]: b.torus('wood',(0,0,h),(0,0,1),r,.04,24,5)
fin(b,'man')
# ------- Temple: tiered lattice spire
b=B()
def poly(r,n,z,o=0): return [(r*math.cos(2*pi*(i+o)/n),r*math.sin(2*pi*(i+o)/n),z) for i in range(n)]
tiers=[(9,0,7.0,4.6),(6.4,5.2,5.0,9.0),(4.2,9.2,3.0,13.5),(2.4,13.4,1.2,18.5),(1.0,18.2,.08,25)]
for r0,z0,r1,z1 in tiers:
    n=16
    for i in range(n):
        for k in range(6):
            a,c=poly(1,n,0)[i],poly(1,n,0,1)[i]; t0,t1=k/6,(k+1)/6; rr0=r0+(r1-r0)*t0**1.4; rr1=r0+(r1-r0)*t1**1.4; zz0=z0+(z1-z0)*t0; zz1=z0+(z1-z0)*t1
            beam(b,(a[0]*rr0,a[1]*rr0,zz0),(c[0]*rr1,c[1]*rr1,zz1),.07); beam(b,(c[0]*rr0,c[1]*rr0,zz0),(a[0]*rr1,a[1]*rr1,zz1),.07); beam(b,(a[0]*rr0,a[1]*rr0,zz0),(a[0]*rr1,a[1]*rr1,zz1),.12)
    P0=poly(r0*1.06,n,z0+.05); 
    for i in range(n): beam(b,P0[i],P0[(i+1)%n],.16)
    if r0>1.5: b.lathe('light',(0,0,(z0+z1)/2),(0,0,1),[(-.8*(z1-z0)/2,.02),(-.5*(z1-z0)/2,r1*.35),(.5*(z1-z0)/2,r1*.3),(.8*(z1-z0)/2,.02)],10)
fin(b,'temple')
# ------- lamplighter spire
b=B(); beam(b,(0,0,0),(0,0,3.3),.10); 
for s in(1,-1): beam(b,(0,0,2.9),(s*.55,0,3.15),.05); beam(b,(s*.55,0,3.15),(s*.55,0,3.3),.04); b.lathe('light',(s*.55,0,2.92),(0,0,1),[(-.15,.0005),(-.14,.08),(0,.10),(.12,.07),(.14,.0005)],8); b.tube('steel',[(s*.55,0,3.15),(s*.55,0,3.05)],.012,5)
for a in range(4): beam(b,(math.cos(a*pi/2)*.4,math.sin(a*pi/2)*.4,0),(0,0,.7),.05)
fin(b,'lamp')
# ------- bicycle
b=B()
for x in(-.52,.52): b.torus('steel',(x,0,.34),(0,1,0),.32,.018,24,5); [b.tube('steel',[(x-math.cos(a)*.31,0,.34-math.sin(a)*.31),(x+math.cos(a)*.31,0,.34+math.sin(a)*.31)],.003,3) for a in np.linspace(0,pi,6)[:-1]]
for p,q in(((-.52,0,.34),(-.12,0,.30)),((-.52,0,.34),(-.22,0,.80)),((-.12,0,.30),(-.24,0,.90)),((-.12,0,.30),(.36,0,.76)),((-.21,0,.78),(.34,0,.84)),((.52,0,.34),(.32,0,.98))): b.tube('cloth',[p,q],.016,6)
b.tube('steel',cat([(.20,.30,1.05),(.30,.2,1.02),(.32,0,.98),(.30,-.2,1.02),(.20,-.30,1.05)],4),.012,5); b.box('dark',(-.25,0,.93),(.24,.13,.05)); b.tube('steel',[(-.12,0,.30),(-.05,.28,.0)],.01,4)
fin(b,'bike')
# ------- camp modules
def drape(b,m,P): b.grid(m,P,[[(p[0]*.25,p[1]*.25) for p in r] for r in P]); b.grid(m,[[V(p)-V((0,0,.01)) for p in r] for r in P],[[(p[0]*.25,p[1]*.25) for p in r] for r in P],flip=True)
b=B() # shade structure with furniture
W,D=9,6
for x in(-W/2,0,W/2):
    for y in(-D/2,D/2): b.tube('steel',[(x,y,0),(x,y,3.0 if y<0 else 2.6)],.035,6)
drape(b,'canvas',[[(x,y,2.8-.2*y/D*2*.5-.16*math.cos(x/W*4*pi)*0-.13*(1-(2*y/D)**2)*(1-abs(math.sin(x/W*2*pi))*.0)) for y in np.linspace(-D/2-.2,D/2+.2,10)] for x in np.linspace(-W/2-.2,W/2+.2,16)])
for i in range(3): b.box('cloth',(-3+i*2.6,.4,.4),(1.7,.8,.38),bev=.09); b.box('cloth',(-3+i*2.6,.75,.75),(1.7,.22,.6),bev=.08)
for y in(-D/2,D/2):
    pts=[(x,y,2.62-.12*abs(math.sin((x+W/2)/W*4*pi))) for x in np.linspace(-W/2,W/2,41)]; b.tube('steel',pts,.006,3)
    for p in pts[::2]: b.lathe('light',p,(0,0,-1),[(0,.01),(.03,.05),(.08,.045),(.10,.0005)],6)
fin(b,'camp_shade')
b=B() # geodesic dome with cover
r=4.5; rows=[]
for i in range(6): 
    ph=i/5*pi/2; rows.append([(r*math.cos(ph)*math.cos(2*pi*(j+.5*(i%2))/12),r*math.cos(ph)*math.sin(2*pi*(j+.5*(i%2))/12),r*math.sin(ph)) for j in range(12)])
for i in range(5):
    for j in range(12):
        a=rows[i][j]; b.tube('steel',[a,rows[i][(j+1)%12]],.03,5); b.tube('steel',[a,rows[i+1][j]],.03,5); b.tube('steel',[a,rows[i+1][(j-1)%12 if i%2==0 else (j+1)%12]],.03,5)
G=[[tuple(.985*q for q in rows[i][j%12]) for j in range(1,12)] for i in range(6)]; b.grid('canvas',G,[[(j*.4,i*.4) for j in range(11)] for i in range(6)],smooth=False); b.grid('canvas',G,[[(j*.4,i*.4) for j in range(11)] for i in range(6)],flip=True,smooth=False)
b.lathe('neon',(0,0,1.8),(0,0,1),[(-.4,.02),(0,.4),(.4,.02)],8)
fin(b,'camp_dome')
b=B() # RV
b.box('white',(0,0,1.75),(7.2,2.4,2.3),bev=.18); b.box('white',(3.1,0,2.35),(1.6,2.35,1.1),bev=.2); b.box('dark',(3.62,0,1.75),(.05,2.0,.7),Matrix.Rotation(-.0,3,'Y')); 
for x in(-2,-.4,1.2): b.box('dark',(x,1.205,2.0),(1.0,.03,.55)); b.box('dark',(x,-1.205,2.0),(1.0,.03,.55))
b.box('cloth',(0,1.21,1.25),(7.0,.02,.18),bev=.003); b.box('cloth',(0,-1.21,1.25),(7.0,.02,.18),bev=.003)
for x in(-2.2,2.4):
    for y in(-1.05,1.05): b.lathe('rubber',(x,y,.40),(0,1,0),[(-.13,.01),(-.13,.38),(.13,.38),(.13,.01)],18)
b.tube('light',[(-2.4,1.25,2.75),(2,1.25,2.75)],.03,5)
fin(b,'camp_rv')
b=B() # frontage: scaffold tower, flags, sound wall
for x in(-3,3):
    for a in((-.6,-.6),(.6,-.6),(-.6,.6),(.6,.6)): b.tube('steel',[(x+a[0],a[1],0),(x+a[0],a[1],7)],.03,5)
    for k in range(7): b.tube('steel',[(x-.6,-.6,k),(x+.6,-.6,k+1)],.02,4); b.tube('steel',[(x+.6,.6,k),(x-.6,.6,k+1)],.02,4); b.tube('steel',[(x-.6,-.6,k+1),(x-.6,.6,k+1)],.02,4)
    b.tube('neon',[(x-.65,-.68,.1),(x-.65,-.68,7),(x+.65,-.68,7),(x+.65,-.68,.1)],.04,5); b.tube('steel',[(x,0,7),(x,0,11)],.03,5)
    drape(b,'cloth',[[(x+u*1.6,.16*math.sin(u*5+x)*u,9.2+v*1.7) for v in np.linspace(0,1,5)] for u in np.linspace(0,1,10)])
    for k in range(3): b.box('dark',(x,-.3,.7+k*1.25),(1.1,.8,1.2),bev=.03)
b.box('wood',(0,0,.5),(4.6,2.6,1.0)); b.tube('neon',cat([(-3,-.7,7),(-1.5,-.7,5.9),(0,-.7,5.5),(1.5,-.7,5.9),(3,-.7,7)],8),.05,5)
fin(b,'camp_front')
b=B() # small tents and coolers
for x,y,h in((-2,0,1.5),(1.6,1,1.3),(.5,-2.2,1.4)):
    G=[[(x+1.4*math.cos(ph)*math.cos(a)*(1-.12*abs(math.sin(2*a))),y+1.2*math.cos(ph)*math.sin(a)*(1-.12*abs(math.sin(2*a))),h*math.sin(ph)) for a in np.linspace(0,2*pi,17)] for ph in np.linspace(0,pi/2-.01,7)]; b.grid('cloth',G,smooth=True)
for x,y in((3.2,-.5),(3.4,.4)): b.box('white',(x,y,.22),(.7,.42,.42),bev=.04)
fin(b,'camp_tents')
# ------- art: bloom of petals, and a great ring
b=B()
for k in range(3):
    n=9; 
    for i in range(n):
        a=2*pi*(i+k/3)/n; 
        G=[[V((math.cos(a+u*(.30-.05*k)*math.sin(pi*min(1,t*.95+.05)))*(.6+(4.6-k*1.3)*math.sin(t*1.45)),math.sin(a+u*(.30-.05*k)*math.sin(pi*min(1,t*.95+.05)))*(.6+(4.6-k*1.3)*math.sin(t*1.45)),.4+(3.2+k*1.9)*t**1.2+.25*u*u)) for u in np.linspace(-1,1,7)] for t in np.linspace(0,1,14)]
        b.grid('canvas',G,[[(u*.3,t) for u in range(7)] for t in np.linspace(0,1,14)]); b.grid('canvas',G,flip=True)
        b.tube('neon',[g[0] for g in G]+[g[-1] for g in G[::-1]],.03,5); b.tube('steel',[g[3]-V((0,0,.03)) for g in G],.035,5)
b.lathe('light',(0,0,1.6),(0,0,1),[(-1.2,.3),(0,.55),(1.4,.35),(2.2,.02)],14); b.lathe('steel',(0,0,0),(0,0,1),[(.5,.01),(.5,1.2),(0,1.5)],18)
fin(b,'art_bloom')
b=B(); 
for k in range(24):
    a=2*pi*k/24; a2=2*pi*(k+1)/24; f=lambda a,r,y:(r*math.cos(a),y,5.2+r*math.sin(a))
    for y in(-.35,.35): beam(b,f(a,5,y),f(a2,5,y),.12,m='steel'); beam(b,f(a,4.2,y),f(a2,4.2,y),.10,m='steel')
    beam(b,f(a,5,-.35),f(a2,4.2,.35),.05,m='steel'); beam(b,f(a,4.2,-.35),f(a,5,.35),.05,m='steel')
b.tube('neon',[(5.15*math.cos(t),-.4,5.2+5.15*math.sin(t)) for t in np.linspace(0,2*pi,72,endpoint=False)],.05,6,closed=True); b.tube('neon',[(4.05*math.cos(t),.4,5.2+4.05*math.sin(t)) for t in np.linspace(0,2*pi,72,endpoint=False)],.05,6,closed=True)
b.box('steel',(0,0,.12),(5,2.4,.24)); fin(b,'art_ring')
for o in allo:
    for x in bpy.context.selected_objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40),keep_sharp_edges=True)
from collections import Counter
C_=Counter()
for o in allo: C_[o.parent.name]+=sum(len(p.vertices)-2 for p in o.data.polygons)
print(C_)
bpy.ops.wm.save_as_mainfile(filepath=__import__('os').path.abspath('out/world_raw.blend'))
