# surfaces for the elephants: wrinkled hide, sinewy leg, embroidered saddle cloth
exec(open('texnw4.py').read().rsplit('\nfor f in',1)[0].replace('\nbarrel()',''))
def rid(s,seed,w=.35):  # thin lines where a soft noise passes zero
    return np.exp(-(noise(*s)/w)**2) if isinstance(s,tuple) else np.exp(-(noise(s,seed)/w)**2)
def hide():
    w1=np.exp(-(noise(7,601,(.5,3.2))/.28)**2);w2=np.exp(-(noise(4,602,(.45,2.6))/.30)**2);w3=np.exp(-(noise(9,603,(2.2,.6))/.16)**2);w4=np.exp(-(noise(13,604)/.13)**2)
    big=np.clip(.55+.5*noise(60,605),0,1.2);f=np.clip(w1*.9*big+w2*.5+w3*.45+w4*.35,0,1.6);f=nd.gaussian_filter(f,.8,mode='wrap')
    c=np.full((N_,N_,3),1.)*np.array([.285,.134,.050]);m=np.clip(.5+.45*noise(70,606)+.2*noise(16,607),0,1)[...,None];c=c*(1-.55*m)+np.array([.13,.046,.020])*.55*m
    c=c*(1-.68*np.clip(f,0,1)**1.1)[...,None];du=np.clip(f*.35*np.clip(-.1+.6*noise(40,608),0,1)+np.clip(noise(3,609)-1.9,0,1)*.3,0,.65)[...,None];c=c*(1-du)+np.array([.44,.36,.29])*du
    pol=np.clip(noise(24,610)-.5,0,1);c=c*(1+.25*pol[...,None]);h=-f*2.4+noise(24,611)*1.2+noise(1.6,612)*.10
    print('hide',c.reshape(-1,3).mean(0).round(3));save('hide',np.clip(c,0,1),np.clip(nor(h,1.0),0,1),np.clip(.36+.16*np.clip(f,0,1)-.10*pol+.3*du[...,0]+.04*noise(9,613),.22,.9),86)
def limb():  # along u: long sinews, stains, scraped pale edges
    a=noise(7,621,(.16,7) if 0 else (7,.35)) if 0 else noise(6,621,(.35,9));b=noise(2.2,622,(.35,14));g=noise(22,623,(.5,3));k=np.exp(-(noise(5,624,(.35,7))/.22)**2)
    c=np.array([.215,.098,.040])*(1+.10*a+.07*b+.22*g)[...,None];st=np.clip(noise(40,625,(.5,2.4))+.4*noise(12,626,(.5,3))-.35,0,1)[...,None]*.75;c=c*(1-st)+np.array([.055,.034,.026])*st
    c=c*(1-.45*k)[...,None];pa=np.clip(noise(3,627,(.5,6))+.5*noise(20,628)-1.7,0,1)[...,None]*.5;c=c*(1-pa)+np.array([.50,.39,.28])*pa;rs=np.clip(noise(26,629,(.6,1.8))-.7,0,1)[...,None]*.6;c=c*(1-rs)+np.array([.33,.135,.045])*rs
    h=-k*1.0+a*.28+b*.10+g*2.2+noise(1.4,630)*.08;print('limb',c.reshape(-1,3).mean(0).round(3));save('limb',np.clip(c,0,1),np.clip(nor(h,1.0),0,1),np.clip(.42+.12*k+.10*pa[...,0]-.08*rs[...,0]+.04*noise(9,631),.25,.9),86)
