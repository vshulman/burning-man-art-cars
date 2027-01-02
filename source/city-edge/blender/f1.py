import os
FONT='BebasNeue'
import sys; from ekit import *
which=sys.argv[1]; random.seed(sum(map(ord,which))*7); b=K()
if which=='sails':
    OR,RD,PU,YE='#d9762a','#a92a22','#4a3580','#d9a036'
    wall(b,-13,-2.0,1.4,2.7,[OR,'#c9602a',OR,'#b84a2c']); wall(b,2.0,13,1.4,2.7,[OR,'#c9602a',YE,OR])
    M_=[(-11,3.5,6.2),(-5.6,2.0,7.8),(5.6,2.0,7.8),(11,3.5,6.0),(-8,10,5.2),(0,11,6.8),(8,10,5.0)]
    for x,y,h in M_: mast(b,x,y,h)
    sail(b,[(-5.6,2,7.5),(5.6,2,7.5),(0,11,6.4)],PU,.9,12); sail(b,[(-5.6,2,7.0),(-11,3.5,5.9),(-8,10,4.9),(0,11,6.0)],RD,.8); sail(b,[(5.6,2,7.0),(11,3.5,5.7),(8,10,4.7),(0,11,6.0)],OR,.8); sail(b,[(-11,3.5,5.6),(-13,-.2,2.4),(-5.6,2,6.6)],YE,.3); sail(b,[(11,3.5,5.4),(13,-.2,2.4),(5.6,2,6.6)],RD,.3); sail(b,[(-5.6,2,6.0),(-2.2,.2,3.2),(2.2,.2,3.2),(5.6,2,6.0)],OR,.25)
    b.c(YE); b.curtain((-2.0,1.0,3.3),(-.9,1.0,3.3),3.2,.07,.3,gather=.45,k=8); b.curtain((.9,1.0,3.3),(2.0,1.0,3.3),3.2,.07,.3,gather=.45,k=8)
    for x in(-7.6,7.4): festoon(b,(x,6,4.0),(x*.1,8,4.6),9,.6)
    b.rug(0,5,5,6,0,'#7a2c3a',border='#c9a25a'); [b.sofa(x,8.2,0,2.2,c,False) for x,c in((-4,'#8a5a34'),(0,'#5a3a5a'),(4,'#8a5a34'))]; b.lamp((0,5.5,3.2),WARM,120,.4); b.lamp((-8,5,2.6),'#ff7a3a',80,.3); b.lamp((8,5,2.6),'#ff5fa0',80,.3); b.lamp((0,-.6,2.4),WARM,26); [b.lamp((x,-.5,.35),c,20,.1) for x,c in((-11,'#ff6a3a'),(-7,'#ff8a3a'),(-3.6,'#ff5a7a'),(3.6,'#ff5a7a'),(7,'#ff8a3a'),(11,'#ff6a3a'))]; [b.lamp((s*9,1.2,4),'#ff7a4a',45,.2) for s in(-1,1)]; b.lamp((0,-1.5,4.2),WARM,26,.3)
    bikes(b,[(-12,-4,-.6,8),(4,12,-.7,7)]); [feather(b,x,2.2,8.6,c) for x,c in((-13,'#c9402a'),(13,'#d9a036'))]
