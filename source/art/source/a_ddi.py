from artlib import *
from skimage import measure
# Dance Dance Immolation. The players stand at -y with their backs to the visitor and face the screen at +y; between them the shields with the flamethrowers
b=A();random.seed(7);YEL=(.72,.40,.02);BLK=(.025,.024,.022);DK=(.05,.045,.04)
def quad(m,p,t,uv=None):b.tint=t;b.add(m,[V(q) for q in p],[(0,1,2,3)],uv or [(0,0),(.3,0),(.3,.3),(0,.3)],False)
def haz(a,c,w,up,n=None,off=.004):  # yellow and black slanted tape from a to c, w wide, up = across, on the side it faces
    a,c,up=V(a),V(c),V(up).normalized();d=c-a;L=d.length;d/=L;nr=d.cross(up)*off;k=max(2,round(L/(w*2.2)))*2;k=k if not FAR else max(2,k//2);s=min(w*.7,L/k*.8)
    for i in range(k):
        t0,t1=L*i/k,L*(i+1)/k;lo=lambda t:min(L,max(0,t+s/2));hi=lambda t:min(L,max(0,t-s/2))
        A0,A1=(0 if i==0 else lo(t0)),(L if i==k-1 else lo(t1));B0,B1=(0 if i==0 else hi(t0)),(L if i==k-1 else hi(t1))
        quad('pnt',[a+d*A0+nr-up*w/2,a+d*A1+nr-up*w/2,a+d*B1+nr+up*w/2,a+d*B0+nr+up*w/2],YEL if i%2 else BLK)
def suit(o,rz,pose):
    h=.030 if not FAR else .055;O=(-.85,-.75,-.03);X,Y,Z=np.mgrid[O[0]:.85:h,O[1]:.85:h,O[2]:2.15:h].astype(np.float32)
    def cap(a,c,r0,r1,sq=1):
        a,c=np.array(a,float),np.array(c,float);d=c-a;t=np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1]+(Z-a[2])*d[2])/(d@d),0,1);return np.sqrt((X-a[0]-d[0]*t)**2+((Y-a[1]-d[1]*t)*sq)**2+(Z-a[2]-d[2]*t)**2)-(r0+(r1-r0)*t)
    def el(c,r):k=np.sqrt(((X-c[0])/r[0])**2+((Y-c[1])/r[1])**2+((Z-c[2])/r[2])**2);k2=np.sqrt(((X-c[0])/r[0]**2)**2+((Y-c[1])/r[1]**2)**2+((Z-c[2])/r[2]**2)**2)+1e-6;return k*(k-1)/k2
    def U(a,c,k):q=np.clip(.5+.5*(c-a)/k,0,1);return c*(1-q)+a*q-k*q*(1-q)
    Q=dict(hip=(0,0,.98),chest=(0,.02,1.42),head=(0,.04,1.80),kn=((-.17,.10,.53),(.17,.06,.53)),ft=((-.19,-.02,.08),(.20,.02,.08)),el=((-.40,.0,1.16),(.40,.0,1.16)),ha=((-.26,.36,1.16),(.26,.36,1.12)))
    Q.update(pose);hp,ch,hd=[np.array(Q[k]) for k in('hip','chest','head')]
    F=cap(hp-(0,0,.12),ch+(0,0,-.05),.235,.245,1.18);F=U(F,cap(ch+(-.17,0,.09),ch+(.17,0,.09),.145,.145),.10)
    for i,s in((0,-1),(1,1)):
        F=U(F,cap(hp+(s*.11,0,-.10),Q['kn'][i],.165,.125),.05);F=U(F,cap(Q['kn'][i],np.array(Q['ft'][i])+(0,0,.10),.135,.125),.05);F=U(F,cap(np.array(Q['ft'][i])+(0,-.05,-.01),np.array(Q['ft'][i])+(s*.03,.17,-.02),.085,.075),.03)
        F=U(F,cap(ch+(s*.23,0,.08),Q['el'][i],.125,.105),.05);F=U(F,cap(Q['el'][i],Q['ha'][i],.11,.095),.04);F=U(F,el(Q['ha'][i],(.085,.10,.085)),.02)
    hood=cap(hd+(0,.0,-.04),hd+(0,0,.06),.185,.170);F=U(F,hood,.04);F=U(F,el(hd+(0,-.01,-.24),(.33,.25,.13)),.04);F=U(F,cap(hp+(0,0,-.16),hp+(0,0,.02),.262,.235,1.15),.03)  # hood with its cape on the shoulders
    F=U(F,cap(ch+(-.02,-.24,-.12),ch+(-.02,-.24,.10),.11,.11),.05)  # air box on the back
    F+=.009*np.sin(X*17+Z*26+2*np.sin(Y*9))*np.sin(Z*15-Y*22+1.3)+.008*np.sin(Z*47+X*13)*np.sin(Y*31+X*21)+(0 if FAR else .017*np.abs(np.sin(Z*17+np.sin(X*8+Z*5)*2.4+Y*7)))
    v,f,n,_=measure.marching_cubes(F,0,spacing=(h,)*3);v+=np.array(O);me=bpy.data.meshes.new('t');me.from_pydata([tuple(p) for p in v],[],[tuple(int(i) for i in t[::-1]) for t in f]);ob=bpy.data.objects.new('t',me);sc.collection.objects.link(ob);md=ob.modifiers.new('d','DECIMATE');md.ratio=min(1,(5600 if not FAR else 420)/len(f));m2=bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(ob)
    vs=[p.co.copy() for p in m2.vertices];fs=[tuple(p.vertices) for p in m2.polygons]
    if sum(vs[a].dot((vs[c]-vs[a]).cross(vs[d]-vs[a])) for a,c,d in fs)<0:fs=[t[::-1] for t in fs]
    b.X=T(o,rz);b.tint=(.80,.74,.64);b.add('sut',vs,fs,[(p.x*1.5+p.y,p.z*1.5) for p in vs],True)
    # visor: a dark curved window in the hood, with a frame
    R=.203;zz=[hd[2]-.075,hd[2]+.075];aa=np.linspace(-.95,.95,3 if FAR else 9);P=[(hd[0]+math.sin(a)*R,hd[1]+math.cos(a)*R,z) for z in zz for a in aa];k=len(aa);b.tint=(.05,.035,.02);b.add('gls',P,[(i+1,i,i+k,i+k+1) for i in range(k-1)],[(0,0)]*len(P),True)
    if not FAR:
        for z in zz:b.tube('sut',[(hd[0]+math.sin(a)*(R+.004),hd[1]+math.cos(a)*(R+.004),z) for a in aa],.011,5)
        for z in(1.05,1.10):b.tint=(.42,.40,.36)
        for s in(-1,1):b.bx('sut',ch+np.array((s*.12,.215,-.10)),(.15,.03,.15),None,(.70,.67,.62))
    b.X=None;M=T(o,rz);return M@V(ch+np.array((-.02,-.35,.0)))
