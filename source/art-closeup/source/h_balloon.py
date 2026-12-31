# The Looners Camp balloon, after the photographs/closeups. Shape and place as in a_balloon.py, everything else new
from herolib import *
b=H();N=24;R=8.6;Z0=12.2;BZ=8.6
def smooth(P,n):
    out=[]
    for i in range(len(P)-1):
        p0,p1,p2,p3=[V((*P[max(0,min(len(P)-1,k))],0)) for k in(i-1,i,i+1,i+2)]
        for q in range(n):t=q/n;v=.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3);out.append((v.x,v.y))
    return out+[P[-1]]
P=smooth([(1.35,0),(2.35,1.6),(3.9,4.1),(5.7,7.1),(7.3,10.1),(8.3,12.8),(8.6,14.9),(8.25,16.9),(7.1,18.5),(5.1,19.5),(2.6,19.95),(0.03,20.0)],12);L=[0]
for a,c in zip(P,P[1:]):L.append(L[-1]+math.dist(a,c))
LA=np.array(L);PR=np.array([p[0] for p in P]);PZ=np.array([p[1] for p in P]);at=lambda s:(float(np.interp(s,LA,PR)),float(np.interp(s,LA,PZ)))
C6=[(.60,.022,.025),(.82,.27,.022),(.84,.50,.05),(.24,.43,.03),(.008,.215,.37),(.022,.022,.026)];ST=2.35;BOT=2.3;TOP=L[-1]-3.3
random.seed(4)
def skin(g,puff=1):  # one of the 24 gores, it swells between the load tapes and gathers a little along them
    ph=random.random()*6
    def f(s,u):
        r,z=at(s);a=2*pi*(g+u)/N;w=math.sin(pi*min(1,max(0,u)));k=1-.010+.027*w**.8
        if LOD==0:e=1-w;k+=.0011*e*e*math.sin(s*9+ph)+.0007*e*math.sin(s*23+ph*2)+.0016*w*math.sin(s*1.9+ph)*math.sin(u*9+ph)
        return V((math.cos(a)*r*k,math.sin(a)*r*k,Z0+z))
    return f
