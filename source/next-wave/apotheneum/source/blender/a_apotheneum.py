# Apotheneum (2025): a cube of box truss, 40 feet wide, round a cylinder 30 feet across. The nets and their lights are drawn by the page (apotheneum.js).
# Sizes from three photos and a video whose cameras were solved together: 12.19 m wide, 11.07 m high, ring 10.42 m up.
# x right, y away from the visitor, z up
from nwlib import *
random.seed(40)
NEW=dict(alu=(.78,.78,.78),blk=(.5,.5,.5),ply=(.5,.37,.22),vin=(.5,.5,.5));MEAN.update(NEW)
for k_ in NEW:mm(k_,(1,1,1),.5)
b=K();Z=V((0,0,1));HW,TW,TOP,RT,RR=6.095,.46,11.07,10.42,4.34;C=HW-TW/2
ALU=(.66,.63,.575);ALD=(.50,.475,.43);BLK=(.017,.017,.019);PLY=(.50,.375,.235);YEL=(.62,.40,.045)
def rod(a,c,r,n,tint,m='alu'):
    b.tint=tint
    if FARL:B2.tube(b,m,[V(a),V(c)],r,3,cap=False)
    else:b.tube(m,[V(a),V(c)],r,n,cap=False)
R1,R2=pick(.0245,.0255,.034),pick(.0125,.0135,.022)
def truss(o,d,L,u,w,bays,ply=3.048,h=TW):   # o: centre of the start, d along, u and w across
    o,d,u,w=V(o),V(d),V(u),V(w);H=h/2-.025;cs=[(-1,-1),(1,-1),(1,1),(-1,1)];at=lambda t,c:o+d*t+u*c[0]*H+w*c[1]*H
    for c in cs:rod(at(0,c),at(L,c),R1,pick(10,4,3),vary(ALU,.04))
    s=L/bays
    for f in range(4):
        if FARL and f%2:continue
        a,c=cs[f],cs[(f+1)%4];st=2 if FARL else 1
        for i in range(0,bays,st):
            p,q=(a,c) if (i//st)%2 else (c,a);rod(at(i*s,p),at(min(L,(i+st)*s),q),R2,pick(7,3,3),vary(ALU,.06))
        if not FARL:
            for i in range(0,bays+1,pick(1,2,9)):
                if f%2==0 or i%4==0:rod(at(i*s,a),at(i*s,c),R2,pick(7,3,3),vary(ALU,.06))
    # bolted plates where two lengths meet
    if not FARL:
        t=ply
        while t<L-.5:
            for f in range(4):
                a,c=cs[f],cs[(f+1)%4];p,q=at(t,a),at(t,c);n=((p+q)/2-(o+d*t)).normalized();b.tint=ALD;b.bar('alu',p,q,.016 if 0 else .05,.07,up=n)
            if HQ:
                for c in cs:p=at(t,c);rod(p-d*.07,p+d*.07,.033,12,ALD)
            t+=ply
X,Y=V((1,0,0)),V((0,1,0))
for sx in(-1,1):
    for sy in(-1,1):
        truss((sx*C,sy*C,.03),Z,TOP-.03,X,Y,24);b.tint=ALD
        b.bx('alu',(sx*C,sy*C,.015),(.72,.72,.03))
for s in(-1,1):
    truss((-C+TW/2,s*C,TOP-TW/2),X,2*C-TW,Y,Z,24);truss((s*C,-C+TW/2,TOP-TW/2),Y,2*C-TW,X,Z,24)
# the ring: two hoops above, two below
n=pick(144,64,32);rh=.40
pt=lambda a,r,z:V((r*math.cos(a),r*math.sin(a),z))
for r in(RR-.19,RR+.19):
    for z in(RT-.025,RT-rh+.025):
        b.tint=ALU;P=[pt(2*pi*i/n,r,z) for i in range(n)]
        if FARL:B2.tube(b,'alu',P,.034,3,closed=True)
        else:b.tube('alu',P,R1,pick(10,4,3),closed=True)
m=pick(64,64,24)
for i in range(m):
    a,c=2*pi*i/m,2*pi*(i+1)/m;e=i%2
    for r in(RR-.19,RR+.19):
        if FARL and r<RR:continue
        rod(pt(a,r,RT-.03 if e else RT-rh+.03),pt(c,r,RT-rh+.03 if e else RT-.03),R2,pick(7,3,3),vary(ALU,.06))
    if not FARL:
        for z in(RT-.03,RT-rh+.03):rod(pt(a,RR-.19 if e else RR+.19,z),pt(c,RR+.19 if e else RR-.19,z),R2,pick(7,3,3),vary(ALU,.06))
        if i%4==0:
            for r in(RR-.19,RR+.19):rod(pt(a,r,RT-rh),pt(a,r,RT),R2*1.3,pick(7,3,3),ALD)
# four cables hold the ring in the corners
for sx in(-1,1):
    for sy in(-1,1):
        a=math.atan2(sy,sx)
        for z0,z1 in((RT-.03,TOP-.06),(RT-rh+.03,TOP-TW+.03)):
            if FARL and z0<RT-.1:continue
            b.tint=(.34,.34,.34);p,q=pt(a,RR+.19,z0),V((sx*(C-.22),sy*(C-.22),z1));B2.tube(b,'alu',[p,q],pick(.006,.008,.014),pick(6,3,3),cap=False)
            if HQ:d=(q-p).normalized();b.tube('alu',[p+d*.25,p+d*.55],.013,8);b.tube('alu',[q-d*.5,q-d*.3],.013,8)
# black boxes with the power for the lights, on little legs
def boxon(c,d,w):   # c: on top of the truss, d: along it
    c,d=V(c),V(d).normalized();w=V(w).normalized();R=Matrix((d,w,Z)).transposed();j=rr(-.05,.05);R=R@Matrix.Rotation(j,3,'Z');b.tint=vary(BLK,.2)
    L,W,H=.72,.50,.19;b.bx('blk',c+Z*(.05+H/2),(L,W,H),R)
    if not FARL:
        b.tint=ALD
        for e in(-1,1):b.bx('alu',c+R@V((e*.24,0,.025)),(.05,.52,.05),R)
    if HQ:
        b.tint=(.03,.03,.032);b.bx('blk',c+Z*(.05+H+.006),(L+.03,W+.03,.014),R)
        for e in(-1,1):
            b.tint=(.10,.10,.10);b.bx('alu',c+R@V((e*.2,-W/2-.004,.15)),(.05,.012,.06),R)
            P=[c+R@V((e*.22,W/2,.11))+V(w)*(.10*math.sin(pi*t/8))-Z*(.34*t/8) for t in range(9)];b.tint=BLK;b.tube('blk',P,.008,6,cap=False)
for i in range(5):
    t=(i-2)*2.12
    for s in(-1,1):boxon((t+rr(-.1,.1),s*C,TOP),X,Y*s);boxon((s*C,t+rr(-.1,.1),TOP),Y,X*s)
for i in range(16):
    a=2*pi*(i+.5)/16;boxon(pt(a,RR,RT),(-math.sin(a),math.cos(a),0),(math.cos(a),math.sin(a),0))
# black plastic wrapped round the feet of the towers, tied and full of creases
for sx in(-1,1):
    for sy in(-1,1):
        rg=random.Random(sx*3+sy);top=3.72+rg.uniform(-.12,.12);nz,na=pick(88,16,2),pick(56,16,4);P=[];U=[];ph=[rg.uniform(0,6) for _ in range(9)];hf=TW/2+.035
        for i in range(nz+1):
            z=.01+(top-.01)*i/nz;row=[];uv=[]
            for j in range(na+1):
                a=2*pi*(j%na)/na+pi/4;ca,sa=math.cos(a),math.sin(a);k=1/max(abs(ca),abs(sa));x,y=ca*k*hf,sa*k*hf;k2=(1-.10*max(0,min(abs(ca),abs(sa))*1.414-.9)*10*.25)
                q=0
                if not FARL:
                    w=z*46+.8*math.sin(a*2+ph[0])+2*math.sin(z*1.7+ph[1]);f=.5+.5*math.sin(z*1.3+ph[2]+math.sin(a+ph[3]))
                    q=(abs(math.sin(w*.5+.7*math.sin(a*3+z*2+ph[4])))**1.6-.5)*.015*(.35+f)+.007*math.sin(z*33+a*2+ph[5])*(1-f)+.006*math.sin(a*7+z*3+ph[6])
                    for zt in(.32,1.55,2.8,top-.18):q-=.030*math.exp(-((z-zt)/.05)**2)
                    if z>top-.16:q+=.018*math.sin(a*11+ph[7])+.02
                row.append(V((sx*C+x*k2+ca*q,sy*C+y*k2+sa*q,z+(.03*math.sin(a*4+ph[8]) if i==nz and not FARL else 0))));uv.append((j/na*2,z))
            P.append(row);U.append(uv)
        b.tint=(.020,.020,.022);b.grid('blk',P,U,flip=False)
        # a speaker on the tower, turned to the middle, and a big one on the ground behind it
        d=V((-sx,-sy,0)).normalized();t=d.cross(Z);R=Matrix((t,d,Z)).transposed();R2_=R@Matrix.Rotation(-.22,3,'X');c=V((sx*C,sy*C,3.05))+d*.66
        b.tint=(.022,.022,.024);b.bx('blk',c,(.36,.38,.64),R2_)
        if not FARL:
            b.tint=(.045,.045,.048);b.bx('blk',c+R2_@V((0,.192,0)),(.31,.012,.58),R2_)
            rod(c-d*.18,V((sx*C,sy*C,3.15))+d*.3,.024,pick(10,4,3),(.05,.05,.05),'blk')
        g=V((sx*C,sy*C,0))+d*1.05;b.tint=(.022,.022,.024);b.bx('blk',g+Z*.34,(.74,.72,.62),R)
        if not FARL:
            b.tint=(.045,.045,.048);b.bx('blk',g+Z*.34+d*.365,(.66,.014,.54),R);b.tint=PLY;b.bx('ply',g+Z*.015,(.95,.95,.03),R)
        # curved bench round it
        ctr=V((sx*C,sy*C,0))+d*1.25;r0,r1=.92,1.36;k=pick(28,12,5);A0=math.atan2(d.y,d.x);W=1.45
        A=[A0-W+2*W*i/k for i in range(k+1)];po=lambda a,r,z:ctr+V((r*math.cos(a),r*math.sin(a),z));b.tint=vary(PLY,.06)
        b.grid('ply',[[po(a,r0,.45) for a in A],[po(a,r1,.45) for a in A]],[[(a*1.1,0) for a in A],[(a*1.1,.44) for a in A]],smooth=False,flip=False)
        b.grid('ply',[[po(a,r1,.45) for a in A],[po(a,r1,.0) for a in A]],[[(a*1.3,0) for a in A],[(a*1.3,.45) for a in A]],smooth=False,flip=False)
        b.grid('ply',[[po(a,r0,0) for a in A],[po(a,r0,.45) for a in A]],[[(a*.9,0) for a in A],[(a*.9,.45) for a in A]],smooth=False,flip=False)
        for a,fl in((A[0],0),(A[-1],1)):q=[po(a,r0,0),po(a,r1,0),po(a,r1,.45),po(a,r0,.45)];b.add('ply',q if not fl else q[::-1],[(0,1,2,3)],[(0,0),(.44,0),(.44,.45),(0,.45)],False)
        # a small white sign hangs on the corner
        if not FARL:b.tint=(.72,.72,.70);b.bx('vin',(sx*(C-.55),sy*(HW+.02),1.35),(.34,.012,.22))
# door frames: in the middle of every side, and on the diagonals of the cylinder
def door(c,d,w=2.36,h=2.93):   # c: middle on the ground, d: way through
    c,d=V(c),V(d).normalized();t=d.cross(Z);R=Matrix((t,d,Z)).transposed()
    for e in(-1,1):b.tint=(.024,.024,.026);b.bx('blk',c+t*e*w/2+Z*h/2,(.09,.17,h),R)
    b.bx('blk',c+Z*(h-.045),(w+.09,.17,.09),R)
    if not FARL:
        for e in(-1,1):b.tint=(.05,.05,.05);b.bx('alu',c+t*e*w/2+Z*.01,(.20,.34,.02),R)
for d in(X,-X,Y,-Y):door(d*C,d)
for i in range(4):a=pi/4+i*pi/2;d=V((math.cos(a),math.sin(a),0));door(d*RR,d,2.30)
# the soft floor in the middle: a hexagon of 96 triangles, lit in its seams (the page draws the seams)
S=3.62;k6=[V((S*math.cos(i*pi/3),S*math.sin(i*pi/3),0)) for i in range(6)]
for i in range(6):
    p,q=k6[i],k6[(i+1)%6];b.tint=PLY;L=(q-p).length;b.add('ply',[p*.985,q*.985,q*.985+Z*.36,p*.985+Z*.36],[(0,1,2,3)],[(0,0),(L,0),(L,.36),(0,.36)],False);b.tint=(.50,.49,.50);b.add('vin',[p+Z*.34,q+Z*.34,q+Z*.455,p+Z*.455],[(0,1,2,3)],[(0,0),(L,0),(L,.12),(0,.12)],False)
    u,v=(p/4),(q/4)
    for a in range(4):
        for c in range(4-a):
            for up in((0,0,1,0,0,1),(1,0,1,1,0,1)) if c<3-a else((0,0,1,0,0,1),):
                T_=[u*(a+up[2*j])+v*(c+up[2*j+1]) for j in range(3)];g=(T_[0]+T_[1]+T_[2])/3;b.tint=vary((.52,.51,.525),.035)
                if FARL:
                    if a+c==0 and up[0]==0:b.add('vin',[Z*.46,p+Z*.46,q+Z*.46],[(0,1,2)],[(0,0),(1,0),(0,1)],False)
                    continue
                I=[g+(x-g)*.955 for x in T_];O=[g+(x-g)*.992 for x in T_];VS=[x+Z*.462 for x in I]+[x+Z*.440 for x in O]
                b.add('vin',VS,[(0,1,2),(3,4,1,0),(4,5,2,1),(5,3,0,2)],[(x.x,x.y) for x in I+O],False)
# ropes to the ground, with yellow sleeves so that nobody rides into them
def guy(a,g):
    a,g=V(a),V(g);d=(a-g).normalized();b.tint=(.62,.61,.58);B2.tube(b,'alu',[a,g],pick(.0075,.010,.018),pick(6,3,3),cap=False)
    b.tint=YEL;B2.tube(b,'blk' if 0 else 'alu',[g+d*.45,g+d*3.9],pick(.038,.040,.05),pick(12,5,3),cap=not FARL)
    if not FARL:b.tint=(.10,.09,.08);b.tube('alu',[g+Z*.13-d*.05,g-Z*.05],.016,pick(8,3,3));b.tube('alu',[g+d*.05,g+d*.42],.012,pick(8,3,3))
for sx in(-1,1):
    for sy in(-1,1):
        guy((sx*(HW-.03),sy*(C),TOP-.03),(sx*16.4,sy*6.5,0));guy((sx*C,sy*(HW-.03),TOP-.03),(sx*5.7,sy*16.5,0))
# wooden benches facing it: a tilted seat and back, a fan of rays cut in the back
def bench(c,an):
    R=Matrix.Rotation(an,3,'Z');o=V(c);w=lambda x,y,z:o+R@V((x,y,z));L=1.02
    for s in(-1,1):   # two side by side
        x0=s*(L/2+.02);a,e=x0-L/2,x0+L/2;th=.035
        seat=[(-.02,.34),(.86,.46)];back=[(-.02,.36),(-.46,.90)]
        for (y0,z0),(y1,z1),nn in((seat[0],seat[1],0),(back[0],back[1],1)):
            k=pick(4,2,1)
            for i in range(k):
                f0,f1=i/k+.012,(i+1)/k-.012
                if nn and HQ and 0<i<3:continue
                b.tint=vary(PLY,.10);q=[w(x,y0+(y1-y0)*f,z0+(z1-z0)*f) for x,f in((a,f0),(e,f0),(e,f1),(a,f1))];nrm=(q[1]-q[0]).cross(q[3]-q[0]).normalized()*th
                b.add('ply',[p for p in q]+[p-nrm for p in q],[(0,1,2,3),(7,6,5,4),(4,5,1,0),(5,6,2,1),(6,7,3,2),(7,4,0,3)],[(0,0),(L,0),(L,.2),(0,.2)]*2,False)
            if nn and HQ:   # the rays
                for j in range(11):
                    t=pi*(j+.5)/11;x1=x0+.07*math.cos(t);x2=max(a+.04,min(e-.04,x0+.60*math.cos(t)));p=lambda x,f:w(x,y0+(y1-y0)*f,z0+(z1-z0)*f);f2=min(.76,.24+abs((x2-x1))*math.tan(min(t,pi-t))/.70*1.0 if abs(math.cos(t))>.05 else .76)
                    b.tint=vary(PLY,.10);b.bar('ply',p(x1,.235),p(x2,f2),.045,.03,up=(R@V((0,-.8,-.6))))
        for x in(a+.03,e-.03):
            b.tint=vary(PLY,.10);b.bar('ply',w(x,-.46,.88),w(x,-.60,0),.09,.045);b.bar('ply',w(x,.80,.42),w(x,.86,0),.09,.045)
            if not FARL:b.bar('ply',w(x,-.60,.12),w(x,.80,.40),.09,.04);b.bar('ply',w(x,.1,.33),w(x,-.40,.80),.08,.04)
for x,y,an in((-3.3,-18.3,0.08),(2.9,-18.4,-.10),(-18.2,2.6,-1.45),(17.6,3.0,1.72),(-3.4,18.6,3.05)):bench((x,y,0),an)
save('apotheneum',(b,'body'))
