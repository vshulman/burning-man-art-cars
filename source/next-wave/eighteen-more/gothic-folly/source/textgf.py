# The Gothic Folly: sand coloured shade mesh (gfmesh), dusty cut aluminium (gfalu), galvanized scaffold tube (gfgalv). Drawn from scratch
exec(open('textit.py').read().split("if __name__=='__main__'")[0])
def wv(x,n):return .5+.5*np.cos(2*np.pi*x/N*n)
def mesh():
    u=X+2.2*noise(70,201);v=Y+2.2*noise(70,202)
    a=wv(u,128);b=wv(v,128);ck=wv(u+v,64)*.5;thr=np.maximum(a**.6,b**.6);hole=np.clip(1-thr*1.25,0,1)
    w1=Y/N*3+.95*noise(85,203,(1.6,.8))+.34*noise(30,204,(1.5,.8));mo=.5+.5*np.cos(2*np.pi*w1*3)                                # moire: the back of the box shows through the front as wandering bands
    c=np.broadcast_to(L(.690,.575,.430),(N,N,3)).copy();c=mixc(c,L(.27,.205,.140),np.clip(hole*.55+.10*mo**1.2*.8+.02*noise(60,205),0,.85))
    st=np.clip(noise(9,215,(22,.7))-.35,0,1);c=mixc(c,L(.30,.25,.20),nd.gaussian_filter(st,1.5)*.14)                                                      # long dark shadows of the frame inside
    c=mixc(c,L(.72,.65,.55),np.clip(.15+.10*noise(120,206)+.05*noise(14,207),0,.55)*.55);c*=(1+.05*noise(1.2,208)+.05*(a-.5)-.04*(b-.5))[...,None]
    d1=noise(46,216);d2=noise(20,217);wk=d1*8+d2*1.2;c*=(1+.025*np.clip(d1,-2,2)+.015*np.clip(d2,-2,2))[...,None];sm=np.clip(1-np.abs(Y-N*.5)/5,0,1);c=mixc(c,L(.30,.235,.165),sm*.75);wk=wk+sm*5      # wrinkles
    save('gfmesh',np.clip(c,0,1),thr*1.6+.3*noise(2,209)+wk,.5,np.full((N,N),.9))
def alu():
    br=noise(1,211,(.5,26));big=noise(130,212);md=noise(24,213);c=np.broadcast_to(L(.70,.71,.735),(N,N,3)).copy();c*=(1+.07*br+.11*big+.05*md)[...,None]
    c=mixc(c,L(.60,.53,.44),np.clip(.20+.28*big+.22*md+.14*noise(4,214),0,.75)*.75)
    im=Image.new('L',(N,N),0);d=ImageDraw.Draw(im);rg=np.random.default_rng(6)
    for _ in range(90):x,y=rg.uniform(0,N,2);a=rg.uniform(0,6.3);s=rg.uniform(8,90);d.line([(x,y),(x+s*math.cos(a),y+s*math.sin(a))],fill=int(rg.uniform(50,200)),width=1)
    c=mixc(c,L(.47,.47,.48),nd.gaussian_filter(np.array(im)/255.,.5)*.5)
    for _ in range(26):x,y=rg.uniform(0,N,2);r=rg.uniform(3,14);d_=np.hypot(wrap(X-x),wrap(Y-y))/r;c=mixc(c,L(.52,.43,.33),np.clip(1-abs(d_-1)*4,0,1)*.35)   # dried drops
    save('gfalu',np.clip(c,0,1),br*.35+md*.2,.3,np.clip(.42+.16*big+.14*md+.05*br,.28,.9))
def galv():
    rg=np.random.default_rng(9);P=rg.uniform(0,N,(900,2));from scipy.spatial import cKDTree
    Q=np.concatenate([P+[i*N,j*N] for i in(-1,0,1) for j in(-1,0,1)]);d,i=cKDTree(Q).query(np.c_[X.ravel()+14*noise(9,221).ravel(),Y.ravel()+14*noise(9,222).ravel()]);sp=rg.uniform(-1,1,900)[i%900].reshape(N,N)
    big=noise(110,223);st=noise(8,224,(9,.5));c=np.broadcast_to(L(.545,.575,.595),(N,N,3)).copy();c*=(1+.09*sp+.10*big)[...,None]
    c=mixc(c,L(.60,.52,.42),np.clip(.14+.26*big+.24*st+.14*noise(3,225),0,.8)*.7);c=mixc(c,L(.38,.40,.415),np.clip(noise(14,226)-.6,0,1)*.6);c=mixc(c,L(.40,.25,.14),np.clip(noise(6,227)-2.0,0,1)*.6)
    save('gfgalv',np.clip(c,0,1),sp*.25+st*.2,.3,np.clip(.50+.10*sp+.16*big+.10*st,.34,.9))
if __name__=='__main__':mesh();alu();galv()
