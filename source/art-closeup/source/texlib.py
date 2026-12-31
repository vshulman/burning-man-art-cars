# makes the shared close-up texture library: <name>_a.webp colour, <name>_b.webp normal x, normal y, roughness. All 1024 pixels, repeating
import numpy as np,os,sys
from PIL import Image,ImageFilter,ImageDraw
from scipy import ndimage as nd
S=os.path.expanduser('~/lib/src/');O=os.path.expanduser('~/lib/hq/');os.makedirs(O,exist_ok=True);N=1024
rd=lambda f,m='RGB':np.asarray(Image.open(f).convert(m).resize((N,N),3),np.float32)/255
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4);srgb=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055)
def save(n,col,nrm,ro,q=82):  # col linear
    Image.fromarray((np.clip(srgb(col),0,1)*255+.5).astype(np.uint8)).save(O+n+'_a.webp',quality=q,method=6)
    b=np.dstack([nrm[...,0],nrm[...,1],ro]);Image.fromarray((np.clip(b,0,1)*255+.5).astype(np.uint8)).save(O+n+'_b.webp',quality=q,method=6)
    print(n,'mean',lin(srgb(col)).mean((0,1)).round(3),'rough',ro.mean().round(2),os.path.getsize(O+n+'_a.webp')//1024,os.path.getsize(O+n+'_b.webp')//1024)
def acg(a):
    p=S+a+'/'+a+'_1K-JPG_';return lin(rd(p+'Color.jpg')),rd(p+'NormalGL.jpg'),rd(p+'Roughness.jpg','L')
def nor(h,k):  # height in pixels -> normal, wrapping
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;gy=(np.roll(h,1,0)-np.roll(h,-1,0))*k;l=np.sqrt(gx*gx+gy*gy+1);return np.dstack([.5-.5*gx/l,.5-.5*gy/l,.5+.5/l])
def noise(sc,seed,aniso=(1,1)):
    r=np.random.default_rng(seed).random((N,N)).astype(np.float32);r=nd.gaussian_filter(r,(sc*aniso[0],sc*aniso[1]),mode='wrap');r-=r.mean();return r/r.std()
def tank():
    c,n,r=acg('Metal062C');g=c.mean(2);g=(g/g.mean())**.38;st=noise(5,11,(14,.35));s2=noise(3,12,(30,.5));cl=noise(60,13);y=noise(1.2,14,(9,1))
    scuff=np.clip((noise(9,15,(2.2,.6))*.6+noise(2,16,(5,.5))*.6-1.15)*1.6,0,1)*np.clip(.5+.5*noise(70,17),0,1)  # pale rubbed patches
    v=g*(1+.045*st+.03*s2)*np.clip(1+.13*cl,.5,1.4);v=v/v.mean();warm=np.clip(.5+.35*noise(45,18)+.04*st,0,1)[...,None]
    c=v[...,None]*(np.array([.47,.455,.435])*(1-warm)+np.array([.44,.385,.32])*warm);c=c*(1-scuff[...,None])+.80*scuff[...,None]
    ro=.27+(r-r.mean())*.35+.05*cl+.04*st+.12*scuff;h=nor(nd.gaussian_filter(noise(40,19)*2.2+noise(12,20)*.25,1),.2);nn=n.copy();nn[...,:2]=.5+(n[...,:2]-.5)*.45+(h[...,:2]-.5)
    save('steel',np.clip(c,0,1),nn,np.clip(ro,.13,.8))
def paint():
    c,n,r=acg('PaintedMetal002');b=c[...,2];b=b/np.median(b);s=(c.max(2)-c.min(2))/(c.max(2)+1e-4);chip=np.clip((.70-s)/.3,0,1);chip=chip*np.clip(1.15-nd.gaussian_filter(chip,14,mode='wrap')*3.2,0,1);v=np.clip(.86*b**.6,.5,1.05);v=v*(1-chip)+.34*chip;v*=1+.035*noise(50,31)+.02*noise(3,32,(8,.6))
    c=np.dstack([v]*3);save('paint',np.clip(c,0,1)*.92,n,np.clip(.30+.45*chip+(r-np.median(r))*.5,.18,.9))
def rubber():
    c,n,r=acg('Rubber004');save('rubber',c/c.mean()*.055,n,np.clip(r/r.mean()*.8,.4,1))
def iron():
    c,n,r=acg('Metal026');save('iron',c,n,np.clip(r,.25,1))
def frame_():
    c,n,r=acg('Metal021');g=c.mean(2,keepdims=True);c=g*.5+c*.5;save('frame',c/c.mean()*.10,n,np.clip(.55+(r-r.mean())*.8,.3,1))
def chrome():
    c,n,r=acg('Metal050B');save('chrome',np.clip(c/c.mean()*.62,0,1),n,np.clip(.10+(r-r.mean())*.8,.05,.6))
def tyre():
    # v: across the tyre from the inner bead (0) over the tread (.34 to .66) to the outer bead (1). u: a sixteenth of the way round
    y,x=np.mgrid[0:N,0:N]/N;h=np.zeros((N,N),np.float32);t=2*np.pi
    tr=(y>.33)&(y<.67);q=(y-.33)/.34;h[tr]=1.
    for k,g in enumerate((.17,.39,.61,.83)):  # four grooves that zigzag round the tyre
        zz=g+.022*(2/np.pi)*np.arcsin(np.sin(t*4*x+k*1.6));d=np.abs(q-zz);h=np.where(tr,np.minimum(h,np.clip((d-.018)/.012,0,1)),h)
    sh=(np.abs(q-.5)>.40)&tr;lug=np.clip((np.abs((x*8)%1-.5)-.10)/.05,0,1);h=np.where(sh,np.minimum(h,.25+.75*lug),h)
    sip=np.clip((np.abs((x*16+q*1.3)%1-.5)-.03)/.02,0,1);h=np.where(tr&~sh,np.minimum(h,.55+.45*sip),h)
    sd=np.minimum(y,1-y)  # side walls: rim rib, two fine rings, small ribs under the shoulder
    for c_,w,a in((.05,.012,.5),(.115,.004,.25),(.235,.004,.3),(.27,.003,.2)):h+=a*np.exp(-((sd-c_)/w)**2)*(~tr)
    rib=(sd>.285)&(sd<.325);h=np.where(rib,h+.35*(np.sin(t*48*x)>0),h);h=nd.gaussian_filter(h,1.1,mode='wrap')
    n=nor(h,5.5);n2=acg('Rubber004')[1];n[...,:2]+=(n2[...,:2]-.5)*.5
    m=noise(30,1)*.5+noise(7,2)*.3+noise(2,3)*.2;low=np.clip(1-h,0,1)*tr;d=np.clip(.34+.22*m+.5*low+.10*(~tr),0,.95)  # pale dust in every groove
    worn=np.clip(h*tr-.75,0,.25)*4*np.clip(.6+.3*m,0,1);d=d*(1-.45*worn)
    c=np.array([.030,.029,.028])*(1-d[...,None])+np.array([.34,.285,.215])*d[...,None]*.85;save('tyre',c,n,np.clip(.78+.16*d,0,1),84)
def shield():
    # the pressed pattern of the exhaust guards: rows of small raised slots
    y,x=np.mgrid[0:N,0:N]/N;K=12;yy=y*K;row=np.floor(yy);xx=x*K+.5*(row%2);u=xx%1-.5;v=yy%1-.5;e=(u/.36)**2+(v/.27)**2;h=np.clip(1.3-e,0,1)*(.35+.65*np.clip(v*2+.5,0,1));hole=np.exp(-((u/.26)**2+((v-.24)/.10)**2)**2)
    n=nor(nd.gaussian_filter(h,2,mode='wrap'),9);c,_,r=acg('Metal050B');g=(c.mean(2)/c.mean())[...,None]*np.array([.56,.54,.50]);g=g*(1-.93*hole[...,None]);m=np.clip(.5+.25*noise(40,5),0,1);save('shield',np.clip(g*(.8+.25*m[...,None]),0,1),n,np.clip(.24+.5*hole+.12*m,0,1))
def cloth():
    # balloon nylon, one picture is 1.3 m: fine ripstop grid, soft creases, pale scuffs of playa dust as in the photographs
    y,x=np.mgrid[0:N,0:N]/N;t=2*np.pi;g=np.maximum(np.cos(t*x*170),np.cos(t*y*170))**9*.5
    cr=noise(26,51,(2.6,.8))*1.1+noise(26,52,(.8,2.4))*.9+noise(60,53)*1.5;w=0
    for k,(a,b_) in enumerate(((3,1),(2,-1),(1,2),(5,2))):p=(a*x+b_*y)+.05*noise(50,60+k);w=w+np.exp(-(((p*1.)%1-.5)/.030)**2)*np.clip(.5+.8*noise(70,70+k),0,1)
    h=cr*1.5+w*5+.10*g;sc=np.clip((noise(4,54,(3.4,.7))*.55+noise(3,55,(.7,3.2))*.45+noise(60,56)*.75-1.35)*1.0,0,1)*np.clip(.6+.4*noise(1.2,57),0,1);v=(.96+.035*g)*(1+.030*noise(80,58))
    c=np.dstack([v]*3)*.86*(1-.55*sc[...,None])+np.array([.86,.80,.70])*.55*sc[...,None];save('cloth',c,nor(nd.gaussian_filter(h,.8,mode='wrap'),.26),np.clip(.50+.02*g+.25*sc,0,1))
def wicker():
    # basket weave, one picture is .50 m: 14 uprights, 42 rows of cane that pass before and behind by turns
    y,x=np.mgrid[0:N,0:N]/N;K,M=14,42;row=np.floor(y*M).astype(int);v=(y*M)%1-.5;R=np.random.default_rng(5);wob=.35*noise(40,40);ph=x*K+(row%2);d=np.cos(np.pi*(ph+.06*noise(30,41)));side=np.where(d>0,1,-1)
    prof=np.sqrt(np.clip(1-(v/.52)**2,0,1));lift=.62+.38*d;st=np.abs(((x*K+.5)%1)-.5);stake=np.sqrt(np.clip(1-(st/.17)**2,0,1))*.95
    cane=prof*(.42+.62*lift);front=cane>stake*.86;h=np.where(front,cane,stake*.86);h=np.where((prof<.15)&~(stake>.3),.02,h)
    a=R.normal(0,1,M);b_=R.normal(0,1,(M,K));sg_=np.floor((ph)/2).astype(int)%K;tone=1+.10*a[row]+.09*b_[row,sg_];fib=1+.10*noise(1.3,42,(.5,9))+.05*noise(60,43);c0=np.where(front[...,None],np.array([.40,.265,.145]),np.array([.33,.21,.115]));deep=np.clip(h,0,1)**1.25
    c=c0*(tone*fib)[...,None]*(.03+1.08*deep[...,None]);dust=np.clip(.28+.18*noise(50,44)+.2*(1-deep),0,.6)[...,None];c=c*(1-dust*.5)+np.array([.36,.29,.20])*dust*.5*(.25+.75*deep[...,None])
    save('wicker',c,nor(nd.gaussian_filter(h,1.0,mode='wrap')*8,1.0),np.clip(.62+.2*(1-deep),0,1),86)
def leather():
    c,n,r=acg('Leather025');g=c.mean(2);g=g/g.mean();save('leather',np.dstack([np.clip(g,.4,1.8)*.5]*3),n,np.clip(.55+(r-r.mean())*.8,.25,1))
def scuff():
    # the horse's panels: dark waxed board, satin, with pale dust rubbed into it, hand prints, long scratches. One picture is 2.2 m
    c,n,r=acg('Wood067');g=c.mean(2);g=np.clip(g/g.mean(),.3,2)**.30;st=noise(4,91,(.4,14))
    blot=np.clip(noise(38,92)*.55+noise(14,93)*.45+noise(4,94)*.28-.75,0,1.6)/1.6;spl=np.clip(noise(3,95,(1.6,1))*.7+noise(1.2,96)*.7-1.55,0,1)*np.clip(.2+.6*noise(80,97),0,1)
    im=Image.new('L',(N*3,N*3));d=ImageDraw.Draw(im);R=np.random.default_rng(9)
    for k in range(90):
        x,y=R.random(2)*N;a=R.normal(0,.35) if k%3 else R.random()*3.1;l=R.random()**2*240+15;w=R.integers(60,200)
        for i in(0,1,2):
            for j in(0,1,2):d.line([(x+i*N,y+j*N),(x+i*N+np.cos(a)*l,y+j*N+np.sin(a)*l)],fill=int(w),width=1)
    sc=nd.gaussian_filter(np.asarray(im,np.float32)[N:2*N,N:2*N]/255,.7)
    v=g*(1+.05*st+.12*noise(60,98));pale=np.clip(blot*.55+spl*.55+sc*.6+.05+.03*st*(blot>0),0,.9)[...,None]
    c=np.array([.105,.097,.084])*v[...,None]*(1-pale)+np.array([.44,.40,.34])*pale;nn=n.copy();nn[...,:2]=.5+(n[...,:2]-.5)*.30+(nor(noise(50,99)*1.6,.2)[...,:2]-.5)
    save('scuff',c,nn,np.clip(.50+.05*noise(30,90)+.36*pale[...,0]+.02*st,.2,1),84)
def ply():
    c,n,r=acg('Wood067');g=c/c.mean((0,1));save('ply',np.clip(g**.38*np.array([.58,.42,.25]),0,1),n,np.clip(.6+(r-r.mean())*.7,.3,1))
def bark():
    # the carved, painted skin of the tree: ridges that run along the limb, grit, paler where they stand out. One picture is 1.1 m
    r1=1-np.abs(noise(7,101,(7,.8)))*.9;r2=1-np.abs(noise(3.2,102,(6,.8)))*.9;gr=noise(1.3,103);bl=noise(34,104);w=noise(16,105,(2.2,1))
    h=np.clip(r1,-1.5,1)*1.5+np.clip(r2,-1.5,1)*.8+gr*.16+w*1.0;h=nd.gaussian_filter(h,.8,mode='wrap');v=(h-h.mean())/h.std();c=np.clip(1+.17*v+.09*bl+.05*gr,.35,1.7)[...,None];wm=np.clip(.5+.4*bl,0,1)[...,None]
    save('bark',c*(np.array([.355,.315,.250])*wm+np.array([.325,.300,.255])*(1-wm)),nor(h,1.1),np.clip(.86-.04*v,.6,1),84)
def lace():
    # one lotus petal, base at the bottom, tip at the top: crinkled white film with patterns cut out. Black is a hole
    k=2;im=Image.new('L',(N*k,N*k),255);d=ImageDraw.Draw(im);q=lambda P,f=0:d.polygon([(x*N*k,(1-y)*N*k) for x,y in P],fill=f)
    def drop(x,y,l,w,a,bend=0.):  # a pointed leaf shape that starts at x,y
        L,R_=[],[]
        for i in range(17):
            u=i/16;h=w*np.sin(np.pi*u**.8)**1.0*.5;aa=a+bend*u;cx=x+np.sin(a+bend*u*.5)*l*u;cy=y+np.cos(a+bend*u*.5)*l*u;L.append((cx-np.cos(aa)*h,cy+np.sin(aa)*h));R_.append((cx+np.cos(aa)*h,cy-np.sin(aa)*h))
        q(L+R_[::-1])
    def star(x,y,r):q([(x+np.cos(j*np.pi/4)*r*(1 if j%2==0 else .30),y+np.sin(j*np.pi/4)*r*(1 if j%2==0 else .30)) for j in range(8)])
    def moon(x,y,r,a):
        P=[(x+np.cos(a+t)*r,y+np.sin(a+t)*r) for t in np.linspace(-1.3,1.3,14)]+[(x+np.cos(a)*r*.62+np.cos(a+t)*r*.78,y+np.sin(a)*r*.62+np.sin(a+t)*r*.78) for t in np.linspace(1.55,-1.55,14)];q(P)
    # after the close photographs: lotus buds of nested curved slits stacked up to the tip, a spray of leaves below them, stars and scales on both sides
    def rib(xc,y0,y1,b0,b1,t):  # a slit from y0 to y1 that bulges from x=b0 to b1 (halfway)
        A=[];B=[]
        for i in range(21):
            u=i/20;x=b0*(1-np.sin(np.pi*u))+b1*np.sin(np.pi*u)**.8;h=t*np.sin(np.pi*u)**.7*.5;y=y0+(y1-y0)*u;A.append((xc+x-h,y));B.append((xc+x+h,y))
        q(A+B[::-1])
    def bud(y,H,W,t,n=3):
        for a in range(-n,n+1):
            f=a/n;e=.10*abs(f)*H
            if a==0:rib(.5,y+H*.10,y+H*.46,0,0,t*1.1);rib(.5,y+H*.54,y+H*.90,0,0,t*1.1)
            else:rib(.5,y+e,y+H*.47,f*W*.40,f*W*.92,t);rib(.5,y+H*.53,y+H-e,f*W*.92 if 0 else f*W*.55,f*W*.90,t)
    bud(.390,.245,.098,.0190);bud(.645,.170,.070,.0150);bud(.823,.090,.040,.0120,2)
    for y,w in((.384,.016),(.640,.013),(.819,.009)):star(.5,y,w)
    for a in(-1,1):
        for y,w in((.385,.052),(.640,.044)):drop(.5+a*w*.55,y+.004,w*1.0,.015,a*1.25,-a*.5)
        # big leaves that swing down and out, smaller ones between them
        drop(.5+a*.030,.372,.135,.030,a*2.62,a*.55);drop(.5+a*.075,.385,.150,.034,a*2.30,a*.75);drop(.5+a*.012,.330,.085,.020,a*2.95,0);drop(.5+a*.125,.400,.105,.026,a*1.75,a*.75)
        drop(.5+a*.030,.225,.070,.018,a*2.7,-a*.6);drop(.5+a*.065,.205,.055,.014,a*2.3,-a*.6)
    star(.5,.30,.020);star(.5,.215,.014);drop(.5,.18,.05,.012,np.pi,0)
    for sg in(-1,1):
        cx,cy=.5+sg*.262,.325
        for r_,n in((.026,4),(.052,7),(.078,10),(.103,13)):
            for j in range(n):a=np.pi*2*(j+.5)/n;moon(cx+np.cos(a)*r_*.86,cy+np.sin(a)*r_,.0085+.060*r_,a)
        for x,y,r_ in((.165,.545,.020),(.215,.590,.016),(.165,.640,.015),(.255,.535,.014),(.215,.685,.012),(.130,.735,.011),(.300,.600,.011),(.32,.50,.011),(.125,.80,.008),(.17,.20,.013),(.23,.165,.010)):star(.5+sg*x,y,r_)
        for x,y in((.12,.47),(.29,.47),(.35,.45),(.375,.39),(.38,.33),(.36,.26),(.31,.20),(.10,.13),(.26,.645),(.15,.59)):d.ellipse([((.5+sg*x)-.0065)*N*k,(1-y-.0065)*N*k,((.5+sg*x)+.0065)*N*k,(1-y+.0065)*N*k],fill=0)
    m=np.asarray(im.resize((N,N),3),np.float32)/255
    cr=noise(22,121,(2.4,.8))+noise(18,122,(.8,2.2))+.6*noise(7,123,(1.6,.7))+.6*noise(6,124,(.7,1.6));cr=np.abs(cr)**.8*np.sign(cr);h=cr*2.0;v=np.clip(.80+.07*cr-.05*noise(60,125),.35,.98)
    y,x=np.mgrid[0:N,0:N]/N;c=np.dstack([v,v*.965,v*.905]);c=.10+.90*c;rim=1-m;c=c*(1-.45*np.clip(nd.gaussian_filter(rim,3)*1.6,0,1)*m)[...,None]*m[...,None]
    n=nor(nd.gaussian_filter(h,1.2),.55);save('lace',c,n,np.clip(.50+.05*cr,.3,.75),86)
def wrap():
    # stem wound with a strap of rough cloth: seven turns in one picture (once round, .42 m along)
    y,x=np.mgrid[0:N,0:N]/N;v=((1-y)*7+x+.05*noise(60,131))%1;row=np.floor((1-y)*7+x).astype(int)%7;R=np.random.default_rng(3);prof=np.clip(v/.10,0,1)*(1-.45*v);w=.5+.25*np.sin(2*np.pi*x*64)*np.sin(2*np.pi*y*150)+.12*noise(1.3,132);tw=noise(9,133,(.5,3))
    h=prof*9+w*1.0+tw*.7;tone=(1+.025*R.normal(0,1,7))[row]*(1+.10*tw)*(.30+.70*np.clip(v/.09,0,1))*(.78+.44*w)*(1-.16*v)
    save('wrap',np.array([.44,.335,.195])*tone[...,None],nor(nd.gaussian_filter(h,.7,mode='wrap'),.55),np.clip(.84+.04*tw,.6,1),84)
def sari():
    # the patterned cloth on the cushions: oranges, golds and brick red that run into each other, pale painted lines, folds
    a=noise(60,141);b_=noise(38,142);c_=noise(26,143);t=np.sin(a*1.9+b_*.9)+.5*np.sin(c_*2.3+a);P=np.array([[.26,.050,.028],[.50,.125,.030],[.62,.25,.035],[.60,.37,.075],[.46,.34,.17]]);s=np.clip((t+1.5)/3*4,0,3.999);i=s.astype(int);f=np.clip((s-i-.30)/.40,0,1)[...,None];c=P[i]*(1-f)+P[i+1]*f
    ln=np.exp(-(((s*1.0)%1-.5)/.055)**2)*(noise(30,144)>-.3);c=c*(1-ln[...,None]*.6)+np.array([.78,.62,.24])*ln[...,None]*.6;l2=np.exp(-((np.sin(b_*3+c_*1.6))/.10)**2)*(noise(44,145)>.35);c=c*(1-l2[...,None]*.55)+np.array([.80,.70,.50])*l2[...,None]*.55
    fo=noise(44,146,(1.3,.8))+.45*noise(18,147,(.8,1.3));w=noise(1.2,148);c=c*(1+.07*fo+.05*w)[...,None];du=np.clip(.52+.20*noise(50,149)+.12*fo,.15,.9)[...,None];c=c*(1-du*.75)+np.array([.33,.25,.165])*du*.75
    save('sari',c,nor(fo*4+w*.35,.36),np.clip(.80+.03*w,.6,1),82)
def edge():
    # sawn edge of plywood: thin layers, pale and dark by turns, one picture is .55 m, layers run along x
    y,x=np.mgrid[0:N,0:N]/N;K=44;l=np.floor(y*K).astype(int)%K;R=np.random.default_rng(7);t=np.where(l%2,.62,1.)*(1+.10*R.normal(0,1,K))[l];v=(y*K)%1;gl=1-.55*np.exp(-(np.minimum(v,1-v)/.07)**2)
    f=1+.10*noise(1.2,71,(.6,7))+.07*noise(2,72,(1,4))+.06*noise(60,73);du=np.clip(.25+.2*noise(40,74),0,.7)[...,None];c=np.array([.56,.42,.26])*(t*gl*f)[...,None]*(1-du*.5)+np.array([.46,.39,.30])*du*.5
    save('edge',np.clip(c,0,1),nor(nd.gaussian_filter(t*gl*f*3,.8,mode='wrap'),.6),np.clip(.78+.05*noise(4,75),0,1))
def rope():
    # braided rope, one picture is one time round and 6 cm along
    y,x=np.mgrid[0:N,0:N]/N;a=(x*8+y*8);b_=(x*8-y*8);p=np.abs(np.sin(np.pi*a));q=np.abs(np.sin(np.pi*b_));o=(np.floor(a)+np.floor(b_))%2;h=np.where(o>0,p**.6,q**.6);f=1+.12*noise(1.2,81,(4,.5))
    save('rope',(np.array([.62,.56,.46])*(.35+.65*h[...,None])*f[...,None]),nor(h*14,.6),np.full((N,N),.82))
def penny():
    # fur of pennies set on edge in cement, one picture is .36 m. Fur runs along y. Every coin is a tilted half disc: buried on one side, its free edge standing out
    R=np.random.default_rng(31);pm=N/360.;r=9.5*pm;H=np.full((N,N),-1.,np.float32);C=np.zeros((N,N,3),np.float32);E=np.zeros((N,N),np.float32);nx,ny=52,25
    kinds=np.array([[.115,.058,.036],[.17,.075,.042],[.27,.112,.058],[.40,.175,.098],[.085,.068,.052],[.56,.29,.19]]);pr=[.30,.27,.22,.10,.07,.04]
    for i in range(nx):
        for j in range(ny):
            if R.random()<.02:continue
            cx=(i+.5+R.normal(0,.16))*N/nx;cy=(j+.5+(i%2)*.5+R.normal(0,.14))*N/ny;a=R.normal(.10,.14);t=np.radians(np.clip(R.normal(42,8),24,62));s=1 if R.random()<.97 else -1;b0=R.uniform(-.6,1.2)*pm;c=kinds[R.choice(6,p=pr)]*R.uniform(.8,1.25)
            q=int(r*1.15);gy,gx=np.mgrid[-q:q+1,-q:q+1];X=gx+int(cx)-cx;Y=gy+int(cy)-cy;v=(Y*np.cos(a)+X*np.sin(a))/r;u=(X*np.cos(a)-Y*np.sin(a))*s/(r*np.sin(t));m=v*v+u*u;ok=(m<=1)&(u>=-.12);h=u*r*np.cos(t)+b0;rim=np.clip((np.sqrt(m)-.84)/.10,0,1)
            iy=(gy+int(cy))%N;ix=(gx+int(cx))%N;w=ok&(h>H[iy,ix]);A,B=iy[w],ix[w];H[A,B]=(h+rim*.5*pm)[w];col=c*(1-.30*np.exp(-((u-.45)**2+v*v)/.12)[...,None]*R.uniform(-.4,1)+.75*rim[...,None]);C[A,B]=col[w];E[A,B]=rim[w]
    gap=H<-.5;g=.5+.12*noise(2.0,152)+.10*noise(7,153);C[gap]=np.array([.135,.098,.066])*(.8+.5*g[gap])[:,None];H[gap]=-2.2*pm+g[gap]*1.6*pm
    lo=nd.gaussian_filter(H,7*pm*.55,mode='wrap');oc=np.clip(.80+(H-lo)/(7.5*pm)*.55,.22,1.12);C=C*oc[...,None];mo=noise(45,154);C*=(1+.06*mo)[...,None];ro=np.clip(.40+.07*noise(3,155)-.10*E+.45*gap,.2,.95)
    n=nor(nd.gaussian_filter(H,.7,mode='wrap'),.42);n[...,:2]-=(n[...,:2].mean((0,1))-.5)*.6;save('penny',np.clip(C,0,1),n,ro,84)
def alum():
    # sheet aluminium, polished once and then years outside: soft dents, fine scratches, grey smudges that ran down, one picture is 1.6 m
    st=noise(3,161,(26,.5));s2=noise(2.2,162,(60,.6));bl=noise(34,163,(1.6,.8));b2=noise(11,164,(2.4,.7));f=noise(.8,165,(.6,14));f2=noise(.7,166,(10,.6))
    sm=np.clip(.35*bl+.28*b2+.20*st-.10,0,1.4)/1.4;v=.80*(1+.035*st+.02*s2+.018*f+.012*f2)*(1-.52*sm);warm=np.clip(.35+.30*noise(60,167)+.5*sm,0,1)[...,None]
    sc=np.clip((noise(1.3,168,(.5,9))+noise(20,169)*.8-2.7)*.9,0,1);v=v*(1-sc*.35)+.92*sc*.35;c=v[...,None]*(np.array([.965,.985,1.0])*(1-warm)+np.array([1.0,.955,.885])*warm)
    dent=noise(80,170,(1.4,.9))*4.2+noise(30,171)*.7;n=nor(nd.gaussian_filter(dent,3,mode='wrap')+.05*f+.02*st,.20);save('alum',np.clip(c,0,1),n,np.clip(.215+.28*sm+.03*st+.02*f+.10*sc,.08,.8),84)
def knit():
    # stretched jersey cloth with playa dust on it, colour comes from the model, one picture is .8 m
    y,x=np.mgrid[0:N,0:N]/N;w=.5+.5*np.sin(2*np.pi*x*256)*np.sin(2*np.pi*y*256);f=noise(1.2,181,(2.2,.6));wr=noise(26,182,(1.8,.8))+.5*noise(11,183,(1.8,.7));sp=np.clip(noise(3,184)*.6+noise(28,185)*1.0-1.55,0,1);st=np.clip(noise(5,186,(6,.7))*.5+noise(60,187)*.8-1.1,0,1)*.5;d=np.clip(sp+st,0,.8)[...,None]*.7
    v=.80*(1+.04*f+.02*wr+.07*(w-.5));c=np.dstack([v]*3)*(1-d*.6)+np.array([.95,.90,.84])*d*.6;save('knit',np.clip(c,0,1),nor(nd.gaussian_filter(wr*1.1,2,mode='wrap')+.22*w+.10*f,.22),np.clip(.78+.05*f+.1*d[...,0],0,1),82)
def fur():
    # long shaggy fur, hot pink with pale locks, one picture is .5 m, the hair runs along y
    a=noise(1.1,191,(26,.75));b=noise(2.6,192,(34,.8));c_=noise(8,193,(6,.8));lk=noise(24,194,(1.7,.8))+.45*c_+.25*b;t=np.clip(.5+.75*lk,0,1)[...,None];hot=np.array([.62,.030,.170]);pale=np.array([.74,.31,.37]);mid=np.array([.74,.13,.27])
    c=np.where(t<.5,hot*(1-t*2)+mid*t*2,mid*(2-t*2)+pale*(t*2-1));h=a*.8+b*1.1+c_*1.0;sh=np.clip(.84+.10*a+.17*b+.10*c_,.28,1.25);save('fur',np.clip(c*sh[...,None],0,1),nor(nd.gaussian_filter(h*.8,1.0,mode='wrap'),.5),np.clip(.62-.06*a,.35,.9),82)
def board():
    # old barn boards left in the sun: raised grain that bends round knots, cracks, nail stains. Colour comes from the model, grain runs along y, one picture is 1.2 m
    y,x=np.mgrid[0:N,0:N].astype(np.float32);R=np.random.default_rng(201);dx=np.zeros((N,N),np.float32);kn=np.zeros((N,N),np.float32)
    for _ in range(17):
        kx,ky,r=R.random()*N,R.random()*N,R.uniform(5,12);u=(x-kx+N/2)%N-N/2;v=((y-ky+N/2)%N-N/2);dx+=-np.sign(u)*r*3.0*np.exp(-np.abs(u)/(r*3.2))*np.exp(-(v/(r*5.5))**2);kn=np.maximum(kn,np.exp(-((u/r)**2+(v/(r*1.35))**2)**1.6))
    dx+=noise(60,202,(3,1))*7
    def w(a):return nd.map_coordinates(a,[y,x+dx],order=1,mode='grid-wrap')
    g1=w(noise(1.6,203,(70,.75)));g2=w(noise(4,204,(40,.9)));g3=w(noise(.9,205,(26,.7)));bl=noise(46,206,(2.4,.6));b2=noise(14,207,(3,.6));gr=noise(.8,208)
    cr=np.clip(w(noise(1.1,209,(64,.8)))*1.0+noise(40,210,(2,.6))*.7-2.75,0,1.2)/1.2
    h=g1*.75+g2*.55+g3*.35;h=(h-h.mean())/h.std();v=np.clip(.60*(1+.17*h+.10*g2+.12*bl+.07*b2+.04*gr),.10,1.05);silver=np.clip(.45+.22*h+.35*bl,0,1)
    c=v[...,None]*(np.array([1.10,.97,.80])*(1-silver[...,None])+np.array([1.0,1.0,.98])*silver[...,None]);dk=np.clip(cr*1.0+kn*.62,0,.93)[...,None];c=c*(1-dk)+np.array([.10,.062,.035])*dk
    st=np.clip(noise(7,211,(5,.45))+noise(50,212)*.8-2.5,0,1)[...,None]*.5;c=c*(1-st)+np.array([.10,.08,.07])*st
    save('board',np.clip(c,0,1),nor(nd.gaussian_filter(h*1.0-cr*7-kn*1.5,.7,mode='wrap'),.42),np.clip(.86-.03*h+.02*b2,.6,1),84)
def music():
    # old sheet music glued into bands: three pages side by side, two pages high, .90 by .80 m. Amber glue along the joints
    S=2;W=N*S;im=Image.new('L',(W,W),255);d=ImageDraw.Draw(im);R=np.random.default_rng(221);pw,ph=W/3,W/2
    for a in range(3):
        for b in range(2):
            x0,y0=a*pw+pw*.09,b*ph+ph*.07;x1=(a+1)*pw-pw*.09;ns=8;gap=(ph*.88)/ns
            if (a+b)%3==0:d.rectangle((x0+pw*.18,y0-10,x1-pw*.18,y0+4),fill=60)
            for s in range(ns):
                sp=gap*.105;sy=y0+s*gap+gap*.18
                for l in range(5):d.line((x0,sy+l*sp,x1,sy+l*sp),fill=95,width=3)
                for q in range(5):xx=x0+(x1-x0)*q/4;d.line((xx,sy,xx,sy+4*sp),fill=60,width=4)
                xx=x0+pw*.06;pv=None
                while xx<x1-12:
                    p=R.integers(-1,9);yy=sy+p*sp/2;r=sp*.62;d.ellipse((xx-r*1.25,yy-r,xx+r*1.25,yy+r),fill=25);up=1 if p>4 else -1;ty=yy-up*sp*3.1;sx=xx+up*r*1.1;d.line((sx,yy,sx,ty),fill=40,width=4)
                    if pv and R.random()<.55 and pv[2]==up:d.line((pv[0],pv[1],sx,ty),fill=20,width=10)
                    if R.random()<.3:d.ellipse((xx-r*1.25,yy+sp*1.4-r,xx+r*1.25,yy+sp*1.4+r),fill=25)
                    pv=(sx,ty,up);xx+=pw*R.uniform(.045,.10)
                if s%2:
                    xx=x0
                    while xx<x1-30:w_=R.uniform(14,60);d.line((xx,sy+gap*.62,min(xx+w_,x1),sy+gap*.62),fill=120,width=9);xx+=w_+R.uniform(10,30)
    ink=1-np.asarray(im.resize((N,N),Image.BOX),np.float32)/255;y,x=np.mgrid[0:N,0:N]/N
    ex=np.minimum((x*3)%1,1-(x*3)%1)*.30;ey=np.minimum((y*2)%1,1-(y*2)%1)*.40;b1,b2=noise(36,222),noise(9,223);gl=np.exp(-np.maximum(ey-.004,0)/(.016*np.clip(1+.35*b1,.3,2)))*(.70+.3*b2.clip(-1,1))+np.exp(-ex/(.008*np.clip(1+.3*b1,.3,2)))*.75+np.clip(b1*.5+b2*.3-1.0,0,1)*.7;gl=np.clip(gl,0,1)[...,None]
    tone=np.array([[1,.90,1.05],[.93,1.04,.97]])[np.floor(y*2).astype(int)%2,np.floor(x*3).astype(int)%3];c=np.array([.70,.635,.50])*(tone*(1+.045*b1+.03*b2+.015*noise(1,224)))[...,None];c=c*(1-gl)+c*np.array([.80,.50,.20])*gl;c=c*(1-.80*ink[...,None]);cr=noise(16,225)+.7*noise(7,226)
    save('music',np.clip(c,0,1),nor(nd.gaussian_filter(cr*2.2,3,mode='wrap'),.13),np.clip(.72-.32*gl[...,0]+.03*b2,.25,1),86)
def rust():
    # old rusted plate: red-brown, orange bloom, dark scale in patches, a few drips. One picture is 1.7 m, down is down. Too many upright streaks make it look like wood
    g,_,_=acg('Metal026');g=g.mean(2);g=(g-g.mean())/g.std();a=noise(95,241);b=noise(26,242);c_=noise(6,243);d=noise(1.1,244);s1=noise(7,245,(9,1));s2=noise(2.2,246,(26,.8));e_=noise(12,249);f_=noise(2.6,250)
    k=np.clip(.53+.09*a+.07*b+.065*e_+.075*c_+.06*f_+.035*s1-.05*g,0,1)[...,None];D=np.array([.075,.031,.018]);M_=np.array([.225,.074,.027]);O=np.array([.42,.155,.045]);col=np.where(k<.5,D*(1-k*2)+M_*k*2,M_*(2-k*2)+O*(k*2-1));col=col*(1+.13*d+.09*f_+.05*c_)[...,None]
    dr=np.clip(s2*.75+s1*.45+a*.5-2.1,0,1)[...,None]*.38;col=col*(1-dr)+np.array([.40,.29,.20])*dr;pit=np.clip(noise(1.7,247)+noise(16,248)*.9-1.9,0,1)[...,None]*.75;col=col*(1-pit)+np.array([.035,.018,.012])*pit
    save('rust',np.clip(col,0,1),nor(nd.gaussian_filter(d*.35+c_*.9+b*1.2-pit[...,0]*4,.8,mode='wrap'),.24),np.clip(.80+.05*c_-.06*a,.5,1),84)
def corten():
    # weathering steel in the sun: golden brown with orange and grey-brown clouds, pale specks, dark spots, faint runs. One picture is 1.6 m
    a=noise(80,341);b=noise(24,342);c_=noise(7,343);d=noise(1.0,344);e_=noise(13,345);f_=noise(2.8,346);s1=noise(6,347,(8,1));s2=noise(2.0,348,(26,.8))
    k=np.clip(.52+.035*a+.055*b+.05*e_+.06*c_+.07*f_+.03*s1+.03*d,0,1)[...,None];D=np.array([.150,.088,.050]);M_=np.array([.315,.190,.093]);O=np.array([.52,.325,.155]);col=np.where(k<.5,D*(1-k*2)+M_*k*2,M_*(2-k*2)+O*(k*2-1))
    w=np.clip(.45*noise(55,349)+.3*noise(10,350)-.25,0,1)[...,None]*.35;col=col*(1-w)+np.array([.36,.27,.175])*w;col=col*(1+.10*d+.09*f_+.05*c_)[...,None]
    dr=np.clip(s2*.6+s1*.5+a*.6-1.9,0,1)[...,None]*.35;col=col*(1-dr)+np.array([.17,.085,.045])*dr;sp=np.clip(noise(1.9,351)+noise(14,352)*.8-2.3,0,1)[...,None]*.6;col=col*(1-sp)+np.array([.12,.068,.04])*sp
    save('corten',np.clip(col,0,1),nor(nd.gaussian_filter(d*.3+c_*.7+b*1.0-sp[...,0]*3,.8,mode='wrap'),.20),np.clip(.60+.07*c_+.05*e_+.05*b-.10*w[...,0],.3,1),84)
def plank():
    # sun-dried reclaimed wood: brown under a grey skin, grain and fine cracks run up and down. One picture is 1 m
    w=noise(60,361,(1.6,.7));x=np.arange(N)[None,:]+w*9;g1=np.sin(x*2*np.pi*22/N*1.0+noise(40,362,(2.5,.6))*2.2);g2=noise(3.0,363,(30,.42));g3=noise(1.0,364,(38,.6));g4=noise(7,365,(14,.5));b=noise(50,366,(1.7,.8));f_=noise(1.0,367)
    k=np.clip(.52+.11*g1+.11*g2+.07*g3+.09*g4+.08*b,0,1)[...,None];D=np.array([.17,.105,.062]);M_=np.array([.385,.265,.165]);O=np.array([.58,.445,.31]);c=np.where(k<.5,D*(1-k*2)+M_*k*2,M_*(2-k*2)+O*(k*2-1))
    gy=np.clip(.35+.35*noise(30,368,(2.2,.8))+.18*g4,0,.8)[...,None];l=c.mean(2,keepdims=True);c=c*(1-gy)+l*np.array([1.12,1.02,.89])*1.08*gy
    cr=np.clip(noise(1.1,369,(46,.55))-2.05,0,1)*np.clip(.6+noise(20,370,(2,1)),0,1);cr=nd.gaussian_filter(cr,(2,.5),mode='wrap');c=c*(1-.85*np.clip(cr*2.2,0,1)[...,None])*(1+.05*f_[...,None])
    save('plank',np.clip(c,0,1),nor(nd.gaussian_filter(g1*.5+g2*.8+g3*.5-cr*9+f_*.15,.7,mode='wrap'),.30),np.clip(.82-.03*g2+.05*b,.5,1),84)
for f in(sys.argv[1:] or['tank','paint','rubber','iron','frame_','chrome','tyre','shield']):globals()[f]()
