# draws the sheet of road signs and scrap metal of I'm Fine: out/tex/signs2.png (2048, see-through where metal is gone) and signs2.json (places, holes)
import numpy as np,json,math,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
random.seed(5);np.random.seed(5);SS=2;N=2048
B=(24,72,150);R=(186,28,34);W=(224,223,214);K=(28,28,30);Y=(232,164,24);O=(236,132,28)
FB='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf';FR='/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf'
import os;FR=FR if os.path.exists(FR) else FB
def noise(w,h,f,o=4,seed=None):
    r=np.random.RandomState(seed if seed is not None else random.randrange(1<<30));a=np.zeros((h,w));t=0
    for i in range(o):
        n=max(2,int(f*2**i));m=max(2,int(n*h/w));g=Image.fromarray((r.rand(m+1,n+1)*255).astype(np.uint8)).resize((w,h),Image.BICUBIC);a+=np.asarray(g)/255*.5**i;t+=.5**i
    a/=t;a-=a.min();return a/a.max()
class S:
    def __init__(s,w,h,bg):s.w,s.h=w*SS,h*SS;s.i=Image.new('RGB',(s.w,s.h),bg);s.d=ImageDraw.Draw(s.i);s.a=Image.new('L',(s.w,s.h),255);s.metal='al'
    def P(s,pts):return[(x*s.w,y*s.h) for x,y in pts]
    def poly(s,pts,c):s.d.polygon(s.P(pts),c)
    def line(s,pts,c,w):
        q=s.P(pts);w*=s.h;s.d.line(q,c,int(w),joint='curve')
        for x,y in q[1:-1]:s.d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),c)
    def text(s,t,x,y,size,c,wd=None,f=None):  # centre, size as part of the height, wd: width as part of the sign
        F=ImageFont.truetype(f or FB,int(size*s.h*1.38));b=F.getbbox(t);im=Image.new('L',(b[2]-b[0]+4,b[3]-b[1]+4),0);ImageDraw.Draw(im).text((2-b[0],2-b[1]),t,255,F)
        if wd:im=im.resize((int(wd*s.w),im.size[1]),Image.LANCZOS)
        s.i.paste(c,(int(x*s.w-im.size[0]/2),int(y*s.h-im.size[1]/2)),im)
    def frame(s,c,ins,wd,r):s.d.rounded_rectangle((ins*s.h,ins*s.h,s.w-ins*s.h,s.h-ins*s.h),r*s.h,None,c,int(wd*s.h))
    def cut(s,r=.08):s.a=Image.new('L',(s.w,s.h),0);ImageDraw.Draw(s.a).rounded_rectangle((1,1,s.w-2,s.h-2),r*s.h,255)
    def shape(s,pts,r=.03):
        s.a=Image.new('L',(s.w,s.h),0);d=ImageDraw.Draw(s.a);q=s.P(pts);c=np.mean(q,0);r*=s.h;m=[]
        d.polygon(q,255);return s
    def arrow(s,pts,c,w,hd=2.4):  # a road arrow with a head at the end
        (x0,y0),(x1,y1)=pts[-2],pts[-1];q=[(x*s.w/s.h,y) for x,y in pts];d=np.array(q[-1])-q[-2];d/=np.linalg.norm(d);n=np.array((-d[1],d[0]));e=np.array(q[-1]);b=e-d*w*hd*.95;q[-1]=tuple(b+d*w*.2);f=lambda p:(p[0]*s.h/s.w,p[1]);s.line([f(p) for p in q],c,w);s.poly([f(e),f(b+n*w*hd/2),f(b-n*w*hd/2)],c)
E_={}
def add(k,s,dens=1.,metal='al',big=0):E_[k]=(s,dens,metal,big)
def town(k,w,h,rows,fg,bg,slash=False,bd=None,dens=1.,big=0,r=.12):
    s=S(w,h,bg);s.cut(r);s.frame(bd or fg,.035,.035,r*.8)
    for t,y,z,wd in rows:s.text(t,.5,y,z,fg,wd)
    if slash:s.line([(.03,.94),(.97,.06)],R,.075)
    add(k,s,dens,big=big)
