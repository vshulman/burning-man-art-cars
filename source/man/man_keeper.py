# The Lantern Keeper: a hooded, robed giant of stacked bent boards, lit from inside, holding a lantern out on a crook
GLOW,NEON,SOFT=9,3,7; Z=1.0; WARM=(1,.93,.84)
deck(0,7.0,.5,24); deck(.5,5.7,.5,20)
fold=lambda u,a:1+(.085*math.cos(9*a+.6)+.035*math.cos(5*a+2))*max(0,1-u*1.25)
prof=curve([(3.75,3.45),(3.35,3.0),(2.75,2.35),(2.35,1.9),(2.25,1.7),(2.3,1.55),(1.95,1.25),(1.0,.85)])
robe=shell([(0,0,Z),(0,.05,Z+4),(-.05,.05,Z+8),(-.05,-.1,Z+11.9)],lambda u,a:[x*fold(u,a) for x in prof(u)],(1,0,0))
door=lambda u,a:abs(a-pi/2)<.36*math.sqrt(max(0,1-(u/.27)**2.6)) if u<.27 else False
front=-1 if robe(.1,-pi/2).y<robe(.1,pi/2).y else 1
dr=door if front>0 else (lambda u,a:door(u,-a))
hoops(robe,np.linspace(.012,.985,34),.255,.05,54,3,dr,WARM,.22)
for i in range(12): # ribs behind the boards
    a=TAU*(i+.5)/12
    us=np.linspace(.0,.97,9); us=[u for u in us if not dr(u,(a+pi)%TAU-pi)]
    P=[cen(robe,u).lerp(robe(u,a),.93) for u in us]; plank(P,[norm(robe,u,a,cen(robe,u)) for u in us],.13,.16,tone((.7,.66,.6)))
s=1 if front>0 else -1; E_=[]
for t in np.linspace(-1,1,11): # arch over the way in
    u=.27*(1-abs(t)**2.6)**(1/2.6) if abs(t)<1 else 0; E_.append((u,s*pi/2+.38*t))
plank([robe(u,a)+norm(robe,u,a,cen(robe,u))*.05 for u,a in E_],[norm(robe,u,a,cen(robe,u)) for u,a in E_],.26,.2,tone((.8,.74,.66)))
# lamps inside the robe
for z,r in((3.6,.5),(6.4,.5),(9.0,.42),(11.0,.32)): orb('lightsoft',(0,.2,Z+z),r*1.15,10,1.5)
beam((0,.2,Z),(0,.2,Z+12.6),.24,tint=(.6,.56,.5))
# hood
hd=curve([(1.05,1.0),(1.42,1.45),(1.62,1.72),(1.5,1.65),(1.08,1.25),(.5,.62),(.08,.1)])
hood=shell([(0,-.1,Z+11.5),(0,-.28,Z+12.7),(0,-.30,Z+13.9),(0,.0,Z+15.0),(0,.65,Z+15.9),(0,1.35,Z+16.4)],lambda u,a:hd(u),(1,0,0))
hs=-1 if hood(.3,-pi/2).y<hood(.3,pi/2).y else 1
face=lambda u,a:((u-.33)/.23)**2+((a-hs*pi/2)/.80)**2<1
hoops(hood,np.linspace(.02,.97,20),.225,.05,36,2,face,WARM,.1)
for i in range(8):
    a=TAU*(i+.5)/8; us=[u for u in np.linspace(.0,.95,9) if not face(u,(a+pi)%TAU-pi)]
    if len(us)>2 and max(np.diff(us))<.2: plank([cen(hood,u).lerp(hood(u,a),.93) for u in us],[norm(hood,u,a,cen(hood,u)) for u in us],.1,.1,tone((.7,.66,.6)))
