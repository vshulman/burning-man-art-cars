# Sonic Runway (Rob Jensen, Warren Trezevant and team, 2016): eight of its 32 light gates, 9.83 m apart (1,000 feet for all). The page puts four of these in a row.
# Sizes from two photos on the playa: rings about 13.5 feet across, cut off 45 degrees from the bottom. Every gate: a steel hoop, a milky tube of LEDs on its inside, two T feet, an upturned crate over the electronics, two solar lamps on stakes.
# x right, y along the runway, z up
from nwlib import *
random.seed(32)
NEW=dict(milk=(1,1,1),lens=(1,1,1),plas=(1,1,1));MEAN.update(NEW)
for k_ in NEW:mm(k_,(1,1,1),.5)
b=K();Z=V((0,0,1));Y=V((0,1,0));X=V((1,0,0))
R1,R2,r1,r2=2.075,2.0315,.0240,.0205;GAP=math.radians(45.5);ZC=R1*math.cos(GAP)+.026;STEP=9.83
GAL=(.50,.485,.455);BLK=(.022,.022,.024);MILK=(.74,.70,.655);CR=(.50,.50,.485);DUST=(.42,.355,.27);STK=(.42,.42,.43)
def gate(i):
    rg=random.Random(100+i);y=(i-3.5)*STEP;th=rg.gauss(0,.006);ln=rg.gauss(0,.008);dz=rg.uniform(-.008,.006)
    def at(a,R,dy=0):  # a: angle from the top, + to the right
        x,z=R*math.sin(a),R*math.cos(a)+ZC+dz;return V((x*math.cos(th)-dy*math.sin(th),y+x*math.sin(th)+dy+z*ln,z))
    A=pi-GAP;tan=lambda a:(at(a+.001,R1)-at(a-.001,R1)).normalized();out=lambda a:(at(a,R1+1)-at(a,R1)).normalized()
    n=pick(144,64,32);tn=rg.uniform(.92,1.06);b.tint=tuple(v*tn for v in GAL)
    P=[at(-A+2*A*k/n,R1) for k in range(n+1)]
    if FARL:B2.tube(b,'steel',P,.030,3,cap=False)
    else:b.tube('steel',P,r1,pick(14,6,3),cap=False)
    # the milky tube, made of eight lengths; it stops a hand above the feet
    A2=A-math.radians(4.6);b.tint=MILK;n=pick(144,64,32)
    if FARL:B2.tube(b,'milk',[at(-A2+2*A2*k/n,R2) for k in range(n+1)],.026,3,cap=False)
    else:b.tube('milk',[at(-A2+2*A2*k/n,R2) for k in range(n+1)],r2,pick(14,6,3),cap=HQ)
    if HQ:
        for s in(-1,1):b.tint=(.30,.29,.27);b.tube('plas',[at(s*A2+s*.0,R2),at(s*(A2+.009),R2)],r2*1.04,14)
        for k in range(1,8):
            a=-A2+2*A2*k/8
            if k!=4:b.tint=tuple(v*.86 for v in MILK);b.tube('milk',[at(a-.0045,R2),at(a+.0045,R2)],r2*1.035,14)
        # dark channel between the two
        for sd in(-1,1):b.tint=(.05,.05,.05);b.tube('frame',[at(-A2+2*A2*k/96,(R1+R2)/2,sd*.0085) for k in range(97)],.0045,4)
    # clamps that hold it: a strap round both and a bolt through
    for a in([-A+.17,-2.02,-1.42,-.78,-.02,.78,1.42,2.02,A-.17] if not FARL else []):
        if NEAR and abs(a)<1.6 and abs(a)>.1:continue
        t=tan(a);o=out(a);p=at(a,R1);b.tint=STK
        b.tube('steel',[p-t*.012,p+t*.012],r1*1.13,pick(14,6,3))
        if HQ:
            b.tube('steel',[p-Y*.036,p+Y*.036],.0042,6)
            for s in(-1,1):b.lathe('steel',p+Y*s*.026,Y*s,[(0,.0095),(.006,.0095),(.0061,.005),(.011,.005),(.0111,0)],6)
            b.tint=BLK;b.tube('frame',[p-o*.0215+o*math.cos(q)*.0485+Y*math.sin(q)*.0265 for q in[2*pi*j/18 for j in range(18)]],.0020,4,closed=True)
    # where the two halves meet at the top: a sleeve, cable plugs and their loops
    if not FARL:
        p=at(0,R1);b.tint=tuple(v*.9 for v in GAL);b.tube('steel',[at(-.022,R1),at(.022,R1)],r1*1.16,pick(16,6,3));b.tint=BLK;b.tube('frame',[at(-.0035,R1),at(.0035,R1)],r1*1.20,pick(16,6,3))
        for a in(-.155,-.045,.050,.150):
            q=at(a,R1+r1+.013);t=tan(a);b.tint=BLK;L=.034;b.lathe('frame',q-t*L,t,[(0,0),(0,.007),(.016,.008),(.017,.012),(.044,.012),(.045,.009),(.068,.008),(.068,0)] if HQ else [(0,.010),(.068,.010)],pick(12,4,3))
        if HQ:
            for a,c,h in((-.140,-.060,.034),(-.030,.036,.060),(.065,.135,.030)):
                b.tint=(.42,.41,.39) if a==-.030 else BLK;b.tube('frame',[at(a+(c-a)*k/36,R1+r1+.013+h*math.sin(pi*k/36)**2*(1+.18*math.sin(k*.17+i+a*9)),.013*math.sin(pi*k/36)*math.sin(k*.1+i)) for k in range(37)],.0030,7)
            for a in(-.165,.160):b.tint=BLK;s=1 if a>0 else -1;b.tube('frame',[at(a+s*.05*k/6,R1+r1+.012-.006*k/6-.006*(k/6)**2,.004*k/6) for k in range(7)],.003,5)
    # a black cable runs down the outside of the hoop on the side of the crate
    if not FARL:
        S=[at(.18+(A-.10-.18)*k/pick(70,20,2),R1+.017,.021+(.002*math.sin(k*.5+i) if HQ else 0)) for k in range(pick(70,20,2)+1)];b.tint=BLK;b.tube('frame',S,pick(.0042,.0065,.01),pick(6,3,3),cap=False)
        if HQ:
            for a in(.45,.95,1.25,1.7,2.15):q=at(a,R1);o=out(a);b.tint=BLK;b.tube('frame',[q+(o*math.cos(v)+Y*math.sin(v))*.0275 for v in[2*pi*j/14 for j in range(14)]],.0016,4,closed=True)
    # feet: a pipe across, half dug in, and dust kicked up against it
    for s in(-1,1):
        f=at(s*A,R1);f.z=.014;j=rg.uniform(-.03,.03);d=V((rg.uniform(-.10,.10),1,0)).normalized();b.tint=tuple(v*tn*.93 for v in GAL);h=.21
        b.tube('steel',[f-d*(h-j)+Z*rg.uniform(-.012,.004),f+d*(h+j)],pick(r1*1.03,r1*1.05,.032),pick(14,6,3),cap=not FARL)
        if HQ:
            t=tan(s*A)*s;b.tint=(.30,.27,.235);b.tube('steel',[f+(X*math.cos(q)*.027+d*math.sin(q)*.030)+Z*(.020+.008*math.cos(q*s)*s) for q in[2*pi*k/16 for k in range(16)]],.0055,5,closed=True)
            for e in(-1,1):  # a stake with a bent head over the pipe
                g=f+d*e*.13+d*j;b.tint=(.17,.105,.07);b.tube('iron',[g+X*.034-Z*.10,g+X*.034+Z*.012,g+X*.022+Z*.033,g+Z*.036,g-X*.022+Z*.031,g-X*.031+Z*.012],.0062,6)
    # the crate: a laundry basket turned over, holes all round, rounded rim
    f=at(A,R1);x0=f.x+.075;W,D,H=.40,.30,.155;cx=x0+W/2+.015;yaw=rg.uniform(-.10,.10);cs,sn=math.cos(yaw),math.sin(yaw);o0=V((cx,y+rg.uniform(-.03,.03),0));w=lambda u,v,z:o0+V((u*cs-v*sn,u*sn+v*cs,z));tc=rg.uniform(.9,1.05);b.tint=tuple(v*tc for v in CR)
    T=.86   # narrower towards the top
    def loop(k,z,r,n):  # rounded rectangle
        q=[]
        for c,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
            for m in range(n+1):e=c*pi/2+m/n*pi/2 if n else c*pi/2+pi/4;q.append(w(sx*(W/2*k-r)+math.cos(e)*r*(1 if n else 1.2),sy*(D/2*k-r)+math.sin(e)*r*(1 if n else 1.2),z))
        return q+[q[0]]
    n=pick(6,2,0);LV=[(1.055,.0,.05),(1.055,.012,.05),(1.0,.020,.045),(T+.012,H-.012,.04),(T,H-.003,.036),(T-.03,H,.03)] if HQ else [(1.03,0,.05),(T,H,.04)]
    RW=[loop(k,z,r,n) for k,z,r in LV];b.grid('plas',RW,[[(j*.05,z) for j in range(len(RW[0]))] for _,z,_ in LV],flip=False)
    top=RW[-1][:-1];b.add('plas',top,[tuple(range(len(top)))],[(p.x,p.y) for p in top],False)
    if not FARL:
        nr=pick(6,3,1);b.tint=(.035,.035,.036)
        for sx,sy,L_,nc in((0,-1,W,14),(0,1,W,14),(1,0,D,10),(-1,0,D,10)):
            nc=pick(nc,nc//2+1,1)
            for r in range(nr):
                for c in range(nc):
                    zz=.034+(H-.064)*r/(nr-1);k=1-(1-T)*(zz-.02)/(H-.03)+.004;u=(c/(nc-1)-.5)*(L_*k-.10);hw=pick(.0066,.0085,0);hh=pick(.0062,.013,0)
                    if sx:q=[(sx*(W/2*(k-(1-T)*dz_/(H-.03))+.0012),u+du,zz+dz_) for du,dz_ in((-hw,-hh),(hw,-hh),(hw,hh),(-hw,hh))]
                    else:q=[(u+du,sy*(D/2*(k-(1-T)*dz_/(H-.03))+.0012),zz+dz_) for du,dz_ in((-hw,-hh),(hw,-hh),(hw,hh),(-hw,hh))]
                    if sx<0 or sy>0:q=q[::-1]
                    b.add('frame',[w(*v) for v in q],[(0,1,2,3)],[(0,0),(.01,0),(.01,.01),(0,.01)],False)
        # cable from the hoop under the rim, and the power line that runs on under the dust
        b.tint=BLK;q=at(A-.10,R1+.017,.021);b.tube('frame',[V(p) for p in cat([q,q+X*.035-Z*.10,w(-W/2*1.04,.03,.05),w(-W/2+.03,.03,.02)],pick(6,3,1))],pick(.0045,.007,.01),pick(6,3,3),cap=False)
        if HQ:
            for e in(-1,1):b.tube('frame',[w(.09*e,e*D/2*.98,.012),w(.09*e+.01,e*(D/2+.10),.008),w(.10*e,e*(D/2+.24),.003),w(.10*e+.015,e*(D/2+.36),-.012)],.006,6)
    # solar lamps on stakes, one on either side
    for s in(-1,1):
        q=V((s*(1.48+rg.uniform(.88,1.02))+(.10 if s>0 else 0),y+rg.uniform(-.10,.18),0));t=V((rg.gauss(0,.05),rg.gauss(0,.05),1)).normalized();h=.285;b.tint=STK
        if FARL:b.tint=(1,.55,.13);b.bx('lens',q+Z*(h+.035),(.05,.05,.07));continue
        b.tube('steel',[q-t*.03,q+t*h],.0065,pick(8,4,3));c=q+t*h;b.tint=(.40,.40,.41)
        b.lathe('steel',c,t,[(-.004,0),(-.004,.020),(.004,.026),(.008,.026)],pick(16,6,4));b.tint=(1.0,.58,.15);b.lathe('lens',c,t,[(.006,.021),(.066,.030)],pick(16,6,4))
        b.tint=(.36,.36,.375);b.lathe('steel',c,t,[(.060,.030),(.062,.041),(.070,.041),(.082,.030),(.086,0)] if HQ else [(.064,.040),(.086,.02),(.086,0)],pick(16,6,4))
        if HQ:
            b.tint=(.02,.025,.05);b.bx('frame',c+t*.0865,(.036,.036,.003))
            for k in range(8):e=2*pi*k/8;u=X*math.cos(e)+Y*math.sin(e);b.tint=(.35,.35,.36);b.tube('steel',[c+t*.006+u*.023,c+t*.064+u*.032],.0014,4,cap=False)
for i in range(8):gate(i)
print('feet',R1*math.sin(GAP),'top',ZC+R1)
save('sonic-runway',(b,'body'))
