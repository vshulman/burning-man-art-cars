from herolib import *
# the Orb from close by: the steel mast, the cloth that is pulled tight around it, the low wooden deck over its foot. The mirror itself is drawn by the page
b=H();R=12.5;C=V((0,0,4.2+R));b.raw=True;b.pv=(.99,1,1,1)
b.tint=(1,1,1);b.lathe('mir',C,(0,0,1),[(-math.cos(a)*R,math.sin(a)*R) for a in np.linspace(0,pi,73)],128);b.raw=False;b.pv=(1,1,1,1)
A0=V((-5.4,0,.44));A1=C+V((-1.6,0,-R*.93));d=(A1-A0).normalized();s=V((0,1,0));u=s.cross(d).normalized();w0,w1=.95,.80;L=(A1-A0).length;st=(.40,.355,.30)
P=lambda k,q:A0.lerp(A1,k)+(s*q[0]+u*q[1])*(w0+(w1-w0)*k);Q=[(-1,-1),(1,-1),(1,1),(-1,1)]
for q in Q:
    b.rbar('stl',P(-.03,q),P(1.14,q),.17,.17,tint=st,up=u,bev=.018)
    f=P(-.03,q);b.rbox('stl',V((f.x,f.y,.47)),(.42,.42,.025),None,st,.004)
    for x in(-.15,.15):
        for y in(-.15,.15):b.tint=(.5,.48,.44);b.bolt('bolt',(f.x+x,f.y+y,.4825),(0,0,1),.02,.02)
N=3;e_=.045  # bays: a cross, and a pair of bars between one bay and the next
for i in range(N):
    k0,k1=.02+i*.345,.02+i*.345+.30
    for j in range(4):
        q,r=Q[j],Q[(j+1)%4];n=((V((0,0,0))+s*(q[0]+r[0])+u*(q[1]+r[1]))).normalized()
        b.rbar('stl',P(k0,q),P(k1,r),.075,.075,tint=st,up=n,bev=.008);b.rbar('stl',P(k0,r)+n*.0,P(k1,q)+n*.0,.074,.074,tint=st,up=n,bev=.008)
        for k in(k0-.012,k1+.012):b.rbar('stl',P(k,q),P(k,r),.085,.085,tint=st,up=n,bev=.008)
        for k,z in((k0+.012,q),(k0+.012,r),(k1-.012,q),(k1-.012,r)):  # gusset plates with bolts
            o=r if z is q else q;c=P(k,z).lerp(P(k,o),.075)+n*.045;rt=(P(k,o)-P(k,z)).normalized();b.rbox('stl',c,(.20,.26,.012),Matrix((rt,d,rt.cross(d))).transposed(),st,.003)
            for x,y in((-.05,-.08),(.05,-.08),(-.05,.08),(.05,.08)):b.tint=(.5,.48,.44);b.bolt('bolt',c+rt*x+d*y+n*.006,n,.013,.012)
# air hose and cables up the mast, black tape around them
b.tint=(.10,.095,.09);hs=[P(-.02,(-1,-1))+u*-.14,P(.18,(-1,-1))+u*-.13,P(.34,(-1,-1))+u*-.16+s*-.05,P(.42,(-1,-1))+u*-.42+s*-.12,P(.55,(-1,-1))+u*-.40+s*-.12,P(.62,(-1,-1))+u*-.13,P(.85,(-1,-1))+u*-.13,P(1.03,(-.8,-.8))]
def spl(P_,n=10):
    o=[]
    for i in range(len(P_)-1):
        p0,p1,p2,p3=P_[max(0,i-1)],P_[i],P_[i+1],P_[min(len(P_)-1,i+2)]
        for j in range(n):t=j/n;o.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3))
    return o+[P_[-1]]