R=[(.33+.245*math.sin(t),hs*pi/2+.85*math.cos(t)) for t in np.linspace(0,TAU,25)]; plank([hood(u,a)+norm(hood,u,a,cen(hood,u))*.05 for u,a in R],[norm(hood,u,a,cen(hood,u)) for u,a in R],.2,.16,(.78,.70,.6),caps=False)
orb('lightsoft',(0,-.35,Z+13.75),.78,16,1.3)
# sleeves: right one reaching out to the crook, left one folded across
def sleeve(path,r0,r1,n,droop): return hoops(shell(path,lambda u,a:[r0+(r1-r0)*u**1.5]*2 if 0 else (r0+(r1-r0)*u**1.5,(r0+(r1-r0)*u**1.5)*(1+droop*u)),(0,1,0)),np.linspace(.03,.985,n),.215,.045,26,2,None,WARM)
CX,CY=-4.75,-1.5
sleeve([(-1.35,-.05,Z+10.6),(-2.5,-.45,Z+10.35),(-3.75,-1.1,Z+10.75)],.72,.86,11,.45)
sleeve([(1.4,-.05,Z+10.5),(2.35,-.6,Z+9.0),(1.9,-1.75,Z+8.0),(.75,-2.35,Z+8.25)],.70,.80,16,.25)
def hand(c,d,up): # a mitt of short blocks closed round something
    c,d,up=V(c),V(d).normalized(),V(up).normalized(); s_=d.cross(up).normalized()
    for i in range(4): k=up*(i-1.5)*.24; plank([c-d*.55+k+s_*.0,c+k+s_*.24,c+d*.24+k+s_*.12,c+d*.24+k-s_*.12,c+k-s_*.24],[s_,s_,d,-s_,-s_],.2,.09,tone((.95,.8,.66)))
hand((CX,CY,Z+10.8),(-1,-.45,0),(0,0,1)); beam((-3.2,-.8,Z+10.65),(CX+.3,CY+.12,Z+10.8),.4,tint=(.8,.68,.56))
hand((.45,-2.45,Z+8.3),(-1,-.3,0),(0,.2,1))
orb('lightsoft',(-2.3,-.4,Z+10.4),.22,8); orb('lightsoft',(2.2,-.8,Z+8.9),.22,8)
# crook and lantern
K=[(CX,CY,.5),(CX,CY,Z+6),(CX,CY,Z+12),(CX-.05,CY,Z+14.6),(CX-.55,CY-.1,Z+15.9),(CX-1.5,CY-.2,Z+16.1),(CX-2.05,CY-.25,Z+15.3)]; tube('wood',cat(K,6),.15,8,(.72,.62,.52))
LX,LY,LZ=CX-2.05,CY-.25,Z+15.2; tube('steel',[(LX,LY,LZ),(LX,LY,LZ-.75)],.03,5)
top=LZ-.75; lathe('wood',(LX,LY,top-.55),[(0,1.02),(.08,1.0),(.55,.12),(.6,.02)],6,(.7,.6,.5)); lathe('wood',(LX,LY,top-2.6),[(-.12,.02),(-.12,.72),(.1,.74),(.1,.02)],6,(.7,.6,.5))
for i in range(6):
    a=TAU*i/6; p=lambda r,z:(LX+math.cos(a)*r,LY+math.sin(a)*r,z); beam(p(.68,top-2.5),p(.88,top-.5),.09,tint=(.65,.56,.46))
lathe('lightsoft',(LX,LY,top-2.45),[(0,.02),(.05,.58),(1.85,.76),(1.9,.02)],6)
# bulbs round the platform
for i in range(14):
    a=TAU*(i+.5)/14
    if abs(a-1.5*pi)<.35: continue
    p=(math.cos(a)*6.5,math.sin(a)*6.5); beam((*p,.45),(*p,1.35),.11,tint=(.8,.74,.66)); orb('light',(*p,1.5),.13,8)
for i in range(3): plank([(-1.3,-7.15-.32*i,.42-.14*i),(1.3,-7.15-.32*i,.42-.14*i)],[(0,0,1)]*2,.31,.08)
