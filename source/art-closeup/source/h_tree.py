# Tree of Ténéré, after the photographs/closeups: carved grey-tan trunk and heavy limbs, twigs with small pointed oval leaves, plywood deck
from herolib import *
from mathutils.kdtree import KDTree
b=H();random.seed(11);DK=.95
CR,CZ0,CH=6.7,4.0,5.9
def dome(a):return 1+.10*math.sin(a*3+1)+.07*math.sin(a*5+2.2)
rr=random.uniform;PT=[]
while len(PT)<2500:
    a=rr(0,2*pi);e=math.asin(rr(-.24,1));k=rr(.40,1)**.5 if len(PT)%5 else rr(.30,.62);r=CR*dome(a)*(1+.07*math.sin(e*7+a*4));x,y,z=math.cos(a)*math.cos(e)*r*k,math.sin(a)*math.cos(e)*r*k,CZ0+max(-1.7,math.sin(e)*CH)*k
    if e<0 and math.hypot(x,y)<2.2:continue
    PT.append(V((x,y,z+DK)))
nodes=[];par=[]
def nd(p,q):nodes.append(V(p));par.append(q);return len(nodes)-1
q=nd((0,0,DK-.1),-1)
for z in(.45,.9,1.35,1.7):q=nd((.05*z,.03*z,DK+z),q)
# heavy limbs: some leave almost level and sweep up at the end, others rise at once
LM={}
LIMBS=[(0.1,4.0,2.9,1),(1.15,2.6,4.2,0),(2.2,3.6,3.1,1),(3.25,4.0,2.8,1),(4.2,2.3,4.6,0),(5.25,3.6,3.0,1),(.6,.7,5.2,0)]
for a,ro,zo,lv in LIMBS:
    k=q
    for i in range(1,8):
        f=i/7;rad=ro*(f**.85)+.25*f;zz=DK+1.7+(zo-1.7)*(f**(1.9 if lv else 1.35) if ro>1 else f);aa=a+.22*math.sin(f*3.4+a);k=nd((math.cos(aa)*rad+.10*math.sin(f*7+a),math.sin(aa)*rad+.10*math.cos(f*6+a),zz),k);LM[k]=(.36 if ro>1 else .30)*(1-f)+.14*f
alive=PT[:];ST=.30
for it in range(60):
    kd=KDTree(len(nodes));[kd.insert(p,i) for i,p in enumerate(nodes)];kd.balance();pull={};rest=[]
    for p in alive:
        _,i,d=kd.find(p)
        if d<.42:continue
        rest.append(p)
        if d<3.2:pull.setdefault(i,V());pull[i]+=(p-nodes[i]).normalized()
    alive=rest
    if not pull:break
    for i,v in pull.items():
        if i<4:continue
        v=(v.normalized()+V((rr(-.2,.2),rr(-.2,.2),rr(-.1,.25)))).normalized();nd(nodes[i]+v*ST,i)
N=len(nodes);ch=[[] for _ in range(N)]
for i in range(1,N):ch[par[i]].append(i)
R=[0]*N
for i in range(N-1,-1,-1):R[i]=max(.013,sum(R[c]**2.25 for c in ch[i])**(1/2.25)) if ch[i] else .013
mx=R[4];sc_=.86/mx;R=[r*(1+(sc_-1)*sm(.03,.3,r)) for r in R];R=[max(r,LM.get(i,0)) for i,r in enumerate(R)];R[0]=.80;R[1]=.60;R[2]=.53;R[3]=.53;R[4]=.56
def chain(i):
    c=[i]
    while ch[c[-1]]:c.append(max(ch[c[-1]],key=lambda k:R[k]))
    return c
BIG=.085;seen=set();start=[0];CH_=[]
while start:
    i=start.pop();c=chain(i);seen.update(c)
    for k in c:start+=[x for x in ch[k] if x not in seen]
    p=([nodes[par[i]]] if par[i]>=0 else [])+[nodes[k] for k in c];r=[min(R[c[0]],R[par[i]]*.9)*1.05]+[R[k] for k in c] if par[i]>=0 else [R[k] for k in c]
    CH_.append((p,r))