b.tube('rub',spl(hs),.032,10);b.tint=(.62,.46,.08);b.tube('rub',spl([q+s*.07+u*.02 for q in hs]),.014,8);b.tint=(.02,.02,.02)
for k in(.12,.30,.64,.80):c=P(k,(-1,-1));b.rbar('rub',c-d*.05,c+d*.05,.30,.30,tint=(.025,.025,.025),up=u,bev=.03)
# the cloth's collar: gathered folds, drawn together around the mast. It starts on the ball and comes down to the steel
ax=(A1-C).normalized();e1=ax.orthogonal().normalized();e2=ax.cross(e1);c_=lambda v:C+v
def collar(t,k):  # t around, k from the ball (0) to the steel (1)
    k=max(0,k)
    sq=max(abs(math.cos(t)),abs(math.sin(t)));r0,r1=1.62+.10*math.sin(t*5+1)+.07*math.sin(t*13)+.05*math.sin(t*29),1.12/max(.78,sq);fo=(.5+.5*math.sin(t*37+1.3*math.sin(t*5)))**1.7+.5*(.5+.5*math.sin(t*61+2*math.sin(t*3)));r=r0+(r1-r0)*k**.8
    h=math.sqrt(max(0,R*R-r*r))+.012+(.10*k+.055*math.sin(pi*min(1,k*1.2)))*fo*(1 if k>0 else 0)+.16*k**3
    return C+ax*h+(e1*math.cos(t)+e2*math.sin(t))*r
b.tint=(.40,.375,.33);b.surf('foil',collar,lin(0,2*pi,360),[0,.12,.25,.4,.55,.7,.85,1],c=C)
b.tint=(.02,.02,.02);b.rbox('rub',C+ax*(R+.06),(1.9,1.9,.02),Matrix((s,u,s.cross(u))).transposed(),(.02,.018,.016))
for i in range(4):q,r=Q[i],Q[(i+1)%4];k=.985;b.rbar('strap',P(k,q)*1.0+(P(k,q)-P(k,(0,0)))*.13,P(k,r)+(P(k,r)-P(k,(0,0)))*.13,.02,.09,tint=(.05,.05,.05),up=d,bev=.004)
# the platform around the mast (photos 2, 4 and closeups/a): a long low deck, two heavy timbers high at the edge
X0,X1,Y0,Y1,TZ=-12.4,2.0,-3.3,3.3,.46;tm=lambda:(lambda g:(.50*g,.36*g,.23*g))(random.uniform(.8,1.12))
for lv,(z,o) in enumerate(((.115,.0),(.345,.10))):
    for y,sg in((Y0,1),(Y1,-1)):
        x=X0+o
        while x<X1-o-.3:
            L=min(X1-o-x,random.uniform(3.4,4.9));b.rbar('plank',(x+.006,y+sg*(o+.07),z),(x+L-.006,y+sg*(o+.07),z),.14,.222,tint=tm(),bev=.010)
            if LOD==0:
                for q in(.14,L-.14):
                    for dz in(-.05,.05):b.tint=(.30,.28,.26);b.bolt('bolt',(x+q,y+sg*o,z+dz),(0,-sg,0),.016,.014)
            x+=L
    for x,sg in((X0,1),(X1,-1)):b.rbar('plank',(x+sg*(o+.07),Y0+o+.15,z),(x+sg*(o+.07),Y1-o-.15,z),.14,.222,tint=tm(),bev=.010)
x=X0+.25
while x<X1-.3:
    w=.235;t=(lambda g:(.56*g,.45*g,.34*g))(random.uniform(.76,1.08))
    for a,c in((Y0+.25,-1.32),(1.32,Y1-.25)) if -6.75<x<-4.05 else((Y0+.25,-.01),(.01,Y1-.25)):b.rbox('plank',(x,(a+c)/2,TZ-.022),(w-.010,c-a,.045),None,t,.005)
    if LOD==0:
        for y in(-2.9,-1.45,1.45,2.9):
            for z in(-.06,.06):b.tint=(.3,.29,.28);b.dome('bolt',(x+z,y,TZ+.0005),(0,0,1),.007,.003,5)
    x+=w
hdone(b,'the-orb')
