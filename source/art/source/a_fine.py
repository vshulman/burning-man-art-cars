from artlib import *
import json
random.seed(21);b=A();EX=[];SG=json.load(open('out/tex/signs.json'));K=43.;W=lambda x,y:V(((x-760)/K,0,(464-y)/K));SC=('teal','tin','blue','camo','orange','crim','blue2','rusty','grey','green')
def uv(k,pts):  # pts in -1..1 of the sign
    x,y,w,h=SG[k];return[((x+w*(p[0]*.492+.5))/1024,(y+h*(.5-p[1]*.492))/1024) for p in pts]
def sheet(k,c,w,h,a=0,y=0,shape='r',tl=None,sub=None):
    """one sign or scrap sheet: front from the atlas, bare grey back. a: turn, y: how far it stands out"""
    sh={'r':[(-1,-1),(1,-1),(1,1),(-1,1)],'c':[(math.cos(2*pi*i/16),math.sin(2*pi*i/16)) for i in range(16)],'t':[(-1,-.92),(1,-.92),(0,.95)],'o':[(math.cos(pi/8+pi/4*i)*1.05,math.sin(pi/8+pi/4*i)*1.05) for i in range(8)],'d':[(-1,-1),(1,-1),(1,1),(-1,1)]}[shape]
    if shape=='c' and FAR:sh=sh[::2]
    M_=Matrix.Rotation(tl[0] if tl else rr(-.05,.05),3,'X')@Matrix.Rotation(tl[1] if tl else rr(-.06,.06),3,'Z')@Matrix.Rotation(a,3,'Y');vs=[c+V((0,-y,0))+M_@V((p[0]*w/2,0,p[1]*h/2)) for p in sh];q=sh if not sub else [(sub[0]+(sub[1]-sub[0])*(p[0]+1)/2,sub[2]+(sub[3]-sub[2])*(p[1]+1)/2) for p in sh]
    if shape in 'to':q=[(p[0]*(.97 if shape=='o' else 1),p[1]*(.97 if shape=='o' else 1)) for p in sh]
    f=tuple(range(len(vs)));b.tint=(1,1,1);b.add('sign',vs,[f],uv(k,q),False);EX.extend([(.55,.15,0)]*len(vs));o=M_@V((0,.025,0));b.tint=(.20,.20,.20);b.add('stl',[p+o for p in vs],[f[::-1]],None,False)
def fill(x0,x1,y0,y1,deg=0,dens=1.0,base=None):  # a stroke of a letter: big scraps first, then smaller ones over them
    c=W((x0+x1)/2,(y0+y1)/2);w,h=(x1-x0)/K,(y1-y0)/K;a=math.radians(deg);R_=Matrix.Rotation(a,3,'Y');L=max(w,h);n=max(1,round(L/1.15))
    for i in range(n):
        for side in((-.25,.25) if min(w,h)>1.2 else(0,)):
            t=(i+.5)/n-.5;o=V((side*w,0,t*h)) if h>=w else V((t*w,0,side*h));k=random.choice(base or SC);sw,shh=(w*(.72 if side else 1.03),h/n*1.12) if h>=w else(w/n*1.12,h*(.72 if side else 1.03));u0,v0=rr(-1,.2),rr(-1,.2);sheet(k,c+R_@o,sw,shh,a+rr(-.07,.07),.02+rr(0,.10),sub=(u0,u0+.8,v0,v0+.8))
    if not FAR:
        for _ in range(int(w*h*1.1*dens)):
            o=V((rr(-.42,.42)*w,0,rr(-.45,.45)*h));k=random.choice(SC);s=rr(.35,.8);u0,v0=rr(-1,.4),rr(-1,.4);sheet(k,c+R_@o,s,s*rr(.6,1.6),rr(-.6,.6),.14+rr(0,.12),sub=(u0,u0+.6,v0,v0+.6),tl=(rr(-.18,.18),rr(-.2,.2)))
    # crumpled sheet metal along the edge
SH={'walk':'r','noent':'c','warn':'t','warn2':'t','main':'d','uturn':'r','fork':'r','right':'c','stop':'o','speed':'c'}
def S(k,x,y,w,a=0,o=.30,h=None):
    if k in SH:sheet(k,W(x,y),w/K,(h or w)/K*(.9 if SH[k]=='t' else 1),math.radians(a),o+rr(0,.04),SH[k])
    else:_,_,q,r=SG[k];sheet(k,W(x,y),w/K,(h or w*r/q)/K,math.radians(a),o+rr(0,.04))