if which=='ribbons':
    top=V((0,8,10.5)); b.truss((0,8,0),(0,8,10.4),.4); n=26
    for i in range(n):
        a=2*pi*(i+.5)/n; w=math.atan2(math.cos(a),-math.sin(a)); R=12.6 if abs(math.cos(a))>.5 else 8.2; e=V((math.cos(a)*R,8+math.sin(a)*R*.95,0)); 
        if abs(math.cos(a))<.13 and math.sin(a)<0: continue
        sd=V((-math.sin(a),math.cos(a),0)); b.c('#e6e0d2' if i%4 else '#cdbba0',.04); ph=rr(0,6); G=[]
        for t in np.linspace(.03,1,15):
            c=top.lerp(e,t); c.z-=1.5*4*t*(1-t)*.62; wd=.10+.95*t**.8*(1-.55*max(0,t-.72)/.28); tw=.5*math.sin(t*5+ph)*t; G.append([c+sd*wd*u*math.cos(tw)+V((0,0,1))*(wd*u*math.sin(tw)-.16*(1-u*u)*t+.05*math.sin(u*5+t*8+ph)*t) for u in(-1,-.5,0,.5,1)])
        b.sheet(G); 
        if e.z>1: guy(b,e,(e.x*1.5,e.y-3.0,.03))
    b.rug(0,7.5,7,6,0,'#6a3a2c',border='#c9a25a'); b.rug(-5,8,3,4,.3,'#34506a'); b.rug(5,8,3,4,-.3,'#7a5a2c')
    for k in range(9): a=rr(0,6.3); b.c(random.choice(['#a63d2f','#d98a2a','#3a6a8a','#6a3a8a','#3f6a4a']),.1); b.pill('cloth',(math.cos(a)*rr(2,6),8+math.sin(a)*rr(1.5,3.5),.2),(1,.7,.36),Matrix.Rotation(a,3,'Z'),.62,11,7,.12)
    for s in(-1,1): b.speaker(s*4.6,11.5,0,1,1.5,.9,0,2); b.lamp((s*5,8,1.6),'#ff8a4a' if s<0 else '#d060ff',95,.3)
    b.lamp((0,8,5.2),'#ffc98a',240,.5); b.table(0,12,0,2.6,.8,1.0); festoon(b,(-9,3.5,2.2),(0,4,4.6),9,.5); festoon(b,(9,3.5,2.2),(0,4,4.6),9,.5)
    bikes(b,[(-12,-6,.2,6),(6,12,0,6),(-3.5,3.5,-1.2,3)]); truck(b,8.5,18,pi,box='#d8d4ca')
if which=='dome':
    dome(b,-3.5,8,6.6,['#d8d2c2','#d8d2c2','#cfc6b2','#b9a888'],.70,bands=5,seg=15); dome(b,8.6,8,3.6,'#39556b',.66,bands=4,seg=11,open_=.6)
    b.rug(-3.5,6.5,7,6,0,'#5a2c4a',border='#c9a25a'); b.sofa(-6.2,8.5,.7,2.2,'#6a3a5a',False); b.sofa(-1,9,-.5,2.2,'#3f5a6a',False); b.lamp((-3.5,7.5,3.2),'#b46bff',210,.5); b.lamp((-3.5,2.6,2),'#ff9a5a',50,.3); b.lamp((8.6,7.6,1.8),'#35b8ff',75,.3)
    b.strip([V((-3.5+math.cos(a)*6.9,8+math.sin(a)*6.9,.10)) for a in np.linspace(-pi*.93,-pi*.60,12)],'#b46bff',.03,4); b.strip([V((-3.5+math.cos(a)*6.9,8+math.sin(a)*6.9,.10)) for a in np.linspace(-pi*.40,-pi*.07,12)],'#b46bff',.03,4)
    for x,c in((-12.4,'#c74a7a'),(-11.2,'#e0a33a'),(3.9,'#3f9a9a'),(12.6,'#c74a7a')): feather(b,x,1.6,rr(7.4,9),c)
    carport(b,3.8,3.0,3.4,3.4,2.6,'#d8a24a'); [b.chair(3+i*.9,2.8+rr(-.3,.3),rr(-.3,.3),'#35587a') for i in range(3)]; festoon(b,(2.1,1.3,2.5),(5.5,1.3,2.5),7,.15); festoon(b,(5.5,1.3,2.6),(11.5,3,3.4),9,.5)
    wall(b,-13,-10,4.5,2.2,'#7a6a8a'); bikes(b,[(-12,-7.5,.4,5),(.6,8,-.2,7)]); junk(b,5.2,7,4.6,7,4)
