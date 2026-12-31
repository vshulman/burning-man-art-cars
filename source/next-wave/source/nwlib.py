# shared by the next wave. LOD 0: close-up, 1: near, 2: far. Colours in the piece files are what you see (linear); each surface picture has its own mean colour and is divided out
import os;LOD=int(os.environ.get('LOD','0'));os.environ['FAR']='far' if LOD==2 else ''
from artlib import *
HQ,NEAR,FARL=LOD==0,LOD==1,LOD==2;pick=lambda h,n,f:(h,n,f)[LOD]
MEAN=dict(steel=(.46,.43,.385),iron=(.155,.12,.104),wood=(.306,.252,.19),rope=(.42,.314,.166),cloth=(.5,.5,.5),frame=(.095,.097,.10),paint=(.78,.78,.78),flat=(1,1,1),lhed=(1,1,1),lred=(1,1,1),lamb=(1,1,1),glas=(1,1,1),chrome=(.62,.62,.61),mirr=(.85,.86,.88))
for k_ in MEAN:mm(k_,(1,1,1),.6 if k_ not in('steel','chrome','mirr') else .3,.8 if k_ in('steel','chrome','mirr') else 0)
def cat(P,k):  # smooth curve through the points, any number of values each
    P=[np.array(p,float) for p in P];n=len(P);o=[]
    for i in range(n-1):
        a,p,q,c=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,n-1)]
        for j in range(k):t=j/k;o.append(.5*(2*p+(q-a)*t+(2*a-5*p+4*q-c)*t*t+(3*p-a-3*q+c)*t**3))
    o.append(P[-1]);return o
def vary(c,k=.12):x=rr(1-k,1+k);return tuple(v*x*rr(1-k*.25,1+k*.25) for v in c)
class K(A):
    def add(s,m,*a,**k):
        t=s.tint;s.tint=tuple(min(2,x/y) for x,y in zip(t,MEAN[m]));super().add(m,*a,**k);s.tint=t
    def board(s,m,pts,nrm,w,t,ends=True):  # plank swept along points; nrm: which way its face looks at each point (or one for all); u runs along the grain
        pts=[V(p) for p in pts];k=len(pts);N=nrm if isinstance(nrm,list) else [nrm]*k;ou,ov=random.random()*9,random.random()*9;R=[];L=[0]
        for i,p in enumerate(pts):
            d=(pts[min(i+1,k-1)]-pts[max(i-1,0)]).normalized();n=V(N[i]);n=(n-d*n.dot(d)).normalized();y=n.cross(d);h=w[i] if hasattr(w,'__len__') else w
            R.append([p+y*(-h/2)+n*t/2,p+y*h/2+n*t/2,p+y*h/2-n*t/2,p+y*(-h/2)-n*t/2])
            if i:L.append(L[-1]+(p-pts[i-1]).length)
        q=(0,1,1+0,1);hh=w[0] if hasattr(w,'__len__') else w
        for e,(a,c,wd) in enumerate(((0,1,hh),(1,2,t),(2,3,hh),(3,0,t))):
            if FARL and e in(1,2,3):continue
            if NEAR and e==2 and s.thin:continue
            P=[];U=[]
            for i in range(k):P+=[R[i][a],R[i][c]];U+=[(L[i]+ou,ov+e*.3),(L[i]+ou,ov+e*.3+wd)]
            s.add(m,P,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(k-1)],U,False)
        if ends and not FARL and not(NEAR and s.thin):
            s.add(m,R[0],[(0,1,2,3)],[(0,0),(w0:=.1,0),(w0,t),(0,t)],False);s.add(m,R[-1],[(3,2,1,0)],[(0,0),(.1,0),(.1,t),(0,t)],False)
    thin=False
    def beam(s,m,a,b,w,t=None,n=None):  # straight timber
        a,b=V(a),V(b);d=(b-a).normalized();n=V(n) if n else(V((0,0,1)) if abs(d.z)<.9 else V((1,0,0)))
        if FARL:s.bar(m,a,b,w,t or w,up=n);return
        s.board(m,[a,b],n,w,t or w)
    def rope(s,P,r=.028,sag=0,n=None,m='rope'):
        P=[V(p) for p in P]
        if sag and len(P)==2:k=pick(16,8,3);P=[P[0].lerp(P[1],i/k)-V((0,0,1))*sag*4*(i/k)*(1-i/k) for i in range(k+1)]
        if FARL:
            if r<.03:return
            B.tube(s,m,P,max(r,.045),3,cap=False);return
        s.tube(m,P,r,n or pick(8,4,3),cap=HQ)
    def ball(s,m,c,r,n=None,sq=(1,1,1)):
        n=n or pick(18,10,6);c=V(c);s.grid(m,[[c+V((math.sin(pi*i/n)*math.cos(2*pi*j/n)*sq[0],math.sin(pi*i/n)*math.sin(2*pi*j/n)*sq[1],math.cos(pi*i/n)*sq[2]))*r for j in range(n)] for i in range(n+1)],[[(j/n*6*r,i/n*3*r) for j in range(n)] for i in range(n+1)],close_v=True)
    def ring(s,m,c,ax,R,r,n=None,k=None):
        n=n or pick(28,14,7);k=k or pick(10,6,3);ax=V(ax).normalized();u=ax.orthogonal().normalized();w=ax.cross(u);B.tube(s,m,[V(c)+(u*math.cos(2*pi*i/n)+w*math.sin(2*pi*i/n))*R for i in range(n)],r,k,closed=True)
    def write(s,t,o,x,y,size,depth,m='paint',cx=True):  # raised letters: x reading direction, y up
        if FARL:return
        cu=bpy.data.curves.new('t','FONT');cu.body=t;cu.size=size;cu.extrude=depth/2;cu.align_x='CENTER';cu.align_y='CENTER';cu.resolution_u=pick(3,1,1);ob=bpy.data.objects.new('t',cu);sc.collection.objects.link(ob);me=bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(ob);x=V(x).normalized();y=V(y).normalized();z=x.cross(y);o=V(o)
        for p in me.polygons:
            if NEAR and p.normal.z<.5:continue
            q=[me.vertices[i].co for i in p.vertices];s.add(m,[o+x*v[0]+y*v[1]+z*(v[2]+depth/2) for v in q],[tuple(range(len(q)))],None,False)
def save(name,*parts):  # parts: (builder, 'body') or (builder, 'head'), a part called head... can turn by itself
    e=empty(name)
    for b,n in parts:b.make(n,parent=e)
    t={o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o in sc.objects if o.type=='MESH'};print('TRIS',name,LOD,sum(t.values()),t);bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'out/{name}_{LOD}.blend'))