town('kherson',640,176,[('ХЕРСОН',.5,.50,.80)],K,W,big=1)
town('perem',352,80,[('ПЕРЕМОГА',.5,.52,.86)],B,W,r=.1)
town('blago',640,112,[('БЛАГОДАТІВКА',.5,.56,.92)],W,B,big=1)
town('khark',400,216,[('ХАРКІВ',.34,.33,.72),('KHARKIV',.74,.22,.60)],K,W)
town('kharkx',400,216,[('ХАРКІВ',.34,.33,.72),('KHARKIV',.74,.22,.60)],K,W,slash=True)
town('kostrx',480,112,[('КОСТРОМКА',.52,.52,.90)],K,W,slash=True)
town('kostr',480,112,[('КОСТРОМКА',.52,.52,.90)],W,B)
town('chern',480,224,[('ЧЕРНІГІВ',.35,.36,.80),('CHERNIHIV',.74,.25,.66)],K,W,big=1)
town('posad',640,144,[('Посад-Покровське',.34,.36,.88),('Posad-Pokrovske',.76,.25,.62)],K,W)
town('brus',448,104,[('БРУСКИНСЬКЕ',.52,.54,.90)],K,W,slash=True,big=1)
town('km5',160,72,[('5 км',.52,.44,.46)],K,W)
E_['km5'][0].arrow([(.12,.8),(.12,.2)],K,.09);E_['km5'][0].arrow([(.88,.8),(.88,.2)],K,.09)
s=S(320,128,B);s.cut(.08);s.text('БІЛА',.36,.30,.30,W,.5);s.text('КРИНИЦЯ',.5,.70,.30,W,.84);add('bila',s,1.8,big=1)
s=S(640,176,B);s.cut(.06);s.frame(W,.03,.02,.05);s.arrow([(.10,.80),(.10,.52),(.10,.2)],W,.16,2.2)
for t,x,y,wd in(('GO',.27,.22,.10),('ТІR СТО',.33,.50,.24),('ХЕРСОН',.35,.79,.29),('vice',.72,.22,.12),('26',.90,.22,.075),('27',.90,.79,.075)):s.text(t,x,y,.19,W,wd)
add('dir1',s,.6)
s=S(576,320,B);s.cut(.03);s.arrow([(.06,.62),(.06,.40),(.06,.20)],W,.09,2.2)
for t,e,y,n in(('ПРИЛУКИ','PRYLUKY',.18,'76'),('СОКИРИНЦІ','SOKYRYNTSI',.50,'112'),('ДІГТЯРІ','DIHTIARI',.82,'140')):s.text(t,.45,y-.055,.125,W,.05*len(t));s.text(e,.44,y+.085,.075,W,.038*len(e));s.text(n,.90,y,.12,W,.035*len(n))
add('dir2',s,1.6,big=1)
def rd(w,h,f,dens=1.,r=.08,big=0):
    def g(k):s=S(w,h,B);s.cut(r);s.frame(W,.035,.03,r*.8);f(s);add(k,s,dens,big=big)
    return g
rd(352,208,lambda s:(s.arrow([(.30,.96),(.27,.42),(.20,.30),(.07,.30)],W,.10),s.arrow([(.52,.96),(.50,.10)],W,.10),s.arrow([(.80,.96),(.78,.10)],W,.10),[s.line([(x,y),(x,y+.10)],W,.02) for x in(.405,.655) for y in(.45,.62,.79)]))('lanes')
rd(352,208,lambda s:(s.arrow([(.25,.96),(.25,.60),(.20,.45),(.06,.45)],W,.11),s.arrow([(.62,.96),(.62,.10)],W,.12),s.line([(.90,.96),(.90,.35)],W,.11),[s.line([(x,y),(x,y+.10)],W,.02) for x in(.44,.78) for y in(.15,.33,.51,.69)]))('lanel')
rd(176,160,lambda s:(s.line([(.28,.12),(.28,.60)]+[(.46-.18*math.cos(a),.60+.20*math.sin(a)) for a in np.linspace(.1,3.0,14)],W,.11),s.arrow([(.64,.62),(.64,.12)],W,.11)))('uturn')
rd(144,176,lambda s:(s.arrow([(.30,.92),(.30,.16)],W,.10),s.arrow([(.45,.92),(.62,.66),(.66,.40),(.66,.16)],W,.10),s.line([(.49,.12),(.49,.26)],W,.022),s.line([(.49,.36),(.49,.50)],W,.022)))('fork')
rd(176,176,lambda s:(s.arrow([(.46,.92),(.46,.72),(.26,.50),(.26,.14)],W,.10),s.arrow([(.56,.92),(.56,.72),(.76,.50),(.76,.14)],W,.10)))('fork2')
def man(s,c,x0=0,y0=0,k=1,sh=0):
    f=lambda *p:[(x0+k*(x-.5)+.5,y0+k*(y-.5)+.5) for x,y in p];r=.045*k;x,y=f((.52,.30))[0];s.d.ellipse(((x-r)*s.w,(y-r)*s.h,(x+r)*s.w,(y+r)*s.h),c)
    s.line(f((.51,.37),(.49,.56)),c,.085*k);s.line(f((.49,.54),(.42,.66),(.35,.80)),c,.05*k);s.line(f((.49,.54),(.57,.65),(.60,.80)),c,.05*k);s.line(f((.52,.38),(.60,.47),(.67,.52)),c,.035*k);s.line(f((.50,.38),(.42,.46),(.38,.55)),c,.035*k)
