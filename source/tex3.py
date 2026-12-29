exec(open('tex.py').read().split('# copper patina')[0])
b=noise(1.5,1,60,seed=1); m=noise(1.1,4,200,seed=2); s=noise(1.55,1,160,ax=2.2,ay=.55,seed=3) # ax acts on rows: long in v
s2=noise(1.35,1,220,ax=3.2,ay=.45,seed=13); g=noise(.4,60,512,seed=4); f=noise(1.2,8,400,seed=15)
c=np.ones((N,N,3))*lin('63392a')
c=mix(c,lin('7d4a2e'),ss(-.3,1.6,b+.5*m)*.8)
c=mix(c,lin('4a2818'),ss(-.1,1.7,-b+.5*s)*.85)
c=mix(c,lin('35201a'),ss(.5,2.2,s2*.8+m*.5)*.75)
oc=ss(1.0,2.6,s*.9+b*.5+.25*f); c=mix(c,lin('96713a'),oc*.62)
ol=ss(.9,2.2,s2*.7-b*.6+.3*f); c=mix(c,lin('6c6430'),ol*.5)
c=mix(c,lin('c8a878'),ss(2.0,3.2,f+.5*b)*.4)
c*=(1+.03*g+.05*m)[...,None]
save('copper_c.jpg',c,88)
r=.30+.045*m+.04*s+.08*oc+.06*ol+.05*ss(1.5,3,f); save('copper_orm.jpg',orm(np.clip(r,.2,.8),np.full((N,N),.92)-.25*oc),88)
save('copper_n.jpg',nrm(noise(1.9,1,40,seed=6)*5+.18*g+.5*m,.045),90)
# worn dark steel for straps, tube and rivets
c=np.ones((N,N,3))*lin('4b4a49'); c=mix(c,lin('77746e'),ss(.2,2,m+.5*s)*.3); c=mix(c,lin('2c2b2c'),ss(0,1.8,-m+.4*b)*.4); c=mix(c,lin('6a4a34'),ss(1.4,2.6,f+.4*b)*.5); save('steel_c.jpg',c*(1+.05*g)[...,None],86)
save('steel_orm.jpg',orm(np.clip(.44+.08*m+.03*g,.25,.8),np.full((N,N),.9)),86); save('steel_n.jpg',nrm(.5*m+.25*g+.3*f,.03),86)
# fine perforated sheet, 48 x 56 holes a tile
Y,X=np.mgrid[:N,:N]/N; n=48; ry=56
row=np.floor(Y*ry); u=(X*n+.5*(row%2))%1-.5; w=(Y*ry)%1-.5; dist=np.hypot(u,w*n/ry)
al=ss(.24,.36,dist); c=np.array(Image.open('tex/copper_c.jpg'))/255.; gray=c.mean(-1,keepdims=True); c=(c*.55+gray*np.array([1.0,.93,.84])*.45)*.95
im=Image.fromarray((np.clip(np.dstack([c,al]),0,1)*255).astype(np.uint8)); im.save('tex/perf_c.png')