if which=='trucks':
    truck(b,-8.2,7.2,-pi/2,7.6,'#dbd7cd'); truck(b,7.9,7.6,-pi/2+.05,7.6,'#c9ccd0',cab='#b9bcc0'); b.c('#39463a',.05)
    b.c('#4b5a44',.04); b.span((-7.1,3.4,3.3),(6.8,3.6,3.3),(6.8,10.5,3.4),(-7.1,10.5,3.4),.45,20,12,.10); b.c('#4b5a44'); b.curtain((-7.1,3.4,3.3),(6.8,3.6,3.3),.45,.03,.9,k=2); mast(b,0,3.5,3.4,r=.05); mast(b,0,10.4,3.5,r=.05)
    b.c('#5d5148',.05); b.curtain((-7,10.6,3.3),(6.8,10.6,3.3),3.2,.06,.8,k=6)
    b.rug(-3,7,4.4,4,.05,'#7a2c3a',border='#b98a4a'); b.rug(3,7.2,4,4,-.08,'#2f4a5a'); b.sofa(-4,8.6,0,2.3,'#7a4a2c',False,('#c9a25a','#a63d2f')); b.sofa(-1,8.7,0,2.0,'#4a5a3c',False); b.sofa(3.4,8.6,0,2.3,'#8a3a3a',False); b.table(-2.6,6.6,.1,1.4,.7,.42); b.table(3.2,6.5,-.1,1.2,.7,.42); [b.chair(x,5.4,pi+rr(-.5,.5),c) for x,c in((-4.4,'#35587a'),(1.8,'#7a2f2f'),(4.9,'#3d6446'))]
    for y in(3.7,6.9,9.8): festoon(b,(-6.9,y,3.0),(6.6,y,3.0),16,.35,lamps=3,w=30)
    for s,x in((-1,-9.55),(1,9.3)): b.strip([(x,3.6,3.35),(x,10.6,3.35)],'#ff9a3a',.022,4)
    festoon(b,(-8.2,3.2,3.5),(-12.6,1.2,5.2),8,.4); pole(b,-12.6,1.2,5.4,top='#ffb765'); feather(b,12.4,1.5,8.4,'#3f7a9a'); feather(b,11.3,1.7,7.6,'#d9a036'); junk(b,-12.5,-10.3,4,9,6); junk(b,10,12.6,4,9,6); bikes(b,[(-12.5,-7.5,.2,6),(-5,0,1.5,5),(3,9,0,6)]); bell(b,0,15.5,2.4,3.1,'#cbbd9c',False)
if which=='bus':
    # an old school bus with a deck on the roof
    X=b.X; b.X=T((-2.5,7.2,0),.04); L_=11.2; b.c('#2f7f86',.03); b.box('solid',(-.6,0,1.55),(L_-1.4,2.4,1.5),None,.10); b.c('#d9a032'); b.box('solid',(-.6,0,2.58),(L_-1.4,2.38,.72),None,.06); b.c('#e6ded0'); b.grid('solid',[[(-.6+(L_-1.4)*(u-.5),math.cos(a)*1.19,2.92+math.sin(a)*.34) for a in np.linspace(0,pi,9)] for u in(0,1)],flip=True)
    b.c('#2f7f86'); b.box('solid',(L_/2-.75,0,1.25),(1.3,2.05,.95),None,.18); b.c('#14181b')
    for i in range(9):
        for s in(-1,1): b.box('solid',(-5.1+i*1.02,s*1.205,2.56),(.80,.03,.52),None,.02)
    b.box('solid',(L_/2-1.28,0,2.45),(.06,2.0,.75),None,.03); b.c('#e0d6c0'); b.box('solid',(-.6,0,1.98),(L_-1.36,2.44,.10)); b.box('solid',(-.6,0,1.32),(L_-1.36,2.44,.06)); b.c('#c9402a')
    for i in range(14): a=i*.72-4.9; b.lathe('solid',(a,-1.215,1.64),(0,-1,0),[(0,.17),(.008,.0)],10); b.c(['#c9402a','#e6a63a','#e6ded0'][(i+1)%3])
    for x in(-3.6,L_/2-.95):
        for s in(-1,1): b.c('#1b1a18'); b.lathe('solid',(x,s*1.02,.48),(0,s,0),[(-.14,.02),(-.14,.45),(-.1,.48),(.12,.48),(.17,.42),(.17,.25)],18); b.c('#d9a032'); b.lathe('solid',(x,s*1.02,.48),(0,s,0),[(.17,.25),(.08,.2),(.12,.0)],12)
    b.c('#8a6a43',.08)
    for i in range(20): b.box('timber',(-5.3+i*.43,0,3.42),(.40,2.7,.05))
    b.rail((-5.5,-1.35,0),(3.2,-1.35,0),3.44,.95,False,'#6a5236'); b.rail((-5.5,1.35,0),(3.2,1.35,0),3.44,.95,False,'#6a5236'); b.rail((-5.5,-1.35,0),(-5.5,1.35,0),3.44,.95,False,'#6a5236'); [b.chair(x,0+rr(-.3,.3),rr(-.5,.5),'#7a2f2f') for x in()] 
    for x in(-5.5,-1.2,3.2): pole(b,x,-1.35,6.0); pole(b,x,1.35,6.0)
    sail(b,[(-5.5,-1.35,5.9),(-1.2,-1.35,5.6),(-1.2,1.35,5.9),(-5.5,1.35,5.5)],'#c74a5a',.3); sail(b,[(-1.2,-1.35,5.8),(3.2,-1.35,5.5),(3.2,1.35,5.9),(-1.2,1.35,5.6)],'#e6a63a',.3); festoon(b,(-5.5,-1.4,5.3),(3.2,-1.4,5.3),15,.3,['#ff5a4a','#ffb765','#4ac8ff','#7aff8a'],3,18); b.strip([(-5.4,-1.24,3.0),(4.2,-1.24,3.0)],'#ff4aa0',.022,4)
    for i in range(4): b.lamp((-4.5+i*2.5,0,2.5),'#ffb765',5)
    b.X=X; b.c('#d8cdb4'); b.span((-8,2.6,2.5),(3,2.8,2.5),(3,5.9,3.0),(-8,5.7,3.0),.2,16,6,.06); [pole(b,x,2.7,2.55) for x in(-8,-4.3,-.6,3)]; festoon(b,(-8,2.7,2.45),(3,2.8,2.45),15,.18,lamps=3,w=26); b.rug(-2.5,4.3,8,2.6,0,'#4a6a5a',border='#c9a25a'); [b.chair(-6.5+i*1.6,4.4+rr(-.4,.4),rr(-.6,.6),random.choice(['#35587a','#7a2f2f','#c98a2a'])) for i in range(6)]
    b.tent(9,8,6,7,2.3,3.5,'#cfc8b6',wall='#a99f8a'); b.lamp((9,7,1.9),WARM,70,.3); barrel(b,6.4,2.2); junk(b,5,11.5,3.4,4.3,5); feather(b,12.6,1.4,8,'#3f9a7a'); feather(b,-12.5,1.6,8.8,'#c74a5a'); hexa(b,-11,9.5,.3); bikes(b,[(-12.5,-8.4,1,5),(-6,2,0.3,7),(8,12.6,.6,5)])