def oct_(cx,cy,r,q):return [(cx+sx,cy+sy) for sx,sy in((-r+q,-r),(r-q,-r),(r,-r+q),(r,r-q),(r-q,r),(-r+q,r),(-r,r-q),(-r,-r+q))]
H=.46
for s in(-1,1):
    cx,cy=s*2.05,-3.8;o8=oct_(cx,cy,1.02,.42)
    b.tint=DK;b.add('stl',[V((x,y,H)) for x,y in o8],[tuple(range(8))],[(x*1.2,y*1.2) for x,y in o8],False)
    for i in range(8):
        (x0,y0),(x1,y1)=o8[i],o8[(i+1)%8];quad('pnt',[(x0,y0,0),(x1,y1,0),(x1,y1,H),(x0,y0,H)],(.045,.036,.030));haz((x0,y0,H-.045),(x1,y1,H-.045),.075,(0,0,1))
        if not FAR:
            for t in(.04,.96):x,y=x0+(x1-x0)*t,y0+(y1-y0)*t;b.rod('stl',(x,y,.02),(x,y,H-.09),.018,4,(.12,.11,.10))
    if not FAR:  # four arrow plates to dance on, tread bars between them
        for q in range(4):
            a=q*pi/2;c=V((cx+math.cos(a)*.42,cy+math.sin(a)*.42,H+.012));b.bx('stl',c,(.38,.38,.02),None,(.30,.29,.28));d=V((math.cos(a),math.sin(a),0));e=V((-d.y,d.x,0));k=c+V((0,0,.013));b.tint=YEL;b.add('pnt',[k+d*.13,k+e*.13,k+e*.05,k-d*.12+e*.05,k-d*.12-e*.05,k-e*.05,k-e*.13],[(0,1,6),(2,3,4,5)],[(0,0)]*7,False)
        for i in range(15):y=cy-.94+i*.134;w=1.02-max(0,abs(y-cy)-.60);b.bx('stl',(cx,y,H+.004),(w*2-.04,.02,.008),None,(.20,.19,.18))
    # two steps at the outer side
    b.bx('pnt',(cx+s*1.28,cy-.1,.12),(.52,1.0,.24),None,(.045,.036,.030));b.bx('stl',(cx+s*1.28,cy-.1,.245),(.54,1.02,.012),None,(.12,.11,.10));x=cx+s*1.545;haz((x,cy-.6*s-.1+(0.1*s),.20),(x,cy+.4*s-.1+(.1*s),.20),.07,(0,0,1));haz((cx+s*1.28-.26,cy-.605,.20),(cx+s*1.28+.26,cy-.605,.20),.07,(0,0,1))
    # yellow rail behind the player, post with the steel box in front
    b.tint=YEL;yb=cy-.80
    for x in(-.42,.42):b.tube('pnt',[(cx+x,yb,H),(cx+x,yb,H+1.02)],.030,8)
    for z in(.55,1.02):
        w=[(cx-.42,yb+.42,H+z),(cx-.42,yb,H+z),(cx+.42,yb,H+z),(cx+.42,yb+.42,H+z)]
        for p,q in zip(w[:-1],w[1:]):b.tube('pnt',[p,q],.030,8)
    for x in(-.42,.42):b.tube('pnt',[(cx+x,yb+.42,H+.55),(cx+x,yb+.42,H+1.02)],.028,8)
    b.tint=YEL;b.tube('pnt',[(cx,cy+.86,H),(cx,cy+.86,H+1.10)],.042 if not FAR else .06,10)
    c=V((cx,cy+.84,H+1.24));q=[V((x,y,z)) for z in(-.14,.14) for x,y in((-.24,-.17),(.24,-.17),(.30,.20),(-.30,.20))];q[4].z=q[5].z=.06;b.tint=(.40,.38,.35);b.add('stl',[c+p for p in q],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],[(p.x*2,p.y*2+p.z*2) for p in q],False)
    # player and air hose
    ps=dict(ft=((-.30,-.05,.08),(.24,.10,.15)),kn=((-.24,.10,.52),(.24,.22,.58)),ha=((-.36,.42,1.30),(.42,.30,1.38)),el=((-.44,.05,1.14),(.46,.02,1.14)),head=(.03,.05,1.79)) if s<0 else dict(ft=((-.16,.0,.08),(.34,-.02,.08)),kn=((-.17,.12,.53),(.29,.08,.52)),ha=((-.12,.40,1.52),(.50,.12,.90)),el=((-.40,.12,1.30),(.46,-.04,1.12)),hip=(.05,0,.97),head=(-.03,.06,1.79))
    bk=suit((cx,cy-.05,H),(.12 if s<0 else -.10),ps);b.tint=(.50,.085,.035)
    hs=[bk,bk+V((0,-.35,-.05)),V((cx+s*.30,cy-1.35,1.00)),V((cx+s*.62,cy-1.75,.28)),V((cx+s*.9,cy-2.2,.05)),V((cx+s*1.6,cy-2.5,.045)),V((cx+s*2.5,cy-2.25,.045))]
    def spl(P,n=5):
        o=[]
        for i in range(len(P)-1):
            p0,p1,p2,p3=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
            for j in range(n):t=j/n;o.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
        return o+[P[-1]]
    b.tube('pnt',spl(hs),.042,8)
    # shield: a steep black pyramid with taped edges, the flamethrowers on a bent pipe on top
    sx,sy=s*2.05,.35;B_=[V((sx+x,sy+y,.02)) for x,y in((-.92,-.42),(.92,-.42),(.92,.62),(-.92,.62))];T_=[V((sx+x,sy+y,1.62)) for x,y in((-.26,-.10),(.26,-.10),(.26,.30),(-.26,.30))]
    for i in range(4):
        a0,a1,t0,t1=B_[i],B_[(i+1)%4],T_[i],T_[(i+1)%4];quad('stl',[a0,a1,t1,t0],(.075,.060,.045),[(0,0),(1.6,0),(1,1.6),(.5,1.6)]);u=(t0-a0).normalized();w=(a1-a0).normalized();n_=w.cross(u)
        ac=lambda d:n_.cross(d)
        haz(a0+ac(t0-a0).normalized()*-.05,t0+ac(t0-a0).normalized()*-.05,.085,ac(t0-a0),off=.006);haz(t1+ac(t1-a1).normalized()*.05,a1+ac(t1-a1).normalized()*.05,.085,ac(a1-t1),off=.006);haz(a0+u*.06,a1+u*.06,.10,u,off=.008);haz(t0-u*.05,t1-u*.05,.07,u,off=.008)
    b.tint=BLK;b.add('blk',T_,[(0,1,2,3)],[(0,0)]*4,False);b.tint=(.10,.085,.07);r=.024
    zt=2.34;b.tube('blk',[(sx+.14,sy+.1,1.6),(sx+.14,sy+.1,zt-.12),(sx+.12,sy+.04,zt-.02),(sx+.04,sy-.1,zt+.02),(sx,sy-.5,zt)],r if not FAR else .035,6);b.tube('blk',[(sx-.12,sy+.12,1.6),(sx-.12,sy+.12,2.16),(sx-.1,sy-.05,2.22),(sx,sy-.5,2.2)],r,6)
    for x,z in((-.30,2.18),(0,2.36),(.30,2.18)):
        b.tint=(.10,.085,.07);b.tube('blk',[(sx,sy-.35,2.26),(sx+x*.9,sy-.52,z),(sx+x,sy-.62,z)],r,5);b.tint=(.42,.30,.16);b.lathe('stl',(sx+x,sy-.60,z),(0,-1,0),[(0,0),(0,.045),(.10,.050),(.12,.036),(.34,.036),(.35,.052),(.46,.055),(.46,.036),(.40,.02)],10)
        if not FAR:b.tint=(.35,.03,.02);b.tube('rub',[(sx+x,sy-.7,z-.04),(sx+x*.8,sy-.5,z-.22),(sx+x*.3+.05,sy-.1,2.0),(sx+.05,sy+.1,1.62)],.014,4)
    # pilot lights: a bent pipe on thin legs, little spouts pointing up
    y0,y1=-1.05,-2.0;R=[(sx-.95,y1,1.02),(sx-.95,y0,1.02),(sx+.95,y0,1.02),(sx+.95,y1,1.02)];b.tint=(.09,.075,.06)
    for p,q in zip(R[:-1],R[1:]):b.tube('blk',[p,q],.017 if not FAR else .031,5)
    for p in R+[(sx,y0,1.02)]:b.tube('blk',[(p[0],p[1],0),p],.016 if not FAR else .031,5)
    if not FAR:
        for i in range(7):x=sx-.84+i*.28;b.tube('blk',[(x,y0,1.02),(x+.02,y0-.04,1.12),(x-.01,y0-.05,1.22)],.010,4)
        for x,y in((sx-.95,-1.5),(sx+.95,-1.5)):b.tube('blk',[(x,y,1.02),(x,y,1.2)],.010,4)
        b.tint=(.02,.02,.02)
        for j in range(4):
            p=V((sx+rr(-.6,.6),sy-.3,.03));P=[p]
            for _ in range(5):p=p+V((rr(-.5,.5),rr(-.5,.1),0));P.append(p)
            b.tube('rub',spl(P,3),.014,4)
        # two small spots at the feet
        for x,y,t in((sx-s*1.25,-1.2,(1,.42,.10)),(sx+s*1.3,-.9,(1,.10,.03))):b.rod('blk',(x,y,0),(x,y,.30),.012,4,(.05,.05,.05));b.tint=(.05,.05,.05);d=V((0,-1,.25)).normalized();b.lathe('blk',V((x,y,.36))-d*.10,d,[(0,0),(0,.06),(.14,.10)],10);b.tint=t;b.lathe('sgl',V((x,y,.36))+d*.03,d,[(0,.092),(.01,0)],10)
