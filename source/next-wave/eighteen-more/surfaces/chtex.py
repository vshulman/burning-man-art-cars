exec(open('texnw4.py').read().rsplit('\nfor f in',1)[0].replace('\nbarrel()',''))
def patina():  # heated copper sheet under lacquer: orange clouds, brown smoke drawn out along u, fine speckle, a few clean bright patches
    R=lambda s,sd,lo,hi:np.clip((noise(s,sd) if not isinstance(s,tuple) else noise(s[0],sd,s[1:][0]))-lo,0,hi-lo)/(hi-lo)
    a=np.clip(.5+.42*noise(70,901)+.16*noise(18,902),0,1)[...,None];c=np.array([.33,.130,.040])*(1-a)+np.array([.47,.235,.095])*a
    sm=np.clip(.30*noise(15,903,(.8,3.6))+.62*noise(54,904)+.16*noise(9,905)-.12,0,1.4)/1.4;sm=(sm**.85)[...,None];c=c*(1-.72*sm)+np.array([.060,.030,.020])*.72*sm
    g=noise(.9,906);sp=np.clip(noise(1.6,907)-1.5,0,1)[...,None];c=c*(1+.07*g)[...,None]*(1-.5*sp);b=np.clip(noise(26,908)-1.3,0,1)[...,None];c=c*(1-b)+np.array([.55,.34,.19])*b
    du=np.clip(.25+.4*noise(38,909)+.2*noise(8,910),0,1)[...,None]*.16;c=c*(1-du)+np.array([.50,.40,.31])*du
    h=noise(60,911)*1.6+g*.10-sp[...,0]*.5;print('patina',c.reshape(-1,3).mean(0).round(3));save('patina',np.clip(c,0,1),np.clip(nor(h,.55),0,1),np.clip(.40+.22*sm[...,0]+.25*du[...,0]+.04*g,.25,.9),88)
patina()