if which=='stage':
    for s in(-1,1):
        b.scaff(s*8.6,7,7.2,2.4,2.0,1.8); b.speaker(s*8.6,5.6,0,1.25,1.45,1,0,1); b.speaker(s*8.6,5.6,1.45,1.25,1.1,.95,0,2); b.speaker(s*8.6,5.6,2.55,1.1,1.0,.9,0,2); b.c('#5a2f7a'); b.flag(s*9.9,6,6.6,2.6,1.5,'#7a3a9a' if s<0 else '#c9402a',az=0 if s>0 else pi); pole(b,s*9.9,6,7.6)
    b.truss((-8.6,6.4,7.4),(8.6,6.4,7.4),.5); b.truss((-8.6,8,7.4),(8.6,8,7.4),.4); b.c('#2c2825'); b.box('timber',(0,8,.55),(12,4.4,1.1)); b.c('#5a4634',.1)
    for i in range(24): b.box('timber',(-5.75+i*.5,8,1.13),(.48,4.5,.05))
    b.c('#1a1718'); b.curtain((-7.3,10.4,7.1),(7.3,10.4,7.1),6.9,.10,.8,k=7)
    # a wall of light panels, a little uneven, as if built by hand
    for i in range(9):
        for j in range(4):
            if (i in(0,8) and j==3): continue
            h=((i*.07+j*.11)%1); cs=['#ff2f7a','#ff6a2a','#ffb52a','#7a3aff','#2a8aff']; x,z=-5.6+i*1.4,2.3+j*1.22; b.c('#201d1c'); b.box('solid',(x,10.0,z),(1.30,.10,1.12),None,.02); b.c(cs[(i+j*2)%5]); 
            for k in range(4): b.box('neon',(x-.45+.3*k,9.93,z),(.07,.03,.96),None,.01)
    b.c('#2a2624'); b.box('timber',(0,7.3,1.65),(3.2,.9,1.0)); b.c('#ff5a2a'); b.box('neon',(0,6.83,1.35),(3.0,.03,.06)); b.box('neon',(0,6.83,1.95),(3.0,.03,.06))
    for x in(-6,-3,0,3,6): b.c('#1a1918'); b.pill('solid',(x,6.3,7.0),(.34,.34,.5),None,.6,8,5); b.c('#ffd9a8'); b.lathe('bulb',(x,6.2,6.74),(0,0,-1),[(0,.13),(.01,.0)],9); b.lamp((x,5.2,6.2),['#ff5a8a','#ff9a4a','#ffd0a0','#8a5aff','#3a9aff'][int((x+6)/3)],150,.2)
    b.lamp((0,8.6,4),'#ff6a7a',170,.5); b.lamp((0,3,4.5),'#ff8a5a',90,.5); [b.lamp((s*8.6,4.6,2.4),'#8a5aff',60) for s in(-1,1)]
    wall(b,-13,-10.4,8,2.3,'#54405f'); wall(b,10.4,13,8,2.3,'#54405f'); truck(b,0,15.2,0,8); bikes(b,[(-13,-9.8,2.6,4),(9.8,13,2.6,4),(-7,-2,-.4,5),(2.5,7,-.2,4)]); [b.strip([(s*6.05,5.75,.1),(s*6.05,5.75,1.1)],'#ff5a2a',.02,4) for s in(-1,1)]
