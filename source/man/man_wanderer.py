# The Wanderer: a giant in plank armour striding over a boardwalk hill, staff in hand, bedroll and lantern on the back, wide hat
GLOW,NEON,SOFT,FLOOD=9,5,11,150; WARM=(1,.93,.84); H=1.9
Rz=Matrix.Rotation(math.radians(-24),4,'Z'); X=lambda p:Rz@V(p)
def limb(path,rad,n,us=9,gap=.10,phase=0,tint=WARM,cut=.3):
    f=shell([X((x,y,z+H)) for x,y,z in path],rad,X((0,1,0))); staves(f,n,np.linspace(.015,.985,us),gap,.06,tint,phase,cut); return f
def band(f,u,w=.22,seg=24,tint=(.72,.64,.55)): hoops(lambda uu,a:f(uu,a)+norm(f,uu,a,cen(f,uu))*.05,[u],w,.07,seg,1,None,tint)
def glowring(f,u,k=1.0): P=[cen(f,u).lerp(f(u,a),k) for a in np.linspace(0,TAU,25)]; tube('neon',P,.05,5)
lin=lambda *r:(lambda u,a,c=curve(r):c(u))
# hill of boards: radial, dished
hr=curve([(7.2,.0),(6.2,.75),(4.9,1.35),(3.3,1.75),(1.4,1.9),(.25,1.92)])
hill=lambda u,a:V((hr(u)[0]*math.cos(a),hr(u)[0]*math.sin(a),hr(u)[1]))
for r0,r1,n in((.0,.36,44),(.375,.70,30),(.715,.97,14)):
    us=np.linspace(r0+.004,r1,4)
    for i in range(n):
        a=TAU*(i+random.random()*.0)/n; plank([hill(u,a) for u in us],[(math.cos(a)*.5,math.sin(a)*.5,1)]*4,[2*pi*hr(u)[0]/n-.06 for u in us],.09,tone((.9,.88,.84)))
for i in range(9): a=TAU*(i+.5)/9; orb('lightsoft',(math.cos(a)*4.6,math.sin(a)*4.6,.55),.24,8)
orb('lightsoft',(0,0,.9),.4,8)
# legs
for y,hip,knee,ank,toe in((-.78,(.25,8.6),(1.75,5.0),(2.95,1.05),(4.15,.42)),(.78,(-.1,8.6),(-.55,4.75),(-2.75,1.75),(-2.05,.22))):
    kx,kz=knee; hx,hz=hip; ax_,az=ank
    th=limb([(hx,y,hz),(hx*.5+kx*.5+.12,y,hz*.5+kz*.5),(kx,y,kz)],lin((.86,.98),(.92,1.0),(.76,.82),(.60,.62)),11)
    sh=limb([(kx,y,kz-.12),(kx*.55+ax_*.45-.10,y,kz*.55+az*.45),(ax_,y,az+.15)],lin((.62,.64),(.74,.80),(.62,.62),(.46,.46)),10,phase=.5)
    band(th,.95);band(sh,.06);band(sh,.95);glowring(sh,.0,.96)
    tx,tz=toe; heel=(ax_-.45,az-.45) if ax_>0 else (ax_-.25,az-.1)
    limb([(heel[0],y,heel[1]),(ax_+.15,y,(az+tz)*.5+.02),(tx,y,tz)],lin((.40,.36),(.56,.56),(.60,.42),(.40,.22)),9,5)
    for u in(.3,.75): orb('lightsoft',cen(th,u),.2,8)
    for u in(.25,.7): orb('lightsoft',cen(sh,u),.17,8)
# body, leaning into the walk
bd=limb([(-.05,0,8.35),(.15,0,9.6),(.45,0,11.2),(.72,0,12.9),(.85,0,13.7)],lin((1.35,.95),(1.42,1.0),(1.55,1.08),(1.95,1.22),(1.85,1.10),(.72,.6)),18,11,.12)
for u in(.07,.97): band(bd,u,.3,34)
band(bd,.24,.34,34,(.52,.42,.34)); glowring(bd,.30,1.03)
for z in(9,10.4,11.8,12.9): orb('lightsoft',X((.1+(z-9)*.17,0,z+H)),.34,10,1.3)
# arms: far one swings back, near one holds the staff
SX,SY=3.55,2.35
a1=limb([(.75,1.75,13.0),(1.05,2.55,12.0),(1.35,2.65,10.75)],lin((.66,.62),(.60,.6),(.46,.46)),9); a2=limb([(1.40,2.65,10.6),(2.4,2.55,10.75),(3.15,2.40,11.25)],lin((.47,.47),(.50,.5),(.34,.34)),8)
b1=limb([(.7,-1.75,13.0),(.15,-2.55,11.9),(-.45,-2.7,10.6)],lin((.66,.62),(.60,.6),(.46,.46)),9); b2=limb([(-.5,-2.7,10.45),(-.75,-2.65,9.4),(-.45,-2.5,8.35)],lin((.47,.47),(.50,.5),(.34,.34)),8)
for f in(a1,b1): band(f,.95,.18); orb('lightsoft',cen(f,.5),.15,6)
for f in(a2,b2): band(f,.93,.18); glowring(f,0,.95); orb('lightsoft',cen(f,.5),.13,6)
def fist(c,ax,d): # fingers wrapped round
    c,ax,d=X(c),(X(ax)).normalized(),(X(d)).normalized(); s=ax.cross(d)
    for i in range(4): k=ax*(i-1.5)*.21; plank([c-d*.42+k,c+k+s*.27,c+d*.27+k+s*.1,c+d*.27+k-s*.1,c+k-s*.27,c-d*.42+k],[s,s,d,d,-s,-s],.18,.1,tone((.92,.78,.64)))