# the screen: white cloth in a frame on taped legs. What it shows is drawn in the page (uv 0 to 1)
sw,sh_,sy,sz=2.45,1.75,7.0,1.15;quad('scr',[(-sw,sy,sz),(sw,sy,sz),(sw,sy,sz+sh_*2),(-sw,sy,sz+sh_*2)],(.80,.79,.76),[(0,0),(1,0),(1,1),(0,1)]);quad('plain',[(sw,sy+.02,sz),(-sw,sy+.02,sz),(-sw,sy+.02,sz+sh_*2),(sw,sy+.02,sz+sh_*2)],(.55,.54,.52))
for a,c in(((-sw,sz),(sw,sz)),((-sw,sz+2*sh_),(sw,sz+2*sh_)),((-sw,sz),(-sw,sz+2*sh_)),((sw,sz),(sw,sz+2*sh_))):b.bar('alu',(a[0],sy,a[1]),(c[0],sy,c[1]),.06,.06,(.30,.30,.30))
haz((-sw,sy-.035,sz-.09),(sw,sy-.035,sz-.09),.11,(0,0,1))
for x in(-sw,-.8,.8,sw):b.bar('pnt',(x,sy+.05,0),(x,sy+.05,sz),.07,.07,YEL);b.bar('pnt',(x,sy+1.1,0),(x,sy+.05,sz+.7),.05,.05,(.05,.05,.05))
for x in(-1,1):
    b.tint=(.10,.09,.08);b.tube('blk',[(x*sw,sy+.03,sz+2*sh_),(x*sw,sy+.03,sz+2*sh_+.30)],.03,6);b.lathe('stl',(x*sw,sy+.03,sz+2*sh_+.28),(0,0,1),[(0,.03),(.0,.09),(.12,.11),(.12,.09)],10);b.tint=(.55,.5,.4);b.tube('plain',[(x*sw,sy,sz+2*sh_),(x*5.0,sy+1.6,0)],.012,3);b.tube('plain',[(x*sw,sy,sz+2*sh_),(x*4.3,sy-1.6,0)],.012,3)
