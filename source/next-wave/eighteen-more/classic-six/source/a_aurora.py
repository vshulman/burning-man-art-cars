# Aurora, Charles Gadeken, 2011, after photographs: a weeping willow of white steel tube, metal leaves and light strips, 9.1 m high
from c6lib import *
MEAN['leafm']=(1,1,1);mm('leafm',(1,1,1),.4,.8);MEAN['strp']=(1,1,1);mm('strp',(1,1,1),.4)
MEAN['chip']=(0.768,0.736,0.695);mm('chip',(1,1,1),.5)
b=C6();WH=(.77,.745,.715);random.seed(11)
def wob(a,k=.05):x=rr(1-k,1+k);return tuple(v*x for v in a)
def tubep(P,r,n):
    b.tint=wob(WH)
    if FARL:B.tube(b,'chip',P[::max(1,len(P)//5)]+[P[-1]],[max(.03,q) for q in (list(r)[::max(1,len(P)//5)]+[r[-1]])] if hasattr(r,'__len__') else max(.03,r),3,cap=False)
    else:b.pipe('chip',P,r,n)
# ---- trunk: tubes that rise from a wide foot, swing round each other and gather into the limbs
PR=[(0,1.02),(.35,.86),(.8,.70),(1.35,.60),(2.0,.57),(2.55,.43),(2.9,.42),(3.3,.55),(3.7,.66),(4.05,.60),(4.4,.50)]
def R(z):
    for p,q in zip(PR,PR[1:]):
        if z<=q[0]:k=(z-p[0])/(q[0]-p[0]);k=k*k*(3-2*k);return p[1]+(q[1]-p[1])*k
    return PR[-1][1]
# limbs: where each goes: direction, points (distance out, height)
LB=[(186,[(.42,4.1),(1.1,4.45),(2.0,5.1),(2.75,6.1),(3.15,7.0),(3.0,8.3)],1),(238,[(.38,4.3),(.8,5.0),(1.25,6.2),(1.5,7.5),(1.6,8.75)],1),(75,[(.36,4.3),(.75,5.0),(1.1,6.1),(1.3,7.0),(1.4,7.5)],1),
 (8,[(.42,4.05),(1.25,4.35),(2.2,4.95),(3.1,5.6),(3.9,6.05)],0),(318,[(.42,4.1),(1.0,4.6),(1.75,5.3),(2.5,5.75),(3.1,6.0)],0),(140,[(.42,4.1),(1.0,4.6),(1.9,5.3),(2.6,6.0),(3.0,6.6)],0),(40,[(.40,4.2),(1.0,4.8),(1.8,5.6),(2.5,6.4),(2.9,6.95)],0),(277,[(.40,4.2),(.8,4.8),(1.4,5.5),(1.9,6.0),(2.3,6.35)],0)]
W_=lambda r:.42+(r-.42)*1.62
NT=pick(24,16,8);TW=.80;nz=pick(34,13,6)
def tp(i,z,NT=NT):
    a=2*pi*i/NT+TW*math.sin(z*.9+.5)+.13*math.sin(z*2.1+i*1.7)+.10*math.sin(z*3.3+i*2.9);r=R(z)*(1+.05*math.sin(z*2.6+i*2.1));return V((r*math.cos(a),r*math.sin(a),z))
ends=[]
for i in range(NT):
    P=[tp(i,4.4*k/nz) for k in range(nz+1)];P[0].z=-.05
    # which limb takes it on
    a=math.degrees(math.atan2(P[-1].y,P[-1].x))%360;j=min(range(len(LB)),key=lambda j:abs((LB[j][0]-a+180)%360-180)+sum(e[0]==j for e in ends)*9);ends.append((j,i));d=math.radians(LB[j][0]);kk=sum(e[0]==j for e in ends)-1
    C=[V((math.cos(d)*W_(r),math.sin(d)*W_(r),z)) for r,z in LB[j][1]];C=[V(c) for c in cat(C,pick(7,3,1))];m=len(C);Q=[]
    for q,c in enumerate(C):
        t=(C[min(q+1,m-1)]-C[max(q-1,0)]).normalized();u=t.orthogonal().normalized();w=t.cross(u);f=q/(m-1);rd=.17*(1-f)**.8+.045;an=kk*2*pi/3+f*4.2
        Q.append(c+(u*math.cos(an)+w*math.sin(an))*rd)
    L0=P[:-pick(6,2,1)];tail=Q[pick(3,1,1):pick(99,99,99)] if kk<3 else Q[pick(3,1,1):int(m*.55)]
    path=L0+[L0[-1].lerp(tail[0],.5)+V((0,0,.10))]+tail;path=[V(p) for p in cat(path,2)] if HQ else path
    a0_=len(L0)*(2 if HQ else 1)
    for _ in range(pick(14,4,0)):path=[path[0]]+[path[i_].lerp((path[i_-1]+path[i_+1])/2,.5 if a0_-pick(10,5,2)<i_<a0_+pick(16,7,2) else 0) for i_ in range(1,len(path)-1)]+[path[-1]]
    n_=len(path);rs=[.030 if z_<n_*.5 else .030-.014*(z_/n_-.5)*2 for z_ in range(n_)];tubep(path,rs,pick(8,5,3))
# lacing rods between neighbours, and the three rings
if not FARL:
    st=pick(.19,.42,1)
    for i in range(NT):
        z=.15+.05*(i%3)
        while z<4.1:
            b.tint=wob(WH,.08);q=(z+st,z) if (int(z/st)+i)%2 else (z,z+st);B.tube(b,'chip',[tp(i,q[0]),tp(i+1,q[1])],.0085,pick(5,3,3),cap=False)
            if HQ:  # a bead where each rod is welded on, burnt and rusty round the edge
                for e_,zz in((i,q[0]),(i+1,q[1])):
                    b.tint=random.choice([(.34,.20,.11),(.46,.36,.27),(.60,.54,.47),(.22,.12,.07)]);o_=tp(e_,zz);o_=V(o_);ax=V((o_.x,o_.y,0)).normalized();b.ball('chip',o_-ax*.018,rr(.019,.028),6)
            z+=st
    for z in(2.02,4.38):
        n=pick(48,24,8);b.tint=wob(WH);b.tube('chip',[V(((R(z)+.03)*math.cos(2*pi*k/n),(R(z)+.03)*math.sin(2*pi*k/n),z)) for k in range(n)],.014,pick(6,4,3),closed=True)
#BEAMS
# lacing round each limb
# ---- branches, twigs that arch over and hang, leaves
ST=0
def strand(p,d,rise,out,hang,sid):
    global ST
    ST+=1;k=pick(9,4,2);P=[]
    for i in range(k+1):
        a=pi*i/k;P.append(p+d*(out*.5*(1-math.cos(a)))+V((0,0,rise*math.sin(a)*1.0)))
    P=[p+d*(out*.5*(1-math.cos(pi*i/k)))+V((0,0,rise*math.sin(pi*i/k))) for i in range(k+1)];q=P[-1];kh=pick(8,3,1);sw=V((rr(-.10,.10),rr(-.10,.10),0))+d*rr(-.02,.10)
    P+=[q+sw*(i/kh)**1.5+V((0,0,-hang*i/kh))+V((rr(-.008,.008),rr(-.008,.008),0)) for i in range(1,kh+1)]
    L=[0]
    for a,c in zip(P,P[1:]):L.append(L[-1]+(c-a).length)
    T=L[-1];sd=d.cross(V((0,0,1))).normalized()
    # strip: id, brightness, place along it
    w=pick(.013,.015,.036);h=pick(.007,.009,0)
    def sec(i):
        t=(P[min(i+1,len(P)-1)]-P[max(i-1,0)]).normalized();n=sd.cross(t).normalized();return [P[i]+sd*w*x+n*h*y for x,y in((-1,-1),(1,-1),(1,1),(-1,1))] if not FARL else [P[i]-sd*w,P[i]+sd*w]
    if NEAR:sec=lambda i,w=w,h=h:[P[i]+sd*w,P[i]-sd*w*.5+d*w*.87,P[i]-sd*w*.5-d*w*.87]
    G=[sec(i) for i in range(len(P))];m=len(G[0]);col=[[(sid,.52,L[i]/T)]*m for i in range(len(P))]
    b.cgrid('strp',G,[[(0,0)]*m for _ in P],col,close_v=not FARL,smooth=False)
    if FARL:
        G=[[p_-d*w,p_+d*w] for p_ in P];b.cgrid('strp',G,[[(0,0)]*2 for _ in P],[c[:2] for c in col],smooth=False);return
    s=.10;sp=pick(.056,.165,1);q_=0
    while s<T-.02:
        while L[q_+1]<s and q_<len(L)-2:q_+=1
        f=(s-L[q_])/(L[q_+1]-L[q_]);c=P[q_].lerp(P[q_+1],f);t=(P[q_+1]-P[q_]).normalized();az=rr(0,2*pi);u=(sd*math.cos(az)+sd.cross(t)*math.sin(az)).normalized();l=rr(.14,.21)*pick(1,1.3,1);wd=rr(.014,.021)*pick(1,1.75,1);dr=(t+u*rr(.25,.75)+V((0,0,-.15))).normalized();sdv=dr.cross(u).normalized();nn=sdv.cross(dr);o=c+u*.012;g=min(1,max(0,rr(.0,.85)))
        tip=o+dr*l+nn*l*.10
        if HQ:vs=[o,o+dr*l*.42+sdv*wd+nn*.006,o+dr*l*.45-nn*.006,o+dr*l*.42-sdv*wd+nn*.006,tip];fs=[(0,1,2),(0,2,3),(1,4,2),(2,4,3)];uv=[(0,0),(.10,.03),(.10,0),(.10,-.03),(l,0)]
        else:vs=[o,o+dr*l*.43+sdv*wd,tip,o+dr*l*.43-sdv*wd];fs=[(0,1,2,3)];uv=[(0,0),(.1,.03),(.2,0),(.1,-.03)]
        k0=random.random();uv=[(x+k0,y+k0*3) for x,y in uv];b.add('leafm',vs,fs,uv,False);b.paintlast('leafm',len(vs),[(sid,g,s/T)]*len(vs));s+=sp*rr(.7,1.3)
S_=0
for j,(a0,prof,spike) in enumerate(LB):
    d0=math.radians(a0);C=[V((math.cos(d0)*W_(r),math.sin(d0)*W_(r),z)) for r,z in prof];C=[V(c) for c in cat(C,8)];m=len(C)
    nb=pick(13,13,8)+2*spike
    for q in range(nb):
        f=.42+.58*q/(nb-1);p=C[min(m-1,int(f*(m-1)))];top=f>.97;sg=1 if q%2 else -1;a=d0+sg*rr(.5,1.5)*(1.1-.5*f)+rr(-.2,.2);ln=rr(.55,1.35)*(1.15-.35*f)*(1 if not spike or p.z<7.6 else .5);rise=rr(.15,.6)
        e=p+V((math.cos(a)*ln,math.sin(a)*ln,rise));mid=p.lerp(e,.5)+V((0,0,-.10+.1*rise));BP=[V(c) for c in cat([p,mid,e],pick(5,2,1))];tubep(BP,[.020-.008*i/(len(BP)-1) for i in range(len(BP))],pick(7,4,3))
        for k in range(pick(3,3,3)+(1 if q%3==0 else 0)):
            fk=[1.,.72,.45,.88][k];c=BP[min(len(BP)-1,int(round(fk*(len(BP)-1))))];aa=a+rr(-1.1,1.1)+(0 if k<1 else (1 if k%2 else -1)*.9);dd=V((math.cos(aa),math.sin(aa),0));rs=rr(.28,.62);h=min(rr(.9,2.1),c.z-3.35)
            strand(c,dd,rs,rr(.28,.62),h+0,((S_*.6180339)%1)*.92+.04);S_+=1
for q in b.p.values():q[0][:]=[(v[0],v[1],v[2]+.34) for v in q[0]]

# ---- the cross of old steel beams it stands on, .31 m high, and the square plate between them
def beam(a,r0,r1,tw=0):
    d=math.radians(a);X=V((math.cos(d),math.sin(d),0));Y=V((-X.y,X.x,0));H=.31;W=.30;tf=.022
    b.tint=(.115,.085,.066) if a%180 else (.10,.076,.06)
    c=X*((r0+r1)/2)
    for z,h,w in((tf/2,tf,W),(H-tf/2,tf,W),(H/2,H-2*tf,.016)):
        b.bx('iron',c+V((0,0,z)),((r1-r0),w,h),Matrix([[X.x,Y.x,0],[X.y,Y.y,0],[0,0,1]]))
    if HQ:
        for k in range(3):
            x=r0+(r1-r0)*(k+.6)/3.2
            for s in(-1,1):b.bx('iron',X*x+Y*(s*.075)+V((0,0,H/2)),(.014,.13,H-2*tf),Matrix([[X.x,Y.x,0],[X.y,Y.y,0],[0,0,1]]))
for a,r in((0,4.6),(90,4.1),(180,4.6),(270,4.1)):beam(a,.55,r)
b.tint=(.105,.085,.072);b.bx('iron',V((0,0,.325)),(2.1,2.1,.03),Matrix.Identity(3))
print('strands',ST)
# dust and splashed mud climb the foot, grime lies on everything that leans
if not FARL and 'chip' in b.t:
    import numpy as _n
    vs,cs=b.p['chip'][0],b.t['chip']
    for j,(p,c) in enumerate(zip(vs,cs)):
        f=fbm(V(p),2.1,3);k=max(0,1-p[2]/1.1)**1.2*(.75+1.1*max(-.3,f))+max(0,f-.02)*.9;k=min(.8,max(0,k));cs[j]=tuple(x*(1-k)+y*k for x,y in zip(c,(.68,.53,.37)))
save('aurora',(b,'body'))
