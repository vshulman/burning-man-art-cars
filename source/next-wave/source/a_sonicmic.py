# The microphone on the first gate of the Sonic Runway: "We mounted the microphone to the top of the first gate with some zip ties, and ran the XLR cable back to the base station."
# The origin is the spot 8 m in front of that gate
from nwlib import *
MEAN.update(plas=(1,1,1));mm('plas',(1,1,1),.5)
b=K();X,Y,Z=V((1,0,0)),V((0,1,0)),V((0,0,1));R1,r1,ZC=2.075,.024,2.075*math.cos(math.radians(45.5))+.026
c=V((.16,8-.03,ZC+R1+r1+.013));d=V((0,-1,.10)).normalized();b.tint=(.030,.030,.032)
if FARL:b.lathe('frame',c-d*.07,d,[(0,.012),(.12,.02),(.17,.02),(.17,0)],6)
else:
    b.lathe('frame',c-d*.075,d,[(0,0),(0,.0115),(.02,.0117),(.07,.0140),(.108,.0195),(.110,.0195)],20);b.tint=(.32,.32,.33);b.lathe('steel',c-d*.075,d,[(.110,.0205),(.113,.0245),(.128,.0258),(.131,.0250)],20)
    b.tint=(.40,.40,.41);b.lathe('steel',c-d*.075,d,[(.116,.0240)]+[(.133+.029*math.sin(k*pi/16),.0250*math.cos(k*pi/16)) for k in range(9)],20)
    b.tint=(.62,.62,.62);b.lathe('steel',c-d*.075,d,[(-.052,.0),(-.052,.0065),(-.030,.0095),(0,.0095)],12)
    for y in(-.012,.030):
        q=c+V((0,.03+y,0));b.tint=(.02,.02,.022);b.tube('frame',[V((q.x,q.y,ZC+R1+.006))+X*math.cos(t)*.030*0+Y*0+(Z*math.cos(t)*.043+X*math.sin(t)*.027)+Y*y*0 for t in[2*pi*k/20 for k in range(20)]],.0016,4,closed=True)
at=lambda a,R,dy=0:V((R*math.sin(a),8+dy,R*math.cos(a)+ZC));A=pi-math.radians(45.5);e=c-d*.127
P=[e,e+V((-.03,.07,-.01)),V((.02,8.035,ZC+R1+r1+.03)),at(-.10,R1+.012,.024)]+[at(-.10-(A-.16)*k/14,R1+.010,.0265+.003*math.sin(k*1.9)) for k in range(1,15)]+[V((-1.56,7.96,.05)),V((-1.70,7.80,.006)),V((-2.0,7.3,.004)),V((-2.35,6.9,-.02))]
b.tint=(.025,.025,.027);b.tube('frame',[V(p) for p in cat(P,pick(10,8,1))],pick(.0035,.0035,.012),pick(6,6,3),cap=False)
save('sonic-mic',(b,'body'))
