# Eiffela's three surfaces, drawn from scratch, no photo pixels: lattice steel with a strip of bolts and a bolted gusset (eifsteel, 1 m), rolled rust plate of the gallery and crown (eifplate, 2 m), anti-slip deck board (eifdeck, 1 m)
import numpy as np,scipy.ndimage as nd
from PIL import Image
exec(open('mtex.py').read().split('def base(')[0])
rg=np.random.default_rng(7);N=1024;Y,X=np.mgrid[0:N,0:N].astype(float)
L=lambda *c:np.array(c)
def mixc(a,b,t):return a*(1-t[...,None])+b*t[...,None]
def steel():
    s=noise(38,1)*.6+noise(13,2)*.5+noise(4,3)*.3;fine=noise(1.1,4);gr=noise(1.3,5,(1,14))   # grain along the bars
    c=np.broadcast_to(L(.215,.150,.098),(N,N,3)).copy()                     # brown weathering steel
    c=mixc(c,L(.30,.235,.165),np.clip(.35+.55*s,0,1))                      # sun-bleached, dusty
    c=mixc(c,L(.205,.095,.040),np.clip(noise(17,6)*.8+noise(5,7)*.6-.75,0,1)*.85)  # fresh orange rust
    c=mixc(c,L(.085,.060,.045),np.clip(noise(11,8)*.7+noise(3,9)*.6-1.05,0,1)*.9)  # dark mill scale
    c*=(1+.10*fine+.08*gr)[...,None]
    pit=np.clip(noise(1.7,10)-1.5,0,1.4);h=noise(6,11)*.5+noise(2,12)*.28-pit*1.1+gr*.16;ro=.66+.07*s+.05*fine
    scr=np.clip(noise(.9,13,(.5,26))-2.3,0,1);c=mixc(c,L(.34,.30,.25),np.clip(scr*.8,0,1))
    def bolt(cx,cy,r,wrap=True):
        nonlocal h
        dx=np.abs(X-cx);dx=np.minimum(dx,N-dx);dy=np.abs(Y-cy);d=np.hypot(dx,dy);a=np.arctan2(Y-cy,X-cx);hx=np.maximum.reduce([np.abs(dx*np.cos(t)+dy*np.sin(t)) for t in(0,np.pi/3,-np.pi/3)])
        w=np.clip((r*1.75-d)/2,0,1);b=np.clip((r-hx)/1.8,0,1);h+=w*1.6+b*5.0;ring=np.clip(1-np.abs(d-r*1.9)/(r*.55),0,1)
        c[:]=mixc(c,L(.36,.32,.27)*(.7+.5*rg.random()),b*.9);c[:]=mixc(c,L(.05,.03,.02),ring*.85)
        # streak of rust under it
        st=np.clip(1-dy/(r*1.3),0,1)*np.clip((X-cx)%N/(r*1),0,1)*np.exp(-((X-cx)%N)/(r*6));c[:]=mixc(c,L(.19,.085,.035),st*.5)
    for i in range(16):
        for y in(17,47):bolt((i+.5)*64,y,8.5)
    # gusset: an eight-sided plate with bolts, drawn in the cell x 0..256, y 72..328
    cx,cy=128,200;q=[(cx+f*52*np.cos(k*np.pi/4),cy+f*52*np.sin(k*np.pi/4)) for k in range(8) for f in(1,1.85)]+[(cx,cy)]
    for x,y in q:bolt(x,y,9)
    h=nd.gaussian_filter(h,.6,mode='wrap');save('eifsteel',np.clip(c,0,1),h,.38,np.clip(ro,.3,1))
def plate():
    s=noise(60,21)*.6+noise(20,22)*.5+noise(6,23)*.3;run=noise(3,24,(70,1))*.6+noise(9,25,(90,1))*.6     # stains run down (v)
    c=np.broadcast_to(L(.225,.118,.055),(N,N,3)).copy();c=mixc(c,L(.27,.165,.090),np.clip(.4+.6*s,0,1))
    c=mixc(c,L(.115,.060,.035),np.clip(.5*run+.5*noise(14,26)-.25,0,1)*.9);c=mixc(c,L(.33,.255,.17),np.clip(noise(34,27)*.7+noise(4,28)*.5-.8,0,1)*.7)
    c=mixc(c,L(.06,.045,.038),np.clip(noise(8,29)*.8+noise(2.5,30)*.5-1.35,0,1));c*=(1+.10*noise(1.1,31))[...,None]
    pit=np.clip(noise(1.5,32)-1.4,0,1.5);h=noise(40,33)*3+noise(5,34)*.5-pit*1.2+noise(1.6,35)*.3
    save('eifplate',np.clip(c,0,1),h,.28,np.clip(.72+.08*s-.10*np.clip(-run,0,1),.35,1))
def deck():
    # phenolic film board: pressed wire pattern of small lozenges, boards 1 m wide with a seam, scratches, dust in the pattern
    p=N/64;u=(X+Y)/p;v=(X-Y)/p;w=np.minimum(np.abs(u-np.round(u)),np.abs(v-np.round(v)));wire=np.clip(1-w/.17,0,1);s=noise(50,41)*.6+noise(14,42)*.5+noise(4,43)*.3
    c=np.broadcast_to(L(.085,.066,.055),(N,N,3)).copy();c=mixc(c,L(.25,.215,.175),np.clip(.42+.42*s-.35*wire,0,1));c=mixc(c,L(.045,.036,.032),np.clip(noise(20,44)-1.1,0,1)*.6)
    foot=np.zeros((N,N))
    for i in range(26):
        cx,cy=rg.uniform(0,N,2);t=rg.uniform(0,6.28);dx=(X-cx+N/2)%N-N/2;dy=(Y-cy+N/2)%N-N/2;a=dx*np.cos(t)+dy*np.sin(t);b=-dx*np.sin(t)+dy*np.cos(t);e=(a/120)**2+((b-8*np.sin(a/60))/40)**2;foot=np.maximum(foot,np.clip(1-e,0,.35)*3*rg.uniform(.3,1)*(.6+.4*np.sign(np.sin(a/5))))
    c=mixc(c,L(.30,.265,.22),np.clip(foot*.16,0,.25));scr=np.clip(noise(.9,45,(.5,30))-2.2,0,1)+np.clip(noise(.9,46,(30,.5))-2.3,0,1);c=mixc(c,L(.04,.033,.03),np.clip(scr,0,1)*.6)
    sm=np.clip(1-np.abs(Y-2)/3,0,1);c=mixc(c,L(.02,.017,.015),sm);c*=(1+.08*noise(1.1,47))[...,None];h=wire*1.5+noise(30,48)*1.0-sm*6
    for x in np.arange(64,N,128):
        for y in(26,N-26):d=np.hypot(X-x,Y-y);k=np.clip((6-d)/1.5,0,1);c=mixc(c,L(.20,.19,.18),k);h-=k*1.5
    save('eifdeck',np.clip(c,0,1),h,.5,np.clip(.72+.1*s-.12*wire,.35,1))
steel();plate();deck()