Hz=lambda p:(p[0],p[1],p[2]+H)
fist(Hz((SX,SY,11.4)),(.05,0,1),(1,0,0)); fist(Hz((-.35,-2.45,8.0)),(1,0,.2),(0,0,-1))
st=cat([(SX-.30,SY+.05,.6-H+.35),(SX-.12,SY,5),(SX+.02,SY-.03,10),(SX+.1,SY,14.2),(SX+.32,SY,15.6),(SX+.12,SY,16.5),(SX-.32,SY,16.3),(SX-.28,SY,15.7)],5); tube('wood',[X(Hz(p)) for p in st],[.17]*20+[.15]*(len(st)-20),8,(.7,.6,.5))
# head, scarf, hat
nk=limb([(.88,0,13.6),(1.02,0,14.3)],lin((.45,.45),(.42,.42)),8,3,cut=0)
hd=limb([(1.05,0,14.2),(1.18,0,14.9),(1.28,0,15.75)],lin((.52,.58),(.72,.80),(.74,.82),(.66,.72)),12,7,.05,cut=0); orb('lightsoft',X(Hz((1.17,0,14.95))),.34,10)
ht=X(Hz((1.30,0,15.65))); axh=(X((.10,0,1))).normalized(); R=V((0,0,1)).rotation_difference(axh).to_matrix()
wav=lambda a:.16*math.cos(2*a)+.05*math.sin(5*a)
for i in range(34): # brim, a fan of boards
    a=TAU*i/34; P=[ht+R@V((math.cos(a)*r,math.sin(a)*r,(r-.7)*.10+wav(a)*((r-.7)/1.5)**2*2.0-.05)) for r in(.62,1.1,1.6,2.15+.08*random.random())]; plank(P,[axh]*4,[TAU*r/34-.02 for r in(.62,1.1,1.6,2.15)],.06,tone((.82,.72,.6)))
cr=lambda u,a:ht+R@V((lambda r,z:(math.cos(a)*r*(1-.10*u*math.cos(2*a)),math.sin(a)*r,z))(*[(.84-.10*u),1.25*u]))
staves(cr,16,[0,.5,1],.02,.05,(.82,.72,.6)); hoops(cr,[.14],.26,.09,28,1,None,(.42,.30,.22)); lathe('wood',ht+axh*1.2,[(0,.72),(.12,.45),(.10,.01)],14,(.78,.68,.56),axh)
sc_=lambda u,v:X(Hz((1.0-1.2*u-3.2*u*u*0-2.6*u,-.55+.35*math.sin(u*5)+.1*v,13.95-.9*u+.45*math.sin(u*7+.6)*u-v*(.75-.25*u)))) # scarf tail in the wind
G=[[sc_(i/16,j/4) for j in range(5)] for i in range(17)]; add('canvas',[p for r in G for p in r],[(i*5+j,i*5+j+1,(i+1)*5+j+1,(i+1)*5+j) for i in range(16) for j in range(4)],[(i*.3,j*.2) for i in range(17) for j in range(5)],(.95,.42,.30))
tube('canvas',[X(Hz((1.0+math.cos(a)*.72,math.sin(a)*.74,13.88+.08*math.sin(2*a)))) for a in np.linspace(0,TAU,22)],.24,8,(.95,.42,.30))
# pack: box of slats, bedroll, small lantern
pk=limb([(-1.35,0,10.0),(-1.15,0,11.5),(-.95,0,12.9)],lambda u,a:[(abs(math.cos(a))**.5*math.copysign(1,math.cos(a))*1.05)/(math.cos(a) or 1e-6) if abs(math.cos(a))>.02 else 1.05,(abs(math.sin(a))**.5)/(abs(math.sin(a)) or 1e-6)*.62 if abs(math.sin(a))>.02 else .62],18,3,.05,cut=0,tint=(.85,.72,.58))
for u in(.12,.55,.93): band(pk,u,.16,40,(.45,.34,.26))
orb('lightsoft',X(Hz((-1.15,0,11.4))),.3,8)
for y0,y1,c in((-1.55,1.55,(.62,.70,.78)),): tube('canvas',[X(Hz((-.95,y,13.4))) for y in np.linspace(y0,y1,5)],[.52,.56,.55,.56,.52],14,c); [lathe('canvas',X(Hz((-.95,y,13.4))),[(0,.52),(.02*s,.3),(.0,.01)],14,tuple(x*.8 for x in c),X((0,s,0))) for y,s in((y0,-1),(y1,1))]
L=X(Hz((-2.15,1.2,10.6))); tube('steel',[X(Hz((-1.7,1.0,12.4))),X(Hz((-2.15,1.2,12.3))),L+V((0,0,.55))],.035,5); lathe('wood',L,[(.35,.42),(.55,.06)],6,(.6,.5,.4)); lathe('wood',L,[(-.55,.02),(-.55,.34),(-.45,.34)],6,(.6,.5,.4)); lathe('lightsoft',L,[(-.45,.02),(-.44,.27),(.33,.32),(.35,.02)],6)
for a in np.linspace(0,TAU,7)[:-1]: flood((math.cos(a-.6)*10.5,math.sin(a-.6)*10.5,.4))
