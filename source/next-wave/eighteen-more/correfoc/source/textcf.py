# Correfoc: neon red-pink paint on plywood (cfpink), neon orange paint on plywood (cforg), raw glued spruce beams (cfbeam). Drawn from scratch
exec(open('textit.py').read().split("if __name__=='__main__'")[0])
def paint(n,col,light,dark,sd):
    gr=noise(1.6,sd,(.35,34))+.6*noise(4,sd+1,(.4,16));peel=noise(1.5,sd+2)*.6+noise(3,sd+3)*.5;big=noise(150,sd+4);md=noise(34,sd+5)
    c=np.broadcast_to(L(*col),(N,N,3)).copy();c=mixc(c,L(*light),np.clip(.02+.16*big+.06*md+.03*gr,0,.5)*.45);c=mixc(c,L(*dark),np.clip(-.05-.25*big+.14*noise(60,sd+6,(.5,2.4)),0,.6)*.5)   # sprayed in passes, sun has bleached it in places
    rg=np.random.default_rng(sd);im=Image.new('L',(N*2,N*2),0);d=ImageDraw.Draw(im)
    for _ in range(46):x,y=rg.uniform(0,2*N,2);a=rg.normal(0,.5)+rg.choice([0,1.57]);s=rg.gamma(2,26);d.line([(x,y),(x+s*math.cos(a)*.5,y+s*.5*math.sin(a)+rg.normal(0,4)),(x+s*math.cos(a),y+s*math.sin(a))],fill=int(rg.uniform(60,190)),width=int(rg.integers(1,4)))
    sc=nd.gaussian_filter(np.array(im.resize((N,N),Image.LANCZOS))/255.,.6);c=mixc(c,L(*light),sc*.45)                                             # scuffs
    du=np.clip(.16+.24*noise(90,sd+7)+.20*noise(20,sd+8)+.12*noise(5,sd+9)+.05*gr,0,.8);c=mixc(c,L(.80,.68,.56),du*.13)                                    # playa dust in the grain
    ch=np.clip(noise(3.2,sd+10)*1.1+noise(40,sd+11)*.8-4.0,0,1);c=mixc(c,L(.84,.70,.50),np.clip(ch*3,0,1)*.8)                                            # a few chips down to the wood
    c*=(1+.010*gr+.014*peel)[...,None];save(n,np.clip(c,0,1),gr*.11+peel*.26-ch*2-sc*.4,.28,np.clip(.34+.06*big+.05*md+.26*du+.03*peel+.14*sc,.22,.8))
def beam():
    V_=N/3;c=np.zeros((N,N,3));h=np.zeros((N,N));ro=np.zeros((N,N));rg=np.random.default_rng(31)                                                     # three laminations side by side, grain runs along v
    warp=noise(60,301,(3,.5))*5+noise(150,302,(2,.5))*12;kn=np.zeros((N,N));kr=np.zeros((N,N));sh=np.zeros((N,N))
    for i in range(11):
        x,y=rg.uniform(0,N,2);r=rg.uniform(5,14);dx,dy=wrap(X-x),wrap(Y-y)/1.25;d=np.hypot(dx,dy);kn=np.maximum(kn,np.clip((r-d)/3,0,1));kr=np.maximum(kr,np.clip(1-abs(d-r)/3.2,0,1));sh+=np.sign(dx+1e-6)*r*1.6*np.exp(-(d/(r*2.1))**2)
    l=np.floor(X/V_);rx=X-sh+warp+l*77
    ring=np.zeros((N,N))
    for k in range(3):
        m=l==k;per=(17,23,14)[k];t=((rx+9*noise(200,310+k))/per)%1;ring[m]=(np.clip(t,0,1)**2.2*np.clip((1-t)*7,0,1))[m]
    fib=noise(1.1,320,(30,.4))+.6*noise(2.4,321,(18,.4));tone=np.array([.0,.05,-.04])[l.astype(int)]
    c[:]=L(.800,.640,.430);c=mixc(c,L(.640,.430,.235),ring*.62);c=mixc(c,L(.42,.25,.13),kn*.72);c=mixc(c,L(.27,.15,.08),kr*.65);c*=(1+tone+.045*fib+.05*noise(120,322))[...,None]
    gl=np.clip(1-abs((X+.5*V_)%V_-.5*V_)/1.6,0,1)
    c=mixc(c,L(.38,.26,.16),gl*.55);du=np.clip(.22+.26*noise(80,323)+.2*noise(16,324,(2,.6)),0,.9);c=mixc(c,L(.74,.66,.56),du*.42)
    im=Image.new('L',(N,N),0);d=ImageDraw.Draw(im)
    for _ in range(9):x,y=rg.uniform(0,N,2);d.line([(x,y),(x+rg.normal(0,4),y+rg.uniform(50,230))],fill=int(rg.uniform(120,230)),width=int(rg.integers(1,3)))
    ck=nd.gaussian_filter(np.array(im)/255.,.5);c=mixc(c,L(.20,.13,.08),ck*.8)                                                                            # drying cracks
    save('cfbeam',np.clip(c,0,1),fib*.3+ring*.5-gl*1.2-ck*2+kn*.5,.42,np.clip(.66+.08*noise(40,325)+.18*du-.10*kn,.4,.95))
if __name__=='__main__':paint('cfpink',(.960,.090,.285),(1.0,.30,.45),(.87,.03,.21),41);paint('cforg',(1.0,.36,.085),(1.0,.55,.27),(.95,.24,.05),61);beam()
