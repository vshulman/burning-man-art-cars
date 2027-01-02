# third pass: truer surfaces, drawn after close-up photos. usage: python3 tx3.py [name ...]
import sys as _s;ARGS=_s.argv[1:];_s.argv=['x']
exec(open('texnw4.py').read().rsplit('\nfor f in',1)[0].replace('\nbarrel()',''))
C=lambda x,a=0,b=1:np.clip(x,a,b)
T3=lambda *v:np.array(v)
def mix(c,d,k):k=k[...,None];return c*(1-k)+d*k
def patina():  # torched copper: fine brushing along the sheet, brown-violet smoke pulled out along it, bright rubbed streaks, drips
    br=noise(.9,901,(.5,16));br2=noise(3.2,902,(.6,5));cl=noise(48,903,(.7,1.7));mid=noise(15,904,(.65,1.9));sp=noise(2.2,905);mo=noise(7,912)
    c=np.ones((N_,N_,3))*T3(.430,.158,.058);c=mix(c,T3(.57,.235,.088),C(.35+.5*noise(30,906,(.5,2.6))))
    s=1/(1+np.exp(-1.9*(.50*cl+.42*mid+.14*br2+.16*sp+.16*mo-.42)))
    c=mix(c,T3(.120,.050,.036),s*.84)
    vi=C(noise(38,907,(.6,1.8))-.7)*.55;c=mix(c,T3(.25,.125,.115),vi)
    rb=C(br2*.6+mid*.5-.95)*C(.6-s)*1.6;c=mix(c,T3(.76,.38,.19),C(rb)*.6)
    dr=C(noise(2.6,908,(9,.55))-1.55)*C(.5+.6*noise(40,909));c=mix(c,T3(.09,.045,.035),C(dr)*.35)
    c=c*(1+.045*br+.05*br2+.06*sp+.05*mo)[...,None];k=np.exp(-(noise(2.5,910,(.35,15))/.035)**2)*C(noise(26,911)-.2);c=c*(1-.35*k)[...,None]
    h=br*.08+mo*.5+noise(34,913)*2.2+sp*.10-k*.6;save('patina',C(c),C(nor(h,.5)),C(.34+.30*s+.05*br+.10*C(dr)-.06*C(rb),.22,.9),88)
def silv():  # satin aluminium: fine turned grain, faint clouds, thin scuffs, a little dust that settled
    br=noise(.8,801,(.45,24));br2=noise(1.6,802,(.5,9));cl=noise(64,803);c2=noise(17,804)
    k=np.exp(-(noise(3,805,(.3,13))/.022)**2)*C(noise(36,806)-.55);k2=np.exp(-(noise(4,807,(5,.5))/.018)**2)*C(noise(30,808)-1.)
    c=np.ones((N_,N_,3))*T3(.600,.605,.620);c=c*(1+.020*br+.016*br2+.095*cl+.055*c2)[...,None];c=c*(1-.30*C(k+k2))[...,None]
    du=C(.30*noise(44,809)+.22*noise(9,810,(3,.7))-.12,0,.5);c=mix(c,T3(.50,.44,.36),du*.5)
    h=br*.05+br2*.03+cl*1.1+c2*.25-k*.8-k2*.8;save('silv',C(c),C(nor(h,.28)),C(.42+.03*br+.06*c2+.08*cl+.28*du+.1*C(k),.2,.9),88)
def _rid(s,sd,w,an=(1,1)):return np.exp(-(noise(s,sd,an)/w)**2)
def hide():  # elephant: long soft folds round the body, finer wrinkles between them, leathery worn tops, dark valleys
    a=_rid(9,601,.24,(.5,3.6));b=_rid(4,602,.24,(.5,3.2));d=_rid(11,603,.13,(2.2,.6));e=_rid(15,604,.10);gate=C(.5+.5*noise(40,605))
    f=C(a*.95*C(.35+.9*gate)+b*.42*C(1.15-.7*gate)+d*.42*gate+e*.28,0,1.5);f=nd.gaussian_filter(f,1.,mode='wrap');wd=nd.gaussian_filter(f,7,mode='wrap');wd=(wd-wd.mean())/wd.std()
    c=np.ones((N_,N_,3))*T3(.275,.130,.056);c=mix(c,T3(.380,.195,.095),C(-.40*wd+.45*noise(26,606)));c=mix(c,T3(.120,.060,.038),C(.5*noise(64,607)+.2*noise(18,608)-.05)*.65)
    c=c*(1-.42*C(f)**1.3)[...,None];du=C(C(.45*noise(34,609))*C(.1+.7*f)+.4*C(noise(2.4,610)-2.2),0,.5);c=mix(c,T3(.42,.33,.25),du*.5)
    g=noise(1.5,611);c=c*(1+.035*g)[...,None];h=nd.gaussian_filter(-f*3.0,.8,mode='wrap')-wd*.8+noise(24,612)*1.4+g*.05;save('hide',C(c),C(nor(h,.68)),C(.44+.20*C(f)+.07*wd+.3*du+.07*noise(20,613),.28,.95),86)
