# The Dancer: one leg up, arms thrown wide, made of bundles of long bent laths that twist through the body and fly off as streamers
GLOW,NEON,SOFT,FLOOD=9,6,11,130; WARM=(1,.93,.84)
# spiral ramp
RT=2.6; N=150; hel=lambda t:(6.6-3.6*t,t*3.6+.12)
for i in range(N):
    t=i/N; a=-pi/2+.55+TAU*RT*t*.75; r,z=hel(t); d=V((math.cos(a),math.sin(a),0)); wd=.95-.1*t; plank([d*(r-wd)+V((0,0,z)),d*(r+wd*.9)+V((0,0,z))],[(0,0,1)]*2,TAU*RT*.75*r/N*1.0+.03,.08,tone())
for i in range(0,N,5):
    t=i/N; a=-pi/2+.55+TAU*RT*t*.75; r,z=hel(t); d=V((math.cos(a),math.sin(a),0)); p=d*(r+.8); 
    if z>.3: beam(p,p+V((0,0,z)),.13,tint=(.8,.74,.66)); q=d*(r-.8); beam(q,q+V((0,0,z)),.12,tint=(.7,.64,.56))
    if i%10==0: beam(p+V((0,0,z)),p+V((0,0,z+.95)),.09,tint=(.8,.74,.66)); orb('light',p+V((0,0,z+1.05)),.10,6)
deck(3.55,2.55,.3,16); orb('lightsoft',(0,0,2.2),.6,12)
for i in range(6): a=TAU*i/6; orb('lightsoft',(math.cos(a)*4.4,math.sin(a)*4.4,.5),.22,8)
Z0=3.85
def bundle(path,rad,n,twist,tw=.14,seg=26,ends=None,lamp=0,tint=WARM,hoop=()):
    """n laths running along a path, wound round it. ends: how far each lath may run past or stop short"""
    f=shell([(x,y,z+Z0) for x,y,z in path],rad)
    for i in range(n):
        e=1 if not ends else 1-random.random()*ends; us=np.linspace(0,e,seg); an=[TAU*i/n+twist*u for u in us]; P=[f(u,a) for u,a in zip(us,an)]; Nn=[norm(f,u,a,cen(f,u)) for u,a in zip(us,an)]
        plank(P,Nn,[tw*(1-.45*max(0,u-.6)/.4) for u in us],.055,tone(tint))
        if ends: orb('light',P[-1],.075,5)
    for u in hoop: hoops(lambda uu,a:cen(f,uu).lerp(f(uu,a),.93),[u],.14,.06,20,1,None,(.7,.62,.54))
    for j in range(lamp): orb('lightsoft',cen(f,(j+.5)/lamp),.13+.05*(rad(( j+.5)/lamp,0)[0]),8,1.4)
    return f
lin=lambda *r:(lambda u,a,c=curve(r):c(u))
# standing leg up through the body to the neck: one long S
bundle([(0,0,.0),(.22,0,1.5),(.38,-.05,3.0),(.18,0,4.8),(.0,0,6.3)],lin((.30,.36),(.36,.36),(.50,.52),(.46,.48),(.72,.74),(.82,.78)),13,1.3,.14,lamp=5,hoop=(.03,.42,.7))
body=bundle([(.0,0,6.0),(-.18,0,7.2),(-.05,.05,8.5),(.30,.05,9.9),(.42,0,10.9)],lin((1.05,.86),(1.0,.82),(.74,.60),(.98,.72),(1.12,.70),(.42,.36)),21,1.6,.15,lamp=5,hoop=(.12,.42,.78))
# lifted leg: knee out to the side, foot back in towards the other knee
bundle([(-.45,-.25,6.35),(-1.7,-1.0,7.05),(-3.1,-1.55,7.35)],lin((.72,.72),(.62,.62),(.44,.46)),15,1.2,.16,lamp=2,hoop=(.9,))
bundle([(-3.08,-1.55,7.45),(-2.75,-1.4,5.9),(-1.9,-1.0,4.4),(-1.15,-.75,3.45)],lin((.44,.46),(.52,.5),(.32,.34),(.16,.26)),13,-1.2,.14,lamp=2,hoop=(.08,.85))
# skirt of laths thrown outwards by the turn
sw_=.75
for i in range(40):
    a=TAU*i/40
    if abs(a+.35-3.65)<.42: continue
    r=2.15+.4*math.sin(3*a+.8)+random.random()*.35; dz=.5*math.sin(2*a+1)+.7*math.exp(-((a+sw_-3.75)/.9)**2); sw=.75
    P=[V((-.05+math.cos(a+sw*u)*(.92+(r-.92)*u**.9),math.sin(a+sw*u)*(.80+(r-.8)*u**.9),Z0+6.75+.30*math.sin(u*pi)*.9-1.25*u*u+dz*u*u)) for u in np.linspace(0,1,8)]; plank(P,[V((math.cos(a),math.sin(a),2.2))]*8,[.15+.16*u for u in np.linspace(0,1,8)],.05,tone((1,.86,.74)))
    if i%2==0: orb('light',P[-1],.085,5)
# arms that run on into streamers
bundle([(.72,0,10.35),(1.35,-.03,10.5),(2.3,-.25,10.9),(3.3,-.4,12.0),(3.75,-.35,13.5),(4.5,0,14.9),(6.2,.5,15.4)],lin((.40,.36),(.38,.35),(.27,.27),(.18,.18),(.34,.30),(.75,.6)),13,2.6,.12,34,.24,lamp=0,hoop=(.05,.36))
bundle([(-.35,0,10.3),(-1.0,-.05,10.4),(-1.9,-.25,10.15),(-3.2,-.55,10.35),(-4.5,-.55,10.2),(-5.7,-.1,9.2),(-6.6,.5,7.7)],lin((.40,.36),(.38,.35),(.27,.27),(.18,.18),(.34,.30),(.75,.6)),13,-2.6,.12,34,.24,lamp=0,hoop=(.05,.36))
for p in((1.9,-.15,10.75),(3.1,-.38,11.7),(-1.6,-.2,10.2),(-3.0,-.5,10.33)): orb('lightsoft',V(p)+V((0,0,Z0)),.13,8)
# neck and head tipped back, hair flying off
bundle([(.42,0,10.8),(.55,0,11.5)],lin((.32,.3),(.26,.26)),10,.6,.14,6)
hd=bundle([(.52,.0,11.35),(.66,.0,12.1),(.85,.0,13.05)],lin((.18,.2),(.52,.58),(.60,.68),(.44,.5),(.06,.06)),16,1.0,.15,14); orb('lightsoft',(.68,0,Z0+12.2),.34,10,1.2)
for i in range(13):
    k=i/12-.5; L_=1+random.random()*.5
    P=[(.80+k*.35,.1+.25*abs(k),Z0+12.95),(.45+k*.8,.7,Z0+13.45+.2*k),(-.55*L_+k*.6,1.2,Z0+13.4+k*1.0),(-1.9*L_,1.35+k*.5,Z0+12.7+k*1.7)]; D=cat(P,5); plank(D,[(k*.3,.5,1)]*len(D),.13,.045,tone((.9,.62,.44))); orb('light',D[-1],.075,5)
for a in np.linspace(0,TAU,7)[:-1]: flood((math.cos(a-.6)*8.0,math.sin(a-.6)*8.0,.5))