NU=(12,4,2)[LOD];DS=(.24,.85,1.3)[LOD]
for g in range(N):
    f=skin(g);r0=-(-g*.5%1);ks=[BOT]+[x for x in((j+(-g*.5)%1)*ST for j in range(0,20)) if BOT+.25<x<TOP-.25]+[TOP]
    def patch(s0,s1,c,cx=(0,0,14)):b.tint=tuple(q*random.uniform(.96,1.04) for q in c);n=max(1,round((s1-s0)/DS));oo=random.random();b.surf('cloth',f,lin(s0,s1,n),lin(0,1,NU),uv=lambda s,u:(u*at(s)[0]*2*pi/N+g*.37+oo,s+oo),c=(0,0,Z0+at((s0+s1)/2)[1]))
    patch(.02,BOT,C6[5])
    for s0,s1 in zip(ks,ks[1:]):
        m=int(math.floor((s0+s1)/2/ST-(-g*.5)%1+1e-6));patch(s0,s1,C6[-int(m-math.floor(-g*.5))%6])
        if LOD==0:b.tint=(.045,.04,.045);b.surf('cloth',lambda s,u:f(s,u)*1.0+(f(s,u)-V((0,0,f(s,u).z))).normalized()*.004,(s1-.011,s1+.011),lin(0,1,NU),c=(0,0,Z0+at(s1)[1]))
    patch(TOP,L[-1]-.03,C6[(g//2+2)%6])
    if LOD<2:  # load tape down each seam
        b.tint=(.05,.045,.05);w=.014 if LOD==0 else .02;q=lambda s,v:V((math.cos(2*pi*g/N),math.sin(2*pi*g/N),0))*(at(s)[0]*.990+.006)+V((-math.sin(2*pi*g/N),math.cos(2*pi*g/N),0))*(v*w)+V((0,0,Z0+at(s)[1]));b.surf('cloth',q,lin(.0,L[-1]-.3,(70,14)[LOD]),(-1,1),c=(0,0,Z0+9))
if LOD<2:
    ring=lambda s,k:[V((math.cos(a)*at(s)[0]*k,math.sin(a)*at(s)[0]*k,Z0+at(s)[1]+.01)) for a in lin(0,2*pi,(96,24)[LOD])[:-1]];b.tint=(.05,.05,.055);b.tube('cloth',ring(TOP,1.006),.022,6,closed=True)
    b.tint=(.55,.52,.48);b.tube('cloth',ring(.02,.995),.018,6,closed=True);b.tint=(.6,.6,.6);b.tube('chrome',[V((math.cos(a)*.14,math.sin(a)*.14,Z0+20.03)) for a in lin(0,2*pi,16)[:-1]],.012,6,closed=True)
# ---- scoop: a black cloth hung from the mouth to three corners of the frame, cut in an arch between them
FZ=BZ+2.14;HX,HY=.70,.46;CA=[(HX,-HY),(HX,HY),(-HX,HY),(-HX,-HY)];ca=[math.atan2(y,x) for x,y in CA]
def scoop(t,v):  # t: 0..2 from corner to corner, v: 0 mouth, 1 lower edge
    i=min(1,max(0,int(t)));q=t-i;k=[1,2,3][i];a0=ca[k];a1=ca[k+1]+(2*pi if k+1>3 and 0 else 0) if k<3 else ca[0]+2*pi
    if k==1:a0,a1=ca[1],ca[2]
    if k==2:a0,a1=ca[2],ca[3]+2*pi
    a=a0+(a1-a0)*q;ar=math.sin(pi*min(1,max(0,q)));m=V((math.cos(a)*1.337,math.sin(a)*1.337,Z0+.03));lo=V((math.cos(a)*(.92+.24*ar),math.sin(a)*(.92+.24*ar),FZ+.42+.78*ar**.75));sag=.05*math.sin(pi*v)
    p=m.lerp(lo,v);return p+V((math.cos(a),math.sin(a),0))*sag
b.tint=(.024,.024,.028);b.surf('cloth',scoop,lin(0,2,(48,16,4)[LOD]),lin(0,1,(14,4,1)[LOD]),c=(0,0,11.6))
if LOD<2:b.tint=(.46,.44,.41);b.tube('cloth',[scoop(t,1) for t in lin(0,2,(48,16)[LOD])],.012,6)
# ---- basket
BX,BY,BR=.875,.625,.19
def loop(off=0,n=9):
    o=[]
    for cx,cy,a0 in((1,-1,-pi/2),(1,1,0),(-1,1,pi/2),(-1,-1,pi)):
        for i in range(n+1):a=a0+pi/2*i/n;o.append((cx*(BX-BR)+math.cos(a)*(BR+off),cy*(BY-BR)+math.sin(a)*(BR+off)))
    return o
nq=(8,3,1)[LOD]
def ringpts(z,off=0):
    o=loop(off,nq);out=[]
    for i,p in enumerate(o):
        q=o[(i+1)%len(o)];d=math.dist(p,q);n=max(1,round(d/(.10,.5,9)[LOD]))
        for k in range(n):out.append(V((p[0]+(q[0]-p[0])*k/n,p[1]+(q[1]-p[1])*k/n,z)))
    return out
RP=ringpts(0);nr=len(RP);cen=[sum((p[k] for p in RP))/nr for k in(0,1)]
nrm=[]
for i in range(nr):
    d=(RP[(i+1)%nr]-RP[i-1]).normalized();nrm.append(V((d.y,-d.x,0)))
cum=[0]
for i in range(nr):cum.append(cum[-1]+(RP[(i+1)%nr]-RP[i]).length)
def wall(m,z0,z1,off,nz,bul=.012,inside=False,wob=.004):
    PP=[];NN=[];UU=[];zs=lin(z0,z1,nz)
    for z in zs:
        for i in range(nr+1):
            j=i%nr;o=off+bul*math.sin(pi*(z-z0)/(z1-z0))+(wob*math.sin(cum[j]*7+z*5) if LOD==0 else 0);PP.append(RP[j]+nrm[j]*o+V((0,0,BZ+z)));NN.append(nrm[j]*(-1 if inside else 1));UU.append((cum[i],z))
    F=[(q*(nr+1)+i,q*(nr+1)+i+1,(q+1)*(nr+1)+i+1,(q+1)*(nr+1)+i) for q in range(len(zs)-1) for i in range(nr)];b.add(m,PP,[f[::-1] for f in F] if inside else F,UU,True,NN)
b.tint=(1.0,.97,.92);wall('wicker',.06,1.10,0,(8,2,1)[LOD]);b.tint=(.7,.68,.64)
if LOD<2:wall('wicker',.06,1.10,-.028,(4,1)[LOD],0,True)
b.tint=(.62,.45,.27)
if LOD<2:wall('leather',-.01,.125,.010,2,.004,wob=.006)
b.tint=(.035,.034,.036);b.tube('leather',[p+nrm[i]*-.012+V((0,0,BZ+1.125)) for i,p in enumerate(RP)],(.040,.045,.06)[LOD],12,closed=True)
b.tint=(.55,.5,.45);o_=ringpts(BZ+.05,-.005);b.add('ply',o_,[tuple(range(len(o_)))],[(p.x,p.y) for p in o_],False);b.add('ply',[p-V((0,0,.02)) for p in o_],[tuple(range(len(o_)))[::-1]],[(p.x,p.y) for p in o_],False)
if LOD<2:
    for y in(-.42,0,.42):b.tint=(.95,.92,.88);b.rbox('ply',(0,y,BZ-.012),(1.62,.075,.055),bev=.008)
    for x in(-.6,0,.6):b.tint=(.7,.66,.6);b.rbox('ply',(x,0,BZ+.022),(.06,1.1,.03),bev=.005)
if LOD==0:
    # two dark cords woven through the cane, with rope handles
    for z,am in((.27,.012),(.92,.011)):
        for sh in(0,pi):b.tint=(.055,.06,.075);w=[];s_=0;n=int(cum[-1]/.022);[w.append((lambda s:(lambda j:RP[j%nr].lerp(RP[(j+1)%nr],(s-cum[j])/(cum[j+1]-cum[j]))+nrm[j%nr].lerp(nrm[(j+1)%nr],(s-cum[j])/(cum[j+1]-cum[j]))*(.010+am*math.sin(s*2*pi/.11+sh))+V((0,0,BZ+z+.006*math.cos(s*2*pi/.11+sh))))(max(0,int(np.searchsorted(cum,s,'right'))-1)))(cum[-1]*k/n)) for k in range(n)];b.tube('leather',w,.0085,6,closed=True)
    for k in range(10):
        s=cum[-1]*(k+.5)/10;j=int(np.searchsorted(cum,s,'right'))-1;p=RP[j]+V((0,0,BZ+.27));d=(RP[(j+1)%nr]-RP[j]).normalized();b.tint=(.05,.05,.055);b.tube('leather',[p+d*(math.cos(a)*.085)+nrm[j]*(.012+.055*math.sin(a))+V((0,0,-.028*math.sin(a))) for a in lin(0,pi,12)],.012,8)
if LOD<2:
    # step holes at the two ends, framed in cane
    for sx in(-1,1):
        for y,z in((-.20*sx,.80),(.22*sx,.42)):
            x=sx*(BX+.014);b.tint=(.012,.011,.010);b.rbox('flat',(x-sx*.02,y,BZ+z),(.05,.20,.115),bev=.002);b.tint=(1.35,1.3,1.2)
            for a,c in(((x,y-.115,BZ+z-.07),(x,y+.115,BZ+z-.07)),((x,y-.115,BZ+z+.07),(x,y+.115,BZ+z+.07)),((x,y-.112,BZ+z-.07),(x,y-.112,BZ+z+.07)),((x,y+.112,BZ+z-.07),(x,y+.112,BZ+z+.07))):b.rbar('ply',a,c,.030,.022,bev=.007)
    # the DJ table: plywood shelf and apron, two battens down the side
    yo=-BY-.030
    for x in(-.60,.60):b.tint=(.86,.80,.72);b.rbar('ply',(x,yo,BZ+.03),(x,yo,BZ+1.12),.060,.040)
    b.tint=(1.1,1.08,1.02);b.rbox('ply',(0,yo-.030,BZ+.97),(1.30,.019,.34),bev=.002);T=Matrix.Rotation(math.radians(9),3,'X');b.rbox('ply',(0,yo-.13,BZ+1.175),(1.42,.52,.019),T,bev=.002);b.tint=(.95,.9,.82);b.rbar('ply',(-.70,yo-.375,BZ+1.115),(.70,yo-.375,BZ+1.115),.022,.075);b.rbar('ply',(-.64,yo-.052,BZ+1.135),(.64,yo-.052,BZ+1.135),.045,.045)
    if LOD==0:
        for x in(-.6,.6):
            for z in(.2,.6,.95):b.tint=(.4,.38,.35);b.bolt('chrome',(x,yo-.021,BZ+z),(0,-1,0),.006,.003)
        for x in(-.62,-.2,.2,.62):b.bolt('chrome',(x,yo-.041,BZ+1.08),(0,-1,0),.005,.002)
        # players and mixer lying on the table, only their black outline is known
        for x,w in((-.40,.30),(0,.27),(.40,.30)):b.tint=(.02,.02,.022);b.rbox('flat',V((x,yo-.09,BZ+1.225)),(w,.32,.075),T,bev=.008)
        for x in(-.40,.40):b.tint=(.05,.05,.055);b.lathe('chrome',V((x,yo-.115,BZ+1.257)),T@V((0,0,1)),[(0,.095),(.012,.095),(.016,.088),(.016,0)],36)
# ---- uprights, frame, burners
for x,y in CA:
    b.tint=(.030,.029,.031);b.rod('leather',(x*1.04,y*1.06,BZ+1.08),(x,y,FZ-.05),(.036,.036,.045)[LOD],14)
    if LOD==0:
        for z in(.35,.62):p=V((x*1.04,y*1.06,BZ+1.08)).lerp(V((x,y,FZ-.05)),z);b.tint=(.02,.02,.02);b.lathe('flat',p,(0,0,1),[(-.012,.0385),(.012,.0385)],16)
        b.tint=(.75,.75,.74);b.lathe('chrome',(x,y,FZ-.05),(0,0,1),[(-.01,.030),(.03,.030),(.045,.022),(.07,.022)],16)
def rr_(hx,hy,r,z,n=6):return[V((cx*(hx-r)+math.cos(a0+pi/2*i/n)*r,cy*(hy-r)+math.sin(a0+pi/2*i/n)*r,z)) for cx,cy,a0 in((1,-1,-pi/2),(1,1,0),(-1,1,pi/2),(-1,-1,pi)) for i in range(n+1)]
b.tint=(.80,.79,.77);b.tube('chrome',rr_(HX+.02,HY+.02,.07,FZ,(6,2,1)[LOD]),(.017,.02,.05)[LOD],10,closed=True)
if LOD<2:
    for x in(-.42,.06):b.rod('chrome',(x,-HY-.02,FZ),(x,HY+.02,FZ),.012,10)
    # polished heat shield over one half
    b.tint=(.80,.79,.77);pl=rr_(.31,HY+.005,.05,0,4);pl=[V((p.x+.385,p.y,FZ+.016+.05*(p.x+.31))) for p in pl];b.add('mirr',pl,[tuple(range(len(pl)))],[(p.x,p.y) for p in pl],False);b.add('mirr',[p-V((0,0,.004)) for p in pl],[tuple(range(len(pl)))[::-1]],[(p.x,p.y) for p in pl],False)
    for y in(-.125,.125):
        c=V((-.18,y,FZ-.10));b.tint=(.50,.030,.035);b.lathe('flat',c,(0,0,1),[(0,.035),(.0,.075),(.012,.088),(.10,.092),(.13,.086),(.135,.070)],32);b.tint=(.55,.55,.54);b.lathe('chrome',c,(0,0,1),[(-.11,.018),(-.05,.022),(-.045,.034),(-.01,.034),(0,.03)],16);b.tint=(.34,.33,.31);b.lathe('chrome',c,(0,0,1),[(.13,.060),(.40,.064),(.40,.058),(.14,.054),(.14,0)],28)
        if LOD==0:
            b.tint=(.62,.60,.57);n=11;b.tube('chrome',[c+V((math.cos(a)*.084,math.sin(a)*.084,.145+.33*a/(2*pi*n))) for a in lin(0,2*pi*n,n*22)],.0088,7)
            for k in range(4):a=pi/4+k*pi/2;b.tint=(.4,.39,.37);b.rod('chrome',c+V((math.cos(a)*.072,math.sin(a)*.072,.12)),c+V((math.cos(a)*.072,math.sin(a)*.072,.49)),.004,5)
            b.tint=(.03,.03,.03);b.tube('leather',[c+V((0,0,-.10)),c+V((-.06,y*.3,-.17)),c+V((-.24,y*1.4,-.12)),V((-HX+.05,y*3.1,FZ-.12)),V((-HX*1.0,y*3.75,FZ-.35)),V((-HX*1.03,y*3.8,BZ+1.2))],.013,8)
        else:b.tint=(.4,.39,.37);b.lathe('chrome',c,(0,0,1),[(.145,.092),(.48,.092)],12)
    # green straps that hold the frame down
    for i in(0,3):
        x,y=CA[i];a=V((x*.97,y*1.02,FZ-.02));c=V((x*.55,-BY-.02,BZ+1.14));b.tint=(.02,.40,.13);b.rbar('flat',a,c,.026,.003,up=(1,0,0),bev=.0008);b.tint=(.10,.10,.10);b.rbox('chrome',a.lerp(c,.35),(.045,.05,.07),bev=.008)
# ---- cables from the mouth down to the four corners
def link(p,d,l=.085,w=.022,r=.0055):
    d=V(d).normalized();s_=d.orthogonal().normalized();b.tube('chrome',[p+d*(math.cos(a)*l/2)+s_*(math.sin(a)*w) for a in lin(0,2*pi,16)[:-1]],r,6,closed=True)
for i,(x,y) in enumerate(CA):
    top=V((x*1.10,y*1.10,FZ+.24));a0=ca[i]
    if LOD==0:b.tint=(.62,.62,.62);d=top-V((x,y,FZ));link(V((x,y,FZ))+d*.25,d);link(V((x,y,FZ))+d*.62,d.cross(V((0,0,1)))*.2+d,.09)
    elif LOD==1:b.tint=(.6,.6,.6);b.rod('chrome',(x,y,FZ),top,.012,4)
    G=sorted(range(N),key=lambda g:abs((2*pi*g/N-a0+pi)%(2*pi)-pi))[:6] if LOD<2 else [round(a0/(2*pi)*N)]
    for g in G:a=2*pi*g/N;b.tint=(.42,.42,.42);b.rod('chrome',top,(math.cos(a)*1.33,math.sin(a)*1.33,Z0+.02),(.0032,.009,.03)[LOD],(5,3,3)[LOD])
if LOD==0:
    b.tint=(.55,.02,.03);b.tube('rope',[V((-1.0,1.05,Z0+.2)),V((-.95,.85,11.3)),V((-.80,.62,10.4)),V((-.74,.56,9.75))],.006,6)
# ---- tethers. Where they are fixed to the ground isn't in the photographs: a plain stake and ring
for (x,y),a in zip([CA[1],CA[2],CA[3],CA[0]],(.5,2.4,4.0,5.4)):
    s=V((x,y,FZ));e=V((math.cos(a)*30,math.sin(a)*30,.12));k=(28,9,4)[LOD];p=[s.lerp(e,t)-V((0,0,2.3*t*(1-t))) for t in lin(0,1,k)];b.tint=(.98,.97,.93);b.tube('rope' ,p,(.0125,.018,.055)[LOD],(8,4,3)[LOD],cap=False)
    if LOD<2:
        d=(p[-1]-p[-2]).normalized();b.tint=(.55,.5,.46);b.rod('chrome',e+V((d.x*.10,d.y*.10,-.25)),e+V((-d.x*.0,-d.y*.0,.12)),.016,10);link(e,d,.10,.035,.008)
        if LOD==0:b.tint=(.95,.93,.88);b.tube('rope',[e-d*.16+V((0,0,.02))+V((math.cos(q)*.02,math.sin(q)*.02,q*.004)) for q in lin(0,2*pi*3,30)],.010,6)
hdone(b,'looners-balloon')