def wk(s):
    s.poly([(.5,.10),(.93,.86),(.07,.86)],W);man(s,K,0,.06,.86)
    for i in range(5):x=.20+i*.135;s.poly([(x,.80),(x+.075,.80),(x+.065,.84),(x-.02,.84)],K)
rd(192,192,wk,r=.05)('walk');rd(192,192,wk,2.2,r=.05,big=1)('walk2')
def bus(s,x0,x1):
    s.poly([(x0,.12),(x1,.12),(x1,.88),(x0,.88)],W);a=x0+(x1-x0)*.16;b=x1-(x1-x0)*.16;s.d.rounded_rectangle((a*s.w,.36*s.h,b*s.w,.62*s.h),.03*s.h,K);n=4;w=(b-a)/n
    for i in range(n):s.d.rectangle(((a+w*(i+.14))*s.w,.40*s.h,(a+w*(i+.86))*s.w,.49*s.h),W)
    for x in(.25,.75):r=.045*s.h;c=(a+(b-a)*x)*s.w;s.d.ellipse((c-r,.62*s.h-r,c+r,.62*s.h+r),K)
rd(144,208,lambda s:bus(s,.12,.88),r=.05)('bus')
def fuel(s):
    s.poly([(.14,.10),(.86,.10),(.86,.72),(.14,.72)],W);s.poly([(.28,.20),(.60,.20),(.60,.64),(.28,.64)],K);s.poly([(.33,.25),(.55,.25),(.55,.36),(.33,.36)],W);s.line([(.60,.30),(.72,.36),(.72,.56),(.65,.56),(.65,.44),(.60,.42)],K,.025);s.text('80',.5,.85,.13,W)
rd(120,208,fuel,r=.05)('fuel')
def snow(s):
    for a in range(3):
        c,q=math.cos(a*pi/3+.5),math.sin(a*pi/3+.5);s.line([(.5-c*.17,.5-q*.34),(.5+c*.17,.5+q*.34)],B,.06)
        for g in(-1,1):
            for t in(-.6,.6):x,y=.5+g*c*.11,.5+g*q*.22;s.line([(x,y),(x+g*.06*math.cos(a*pi/3+.5+t),y+g*.12*math.sin(a*pi/3+.5+t))],B,.04)
pi=math.pi
s=S(192,96,W);s.cut(.1);s.frame(K,.04,.03,.08);snow(s);add('snow',s)
def disc(k,n,bg,rim,f,dens=1.,big=0):
    s=S(n,n,rim or bg);s.a=Image.new('L',(s.w,s.h),0);ImageDraw.Draw(s.a).ellipse((1,1,s.w-2,s.h-2),255);e=lambda m,c:s.d.ellipse((m*s.w,m*s.h,(1-m)*s.w,(1-m)*s.h),c);e(.02,W);e(.05,rim or bg);e(.05 if not rim else .135,bg) ;f(s);add(k,s,dens,big=big)