# projector on its black stand between the platforms
for x in(-.32,.32):
    for y in(-1.75,-1.25):b.bar('pnt',(x,y,0),(x,y,.75),.06,.06,(.04,.035,.03))
b.bx('pnt',(0,-1.5,.78),(.80,.66,.05),None,(.05,.045,.04));b.bx('pnt',(0,-1.5,.25),(.72,.58,.04),None,(.05,.045,.04));b.bx('pnt',(0,-1.5,.93),(.44,.40,.22),None,(.16,.16,.16));b.tint=(.02,.02,.03);b.lathe('gls',(0,-1.30,.94),(0,1,0),[(0,.07),(.06,.07),(.05,.055),(.05,0)],12);haz((-.4,-1.835,.78),(.4,-1.835,.78),.05,(0,0,1))
# two lattice towers behind the players, with lamps
for s in(-1,1):
    c=V((s*4.6,-5.0,0));q=[c+V((math.cos(a)*.19,math.sin(a)*.19,0)) for a in(.5,.5+2*pi/3,.5+4*pi/3)];HT=3.7
    for p in q:b.tint=(.50,.50,.50);b.tube('alu',[p,p+V((0,0,HT))],.024 if not FAR else .035,6)
    if not FAR:
        for i in range(12):
            for j in range(3):z=HT*i/12;b.rod('alu',q[j]+V((0,0,z)),q[(j+1)%3]+V((0,0,z+HT/12)),.011,4,(.45,.45,.45))
    for a in(.5,.5+2*pi/3,.5+4*pi/3):b.bar('alu',c+V((0,0,.04)),c+V((math.cos(a)*.8,math.sin(a)*.8,.03)),.05,.05,(.35,.35,.35))
    b.bx('blk',c+V((0,.12,HT+.10)),(.62,.30,.40),None,(.03,.03,.03));f=V((-s*.45,1,-.42)).normalized()
    for x in(-.17,.17):p=c+V((x,.30,HT+.08));b.tint=(.05,.05,.05);b.lathe('blk',p-f*.06,f,[(0,.10),(.16,.13)],10);b.tint=(1,.45,.12);b.lathe('sgl',p+f*.05,f,[(0,.115),(.015,0)],10)
    # speaker on a stand at the screen
    p=V((s*3.6,6.4,0));b.rod('blk',p,p+V((0,0,1.5)),.03,6,(.04,.04,.04));b.bx('blk',p+V((0,0,1.85)),(.42,.36,.70),None,(.03,.03,.03))
    if not FAR:
        for z,r in((1.70,.14),(2.02,.09)):b.tint=(.07,.07,.07);b.lathe('rub',p+V((0,-.181,z)),(0,-1,0),[(0,r),(.012,r*.95),(-.01,r*.4),(.005,0)],14)
        for a in range(3):b.rod('blk',p+V((0,0,.55)),p+V((math.cos(a*2.1)*.5,math.sin(a*2.1)*.5,.02)),.016,4,(.04,.04,.04))
done(b,'dance-dance-immolation')
import json  # flames: x, y, z, size, direction, kind (1 left jet, 2 right jet, 3 steady corner flame, 4 pilot)
Q=[]
for s in(-1,1):
    for x,z in((-.30,2.18),(0,2.36),(.30,2.18)):Q.append([round(s*2.05+x,2),-.72,z,1.2,-.0-x*.25,-1,.0,1 if s<0 else 2])
    Q.append([s*2.05,-1.7,2.15,1.35,.0,-.85,.5,1 if s<0 else 2]);Q.append([s*2.05,-2.5,2.2,1.15,.0,-.45,.9,1 if s<0 else 2]);Q.append([s*2.45,sy and .35,7,0,0,0,0,9]) if 0 else None
    Q.append([s*sw,sy+.03,sz+2*sh_+.36,.24,0,0,1,3])
    for i in range(7):Q.append([round(s*2.05-.85+i*.28,2),-1.10,1.21,.085,0,0,1,4])
if not FAR:json.dump(Q,open('out/ddi_fire.json','w'))
