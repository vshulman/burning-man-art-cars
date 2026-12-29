exec(open('tex.py').read().split('# copper patina')[0])
# cracked hardpan, 4 m tile
d,i=worley(1900,21); e=d[...,1]-d[...,0]; w1=noise(1.5,2,80,seed=31)
warp=noise(1.2,4,120,seed=33); wd=1.1+.5*warp
crack=1-ss(0,1,(e-.2)/(2.2*np.clip(wd,.35,2.4)))
crack*=ss(-.9,.6,w1+.4)  # crusted areas lose their cracks
big,_=worley(150,5); e2=big[...,1]-big[...,0]; crack2=(1-ss(0,3.2,e2))*ss(-.2,1,noise(1.4,1,20,seed=8))
fine=noise(.5,80,512,seed=41); peb=noise(.8,30,300,seed=42)
tone=np.random.default_rng(2).random(1900)[i]
c=np.ones((N,N,3))*np.array([.70,.61,.50])
c*=(1+.045*w1+.035*(tone-.5)+.028*fine+.02*peb)[...,None]
cr=np.clip(crack*.8+crack2*.8,0,1); c=mix(c,np.array([.38,.31,.245]),cr*.62)
save('playa_c.jpg',c,86)
h=-cr*3.2+ss(0,14,e)*1.6*(1-.6*ss(-.5,1,-w1))+.22*fine+.35*peb+w1*.5
save('playa_n.jpg',nrm(h,.16),88)
# timber
gr=noise(1.0,2,400,ax=.05,ay=1.6,seed=51); kn=noise(1.4,1,30,ax=.2,seed=52)
c=np.ones((N,N,3))*np.array([.56,.42,.28]); c=mix(c,np.array([.27,.18,.11]),ss(-.2,2,gr+.5*kn)*.75); c=mix(c,np.array([.72,.60,.45]),ss(.2,1.8,-gr)*.5)
Y,X=np.mgrid[:N,:N]; pl=(Y%128)<3; c[pl]*=.35; save('wood_c.jpg',c,86); save('wood_n.jpg',nrm(gr*1.2-pl*6,.09),86)
# canvas
wv=np.sin(X*2*np.pi/4)*np.sin(Y*2*np.pi/4); c=np.ones((N,N,3))*(.8+.05*noise(1.6,1,40,seed=61)+.02*wv)[...,None]; save('canvas_c.jpg',c,82); save('canvas_n.jpg',nrm(noise(2.0,1,24,seed=62)*3+.2*wv,.08),84)
# smoke / fire sprite, 4 frames
S=[]
yy,xx=np.mgrid[:N,:N]/N*2-1
for k in range(4):
    r=np.hypot(xx,yy)+.16*noise(1.5,2,60,seed=70+k)*.55; S.append(ss(.92,.12,r)*(.55+.45*ss(-1,1.4,noise(1.3,3,80,seed=80+k))) if False else np.clip(1-ss(.10,.9,r),0,1)*(.45+.55*ss(-1.2,1.3,noise(1.3,3,80,seed=80+k)))*np.clip((1-np.hypot(xx,yy))*4,0,1))
A=np.block([[S[0],S[1]],[S[2],S[3]]])[::4,::4]; save('puff.png',np.dstack([A,A,A]))
