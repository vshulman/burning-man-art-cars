from artlib import *
from mathutils.kdtree import KDTree
b=A();random.seed(11);DK=.95
# canopy: a wide dome with lumps, open underneath. Branches grow towards points scattered in it
CR,CZ0,CH=5.9,3.9,6.1
def dome(a):return 1+.10*math.sin(a*3+1)+.07*math.sin(a*5+2.2)
PT=[]
while len(PT)<1500:
    a=rr(0,2*pi);e=math.asin(rr(-.18,1));k=rr(.42,1)**.6;r=CR*dome(a)*(1+.07*math.sin(e*7+a*4));x,y,z=math.cos(a)*math.cos(e)*r*k,math.sin(a)*math.cos(e)*r*k,CZ0+max(-1.35,math.sin(e)*CH)*k
    if e<0 and math.hypot(x,y)<2.6:continue
    PT.append(V((x,y,z+DK)))
nodes=[];par=[]
def nd(p,q):nodes.append(V(p));par.append(q);return len(nodes)-1
t0=nd((0,0,DK),-1);q=t0
for z in(.5,1.0,1.5,1.9):q=nd((.05*z,.03*z,DK+z),q)
LIMBS=[(0.1,2.9,3.1),(1.15,2.3,4.3),(2.2,2.8,3.3),(3.25,3.0,3.0),(4.2,2.0,4.6),(5.25,2.8,3.2),(.6,.7,5.2)]
for a,ro,zo in LIMBS:
    k=q
    for i in range(1,8):
        f=i/7;rad=ro*(f**.85)+.25*f;zz=DK+1.9+(zo-1.9)*(f**1.5 if ro>1 else f)+.0;aa=a+.18*math.sin(f*3+a);k=nd((math.cos(aa)*rad+.08*math.sin(f*7+a),math.sin(aa)*rad+.08*math.cos(f*6+a),zz),k)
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
for i in range(N-1,-1,-1):R[i]=max(.016,sum(R[c]**2.25 for c in ch[i])**(1/2.25)) if ch[i] else .016
mx=R[4];sc_=.95/mx
R=[r*(1+(sc_-1)*sm(.03,.3,r)) for r in R]
R[0]=1.12;R[1]=.80;R[2]=.68;R[3]=.70;R[4]=.74
def chain(i):
    c=[i]
    while ch[c[-1]]:c.append(max(ch[c[-1]],key=lambda k:R[k]))
    return c
seen=set();TW=[]
b.tint=(.33,.285,.215)
start=[0]
while start:
    i=start.pop();c=chain(i)
    for k in c:seen.add(k)
    for k in c:
        for x in ch[k]:
            if x not in seen:start.append(x)
    pts=([nodes[par[i]]] if par[i]>=0 else [])+[nodes[k] for k in c];r=[min(R[c[0]],R[par[i]]*.9)*1.05]+[R[k] for k in c] if par[i]>=0 else [R[k] for k in c]
    if len(pts)<2:continue
    big=max(r)
    if FAR and big<.09:continue
    if big>.05:
        b.tube('bark',pts,r,14 if big>.35 else 8 if big>.12 else 5,cap=False)
    else:
        keep=list(range(0,len(pts)-1,2))+[len(pts)-1];b.tube('bark',[pts[k] for k in keep],[r[k] for k in keep],3,cap=False)
tips=[(nodes[i],(nodes[i]-nodes[par[i]]).normalized()) for i in range(N) if i>60 and R[i]<.045 and (not ch[i] or random.random()<.62)]
print('nodes',N,'tips',len(tips));LN=0;ids=[]
NL=1150 if FAR else 9600;per=NL/len(tips)
for p,d in tips:
    n=int(per)+(random.random()<per%1)
    for k in range(n):
        o=V((p.x,p.y,(p.z-DK-3.2))).normalized();dr=(d*.7+o*.5+V((rr(-1,1),rr(-1,1),rr(-.8,.55)))).normalized();sd=dr.cross(V((rr(-.4,.4),rr(-.4,.4),1))).normalized();up=sd.cross(dr).normalized()
        if up.z<0:up=-up
        q=p-d*rr(0,.22)+dr*rr(.02,.10);l=rr(.27,.41);w=l*rr(.25,.33);g=rr(.75,1.2);b.tint=(.30*g,.40*g,.14*g) if random.random()<.8 else (.42*g,.47*g,.25*g);dp=up*w*.22
        if FAR:l*=2.6;w*=2.9
        vs=[q,q+dr*l*.38+sd*w+dp,q+dr*l*.38-sd*w+dp,q+dr*l*.74+sd*w*.66+dp*.6,q+dr*l*.74-sd*w*.66+dp*.6,q+dr*l]
        if up.dot(sd.cross(dr))<0:pass
        if FAR:b.add('leaf',[vs[0],q+dr*l*.45+sd*w,q+dr*l*.45-sd*w,vs[5]],[(0,2,1),(1,2,3)],[(0,.5),(.45,0),(.45,1),(1,.5)],True);ids+=[random.random()]*4;LN+=1;continue
        b.add('leaf',vs,[(0,2,1),(1,2,4),(1,4,3),(3,4,5)],[(0,.5),(.38,0),(.38,1),(.74,.15),(.74,.85),(1,.5)],True);ids+=[random.random()]*6;LN+=1
print('leaves',LN);np.save('out/tree_id'+FAR+'.npy',np.array(ids,np.float32))
# the square plywood deck people sit on
D=4.3;b.bx('plk',(0,0,DK-.02),(2*D,2*D,.05),tint=(.95,.84,.68))
for s in(-1,1):
    for i in range(4):
        x=-D+D/4+i*D/2;b.bx('plk',(x,s*(D-.02),DK/2),(D/2-.015,.03,DK-.05),tint=(.92*rr(.9,1.05),.80,.63));b.bx('plk',(s*(D-.02),x,DK/2),(.03,D/2-.015,DK-.05),tint=(.92*rr(.9,1.05),.80,.63))
done(b,'tree-of-tenere')