disc('noent',192,R,None,lambda s:s.poly([(.17,.42),(.83,.42),(.83,.58),(.17,.58)],W));disc('noent2',192,R,None,lambda s:s.poly([(.17,.42),(.83,.42),(.83,.58),(.17,.58)],W),2.5,1)
disc('adown',160,B,None,lambda s:s.arrow([(.5,.16),(.5,.86)],W,.13))
disc('noped',176,W,R,lambda s:(man(s,K,0,-.03,.9),s.line([(.20,.20),(.80,.80)],R,.07)),2.);disc('noturn',176,W,R,lambda s:(s.line([(.36,.74),(.36,.46),(.60,.46)],K,.09),s.poly([(.58,.34),(.78,.46),(.58,.58)],K),s.line([(.22,.22),(.78,.78)],R,.07)),1.5)
disc('five',144,W,R,lambda s:s.text('5',.5,.5,.48,K))
def tri(k,f,bg=W,rim=R,dens=1.,big=0,down=False,n=192):
    s=S(n,n,rim);T=[(.5,.03),(.985,.90),(.015,.90)];g=lambda m:[(.5+(x-.5)*m,.61+(y-.61)*m) for x,y in T];s.shape(T);s.poly(T,W);s.poly(g(.96),rim);s.poly(g(.70),bg);f(s)
    if down:s.i=s.i.rotate(180);s.a=s.a.rotate(180);s.d=ImageDraw.Draw(s.i)
    add(k,s,dens,big=big)
tri('yield',lambda s:0,down=True);tri('yield2',lambda s:0,down=True,dens=3,big=1);tri('plain',lambda s:0)
def kids(s):man(s,K,-.08,.12,.52);man(s,K,.10,.14,.48)
tri('kids',kids,dens=1.6);tri('slip',lambda s:(s.d.rounded_rectangle((.40*s.w,.44*s.h,.60*s.w,.60*s.h),6,K),s.line([(.45,.62),(.38,.70),(.48,.78),(.40,.84)],K,.03),s.line([(.57,.62),(.50,.70),(.60,.78),(.52,.84)],K,.03)))
def side(s):s.line([(.52,.82),(.52,.36)],K,.085);s.line([(.52,.62),(.38,.52)],K,.05);s.poly([(.46,.42),(.52,.30),(.58,.42)],K)
tri('sidel',side,dens=.8);tri('curve',lambda s:(s.line([(.44,.82),(.44,.64),(.56,.54),(.56,.40)],K,.085),s.poly([(.47,.44),(.56,.30),(.66,.44)],K)),dens=2.5,big=1)
def moto(s):
    for x in(.38,.62):r=.065;s.d.ellipse(((x-r)*s.w,(.76-r)*s.h,(x+r)*s.w,(.76+r)*s.h),None,K,int(.02*s.h))
    s.line([(.38,.76),(.50,.66),(.62,.76)],K,.03);s.line([(.60,.76),(.57,.60)],K,.02);s.line([(.46,.64),(.54,.50)],K,.05);r=.03;s.d.ellipse(((.55-r)*s.w,(.45-r)*s.h,(.55+r)*s.w,(.45+r)*s.h),K)
tri('moto',moto);tri('work',lambda s:(man(s,K,-.03,.13,.62),s.poly([(.60,.84),(.70,.70),(.80,.84)],K)),bg=O,dens=.8)
tri('ytri',lambda s:s.line([(.42,.44),(.56,.52),(.44,.66),(.56,.76)],K,.06),bg=(206,150,50),rim=(206,150,50),down=True,dens=1.5)
s=S(184,184,W);s.a=Image.new('L',(s.w,s.h),0);ImageDraw.Draw(s.a).rounded_rectangle((1,1,s.w-2,s.h-2),.06*s.h,255);s.frame(K,.02,.012,.05);s.d.rounded_rectangle((.19*s.w,.19*s.h,.81*s.w,.81*s.h),.03*s.h,Y);add('main',s,1.)
s=S(192,192,W);c=.29;O8=[(c,0),(1-c,0),(1,c),(1,1-c),(1-c,1),(c,1),(0,1-c),(0,c)];s.shape(O8);s.poly([(.5+(x-.5)*.94,.5+(y-.5)*.94) for x,y in O8],R);s.text('STOP',.5,.5,.30,W,.76);add('stop',s,.8)
def chev(k,w,h,n,dirs,a,b,dens,big):
    s=S(w,h,a);s.cut(.05);t=w/h/n
    for i in range(n):
        x=(i+.5)/n;q=.5/n*.92;e=dirs;z=[(x-q*e*.9,.09),(x-q*e*.05,.09),(x+q*e*.95,.5),(x-q*e*.05,.91),(x-q*e*.9,.91),(x+q*e*.1,.5)];s.poly(z,b)
    s.frame(b,.03,.025,.04);add(k,s,dens,big=big)