def tl():pass
# I ' M
fill(121,195,268,470,0,1.2,('rusty','orange','camo','blue','teal'));S('warn2',131,425,26);S('chev',143,398,46,0);S('noent',172,366,20);S('walk',150,310,22,8)
fill(192,250,210,320,-24,1.4,('grey','tin'))
fill(237,291,265,468,0,1.0,('blue2','teal','green'));fill(387,449,262,467,0,1.0,('blue2','grey','teal','green'))
S('kherson',318,356,150,62,.34,38);S('blago',370,392,140,-68,.38,30);S('uturn',271,332,40,-6,.36);S('fork',342,366,44,24,.36);S('fork',338,414,26,-10,.40);S('right',305,369,22,0,.42);S('warn',262,370,28,170);S('noent',274,409,22)
S('khark2',420,293,58,3,.32,26);S('khark',414,322,52,0,.32,24);S('main',433,344,30,0);S('warn',425,276,30);S('noent',415,404,28);S('warn2',446,377,28);S('warn',434,449,30);S('walk',418,436,24);S('warn2',367,327,24,180,.4)
# F
fill(533,602,260,468,0,1.2,('teal','rusty','tin','camo','grey'));fill(598,664,264,320,0,1.3,('grey','crim','rusty'));fill(588,665,342,386,-4,.6,('blue','rusty'))
S('chev',622,307,92,0,.34,24);S('kostr2',622,354,82,-9,.34,22);S('kostr',626,373,80,-6,.38,20);S('noent',646,291,27);S('noent',547,354,27);S('warn',549,291,32);S('walk',571,382,24);S('walk',597,406,28,8);S('warn2',560,438,32,0);S('main',598,331,30)
# I
fill(680,747,298,468,0,1.1,('teal','green','camo','blue2'));fill(676,748,262,304,-5,.8,('blue2','blue'));S('chern',703,416,96,74,.34,32);S('right',700,262,28);S('warn',703,336,34,8);S('main',735,344,28,10);S('walk',734,382,30,10);S('stop',690,361,24);S('chev',716,360,26,0)
# N
fill(790,852,262,462,0,1.0,('green','blue2','rusty','teal'));fill(910,987,243,458,0,1.0,('camo','crim','blue2','blue'))
S('lanes',818,276,70,-10,.34,46);S('posad',795,366,112,82,.34,26);S('walk',818,327,32,14);S('warn',834,374,30,0);S('stop',818,440,32,0,.4)
sheet('blue2',W(884,362),46/K,172/K,math.radians(-27),.30,sub=(-.9,.1,-.9,.9));S('kherson',906,350,122,57,.36,24);S('lanes',858,318,52,-20,.36);S('fork',876,368,34,-24,.37);S('walk',890,396,30,-22,.38);S('walk',905,426,30,-22,.38);S('lanes',916,430,46,-20,.40)
S('noent',933,336,28);S('warn2',970,291,30,20);S('warn',962,373,32,0);S('walk',963,262,34);S('posad',957,412,86,84,.33,24)
# E
fill(1017,1088,250,458,0,1.3,('grey','tin','camo','rusty'));fill(1084,1145,250,306,0,1.4,('teal','grey','rusty'));fill(1084,1145,344,372,-3,.6,('blue','blue2'));fill(1070,1150,404,436,8,.6,('crim','grey'))
S('chev',1118,420,84,14,.36,24);S('noent',1066,437,28,0,.4);S('kostr',1108,362,58,-4,.35,20);S('warn',1036,446,32,-8);S('main',1066,294,30,8);S('walk',1041,326,32,-8);S('walk',1028,276,24);S('warn2',1060,382,28,14)
# ;  two solar panels with dishes
for x,y in((1226,272),(1230,363)):
    c=W(x,y);b.bx('gls',c,(66/K,.06,40/K),Matrix.Rotation(.22,3,'Y'),tint=(.03,.04,.07));b.bx('stl',c+V((0,.05,0)),(68/K,.05,42/K),Matrix.Rotation(.22,3,'Y'),tint=(.3,.3,.3));R_=Matrix.Rotation(.22,3,'Y')
    for i in range(1,6 if not FAR else 1):b.bx('stl',c+R_@V(((i/6-.5)*66/K,-.032,0)),(.012,.01,40/K),R_,tint=(.35,.37,.4));
    for i in range(1,4 if not FAR else 1):b.bx('stl',c+R_@V((0,-.032,(i/4-.5)*40/K)),(66/K,.01,.012),R_,tint=(.35,.37,.4))
    d=c+V((-9/K,-.30,-12/K));b.tint=(.55,.52,.46);b.lathe('pnt',d,(0,-1,.1),[(-.12,0),(-.08,.18),(.0,.34),(.02,.355),(-.02,.34),(-.10,.16),(-.115,0)][3:],18);b.lathe('pnt',d,(0,-1,.1),[(-.14,0),(-.10,.18),(-.02,.34),(.02,.355)],18);b.rod('stl',d,d+V((0,-.42,0)),.015,4,tint=(.2,.2,.2))
