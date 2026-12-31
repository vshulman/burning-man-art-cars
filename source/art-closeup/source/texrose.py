# wood for the troll: pine boards (from ambientCG Wood092, CC0) and thin branches. Grain runs along y
import sys;sys.argv=['x','chrome'] if 0 else ['x','_n']
def _n():pass
import builtins
src=open('texlib.py').read().replace("for f in(sys.argv[1:] or","for f in([] or [] if 1 else");exec(src)
def pine():
    c,n,r=acg('Wood092');m=c.mean((0,1));g=c/m;l=g.mean(2,keepdims=True)
    k=(g*.45+l*.55)**1.25;saw=noise(1.0,701,(.7,22))*np.clip(noise(40,704+5,(3,.8))*.7,0,1)*.6;fz=noise(1.2,702,(9,.5));bl=noise(46,703,(2.2,.8));gy=np.clip(.16+.17*noise(26,704,(3,.7))+.06*fz,0,.55)[...,None]
    base=np.array([.60,.445,.285]);c=base*k*(1+.035*saw+.05*fz+.04*bl)[...,None];lum=c.mean(2,keepdims=True);c=c*(1-gy)+lum*np.array([1.06,1.0,.90])*gy
    h=nor(nd.gaussian_filter(saw*.35+fz*.8,.6,mode='wrap'),.22);nn=n.copy();nn[...,:2]=.5+(n[...,:2]-.5)*1.3+(h[...,:2]-.5)
    save('pine',np.clip(c,0,1),nn,np.clip(.72+(r-r.mean())*.5+.03*fz,.45,1),84)
def twig():
    # a branch as thick as a wrist: bark in flaps and rings, short cross marks, pale rubbed skin. One picture is .5 m, y along the branch
    R=np.random.default_rng(711);ri=noise(2.2,712,(1.1,6));lg=noise(5,713,(5,.8));bl=noise(30,714,(1.6,.8));gr=noise(1.0,715);lt=np.clip(noise(1.5,716,(.62,5.5))*1.0+.4*noise(12,717)-1.55,0,1.2);cr=np.clip(noise(1.1,718,(26,.7))-1.9,0,1)
    kn=np.zeros((N,N),np.float32);y,x=np.mgrid[0:N,0:N].astype(np.float32)
    for _ in range(9):
        a,b_,q=R.random()*N,R.random()*N,R.uniform(9,20);u=(x-a+N/2)%N-N/2;v=(y-b_+N/2)%N-N/2;d=np.sqrt(u*u+(v*1.3)**2)/q;kn=np.maximum(kn,np.exp(-(d**2)*1.2)-.35*np.exp(-((d-1.35)/.25)**2))
    t=np.clip(.50+.24*bl+.12*lg+.03*ri,0,1)[...,None];c=np.array([.215,.150,.105])*(1-t)+np.array([.47,.395,.315])*t
    c=c*(1+.03*ri+.05*gr+.10*lg)[...,None];c=c*(1-.62*np.clip(lt,0,1))[...,None];c=c*(1-.7*np.clip(cr*2,0,1))[...,None];c=c*(1-.55*np.clip(kn,0,1))[...,None]
    h=ri*.22+lg*1.5+gr*.2+lt*1.5-cr*5+kn*7;save('twig',np.clip(c,0,1),nor(nd.gaussian_filter(h,.8,mode='wrap'),.45),np.clip(.80-.06*lt+.03*bl,.5,1),84)
pine();twig()