chev('chevl',480,120,4,-1,R,W,1.2,1);chev('chevr',240,104,2,1,R,W,2.,1);chev('cheve',480,112,3,-1,R,W,1.,0)
def curve(s):s.line([(.12,.72),(.28,.72),(.36,.60),(.38,.40),(.50,.26),(.64,.38),(.64,.58),(.76,.70),(.92,.70)],K,.09)
s=S(208,160,W);s.cut(.05);s.line([(.04,.36),(.96,.36)],K,.012);s.line([(.33,0),(.33,1)],K,.012);curve(s);add('road',s)
s=S(208,200,(226,182,92));s.a=Image.new('L',(s.w,s.h),0);ImageDraw.Draw(s.a).polygon(s.P([(0,.05),(.05,0),(.95,0),(1,.05),(1,.78),(.80,1),(.20,1),(0,.78)]),255);s.d.rectangle((.28*s.w,.30*s.h,.72*s.w,.72*s.h),None,(76,138,170),int(.03*s.h));add('hoop',s,1.,'st')
s=S(192,176,(206,206,198));s.cut(.04);s.frame(K,.14,.02,.03);s.frame(K,.30,.015,.02);add('squa',s,1.)
# scrap: what colour, what rust
def scrap(k,w,h,col,rust,dens,kind='st',big=1,peel=.5,under=(150,146,134)):
    s=S(w,h,col);a=np.asarray(s.i).astype(float);n=noise(s.w,s.h,3,6);m=noise(s.w,s.h,8,5);l=noise(s.w,s.h,2.5,2);a*=(.80+.36*l)[...,None]
    p=np.clip((n-peel)*26,0,1)[...,None];a=a*(1-p)+np.array(under)*(.7+.6*m[...,None])*p
    e=np.clip(1-abs(n-peel)*34,0,1)[...,None];a=a*(1-.55*e)+np.array((104,58,34))*.55*e
    q=np.clip((m*.6+noise(s.w,s.h,2,4)*.4-(1-rust))*14,0,1)[...,None];ru=np.array((112,64,40))*(.55+.9*noise(s.w,s.h,30,4)[...,None]);a=a*(1-q)+ru*q
    # streaks running down
    st=np.asarray(Image.fromarray((np.random.rand(1,s.w//6)*255).astype(np.uint8)).resize((s.w,s.h),Image.BICUBIC))/255.;a*=(1-.16*st*l)[...,None]
    s.i=Image.fromarray(np.clip(a,0,255).astype(np.uint8));s.d=ImageDraw.Draw(s.i)
    # a torn outline
    P=[];r=lambda:abs(random.gauss(0,1))
    for (x0,y0),(x1,y1),(nx,ny) in(((0,0),(1,0),(0,1)),((1,0),(1,1),(-1,0)),((1,1),(0,1),(0,-1)),((0,1),(0,0),(1,0))):
        L=(w if nx==0 else h);c=0
        for i in range(int(L/9)):
            t=(i+random.random()*.6)/int(L/9);c=c*.86+r()*.75;dd=(2+c*(1 if random.random()<.94 else 3.))/(h if nx==0 else w);P.append((x0+(x1-x0)*t+nx*dd,y0+(y1-y0)*t+ny*dd))
    s.a=Image.new('L',(s.w,s.h),0);ImageDraw.Draw(s.a).polygon(s.P(P),255);add(k,s,dens,kind,big)
TE=(50,120,104);scrap('teal',384,288,TE,.27,2.4);scrap('teal2',320,256,(60,134,118),.24,2.0,peel=.62);scrap('green',288,256,(40,92,70),.25,2.,under=(96,120,96))
scrap('blue',352,240,(66,128,166),.24,1.6,under=(120,150,160));scrap('navy',320,256,(30,56,116),.2,1.6,under=(70,86,116));scrap('orange',256,224,(204,82,34),.25,1.6);scrap('rust',320,240,(150,92,44),.62,1.4,under=(120,72,40));scrap('brown',288,240,(92,64,50),.55,1.5,under=(76,58,48))
scrap('tin',352,240,(150,152,148),.30,1.4,under=(178,178,170));scrap('tin2',320,224,(108,110,112),.3,2.2,under=(140,138,130));scrap('cream',288,224,(200,196,182),.33,1.6,under=(140,130,112));scrap('crim',320,240,(104,26,34),.32,2.6,under=(82,40,40));scrap('yell',224,176,(212,150,44),.34,1.3);scrap('white',224,176,(216,215,206),.24,1.2,under=(150,146,138))
s=S(128,128,(176,174,166));add('bare',s,0);
HO={};SP={}
def finish(k):
    s,dens,metal,big=E_[k];w,h=s.w,s.h;a=np.asarray(s.i).astype(float)/255;A=s.a.copy();yy,xx=np.mgrid[0:h,0:w].astype(float);bare=np.array((.70,.69,.65)) if metal=='al' else np.array((.40,.235,.15));fresh=np.array((.62,.60,.56));area=w*h/(SS*SS)
    if k!='bare':
        # sun, dust and scratches
        if metal=='al':a=a*(.90+.14*noise(w,h,2.5,4)[...,None]);d=np.clip(noise(w,h,3,5)-.55,0,1)[...,None]*.9;a=a*(1-d)+np.array((.62,.57,.49))*d
        L=Image.new('L',(w,h),0);D=ImageDraw.Draw(L)
        for _ in range(int(area/1500*(1 if metal=='al' else .6))):
            x,y,t,l=random.random()*w,random.random()*h,random.gauss(.5,.7),random.expovariate(1/40)*SS;D.line((x,y,x+math.cos(t)*l,y+math.sin(t)*l),random.randrange(60,190),random.choice((1,1,1,2,3)))
        q=np.asarray(L)[...,None]/255.;a=a*(1-q)+bare*q
        # small pits where the paint jumped off without a hole
        L=Image.new('L',(w,h),0);D=ImageDraw.Draw(L)
        for _ in range(int(area/420*dens)):
            x,y,r=random.random()*w,random.random()*h,(.5+random.expovariate(1.4))*SS*.9;D.polygon([(x+r*random.uniform(.5,1.5)*math.cos(i*pi/3.5),y+r*random.uniform(.5,1.5)*math.sin(i*pi/3.5)) for i in range(7)],255)
        q=np.asarray(L.filter(ImageFilter.GaussianBlur(.6)))[...,None]/255.;a=a*(1-q*.85)+bare*(.75+.4*noise(w,h,60,2)[...,None])*q*.85
    H=[];cl=[(random.uniform(.15,.85),random.uniform(.15,.85)) for _ in range(2)];n=int(area/1150*dens)
    def hole(x,y,r):
        q=.0 if r<5 else .25;f=[r*(1+random.uniform(-.35,.45)*(.6+q)) for _ in range(12)]
        if r>9 and random.random()<.6:
            t=random.random()*6.28;f=[z*(1+.55*math.cos(2*(i*pi/6-t))) for i,z in enumerate(f)]
        H.append((x,y,r,f))
    for i in range(n):
        if random.random()<.45:c=random.choice(cl);x,y=random.gauss(c[0],.11),random.gauss(c[1],.13)
        else:x,y=random.random(),random.random()
        r=min(13,1.7+random.expovariate(.55));x*=w/SS;y*=h/SS
        if 6<x<w/SS-6 and 6<y<h/SS-6 and all(math.dist((x,y),z[:2])>r+z[2]+2 for z in H):hole(x,y,r)
    if big and dens and random.random()<.8:c=cl[0];x,y,r=c[0]*w/SS,c[1]*h/SS,min(w,h)/SS*.10;H=[z for z in H if math.dist((x,y),z[:2])>r*1.4+z[2]];hole(x,y,min(r,26))
    AD=ImageDraw.Draw(A);HA=Image.new('L',(w,h),0);HD=ImageDraw.Draw(HA);DK=Image.new('L',(w,h),0);DD=ImageDraw.Draw(DK);sm=lambda f:[(lambda a,b,t:a+(b-a)*(3*t*t-2*t**3))(f[i//4],f[(i//4+1)%12],i%4/4) for i in range(48)]
    G=lambda x,y,f,m,j=0:[((x+z*m*random.uniform(1-j*.5,1+j*.5)*math.cos(i*pi/24))*SS,(y+z*m*random.uniform(1-j*.5,1+j*.5)*math.sin(i*pi/24))*SS) for i,z in enumerate(sm(f))]
    for x,y,r,f in H:
        HD.polygon(G(x,y,[z+1.2+r*.35 for z in f],1.15,.28),255);DD.polygon(G(x,y,f,1.18),255)
        for _ in range(int(2+r)):t=random.random()*6.28;d=r*random.uniform(1.4,2.6);q=random.uniform(.4,1.3);X,Y=x+d*math.cos(t),y+d*math.sin(t);HD.ellipse([(X-q)*SS,(Y-q)*SS,(X+q)*SS,(Y+q)*SS],255)
    n1=noise(w,h,70,3)[...,None] if k!='bare' else .5;q=np.asarray(HA.filter(ImageFilter.GaussianBlur(.8)))[...,None]/255.;a=a*(1-q)+bare*(.55+.85*n1)*q
    if metal!='al':q=np.asarray(HA.filter(ImageFilter.GaussianBlur(7)))[...,None]/255.*.6;a=a*(1-q)+np.array((.36,.19,.11))*(.6+.7*n1)*q
    q=np.asarray(DK.filter(ImageFilter.GaussianBlur(1.6)))[...,None]/255.;a=a*(1-.42*q)
    for x,y,r,f in H:AD.polygon(G(x,y,f,1.0),0)
    # the worn edge of the sheet
    if k!='bare':e=np.asarray(ImageChops.invert(s.a.filter(ImageFilter.GaussianBlur(3))))[...,None]/255.;q=np.clip(e*2.2-.35,0,1)*np.clip(n1*2.2-.6,0,1);a=a*(1-q)+bare*.85*q
    HO[k]=[(x/(w/SS),y/(h/SS),r/(w/SS),[z/(w/SS) for z in f]) for x,y,r,f in H];return Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)),A
ks=sorted(E_,key=lambda k:(-E_[k][0].h,-E_[k][0].w));out=Image.new('RGB',(N*SS,N*SS),(110,104,96));al=Image.new('L',(N*SS,N*SS),255);sh=[];Y0=0;G_=6*SS
for k in ks:
    im=E_[k][0]
    for t in sh:
        if t[2]>=im.h and t[1]+im.w+G_<=N*SS:x,y=t[1],t[0];t[1]+=im.w+G_;break
    else:x,y=0,Y0;sh.append([Y0,im.w+G_,im.h]);Y0+=im.h+G_
    assert Y0<=N*SS+G_,('full',k,Y0/SS)
    c,a=finish(k)
    # colours bleed outwards under the see-through parts, so that edges stay clean
    m=np.asarray(a)[...,None]/255.;arr=np.asarray(c)/255.;bl=np.asarray(Image.fromarray((arr*m*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6)))/255.;bw=np.asarray(a.filter(ImageFilter.GaussianBlur(6)))[...,None]/255.;arr=arr*m+(1-m)*np.where(bw>.02,bl/np.maximum(bw,.02),arr);c=Image.fromarray((np.clip(arr,0,1)*255).astype(np.uint8))
    out.paste(c,(x,y));al.paste(a,(x,y));SP[k]=[x/SS/N,y/SS/N,im.w/SS/N,im.h/SS/N]
print('used',Y0/SS,len(ks),'holes',sum(map(len,HO.values())))
o=out.resize((N,N),Image.LANCZOS);o.putalpha(al.resize((N,N),Image.LANCZOS));o.save('out/tex/signs2.png');json.dump({'at':SP,'holes':HO},open('out/tex/signs2.json','w'))
v=Image.new('RGB',(N,N),(255,0,255));v.paste(o,(0,0),o);v.save('/tmp/sg2.png')
