exec(open('texnw4.py').read().rsplit('\nfor f in',1)[0].replace('\nbarrel()',''))
def peel():  # old house paint on boards, along u: thin coats, dust in the brush lines, flakes gone down to grey wood, mostly along the grain
    g=noise(1.3,701,(.25,22));g2=noise(3,702,(.3,9));b=noise(46,703,(.7,1.7));f=noise(13,704,(.40,2.8))+.35*noise(3,705,(.4,3))+.7*b
    bare=np.clip((f-1.75)*2.6,0,1);rim=np.clip((f-1.5)*4,0,1)*(1-bare);w=np.array([.215,.165,.12])*(1+.28*g+.16*g2)[...,None]
    p=np.array([.80,.80,.80])*(1+.045*g+.05*g2+.09*b)[...,None];thin=np.clip(.35*noise(20,706,(.5,2.5))+.3*g-.05,0,.55)[...,None];p=p*(1-thin*.5)+np.array([.42,.37,.31])*thin*.5;p=p*(1+.10*rim)[...,None]
    dr=np.clip(noise(30,707,(2,.5))-.9,0,1)[...,None]*.35;p=p*(1-dr)+np.array([.50,.42,.33])*dr
    c=p*(1-bare[...,None])+w*bare[...,None];ck=np.exp(-(noise(3,708,(.22,8))/.05)**2)*np.clip(noise(30,709),0,1);c=c*(1-.55*ck)[...,None]
    h=(1-bare)*1.6+g*.28+g2*.3-ck*1.5;print('peel',c.reshape(-1,3).mean(0).round(3));save('peel',np.clip(c,0,1),np.clip(nor(h,1.0),0,1),np.clip(.62+.25*bare+.05*g,.3,.95),86)
peel()