def suzani():  # one side of the saddle cloth: black felt, ochre and brick-red curls sewn on, a diamond in the middle, little mirrors and beads; the picture is mirrored for the other half
    import cv2
    Z=2;N2=N_*Z;im=np.zeros((N2,N2,3),np.float32)+np.array([.030,.026,.024]);ly=np.zeros((N2,N2),np.float32);rg=np.random.default_rng(8)
    OC=(.42,.235,.060);RD=(.43,.105,.055);OR=(.52,.20,.07);TN=(.50,.40,.24)
    def st(P,w,c,cl=False):
        q=(np.array(P)*N2).astype(np.int32).reshape(-1,1,2);m=np.zeros((N2,N2),np.uint8);cv2.polylines(m,[q],cl,255,max(1,int(w*N2)),cv2.LINE_AA);m=m.astype(np.float32)/255;j=m[...,None];im[:]=im*(1-j)+np.array(c)*j*(1+.0);ly[:]=np.maximum(ly,m)
    def curl(cx,cy,r,a0,turn,s,w,c,fx):  # a spiral with a leaf at its end, drawn in all four quarters
        t=np.linspace(0,1,60);R=r*(1-.82*t);A=a0+s*turn*t*2*np.pi;P=np.stack([cx+R*np.cos(A),cy+R*np.sin(A)],1)
        for sx in(0,1):
            for sy in fx:
                Q=P.copy();Q[:,0]=1-Q[:,0] if sx else Q[:,0];Q[:,1]=1-Q[:,1] if sy else Q[:,1]
                st(Q,w*1.35,(.10,.07,.03));st(Q,w,c);st(Q,w*.22,tuple(v*1.7 for v in c))
    # fields of curls
    for(cx,cy,r,a,t,s,w,c) in((.16,.14,.085,0,.95,1,.030,OC),(.16,.14,.085,3.1,.95,1,.026,OC),(.30,.10,.07,1.5,.9,-1,.028,OC),(.14,.30,.07,-1.2,.9,-1,.028,OC),(.24,.24,.06,2.2,.8,1,.026,RD),(.40,.07,.05,.3,.8,1,.022,OC),(.08,.42,.05,1.3,.8,1,.022,OC)):curl(cx,cy,r,a,t,s,w,c,(0,1))
    d=lambda k:[(.5,.5-k),(.5+k,.5),(.5,.5+k),(.5-k,.5)]
    m=np.zeros((N2,N2),np.uint8);cv2.fillPoly(m,[(np.array(d(.385))*N2).astype(np.int32)],255);m=(m/255.)[...,None];im[:]=im*(1-m)+np.array([.030,.024,.022])*m;ly[:]*=1-m[...,0]
    st(d(.385),.022,RD,True);st(d(.385),.006,TN,True)
    for(cx,cy,r,a,t,s,w,c) in((.5,.30,.085,.2,.9,1,.030,RD),(.40,.40,.07,1.6,.9,-1,.030,OR),(.29,.5,.085,1.4,.9,1,.028,RD),(.44,.25,.04,2.6,.7,1,.020,RD),(.36,.43,.05,-.4,.8,1,.022,RD),(.46,.44,.045,.8,.8,-1,.024,OC)):curl(cx,cy,r,a,t,s,w,c,(0,1))
    for _ in range(150):
        x,y=rg.uniform(.08,.5),rg.uniform(.08,.5);inn=abs(x-.5)+abs(y-.5)<.34
        if ly[int(y*N2),int(x*N2)]>.1 or abs(abs(x-.5)+abs(y-.5)-.385)<.05:continue
        curl(x,y,rg.uniform(.018,.034),rg.uniform(0,6),rg.uniform(.45,.8),rg.choice([-1,1]),rg.uniform(.013,.019),(RD,OR,OC)[rg.integers(0,3)] if inn else (OC,OC,TN)[rg.integers(0,3)],(0,1))
    for q,w,c in((.018,.030,OC),(.052,.010,RD),(.072,.014,OC)):st([(q,q),(1-q,q),(1-q,1-q),(q,1-q)],w,c,True)
    for i in range(230):  # beads and mirrors
        x,y=rg.uniform(.05,.95,2);cc=[(.85,.80,.66),(.80,.06,.09),(.75,.50,.13),(.62,.55,.42)][rg.integers(0,4)];r=rg.uniform(.0035,.0075)
        for X in(x,1-x):cv2.circle(im,(int(X*N2),int(y*N2)),int(r*N2),cc,-1,cv2.LINE_AA);cv2.circle(ly,(int(X*N2),int(y*N2)),int(r*N2),1.3,-1,cv2.LINE_AA)
    c=cv2.resize(im,(N_,N_),interpolation=cv2.INTER_AREA);l=cv2.resize(ly,(N_,N_),interpolation=cv2.INTER_AREA);yy,xx=np.mgrid[0:N_,0:N_];tw=np.sin((xx+yy)*.9)*.5+.5;c=c*(.80+.30*tw+.10*noise(1,641))[...,None]*(1+.16*noise(50,642))[...,None];fa=np.clip(.25+.4*noise(60,643),0,.5)[...,None];c=c*(1-fa)+(c*.55+np.array([.20,.16,.11])*.5)*fa
    h=nd.gaussian_filter(l,1.5)*3+tw*.35+noise(40,644)*3;print('suzani',c.reshape(-1,3).mean(0).round(3));save('suzani',np.clip(c,0,1),np.clip(nor(h,.8),0,1),np.clip(.88-.2*(l>1.05),.3,1),88)
hide();limb();suzani()