def limb():  # leg, along u: ropy sinews, soot bands, bare pinkish patches, splits
    a=noise(6,621,(.35,9));b=noise(2.2,622,(.35,14));g=noise(22,623,(.5,3));k=_rid(5,624,.20,(.35,7));k2=_rid(2.6,631,.16,(.4,9))*C(.4+.6*noise(30,632));x=_rid(6,633,.10,(2.4,.5))*C(noise(20,634)-.2)
    c=np.ones((N_,N_,3))*T3(.235,.112,.056);c=c*(1+.15*a+.11*b+.22*g)[...,None];c=mix(c,T3(.40,.225,.140),C(.55*noise(28,628,(.6,2))+.2*a-.25)*.85)
    st=C(.85*noise(58,625,(.9,1.5))+.12*noise(14,626,(.5,3))-.45);c=mix(c,T3(.040,.027,.022),st*.82);c=c*(1-.58*C(k+.6*k2+.5*x))[...,None]
    du=C(.5*noise(3,627,(.5,6))+.4*noise(24,629)-.8,0,.7);c=mix(c,T3(.48,.39,.30),du*.6)
    h=-k*1.7-k2*.9-x*.9+a*.5+b*.18+g*2.3+noise(1.4,630)*.12;save('limb',C(c),C(nor(h,1.15)),C(.55+.12*k+.15*du+.06*st+.04*noise(9,635),.35,.95),86)
def roller():  # hot-rolled steel, runs downwards along v: blue-black scale, brown rust bleeding from the edges and in runs, grinder marks, pale mud drips
    cl=noise(60,1);m=noise(18,2);fi=noise(1.2,3);run=noise(3.2,4,(13,.5));run2=noise(9,5,(5,.6))
    c=np.ones((N_,N_,3))*T3(.46,.455,.45)*(1+.13*cl+.09*m+.06*fi)[...,None];c=mix(c,T3(.30,.33,.40),C(.6*noise(34,6)+.3*m-.15)*.75)
    ru=C(.55*run2+.35*run+.45*noise(46,7)-.45)+C(noise(6,8)+.5*noise(1.6,9)-1.9)*.8;ru=C(ru);ru=.55*nd.gaussian_filter(ru,(7,3.5),mode='wrap')*1.3+.45*ru;c=mix(c,T3(.47,.285,.17),C(ru)*.62);c=mix(c,T3(.25,.140,.085),C(ru-.5)*1.0)
    sc=_rid(2.4,10,.05,(.4,11))*C(noise(34,11)-.3)+_rid(2.4,12,.05,(6,.6))*C(noise(34,13)-.6);c=mix(c,T3(.80,.78,.74),C(sc)*.45)
    dr=C(noise(1.7,14,(17,.6))-1.45)*C(.35+.7*noise(40,15));c=mix(c,T3(.86,.79,.68),C(dr)*.75);du=C(.35*noise(52,16)+.25*noise(8,17)-.1,0,.5);c=mix(c,T3(.72,.64,.53),du*.45)
    h=fi*.10+m*.5+noise(70,18)*2.2-sc*.7+C(dr)*.5+ru*.35;save('roller',C(c),C(nor(h,.42)),C(.50+.20*ru-.16*C(sc)+.18*du+.18*C(dr)+.04*fi+.05*m,.25,.95),86)
def peel():  # old house paint on boards, along u: chalky coats, edges curled, grey wood showing in long flakes, rust tears under nails
    g=noise(1.3,701,(.25,22));g2=noise(3,702,(.3,9));b=noise(46,703,(.7,1.7));f=noise(11,704,(.38,3.4))+.45*noise(3,705,(.35,4))+.75*b
    bare=C((f-1.42)*2.6);rim=C((f-1.15)*4)*(1-bare);w=T3(.245,.195,.150)*(1+.32*g+.20*g2)[...,None]
    p=np.ones((N_,N_,3))*T3(.80,.80,.80)*(1+.07*g+.08*g2+.17*b)[...,None];thin=C(.45*noise(20,706,(.5,2.5))+.38*g+.05,0,.7);p=mix(p,T3(.40,.345,.29),thin*.62);p=p*(1+.16*rim)[...,None]
    dr=C(noise(4,707,(8,.5))-1.)*C(.4+.5*noise(30,710));p=mix(p,T3(.46,.34,.24),C(dr)*.5);c=mix(p,w,bare);ck=_rid(3,708,.06,(.22,8))*C(noise(30,709)+.3);c=c*(1-.6*C(ck))[...,None]
    h=(1-bare)*2.2+rim*.6+g*.34+g2*.35-ck*1.7;save('peel',C(c),C(nor(h,1.1)),C(.64+.24*bare+.06*g,.3,.95),86)
for n_ in ARGS or ['patina','silv','hide','limb','roller','peel']:globals()[n_]()
