# surfaces for the next wave, same rules as art-closeup/source/texlib.py: wood (grain along u), rope (twist), cloth
import sys,os;sys.argv=['x'];src=open('art-closeup/source/texlib.py').read().rsplit('\nfor f in(',1)[0];exec(src)
def wood():
    c,n,r=acg('Wood049');g=c.mean(2);g=g/g.mean();g=np.clip(g**1.25,.25,1.9);gr=noise(1.3,41,(.5,26));cr=np.clip((noise(1.1,42,(.35,40))-1.9)*.9,0,1)  # fine grain, dark cracks along it
    v=g*(1+.10*gr)*np.clip(1+.12*noise(50,43),.6,1.4)*(1-.75*cr);v=v/v.mean();w=np.clip(.5+.25*noise(70,44)+.2*(1-g),0,1)[...,None]
    c=v[...,None]*(np.array([.300,.262,.215])*(1-w)+np.array([.315,.240,.160])*w);nn=n.copy();h=nor(nd.gaussian_filter(-cr*3+gr*.25,.6),1.6);nn[...,:2]=.5+(n[...,:2]-.5)*1.25+(h[...,:2]-.5)
    save('wood',np.clip(c,0,1),nn,np.clip(.80+(r-r.mean())*.5+.1*cr,.5,1),84)
def rope():
    c,n,r=acg('Rope001');save('rope',c/c.mean()*.30*.5+c*.5*(.30/c.mean()),n,np.clip(r/r.mean()*.9,.6,1),80)
def cloth():
    c,n,r=acg('Fabric030');g=(c.mean(2)/c.mean())[...,None];g=g*np.clip(1+.16*noise(60,51)+.06*noise(9,52),.5,1.5)[...,None];nn=n.copy();h=nor(noise(26,53)*2.4,1.2);nn[...,:2]=.5+(n[...,:2]-.5)+(h[...,:2]-.5)
    save('cloth',np.repeat(np.clip(g*.5,0,1),3,2),nn,np.clip(.9+(r-r.mean()),.6,1),80)

def brick():  # old brick under thick black tar paint: 10 x 28 bricks in 2.1 m, each a little crooked, joints half filled, runs and lumps; the colour is only light and dark
    rng=np.random.default_rng(13);yy,xx=np.mgrid[0:N_,0:N_]/N_;wx=noise(34,71)*.0050+noise(9,72)*.0022;wy=noise(60,73)*.0022+noise(10,74)*.0013
    X=(xx+wx)*10;Yv=(yy+wy)*28;r=np.floor(Yv).astype(int)%28;X=X+(r%2)*.5+rng.uniform(-.05,.05,28)[r];c=np.floor(X).astype(int)%10;fx=X-np.floor(X);fy=Yv-np.floor(Yv)
    R=lambda a,b:rng.uniform(a,b,(28,10))[r,c]
    jx=np.minimum(fx-R(0,.03),1-R(0,.03)-fx)*.21;jy=np.minimum(fy-R(0,.09),1-R(0,.09)-fy)*.075;q=.017;dx=np.clip(q-jx,0,None);dy=np.clip(q-jy,0,None);e=np.clip((np.hypot(dx,dy))/q,0,1.4)  # 0 on the brick, over 1 in the joint
    face=1-np.clip(e,0,1)**2.2;h=face*(1+R(-.30,.25))+(fx-.5)*R(-.35,.35)*face+(fy-.5)*R(-.30,.30)*face+noise(3.2,75)*.075+noise(8,76)*.13+np.clip(noise(5,77)-1.1,0,2)*.25
    h=nd.gaussian_filter(h,.9,mode='wrap');n=nor(h*3.0,1.0);cav=np.clip(1-face,0,1)
    v=1+R(-.22,.30)-.45*cav+.10*noise(60,78)+.12*np.clip(noise(4,79)-.8,0,2);v=np.clip(v,.3,2.2);v=v/v.mean()
    save('brick',np.repeat(np.clip(v*.5,0,1)[...,None],3,2),np.clip(n,0,1),np.clip(.36+.22*cav+.06*noise(26,80)+.05*noise(5,81)+R(-.05,.05),.2,.85),80)
N_=1024

def barrel():  # washed steel drums: blotches of teal, yellow-green and dust, thin lime runs along the barrel (along u), dark burnt spots
    a=np.clip(.5+.55*noise(70,91),0,1)[...,None];d=np.clip(.35+.5*noise(46,92)+.25*noise(14,93),0,1)[...,None];y=np.clip(noise(90,94)*.8-.1,0,1)[...,None]
    c=np.array([.155,.265,.185])*(1-a)+np.array([.235,.30,.215])*a;c=c*(1-y)+np.array([.27,.315,.12])*y;c=c*(1-.55*d)+np.array([.40,.415,.35])*.55*d
    w=noise(5,95)*2.2;L=np.clip(noise(1.0,96,(.75,15))+.35*noise(1.6,97,(1.3,34))-1.05,0,1.2);L=L+np.clip(noise(1.4,98,(1.1,8))-1.5,0,1)*.8;L=np.clip(L*np.clip(.55+.5*noise(30,99),0,1.2),0,1);L=nd.shift(L,(0,0),mode='wrap');L=L[...,None]
    c=c*(1-.75*L)+np.array([.66,.70,.61])*.75*L;D=np.clip(noise(1.1,100,(.8,18))-1.2,0,1)[...,None];c=c*(1-.45*D)
    s_=np.clip(noise(7,101)+.35*noise(2,102)-2.15,0,1)[...,None]*1.4;s_=np.clip(s_,0,1);c=c*(1-s_)+np.array([.055,.055,.065])*s_
    r_=np.clip(noise(9,103)+.4*noise(2.5,104)-2.35,0,1)[...,None]*1.2;r_=np.clip(r_,0,1);c=c*(1-r_)+np.array([.25,.12,.05])*r_
    n=nor(L[...,0]*1.1+noise(40,105)*2.2+noise(3,106)*.10,.8);print('mean',c.reshape(-1,3).mean(0).round(3));save('barrel',np.clip(c,0,1),np.clip(n,0,1),np.clip(.66+.12*L[...,0]+.05*noise(12,107)-.12*s_[...,0],.4,1),84)
barrel()