if which=='bar':
    # timber frontage built from pallets and posts, open on the street side
    for x in(-10,-5,0,5,10): mast(b,x,2.2,3.7,r=.10); mast(b,x,8.5,3.2,r=.08)
    b.c('#6a5236'); b.box('timber',(0,2.2,3.6),(20.4,.14,.22)); b.box('timber',(0,8.5,3.1),(20.4,.14,.2)); 
    for i in range(41): b.c('#8d7350',.18); b.box('timber',(-10+i*.5,5.3,3.47-.0),(.07,7.0,.05),Matrix.Rotation(-.078,3,'X'))
    b.c('#c9b68c',.04); b.span((-10.1,1.6,3.78),(10.1,1.6,3.78),(10.1,8.9,3.25),(-10.1,8.9,3.25),.14,24,10,.05)
    for i in range(64):
        h=rr(.95,1.12); b.c(random.choice(['#7a6040','#8d7350','#6a5b48','#a08a62']),.12)
        x=-9.9+i*.31
        if abs(x+7.5)<1.0 or abs(x-7.5)<1.0: continue
        b.box('timber',(x,2.3,h/2),(.27,.035,h),Matrix.Rotation(rr(-.012,.012),3,'Y'),.006)
    for x0,x1 in((-6.4,6.4),(-9.9,-8.5),(8.5,9.9)): b.c('#5a432c'); b.box('timber',((x0+x1)/2,2.3,1.13),(x1-x0,.62,.07))
    for x in np.arange(-6,6.5,1.2): b.c('#6a5236'); b.lathe('timber',(x,1.35,.72),(0,0,1),[(-.02,.0),(-.02,.19),(.04,.19),(.04,0)],12); [b.tube('pole',[(x+math.cos(a)*.12,1.35+math.sin(a)*.12,.7),(x+math.cos(a)*.22,1.35+math.sin(a)*.22,0)],.014,4) for a in np.linspace(0,2*pi,5)[:-1]]
    b.c('#4a3626'); b.box('timber',(0,7.6,1.5),(9,.4,.06)); b.box('timber',(0,7.6,2.0),(9,.4,.06)); b.box('timber',(0,7.9,1.5),(9.2,.05,3.0))
    for i in range(46): b.c(random.choice(['#3a6a3a','#8a5a2a','#b9d0d0','#6a2a2a','#c9a24a','#2f4a6a'])); b.lathe('solid',(rr(-4.3,4.3),7.5,1.53 if i%2 else 2.03),(0,0,1),[(0,.04),(.17,.04),(.22,.015),(.28,.015),(.28,0)],7)
    b.strip([(-4.5,7.42,1.48),(4.5,7.42,1.48)],'#ff9a3a',.018,4); b.strip([(-4.5,7.42,1.98),(4.5,7.42,1.98)],'#ff9a3a',.018,4)
    for k,y in enumerate((1.9,4.2,6.4)): festoon(b,(-10,y,3.35),(0,y,3.3),11,.25,lamps=2,w=34); festoon(b,(0,y,3.3),(10,y,3.35),11,.25,lamps=2,w=34)
    festoon(b,(-10,2.2,3.9),(-13,0,5.6),6,.3); festoon(b,(10,2.2,3.9),(13,0,5.6),6,.3); pole(b,-13,0,5.7,top='#ffb765'); pole(b,13,0,5.7,top='#ffb765')
    b.c('#a63d2f'); [b.sheet([[V((-9.8+i*1.02+(v-.5)*.8*(1-t),2.05,3.5-.62*t)) for v in(0,.5,1)] for t in(0,.5,1)]) if i%3 else b.c(['#a63d2f','#d9a036','#3f7a7a'][i//3%3]) for i in range(20)]
    b.rv(-8,13.5,.05); b.rv(3,14,pi-.04); b.lathe('timber',(7.5,4.5,0),(0,0,1),[(0,.3),(.45,.38),(.9,.3),(.9,0)],14); junk(b,6.6,9,4.5,7.5,4); bikes(b,[(-12.5,-7.5,-.4,7),(7.2,12.5,-.5,7)])
if which=='bells':
    for x,y,R,h,c in((-8.6,6.2,2.9,3.6,'#d3c6a4'),(-1.2,8.4,3.3,4.1,'#dccfae'),(6.4,6.0,2.9,3.6,'#cdbf9c'),(11.0,11.0,2.4,3.1,'#d3c6a4'),(-5.2,14.5,2.4,3.1,'#c6b893')): bell(b,x,y,R,h,c)
    b.rug(-1.2,3.4,4.2,2.6,.05,'#7a2c3a',border='#c9a25a'); b.rug(2.8,2.9,2.6,1.9,-.2,'#3f5a6a'); barrel(b,2.9,3.0)
    for a in np.linspace(.2,2*pi-.9,6): b.chair(2.9+math.cos(a)*1.7,3.0+math.sin(a)*1.6,a+pi/2+pi,random.choice(['#35587a','#7a2f2f','#3d6446','#8a6a3a']))
    for x,y in((-12.5,2),(-4.8,2.2),(3.9,1.2),(12.5,2)): mast(b,x,y,4.6,r=.05)
    festoon(b,(-12.5,2,4.5),(-4.8,2.2,4.5),12,.6); festoon(b,(-4.8,2.2,4.5),(3.9,1.2,4.5),12,.7); festoon(b,(3.9,1.2,4.5),(12.5,2,4.5),12,.6)
    for i,(x0,y0,x1,y1) in enumerate(((-12.5,2,-4.8,2.2),(3.9,1.2,12.5,2))):
        for k in range(14):
            u=(k+.5)/14; x,y=x0+(x1-x0)*u,y0+(y1-y0)*u; z=4.3-.5*4*u*(1-u); b.c(['#3f6f9a','#d9d4c6','#a63d2f','#4f8a5a','#d9a036'][k%5],.05); b.sheet([[V((x-.2+.4*v,y+.04*math.sin(k+t*3),z-.42*t)) for v in(0,.5,1)] for t in(0,.5,1)])
    carport(b,0,14.5,7,4,2.6,'#b9b09a',sides='#8a8272'); junk(b,-3.5,4,12.6,15.5,7); bikes(b,[(-12,-6,.3,7),(5.5,12.2,.2,7)]); feather(b,-13,3.4,8.2,'#3f6f9a'); feather(b,13,3.4,7.6,'#a63d2f')
if which=='camp1' or which=='camp2' or which=='camp3':
    # where people sleep: the quieter street behind the front. Depth 11
    if which=='camp1':
        b.rv(-8.2,4.2,0); carport(b,-8,1.0,6.5,2.6,2.5,'#c9c2b0'); junk(b,-11,-5,.3,1.8,7); b.rv(8,5.4,pi); carport(b,2.2-.6,4.2,5.2,5,2.6,'#8f9a8a',sides='#6b6f62'); junk(b,-.4,3.2,2.6,5.6,8); festoon(b,(-11.3,-.2,2.4),(-4.7,-.2,2.4),9,.15); festoon(b,(-1,1.8,2.5),(4.2,1.8,2.5),7,.15); b.tent(10.6,1.6-.2,2.6,2.6,1.6,2.1,'#b0562f'); feather(b,-12.8,.2,7.4,'#c9783a'); pickup(b,-1.5,9,0,'#7c2e27'); bikes(b,[(4.6,8.5,1,4)],.3)
    if which=='camp2':
        truck(b,-8,4.6,0,7,'#d4d6d6'); b.tent(.4,4.6,4,4.4,2.1,2.9,'#c8c0ac',wall='#9c9484'); b.tent(9.6,5,4.6,4.6,2.1,3.0,'#7f8c97',wall='#66727c'); carport(b,5.0,3.0,4,4,2.5,'#d8d3c6'); junk(b,3.4,6.6,1.8,4.6,7); junk(b,-12,-5,1,2.3,6); festoon(b,(3,1,2.4),(7,1,2.4),6,.12); festoon(b,(-11.5,2.6,3.0),(-1.8,2.3,2.6),11,.4,['#4ac8ff','#ffb765','#ff5aa0']); b.lamp((.4,4,1.7),WARM,40,.2); feather(b,12.8,.6,7.8,'#8a4a8a'); pole(b,-12.9,.4,5,top='#4ac8ff'); pickup(b,-7,9.4,pi,'#4a5a66'); bikes(b,[(-4,-1.6,.8,3)],.3)
    if which=='camp3':
        hexa(b,-10,4.6,.1); hexa(b,-4.6,5.0,.5,'#b6babb'); hut(b,1.4,4.8,0,3.8,6,2.5,'#8fa0a6'); hut(b,6.2,5,0,3.6,5,2.3,'#a79c86'); pickup(b,10.8,4.4,-pi/2,'#c9c5ba'); carport(b,-7.3,.9,5,2.2,2.4,'#b9a26a'); junk(b,-9.4,-5,.3,1.6,6); junk(b,.4,7,.6,1.6,5); festoon(b,(-9.8,-.1,2.3),(-4.8,-.1,2.3),8,.12); b.lamp((1.4,3.4,1.6),'#ff6ab0',26,.2); b.lamp((6.2,3.6,1.5),WARM,26,.2); feather(b,3.9,.5,7.2,'#3f9a8a'); b.rv(0,10,0)
if which=='gate':
    # a street end closed to cars: two barriers, cones, a parked pickup, a barrel. 15 m wide
    pickup(b,1.3,2.6,.16,'#dedbd2'); barricade(b,-5.0,.2,.06); barricade(b,-2.1,-.1,-.05); barricade(b,5.2,.15,.05); [cone(b,x,y) for x,y in((-6.9,-.5),(-3.6,-.9),(-.6,-.8),(1.0,-1.0),(2.6,-.9),(3.6,-.5),(7.0,-.3))]; barrel(b,-4.2,4.2); X=b.face(-3.5,-.35,1.78); b.c('#e9e5da'); b.box('solid',(-3.5,-.33,1.78),(2.5,.04,.86),None,.01); b.c('#c9441c'); b.box('solid',(-3.5,-.345,2.17),(2.5,.03,.09)); b.box('solid',(-3.5,-.345,1.39),(2.5,.03,.09)); b.c('#171514'); [b.text('solid',t,.34,X@Matrix.Translation((0,z,.0)),FN('Anton') if os.path.exists('fonts/Anton-Regular.ttf') else FN(FONT),.004,res=2) for t,z in(('PEDESTRIAN',.17),('ONLY',-.19))]; [b.tube('pole',[(-3.5+q*1.1,-.28,0),(-3.5+q*1.1,-.28,2.2)],.022,5) for q in(-1,1)]; b.lamp((-3.5,-1.3,2.5),'#fff0d8',30); b.lamp((4.5,-1.2,2.2),'#ffb765',22); [b.chair(x,y,r,c) for x,y,r,c in((-5.6,4.0,1.9,'#35587a'),(-3.9,5.6,.1,'#7a2f2f'))]; b.c('#2a2624'); b.box('solid',(1.0,2.6,1.9),(.9,.24,.10),Matrix.Rotation(.16,3,'Z'),.03); b.c('#ffae2a'); [b.pill('bulb',(1.0+s*.3,2.6+s*.05,1.95),(.2,.14,.10),None,.8,7,4) for s in(-1,1)]; b.lamp((1.0,2.4,2.6),'#ffae2a',24); bikes(b,[(4.4,7.2,2.6,4)])
if which=='spire':
    # lamp post of the promenades: one pole, a crosspiece with hanging lanterns
    b.c('#8d7350')
b.finish(which)