# )
CV=[(1262,178,112,30),(1310,218,118,14),(1330,268,118,6),(1338,320,122,0),(1330,372,122,-4),(1318,424,120,-7)]
for x,y,w,d in CV:fill(x-w/2,x+w/2,y-34,y+34,d,1.4,('crim','rusty') if y<200 else('tin','grey','rusty') if y<340 else('blue','grey','blue2'))
for k,x,y,s,a in(('right',1303,157,28,0),('walk',1227,198,32,-20),('warn2',1258,221,32,10),('walk',1341,224,32,12),('right',1377,317,28,0),('walk',1310,340,34,-30),('warn',1342,360,34,20),('walk',1281,369,28,4),('warn2',1294,397,32,12),('uturn',1330,388,40,-14),('walk',1305,434,32,16),('walk',1334,424,30,0),('uturn',1357,404,24,30)):S(k,x,y,s,a,.34)
# steel frames behind every stroke, standing on long beams
def fr(x0,x1,y0):
    p=[W(x0,464),W(x1,464)];zt=W(0,y0).z;st=.055;co=(.09,.085,.08);D=1.5
    for q in p:
        for d in(.12,D):b.bar('stl',q+V((0,d,.1)),q+V((0,d,zt if d<1 else zt*.86)),st,st,tint=co)
        n=max(2,round(zt/1.25))
        for i in range(n+1):
            z=.1+(zt*.86-.1)*i/n;b.bar('stl',q+V((0,.12,z)),q+V((0,D,z)),st*.8,st*.8,tint=co)
            if i<n:z2=.1+(zt*.86-.1)*(i+1)/n;b.bar('stl',q+V((0,.12 if i%2 else D,z)),q+V((0,D if i%2 else .12,z2)),st*.7,st*.7,tint=co)
        b.bx('stl',q+V((0,.9,.09)),(.2,4.6,.18),tint=(.075,.07,.068))
    n=max(2,round(zt/1.25))
    for i in range(n+1):z=.1+(zt*.86-.1)*i/n;b.bar('stl',p[0]+V((0,D,z)),p[1]+V((0,D,z)),st*.8,st*.8,tint=co);b.bar('stl',p[0]+V((0,.12,z)),p[1]+V((0,.12,z)),st*.8,st*.8,tint=co)
for a in((130,188,275),(243,286,270),(392,444,268),(540,596,265),(685,742,270),(796,846,268),(918,980,250),(1022,1084,256),(1290,1372,215)):fr(*a)
for x,y,z in((1226,272,1296),(1230,363,1296)):b.bar('stl',W(x,y)+V((0,.12,0)),W(z,y)+V((0,.12,0)),.06,.06,tint=(.09,.085,.08))
b.bar('stl',W(1262,178)+V((0,.12,0)),W(1330,330)+V((0,.12,0)),.07,.07,tint=(.09,.085,.08))
for p,q in(((286,300),(345,440)),((392,320),(345,440)),((850,280),(915,440))):b.bar('stl',W(*p)+V((0,.10,0)),W(*q)+V((0,.10,0)),.07,.07,tint=(.09,.085,.08))
np.save(f'out/im-fine{FAR}_ex.npy',np.array(EX));done(b,'im-fine')
