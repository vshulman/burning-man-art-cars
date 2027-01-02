# Zarvan: turquoise metallic car paint on steel (zvblue), flat sign paint (zvink), gold metallic paint (zvgold), hammered coloured plexiglass (zvglass). Drawn from scratch
exec(open('textit.py').read().split("if __name__=='__main__'")[0])
def dust(sd):return np.clip(.10+.26*noise(110,sd)+.20*noise(26,sd+1)+.14*noise(6,sd+2)+.10*noise(3,sd+3,(5,.5)),0,1)
def streak(sd):
    a=noise(3.2,sd,(16,.5));b=noise(70,sd+1,(1.6,.8));return np.clip(a*.55+b*.5-.25,0,1)
def blue():
    fl=noise(.7,11);f2=noise(1.1,12);big=noise(160,13);md=noise(40,14);peel=noise(4.2,15)+.5*noise(9,16)
    c=np.broadcast_to(L(.014,.205,.285),(N,N,3)).copy();c=mixc(c,L(.055,.34,.42),np.clip(.10+.16*fl+.10*f2,0,.6));c=mixc(c,L(.005,.125,.19),np.clip(.05+.16*big+.10*md-.12*f2,0,.5))   # flakes that catch the light, passes of the spray gun
    sp=np.clip(fl-2.1,0,1);c=mixc(c,L(.45,.80,.85),np.clip(sp*1.6,0,1)*.75)
    du=dust(17);st=streak(21);c=mixc(c,L(.52,.47,.39),np.clip(du*.09+st*.07,0,.3))
    save('zvblue',np.clip(c,0,1),peel*.10+fl*.05,.25,np.clip(.25+.03*md+.34*du+.22*st,.18,.8))
def ink():
    br=noise(1.5,31,(.5,9))+.5*noise(5,32,(.6,5));big=noise(90,33);fl=noise(.7,34)
    c=np.broadcast_to(L(.93,.92,.91),(N,N,3)).copy();c*=(1+.035*br+.035*big+.02*fl)[...,None];du=dust(37);st=streak(41);c=mixc(c,L(.74,.68,.58),np.clip(du*.13+st*.07,0,.5))
    save('zvink',np.clip(c,0,1),br*.22+noise(4,35)*.1,.30,np.clip(.40+.04*br+.26*du+.15*st,.28,.85))
def gold():
    fl=noise(.7,51);f2=noise(1.2,52);big=noise(150,53);md=noise(36,54);peel=noise(4.5,55)
    c=np.broadcast_to(L(.60,.345,.018),(N,N,3)).copy();c=mixc(c,L(.80,.52,.08),np.clip(.10+.15*fl+.1*f2,0,.6));c=mixc(c,L(.40,.21,.008),np.clip(.04+.15*big+.10*md-.1*f2,0,.5));sp=np.clip(fl-2.1,0,1);c=mixc(c,L(1,.85,.45),np.clip(sp*1.5,0,1)*.7)
    du=dust(57);st=streak(61);c=mixc(c,L(.56,.48,.36),np.clip(du*.22+st*.16,0,.5))
    save('zvgold',np.clip(c,0,1),peel*.10+fl*.05,.25,np.clip(.28+.03*md+.32*du+.24*st,.2,.8))
def glass():
    a=noise(9,71,(1,1.5));b=noise(18,72,(1,1.5));w=np.abs(a+.6*b);rp=np.clip(1-w*1.5,0,1)**1.6                                   # the worm-like ripples of cathedral glass
    c=np.broadcast_to(L(.80,.80,.80),(N,N,3)).copy();c=mixc(c,L(1,1,1),np.clip(rp*.75,0,1)*.7);c=mixc(c,L(.56,.56,.57),np.clip(-.2-.5*a,0,1)*.55);du=dust(77);c=mixc(c,L(.78,.74,.66),du*.22)
    save('zvglass',np.clip(c,0,1),rp*1.5+a*.5,.55,np.clip(.13+.10*noise(20,73)+.38*du,.08,.7))
if __name__=='__main__':blue();ink();gold();glass()
