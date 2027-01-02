# TITANIC: painted rotary-cut plywood in white (titwhite) and hull grey (titdark, tinted red below), raw plywood (titply), fir studs (titlum) and the funnel (titfun, unrolled once). Drawn from scratch, no photo pixels
import numpy as np,scipy.ndimage as nd,math
from PIL import Image,ImageDraw
exec(open('mtex.py').read().split('def base(')[0])
L=lambda *c:np.array(c,float)
def mixc(a,b,t):return a*(1-t[...,None])+b*t[...,None]
N=1024;Y,X=np.mgrid[0:N,0:N].astype(float)
def wrap(d):return (d+N/2)%N-N/2
def rotary(seed,bands=7,warp=2.1,loops=9,along=0):   # veneer peeled from a log: wide waves that close into long ovals round the knots. Lines run along x. Returns late wood 0..1, fine pores, knots
    rg=np.random.default_rng(seed);f=Y/N*bands+noise(120,seed+1,(.5,2.0))*warp*.55+noise(40,seed+2,(.45,2.6))*warp*.20+noise(12,seed+3,(.5,2.4))*.05;kn=np.zeros((N,N))
    for _ in range(loops):
        x,y=rg.uniform(0,N,2);a=rg.uniform(70,210);b=a*rg.uniform(.16,.32);d=np.hypot(wrap(X-x)/a,wrap(Y-y)/b);f+=rg.choice([-1,1])*rg.uniform(.9,2.6)*np.exp(-d*d)
    for _ in range(max(2,loops//2)):
        x,y=rg.uniform(0,N,2);r=rg.uniform(5,13);d=np.hypot(wrap(X-x)/1.35,wrap(Y-y))/r;f+=2.2*np.exp(-(d/3.2)**2);kn=np.maximum(kn,np.clip((1.15-d)*3,0,1))
    ph=f-np.floor(f);lw=np.clip((ph-.42)/.50,0,1)**1.7*np.clip((1-ph)/.045,0,1);po=noise(.9,seed+5,(.55,11));return lw,po,kn
def screws(seed,n=0):
    return None
def white():
    lw,po,kn=rotary(5,8,2.3,10);big=noise(150,8);md=noise(36,9);fi=noise(5,10)
    wood=mixc(np.broadcast_to(L(.47,.345,.215),(N,N,3)),L(.29,.18,.095),np.clip(lw*.9+.2*po,0,1));wood=mixc(wood,L(.13,.075,.04),kn*.8)
    cov=np.clip(.80-.40*lw+.13*big+.10*md+.05*fi-.07*np.clip(po,0,3)+.10*noise(8,11,(.35,6)),.12,.97);cov*=1-.45*kn      # thin whitewash: late wood shows through
    c=mixc(wood,L(.66,.645,.625),cov);c=mixc(c,L(.47,.455,.445),np.clip(.30*noise(60,12)+.22*noise(18,13)+.10*noise(5,18,(.4,3))-.10,0,.65))       # grey clouds
    c=mixc(c,L(.50,.41,.30),np.clip(.10+.20*noise(90,14)+.12*noise(3,15),0,.42)*.7)                                      # dust
    run=np.clip(noise(6,16,(9,.55))*noise(50,17)-.5,0,1);c=mixc(c,L(.36,.27,.18),nd.gaussian_filter(run,2)*.5);c*=(1+.035*po)[...,None]
    im=Image.new('L',(N,N),0);d=ImageDraw.Draw(im);rg=np.random.default_rng(4)
    for _ in range(46):
        x,y=rg.uniform(0,N,2);a=rg.normal(0,1.2);s=rg.uniform(10,60);d.line([(x,y),(x+s*math.cos(a),y+s*math.sin(a))],fill=int(rg.uniform(60,190)),width=1)
    c=mixc(c,L(.33,.25,.17),nd.gaussian_filter(np.array(im)/255.,.5)*.6)
    save('titwhite',np.clip(c,0,1),-lw*.8+po*.22-kn*1.5+cov*.5,.42,np.clip(.74-.06*cov+.06*lw,.4,1))
def dark():   # neutral; vertex colour makes it grey or oxblood
    lw,po,kn=rotary(25,7,2.5,13);big=noise(140,28);md=noise(30,29)
    c=np.broadcast_to(L(.150,.150,.150),(N,N,3)).copy();c=mixc(c,L(.060,.060,.061),np.clip(lw*(.78+.25*md)+.12*po,0,1)*.9);c=mixc(c,L(.035,.034,.033),kn*.9)
    sm=np.clip(.42+.42*big+.20*md+.16*noise(14,30,(3,.5)),0,1);c=mixc(c,L(.265,.262,.255),np.clip(sm*.62*(1-.5*lw)+.25*np.clip(noise(5,35,(.3,5))-.9,0,1),0,.8))               # dust rubbed into the paint
    st=np.clip(noise(7,31,(14,.5))-1.15,0,1)*np.clip(.5+noise(70,32),0,1);c=mixc(c,L(.40,.375,.34),nd.gaussian_filter(st,2)*.55)   # runs of dust down the boards
    sp=np.clip(noise(1.5,33)-2.0,0,1)*np.clip(.4+noise(60,34),0,1);c=mixc(c,L(.46,.43,.39),sp*.8);c*=(1+.05*po)[...,None]
    save('titdark',np.clip(c,0,1),-lw*.9+po*.25-kn*1.3,.42,np.clip(.66+.14*sm-.05*lw,.4,1))
def ply():
    lw,po,kn=rotary(45,5,2.4,7);big=noise(160,48)
    c=mixc(np.broadcast_to(L(.60,.455,.265),(N,N,3)),L(.34,.185,.070),np.clip(lw*.9+.14*po,0,1)*.98);c=mixc(c,L(.69,.56,.37),np.clip(.35*big+.22*noise(40,49,(.6,1.8)),0,1)*.55)
    c=mixc(c,L(.22,.105,.045),kn*.85);c=mixc(c,L(.30,.17,.08),np.clip(noise(1.1,50,(.5,8))-1.6,0,1)*.6)
    for x,y,a in((300,330,42),(770,690,36)):                                                                             # the boat-shaped patches mills put over bad knots
        d=np.abs(wrap(X-x))/a+(np.abs(wrap(Y-y))/(a*.32))**2;c=mixc(c,L(.66,.52,.33),(d<1)*.55);c=mixc(c,L(.27,.16,.08),np.clip(1-np.abs(d-1)*16,0,1)*.6)
    c=mixc(c,L(.50,.43,.34),np.clip(.16+.24*noise(80,51)+.10*noise(5,52),0,.55)*.8);c*=(1+.04*po)[...,None]
    save('titply',np.clip(c,0,1),-lw*.5+po*.3-kn,.36,np.clip(.72+.04*po-.06*lw,.4,1))
def lum():   # construction fir, 1.2 m long, straight lines along x; four boards wide so that every stud can pick another
    c=np.zeros((N,N,3));h=np.zeros((N,N));ro=np.full((N,N),.78);rg=np.random.default_rng(7)
    for b in range(4):
        y0,y1=b*N//4,(b+1)*N//4;yy=(Y-y0)/(N/4);ce=rg.uniform(-.3,1.3);f=np.abs(yy-ce)*rg.uniform(7,13)+noise(150,70+b,(.3,3))*.9+noise(30,75+b,(.3,4))*.16;ph=f-np.floor(f);lw=np.clip((ph-.35)/.6,0,1)**2*np.clip((1-ph)/.08,0,1)
        k=np.zeros((N,N))
        for _ in range(3):
            x,y=rg.uniform(0,N),rg.uniform(y0+30,y1-30);r=rg.uniform(7,17);d=np.hypot(wrap(X-x)/1.2,Y-y)/r;k=np.maximum(k,np.clip((1.1-d)*3,0,1))
        t=mixc(np.broadcast_to(L(.52,.355,.195),(N,N,3)),L(.34,.175,.075),lw*.75);t=mixc(t,L(.16,.07,.03),k*.9);m=(Y>=y0)&(Y<y1);c[m]=t[m];h[m]=(-lw*.6-k)[m]
    po=noise(.9,80,(.5,14));c=mixc(c,L(.42,.36,.285),np.clip(.30+.30*noise(70,81)+.14*noise(4,82),0,.75)*.75);c*=(1+.06*po)[...,None]
    save('titlum',np.clip(c,0,1),h+po*.35,.38,np.clip(ro+.04*po,.4,1))
FH=5.9;FC=8.05      # metres: how high, how far round
def fun():
    S=16;rg=np.random.default_rng(3);u=X/N*S;si=np.floor(u).astype(int)%S;fx=u-np.floor(u);z=(1-Y/N)*FH;kx,ky=N/FC,N/FH
    lw=np.zeros((N,N));po=np.zeros((N,N));kn=np.zeros((N,N))
    for g in range(4):   # boards with upright veneer lines, each its own piece of log
        a,b,k=[np.rot90(t) for t in rotary(90+g*9,11,1.6,8)];s=int(rg.integers(0,N));m=si%4==g;lw[m]=np.roll(a,s,0)[m];po[m]=np.roll(b,s,0)[m];kn[m]=np.roll(k,s,0)[m]
    tone=rg.permutation(np.linspace(.66,1.24,S))[si];org=rg.uniform(0,1,S)[si]
    buff=mixc(np.broadcast_to(L(.47,.285,.088),(N,N,3)),L(.30,.145,.030),np.clip(lw*.8,0,1)*.62)*tone[...,None];buff=mixc(buff,buff*L(1.0,.74,.40),org**1.3);buff=mixc(buff,L(.12,.055,.02),kn*.8)
    blk=mixc(np.broadcast_to(L(.050,.051,.053),(N,N,3)),L(.022,.022,.022),lw*.7)*(.25+.95*tone+.9*(org-.5)*(org>.6))[...,None];top=FH-1.27+.02*np.sin(X/N*6.283*3)+.006*noise(3,120);B=np.clip((z-top)*60,0,1);c=mixc(buff,blk,B)
    rub=np.clip(.25+.35*noise(60,121)+.18*noise(9,122,(2.4,.6)),0,1);c=mixc(c,mixc(np.broadcast_to(L(.46,.36,.235),(N,N,3)),L(.19,.19,.19),B),rub*.62)
    # dust that ran down along the joints
    ed=np.minimum(fx,1-fx)*FC/S;ws=rg.uniform(.0,1,S+1);ws[S]=ws[0];jn=np.where(fx<.5,ws[si],ws[si+1]);wd=.012+.075*jn*np.clip(.55+.6*noise(40,123,(2.2,.5))+.25*noise(9,124,(2,.6)),0,2);du=np.clip(1.15-ed/np.maximum(wd,.004),0,1)*np.clip(.15+jn*1.1,0,1)*(.55+.45*np.clip(.5+noise(20,125,(3,.5)),0,1));c=mixc(c,L(.58,.52,.44),np.clip(du,0,1)*.82)
    c=mixc(c,L(.03,.022,.015),np.clip(1-ed/.0075,0,1)*.85)
    for zz,off in((1.55,0),(3.3,1)):                                                                                       # joints of the boards, staggered
        jz=zz+off*.0+(si%3)*.42;c=mixc(c,L(.07,.04,.02),np.clip(1-np.abs(z-jz)/.005,0,1)*.7)
    for zz in(.25,.95,1.65,2.35,3.05,3.75,4.45,5.1,5.6):                                                                            # screw heads
        for q in(.16,.84):d=np.hypot((fx-q)*FC/S,z-zz);c=mixc(c,L(.06,.045,.03),np.clip((.011-d)/.004,0,1)*.7)
    c=mixc(c,L(.50,.43,.33),np.clip(.9-z/.5,0,1)*.45);c*=(1+.05*po)[...,None]
    sk=np.clip(noise(26,126,(3.2,.35))*.8+noise(7,127,(4,.5))*.5-.25,0,1);c=mixc(c,L(.20,.105,.035)*(1-B[...,None])+L(.012,.012,.012)*B[...,None],nd.gaussian_filter(sk,2)*.42)   # dark tarnish running down
    bow=-.35*np.clip(1-ed/.02,0,1)*6;save('titfun',np.clip(c,0,1),-lw*.6+po*.25+bow+du*.4,.42,np.clip(.62+.18*rub+.15*du-.04*B,.4,1))
if __name__=='__main__':white();dark();ply();lum();fun()