BT=(.57,.53,.46)
def bcol(p):  # paler where the sun and the hands of climbers have been, darker low down and in patches
    k=.5+.5*math.sin(p.x*1.7+math.sin(p.z*2.1)*1.3+p.y*1.1);return tuple(x*(.86+.26*k) for x in BT)
def cr3(p,r,n):  # smooth curve through the points
    o=[];w=[]
    for i in range(len(p)-1):
        P0,P1,P2,P3=[p[max(0,min(len(p)-1,k))] for k in(i-1,i,i+1,i+2)]
        for q in range(n):t=q/n;o.append(.5*((2*P1)+(P2-P0)*t+(2*P0-5*P1+4*P2-P3)*t*t+(3*P1-P0-3*P2+P3)*t**3));w.append(r[i]+(r[i+1]-r[i])*t)
    return o+[p[-1]],w+[r[-1]]
thick=[]
def tube(m,p,r,n):  # the grain runs along the branch
    A0=b.add;b.add=lambda m,v,f,uv=None,sm_=True,nn=None:A0(m,v,f,[(y,x) for x,y in uv] if uv else None,sm_,nn);B.tube(b,m,p,r,n,False,False,1);b.add=A0
for p,r in CH_:
    n=next((i for i,x in enumerate(r) if x<BIG),len(r))
    if n>=2:thick.append((p[:n+1],r[:n+1]))
    k=max(0,n-1) if n>=2 else 0;p,r=p[k:],r[k:]
    if len(p)<2 or (LOD==2 and max(r)<.05):continue
    if LOD==2:b.tint=BT;b.tube('bark',p[::3]+[p[-1]],r[::3]+[r[-1]],3,cap=False);continue
    if max(r)<.03:
        if LOD:p,r=p[::2]+([p[-1]] if len(p)%2==0 else []),r[::2]+([r[-1]] if len(p)%2==0 else [])
        b.tint=(.46,.44,.38);b.raw=True;tube('bark',p,r,3);b.raw=False
    else:
        if LOD==0:p,r=cr3(p,r,2)
        b.tint=(.60,.57,.51);b.raw=True;tube('bark',p,r,7 if LOD==0 else 4);b.raw=False
# trunk and limbs grown together: thick tubes and roots melted into one skin, then carved
if LOD==2:
    b.tint=BT
    for p,r in thick:B.tube(b,'bark',p,r,7,False,False,1)
