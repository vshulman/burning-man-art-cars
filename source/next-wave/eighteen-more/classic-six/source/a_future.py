# Future's Past, Kate Raudenbush, 2010, after photographs: a pyramid of black steel lace with a tree of rusted steel on its roof. 3 m wide, 7.2 m high
from c6lib import *
import json
RG=json.load(open('out/fpcut.json'));random.seed(3)
for n,c_,ro,me in(('plt',(1,1,1),.5,.3),('gbul',(1,1,1),.4,0),('dsteel',None,.5,.5)):
    MEAN[n]=c_ or MEAN['frame'];mm(n,(1,1,1),ro,me)
MEAN['corten']=(.24,.12,.06);b=C6();Z=V((0,0,1));BK=(.050,.049,.053);SV=(.30,.295,.28);CU=(.29,.125,.056);HF=3.66;ZF=3.60;W0,W1=1.5,.86
def sheet(reg,f,poly,w,h,tint,uv=None,mx=0,n=1):  # flat piece of picture `reg`, w x h metres; poly in metres from its lower left corner; f(x,y): place
    x0,y0,rw,rh=RG[reg];b.tint=tint;vs=[f(x,y) for x,y in poly];U=[(x0+rw*((1-x/w) if mx else x/w),y0+rh*(1-y/h)) for x,y in poly];b.add('plt',vs,[tuple(range(len(poly)))],U,False)
def rot(k):a=k*pi/2;c,s=round(math.cos(a)),round(math.sin(a));return lambda p:V((p[0]*c-p[1]*s,p[0]*s+p[1]*c,p[2]))
hw=lambda v:W0+(W1-W0)*v/HF
for k in range(4):  # the four walls, each two sheets that mirror one another. Wall 0 has the door
    R=rot(k);F=lambda x,v,o=0:R((x,-(hw(v)+o),v*ZF/HF+.0));reg='faced' if k==0 else 'face'
    for s in(1,-1):
        co=[(0,0),(W0,0),(W1,HF),(0,HF)];g=lambda x,y:F(s*x,y);P=co if s>0 else co[::-1];sheet(reg,g,P,W0,HF,vary(BK,.06))
    # roots that hang over the top edge
    w,h=((1.62,1.95) if k else (1.30,1.08));m=k%2;sheet('root',lambda x,y:F(x-w/2,HF-h+y+.012,.022),[(0,0),(w,0),(w,h),(0,h)],w,h,vary((.24,.105,.058),.1),mx=m)
    b.tint=(.06,.058,.06);b.bar('dsteel',F(0,.0 if k else 2.42,-.035),F(0,HF,-.035),pick(.05,.05,.06),.05)
    if not FARL:
        b.bar('dsteel',F(-hw(2.54),2.54,-.03),F(hw(2.54),2.54,-.03),.05,.035)
        for s in(-1,1):b.bar('dsteel',F(s*(W0-.02),0,-.02),F(s*(W1-.02),HF,-.02),.055,.055)
        for x0_,x1_ in(((-W0,W0),) if k else ((-W0,-.64),(.64,W0))):b.bar('dsteel',F(x0_,.02,-.02),F(x1_,.02,-.02),.04,.04)
    if HQ:
        n=(F(0,0,1)-F(0,0,0)).normalized();b.tint=(.13,.125,.12)
        for v in [.12+.27*i for i in range(14)]:
            for s in(-1,1):b.bolt('dsteel',F(s*(hw(v)-.026),v,.001),n,.011,.007,6)
            if k or v>2.5:
                for s in(-1,1):b.bolt('dsteel',F(s*.022,v,.001),n,.009,.006,6)
# roof
b.tint=CU;b.bx('iron',(0,0,ZF+.006),(2*W1+.03,2*W1+.03,.02))
# tree: four flat sheets that meet in the middle, turned to the corners. Further down the same lines go on as roots that grip the edges
D_=[V((math.cos(pi/4+i*pi/2),math.sin(pi/4+i*pi/2),0)) for i in range(4)]
tw,th=1.42,3.58;OUT_=[(0,0),(.66,0),(.42,.30),(.40,.78),(1.42,.80),(1.42,1.72),(1.20,2.42),(.97,2.98),(.60,3.38),(.30,3.58),(0,3.58)]
for i,d in enumerate(D_):
    t_=vary(CU,.10);f=lambda x,y:d*x+Z*(ZF+.01+y);sheet('tree',f,OUT_ if i%2 else OUT_,tw,th,t_)
    c0=d*(W1*1.4142);c1=d*(W0*1.4142);e=(V((c1.x,c1.y,0))-V((c0.x,c0.y,ZF))).normalized();top=V((c0.x,c0.y,ZF+.03))+d*-.02
    sheet('fin',lambda x,y:top+e*(1.60-y)+d*x,[(0,0),(.5,0),(.5,1.6),(0,1.6)],.5,1.6,vary(CU,.1))
    b.tint=vary(CU,.06);n=Z.cross(d);P=[d*.34+Z*(ZF+.02),d*1.22+Z*(ZF+.02),d*1.36+Z*(ZF+.05),d*1.30+Z*(ZF+.10),d*.95+Z*(ZF+.085),d*.60+Z*(ZF+.10),d*.40+Z*(ZF+.24)]
    for o,q in((.006,1),(-.006,-1)):b.add('iron',[p+n*o for p in P],[tuple(range(7))[::-q] if 0 else (tuple(range(7)) if q<0 else tuple(range(7))[::-1])],None,False)
    # roof sheet between trunk and edge lifts a little: two triangles a side
