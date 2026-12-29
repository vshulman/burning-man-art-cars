exec(open('tex.py').read().split('# copper patina')[0])
b=noise(1.5,1,60,seed=21); m=noise(1.1,4,200,seed=22); s=noise(1.5,1,160,ax=2.0,ay=.55,seed=23); g=noise(.4,60,512,seed=24); f=noise(1.0,10,420,seed=25)
c=np.ones((N,N,3))*lin('4c2a20')
c=mix(c,lin('60362a'),ss(-.2,1.5,b+.6*m)*.8); c=mix(c,lin('33211d'),ss(0,1.7,-b+.6*s)*.8); c=mix(c,lin('7a4a30'),ss(1.1,2.5,f*.8+m*.6)*.6); c=mix(c,lin('2b2322'),ss(1,2.2,s*.8-m*.6)*.6)
c*=(1+.05*g+.07*m)[...,None]; save('rust_c.jpg',c,86); save('rust_orm.jpg',orm(np.clip(.70+.06*m+.05*f-.08*b,.45,.95),np.clip(.30+.12*b,.05,.6)),86); save('rust_n.jpg',nrm(noise(1.9,1,30,seed=26)*4+.35*f+.3*g,.05),88)
chip=ss(.95,1.35,f*.75+m*.75); st=ss(.7,2.0,s)
c=np.ones((N,N,3))*lin('d8d5cd'); c=mix(c,lin('a89c8c'),st*.55); c=mix(c,lin('5a3424'),chip); c*=(1+.03*g+.05*m)[...,None]
save('paint_c.jpg',c,86); save('paint_orm.jpg',orm(np.clip(.48+.05*m+.3*chip,.3,.95),.05+.2*chip),86); save('paint_n.jpg',nrm(noise(1.9,1,30,seed=27)*4-1.2*chip+.1*g,.045),88)
d=noise(1.0,14,60,seed=28); c=np.ones((N,N,3))*lin('c9c6c0'); c=mix(c,lin('8e8a82'),ss(.2,2,m+.6*b)*.5); c=mix(c,lin('6b5a48'),ss(1.4,2.6,f+.5*b)*.5); c*=(1+.03*g)[...,None]
save('alu_c.jpg',c,86); save('alu_orm.jpg',orm(np.clip(.34+.07*m+.05*f,.18,.7),np.full((N,N),.95)),86); save('alu_n.jpg',nrm(d*1.1+noise(1.9,1,30,seed=29)*3+.08*g,.06),88)
c=np.ones((N,N,3))*lin('d2cec6'); c=mix(c,lin('b3a898'),ss(-.2,1.8,b+.5*m)*.6); c=mix(c,lin('ece4d6'),ss(.8,2.4,s*.8+f*.3)*.5); c=mix(c,lin('8f8478'),ss(1.9,2.8,f+.3*s)*.35); c*=(1+.035*g)[...,None]
save('matte_c.jpg',c,84); save('matte_orm.jpg',orm(np.clip(.66+.06*m+.04*f,.4,.95),np.full((N,N),.02)),84); save('matte_n.jpg',nrm(.25*g+.12*f+noise(1.9,1,30,seed=33)*1.2,.03),86)