else:
    import bmesh
    ROOT=[(a+.1,l,w) for a,l,w in((.2,1.25,.30),(1.3,.95,.25),(2.5,1.1,.28),(3.6,.95,.26),(4.6,1.15,.28),(5.5,.95,.24))]
    for a,l,w in ROOT:thick.append(([V((math.cos(a)*x,math.sin(a)*x,DK+z)) for x,z in((.12,.95),(.32,.52),(.58,.20),(l*.8,.03),(l,-.08))],[w*.9,w*1.1,w,w*.7,w*.45]))
    tb=B2();
    for p,r in thick:
        pp,rr_=cr3([V(x) for x in p],r,4);tb.tube('tmp',pp,rr_,16,cap=True)
        for x,q in((pp[0],rr_[0]),(pp[-1],rr_[-1])):tb.lathe('tmp',x-V((0,0,0)),(0,0,1),[(-q*.97,0),(-q*.7,q*.7),(0,q*.97),(q*.7,q*.7),(q*.97,0)],12)
    hm('tmp');e_=empty('t_');ob=tb.make('t_',parent=e_)[0];vx=(.045,.10)[LOD]
    m=ob.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=vx;m=ob.modifiers.new('s','SMOOTH');m.factor=.5;m.iterations=(16,5)[LOD]
    me=bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    for o in [ob,e_]:bpy.data.objects.remove(o)
    from mathutils import noise as mn_
    # each bit of skin follows the limb it lies on: the grain runs along it
    SG=[]
    for ci,(p,r) in enumerate(thick):
        pp,rr_=cr3([V(x) for x in p],r,2);k=max(1,round(2*pi*max(rr_[len(rr_)//3],.12)/1.1));L=0;U0=(pp[1]-pp[0]).orthogonal().normalized()
        for i in range(len(pp)-1):
            d=pp[i+1]-pp[i];T=d.normalized();U0=(U0-T*U0.dot(T)).normalized();SG.append((pp[i],pp[i+1],rr_[i],rr_[i+1],T,U0.copy(),T.cross(U0),L,d.length,k,ci));L+=d.length
    kd=KDTree(len(SG)*3);[kd.insert(s_[0].lerp(s_[1],t),i*3+j) for i,s_ in enumerate(SG) for j,t in enumerate((.1,.5,.9))];kd.balance()
    vs=[v.co.copy() for v in me.vertices];ns=[v.normal.copy() for v in me.vertices]
    def seg(p):
        bs=None
        for _,i,d in kd.find_n(p,10):
            s_=SG[i//3];t=max(0,min(1,(p-s_[0]).dot(s_[4])/s_[8]));q=(p-s_[0]-s_[4]*(t*s_[8])).length-(s_[2]+(s_[3]-s_[2])*t)
            if bs is None or q<bs[0]:bs=(q,i//3)
        return bs[1]
    def uvat(p,s_):a=math.atan2((p-s_[0]).dot(s_[6]),(p-s_[0]).dot(s_[5]))/(2*pi);return a,s_[7]+(p-s_[0]).dot(s_[4])
    if LOD==0:
        for i,p in enumerate(vs):
            n=ns[i];h=.030*mn_.noise(p*2.2)+.016*mn_.noise(V((p.x*6,p.y*6,p.z*2.3)))+.008*mn_.noise(p*13);vs[i]=p+n*h
        for i,v in enumerate(vs):me.vertices[i].co=v
        me.update();ns=[v.normal.copy() for v in me.vertices]
    ix={};P=[];Nn=[];U=[];F=[];tsz=1.1
    for f in me.polygons:
        c=f.center
        if c.z<DK-.06:continue
        s_=SG[seg(c)];a0=uvat(c,s_)[0];q=[]
        for vi in f.vertices:
            a,l=uvat(vs[vi],s_)
            if a-a0>.5:a-=1
            if a-a0<-.5:a+=1
            key=(vi,s_[10],round(a*2),round(l*20)) if 1 else 0
            if key not in ix:ix[key]=len(P);P.append(vs[vi]);Nn.append(ns[vi]);U.append((a*s_[9]*tsz+s_[10]*.37,l+s_[10]*.61))
            q.append(ix[key])
        F.append(tuple(q))
    b.tf=bcol;b.raw=True;b.add('bark',P,F,U,True,Nn);b.raw=False;b.tf=None;print('trunk',len(F))
# ---- leaves: pointed ovals on short stalks, by turns along the twigs
tips=[(nodes[i],(nodes[i]-nodes[par[i]])) for i in range(N) if i>60 and R[i]<.045]
# neighbouring twigs hang on one wire and light up in one colour, as on the night photograph
def wire(i):
    for _ in range(3):
        if R[par[i]]<.06:i=par[i]
    return i
WR=[random.Random(wire(i)*7+3).random() for i in range(N) if i>60 and R[i]<.045]
NL=(17500,16000,1350)[LOD];per=NL/len(tips);LN=0;print('nodes',N,'tips',len(tips),'per',round(per,2))
random.seed(5)
for ti,(p,dv) in enumerate(tips):
    n=int(per)+(random.random()<per%1);d=dv.normalized();s0=d.cross(V((rr(-.3,.3),rr(-.3,.3),1))).normalized()
    for k in range(n):
        o=V((p.x,p.y,(p.z-DK-3.4))).normalized();sd_=1 if (k+ti)%2 else -1;t=(k+rr(.1,.9))/max(1,n)
        dr=(d*rr(.45,.75)+s0*sd_*rr(.65,1)+o*.22+V((rr(-.17,.17),rr(-.17,.17),rr(-.30,.16)))).normalized();sd=dr.cross(V((rr(-.38,.38),rr(-.38,.38),1))).normalized();up=sd.cross(dr).normalized()
        if up.z<0:up=-up;sd=-sd
        l=rr(.25,.34);w=l*rr(.30,.35);g=rr(.80,1.18);id_=random.random();skip=random.random()<.28;q=p-dv*t;st=q+dr*rr(.03,.06)-V((0,0,.01));bend=rr(.02,.10)*l;cup=rr(.10,.28)*w
        # dull olive, paler underneath, some almost white
        b.tint=tuple(x*g for x in((.285,.355,.185) if random.random()<.74 else (.40,.46,.345)))
        b.pv=(id_,1,WR[ti],0)
        if LOD==1:
            if skip:continue
            l*=1.13;w*=1.13
        if LOD==2:l*=2.7;w*=2.6
        at=lambda u,s_,z=0:st+dr*(l*u)+sd*(w*s_)+up*(z-bend*u*u*(1+u))
        b.raw=True
        if LOD==0:b.add('leaf',[q,at(.22,.84,cup*.7),at(.18,0),at(.22,-.84,cup*.7),at(.54,.96,cup),at(.54,0),at(.54,-.96,cup),at(1,0,cup*.3)],[(0,2,1),(0,3,2),(1,2,5,4),(2,3,6,5),(4,5,7),(5,6,7)],[(0,.5),(.24,.90),(.20,.5),(.24,.10),(.56,.95),(.56,.5),(.56,.05),(1,.5)],True)
        elif LOD==1:b.add('leaf',[q,at(.32,1,cup),at(.32,-1,cup),at(.70,.66,cup),at(.70,-.66,cup),at(1,0)],[(0,2,1),(1,2,4,3),(3,4,5)],[(0,.5),(.32,1),(.32,0),(.70,.83),(.70,.17),(1,.5)],True)
        else:b.add('leaf',[q,at(.45,1),at(.45,-1),at(1,0)],[(0,2,1),(1,2,3)],[(0,.5),(.45,1),(.45,0),(1,.5)],True)
        b.raw=False;LN+=1
b.pv=(1,1,1,1);print('leaves',LN)
# ---- deck: sheets of pale plywood on a frame, dusty on top
D=4.3;PW=(.94,1.04,1.24);T=lambda k=.08:tuple(x*rr(1-k,1+k*.5) for x in PW)
if LOD==2:b.tint=PW;b.bx('ply',(0,0,DK/2),(2*D,2*D,DK))
else:
    ns_=(7,4);wx=2*D/ns_[0];wy=2*D/ns_[1]
    for i in range(ns_[0]):
        o=(i%2)*wy/2;ys=[-D]+[y for y in[-D+j*wy+(o or wy) for j in range(ns_[1])] if y<D-.01]+[D]
        for y0,y1 in zip(ys,ys[1:]):b.tint=T();b.rbox('ply',(-D+(i+.5)*wx,(y0+y1)/2,DK-.012),(wx-.006,y1-y0-.006,.026),bev=.003)
    for s in(-1,1):
        for i in range(4):
            x=-D+D/4+i*D/2;b.tint=T();b.rbox('ply',(x,s*(D-.035),DK/2+.01),(D/2-.006,.022,DK-.07),bev=.002);b.tint=T();b.rbox('ply',(s*(D-.035),x,DK/2+.01),(.022,D/2-.006,DK-.07),bev=.002)
            if LOD==0:
                for h in(.10,.85):
                    for t in(-.98,-.5,0,.5,.98):b.tint=(.5,.48,.45);b.dome('flat',(x+t*D/4,s*(D-.024),h),(0,s,0),.007,.002);b.dome('flat',(s*(D-.024),x+t*D/4,h),(s,0,0),.007,.002)
        b.tint=(.10,.09,.08)
        # dark slots along the foot, as on the photograph
        b.bx('flat',(D*.72,s*(D-.022),.10),(.9,.006,.11));b.bx('flat',(-D*.72,s*(D-.022),.10),(.9,.006,.11));b.bx('flat',(s*(D-.022),D*.72,.10),(.006,.9,.11));b.bx('flat',(s*(D-.022),-D*.72,.10),(.006,.9,.11))
hdone(b,'tree-of-tenere')
