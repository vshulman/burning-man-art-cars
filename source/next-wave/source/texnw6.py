# skin: thin white cloth, stretched and glued over a lattice: bunches of short feathery wrinkles, brush marks of glue. Only light and dark; every patch has its own colour
import sys;A=sys.argv[1:];exec(open('texnw4.py').read().split("\nif __name__")[0].rsplit('\nfor f in',1)[0].replace('\nbarrel()',''))
def skin():
    N=N_;rg=np.random.default_rng(19);H=np.zeros((N,N));gx=np.arange(-70,71)
    X0,Y0=np.meshgrid(gx,gx)
    for c in range(95):
        cx,cy=rg.uniform(0,N,2);th=rg.normal(0,.45)+np.pi/2*(rg.random()<.35);sp=rg.uniform(30,110);k=int(rg.integers(3,11));fan=rg.normal(0,.012)
        for i in range(k):
            o=(i-(k-1)/2)*rg.uniform(7,20);t=th+o*fan;l=rg.uniform(18,95);w=rg.uniform(1.4,4.6);bend=rg.normal(0,.0035)
            px=cx-np.sin(th)*o+np.cos(th)*rg.normal(0,sp*.35);py=cy+np.cos(th)*o+np.sin(th)*rg.normal(0,sp*.35);ix,iy=int(px),int(py)
            u=(X0-(px-ix))*np.cos(t)+(Y0-(py-iy))*np.sin(t);v=-(X0-(px-ix))*np.sin(t)+(Y0-(py-iy))*np.cos(t)+bend*u*u
            r=np.exp(-(u/l*1.6)**2)*(np.exp(-(v/w)**2)-.45*np.exp(-((v-w*1.7)/(w*1.3))**2))*rg.uniform(.12,1)**1.5
            H[np.ix_((iy+gx)%N,(ix+gx)%N)]+=r
    H=np.clip(H,-1.2,1.8);sw=np.clip(noise(9,401,(.6,6))-.6,0,2)*.5+np.clip(noise(1.5,402,(.6,22))-.9,0,1.5)*.4
    big=noise(120,403)*.6+noise(45,404)*.5;fib=noise(.8,405)*.05
    v=1+.07*H+.10*noise(75,406)+.07*noise(22,407)+.10*(sw-.25)+fib;gl=np.clip(noise(26,408)*.7+noise(6,409)*.5-1.0,0,1)[...,None]
    c=np.clip(v,.5,1.5)[...,None]*np.array([.62,.62,.62]);c=c*(1-gl*.5)+np.array([.74,.73,.64])*gl*.5
    n=nor(nd.gaussian_filter(H,.7,mode='wrap')*1.15+big*2.0+noise(1.2,410)*.10+gl[...,0]*.5,1.0);print('mean',c.reshape(-1,3).mean(0).round(3))
    save('skin',np.clip(c,0,1),np.clip(n,0,1),np.clip(.66+.05*noise(30,411)-.10*gl[...,0]-.05*np.clip(H,0,1),.4,1),84)
skin()
