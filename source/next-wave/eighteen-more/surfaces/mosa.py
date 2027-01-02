# surfaces for the Petaled Portal: streaky art glass and hammered, glittering glass
exec(open('texnw4.py').read().rsplit('\nfor f in',1)[0].replace('\nbarrel()',''))
def glass():
    a=noise(46,501,(.35,2.4));b=noise(14,502,(.3,3));w=noise(5,503,(.35,4));wi=np.clip(a*.6+b*.45+w*.2-.45,0,1.6)[...,None];dk=np.clip(-a*.5-b*.35+w*.15-.35,0,1.2)[...,None]
    c=np.full((N_,N_,3),.46);c=c*(1+.07*noise(60,504)[...,None]);c=c*(1-.42*dk)+wi*np.array([.27,.285,.29]);s=np.clip(noise(1.1,505)-2.9,0,1)[...,None];c=c+s*.35
    c=c/c.reshape(-1,3).mean(0)*.5
    n=nor(noise(38,506)*2.2+noise(9,507)*.30+noise(60,508,(.5,2))*1.2,.8);save('glass',np.clip(c,0,1),np.clip(n,0,1),np.clip(.10+.03*noise(30,509)+.05*np.clip(noise(5,510)-1,0,1),.05,.4),88)
def hammer():
    rg=np.random.default_rng(5);n=5200;P=rg.uniform(0,N_,(n,2));from scipy.spatial import cKDTree as KD
    P3=np.concatenate([P+[i*N_,j*N_] for i in(-1,0,1) for j in(-1,0,1)]);yy,xx=np.mgrid[0:N_,0:N_];wx=noise(5,520)*3;wy=noise(5,521)*3;d,i=KD(P3).query(np.stack([xx+wx,yy+wy],-1).reshape(-1,2),k=2);i=i[:,0]%n
    e=(d[:,1]-d[:,0]).reshape(N_,N_);i=i.reshape(N_,N_);th=rg.uniform(0,6.28,n);am=rg.uniform(.12,.46,n);nx=(np.cos(th)*am)[i];ny=(np.sin(th)*am)[i];k=np.clip(e/3,0,1);h=nor(noise(3,522)*.5,.8)
    n_=np.stack([.5+nx*k+(h[...,0]-.5),.5+ny*k+(h[...,1]-.5),np.ones_like(k)],-1)
    v=rg.uniform(.35,1.0,n)**1.3;hu=rg.normal(0,.13,(n,3));c=np.clip(v[:,None]*(1+hu),.05,1.6)[i]*(.55+.45*k)[...,None];c=c/c.reshape(-1,3).mean(0)*.42
    save('hammer',np.clip(c,0,1),np.clip(n_,0,1),np.clip(.20+.12*(1-k)+.03*noise(8,523),.08,.5),90)
glass();hammer()