for i in range(4):  # trunk: a hollow between the sheets, closed by four bent sheets
    PR=[(0,.56),(.06,.44),(.16,.345),(.32,.285),(.55,.265),(.78,.25),(.92,.22),(1.02,.16),(1.10,.07)];a0=pi/4+i*pi/2;m=pick(8,5,2);G=[];U=[];x0,y0,rw,rh=RG['trunk'];pr=PR if not FARL else PR[::4]
    for z,r in pr:
        q=[a0+pi/2*j/m for j in range(m+1)];rr_=[r*(1-.10*math.sin(pi*j/m)) for j in range(m+1)];G.append([V((math.cos(a)*s,math.sin(a)*s,ZF+.01+z)) for a,s in zip(q,rr_)]);U.append([(x0+rw*j/m,y0+rh*(1-z/1.10)) for j in range(m+1)])
    b.tint=vary(CU,.08);b.grid('plt',G,U,flip=True)
# door: silver box with a front, two sides and a lining
YF=-1.63;fx=lambda z:.63+.05*(1-z/2.5);yb=lambda z:-(W0-(W0-W1)*z/ZF)
b0=lambda x,y:V((x-.63,YF,2.0+y));sheet('lintel',b0,[(0,0),(1.26,0),(1.26,.5),(0,.5)],1.26,.5,SV)
for s in(-1,1):
    x0,y0,rw,rh=RG['jamb'];tile=.85;z=0;b.tint=SV
    while z<2.0-1e-6:
        z2=min(2.0,z+tile);h=z2-z;o0,o1=fx(z),fx(z2);vs=[V((s*(o0-.19),YF,z)),V((s*o0,YF,z)),V((s*o1,YF,z2)),V((s*(o1-.19),YF,z2))];uv=[(x0,y0+rh),(x0+rw,y0+rh),(x0+rw,y0+rh*(1-h/tile)),(x0,y0+rh*(1-h/tile))];b.add('plt',vs,[(0,1,2,3) if s>0 else (3,2,1,0)],uv,False);z=z2
    P=[(0,0),(-yb(0)+0+YF+.0 if 0 else yb(0)-YF,0),(yb(2.5)-YF,2.5),(0,2.5)];sheet('side',lambda x,y:V((s*fx(y),YF+x,y)),P if s>0 else P[::-1],.62,2.5,SV)
    b.tint=vary((.26,.255,.245),.05);q=[V((s*(fx(z)-.19),y,z)) for z,y in((0,YF),(0,yb(0)+.02),(2.0,yb(2.0)+.02),(2.0,YF))];b.add('dsteel',q,[(0,1,2,3)[::-s] if 0 else ((3,2,1,0) if s>0 else (0,1,2,3))],[(p.y,p.z) for p in q],False)
b.tint=(.26,.255,.245);q=[V((-.44,YF,2.0)),V((.44,YF,2.0)),V((.44,yb(2.0),2.0)),V((-.44,yb(2.0),2.0))];b.add('dsteel',q,[(3,2,1,0)],[(p.x,p.y) for p in q],False)
q=[V((-.63,YF,2.5)),V((.63,YF,2.5)),V((.63,yb(2.5),2.5)),V((-.63,yb(2.5),2.5))];b.tint=SV;b.add('dsteel',q,[(0,1,2,3)],[(p.x,p.y) for p in q],False)
# altar: four waisted walls, a dark mirror on top, an hourglass inside
hz=[(0,.37),(.62,.19),(1.20,.36)]
for k in range(4):
    R=rot(k)
    for (z0,r0),(z1,r1) in zip(hz,hz[1:]):
        x0,y0,rw,rh=RG['altar'];P=[(-r0,z0,r0),(r0,z0,r0),(r1,z1,r1),(-r1,z1,r1)];b.tint=(.085,.08,.075);b.add('plt',[R((x,-r,z)) for x,z,r in P],[(0,1,2,3)],[(x0+rw*(x+.4)/.8,y0+rh*(1-z/1.2)) for x,z,r in P],False)
if not FARL:
    b.tint=(.10,.11,.11);b.bx('mirr',(0,0,1.10),(.66,.66,.006))
    G=V((0,0,.64));b.tint=(.8,.85,.85);b.lathe('glas',G,Z,[(.005,-.115),(.045,-.11),(.055,-.07),(.035,-.025),(.006,0),(.035,.025),(.055,.07),(.045,.11),(.005,.115)],pick(18,8,4));b.tint=(.02,.02,.02);b.lathe('dsteel',G,Z,[(.0,-.108),(.040,-.105),(.046,-.08),(.0,-.055)],pick(14,6,4))
    # the seed of life that hangs from the ceiling
    for q in [(0,0)]+[(.19*math.cos(pi*i/3+.52),.19*math.sin(pi*i/3+.52)) for i in range(6)]:
        for j,(r,t) in enumerate(((.19,.009),(.245,.006),(.30,.006),(.35,.009)) if HQ else ((.19,.012),(.35,.012))):b.tint=(.34,.33,.31);b.ring('dsteel',(q[0]*1.6,q[1]*1.6,3.02-.05*j),Z,r*1.15,t,pick(36,14,6),pick(4,3,3))
    for i in range(3):a=i*2*pi/3;b.tint=(1.,.86,.72);b.ball('gbul',(.17*math.cos(a),.17*math.sin(a),3.16),.032,pick(8,5,3))
    for i in range(4):
        d=D_[i];b.tint=(.20,1.,.18);b.ball('gbul',d*.86+Z*3.36,.036,pick(8,5,3));b.tint=(.05,.05,.05);b.tube('dsteel',[d*.86+Z*3.38,d*.86+Z*3.56],.03,pick(8,4,3))
save('futures-past',(b,'body'))
