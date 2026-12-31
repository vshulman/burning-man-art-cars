# building blocks for the very detailed versions of the art. Blender z is up, one unit is a metre. LOD 0: seen from close by, 1: the detailed version of before, 2: far away
import os,sys,math,random
from artlib import *
from mathutils.geometry import delaunay_2d_cdt,intersect_point_line
LOD=int(os.environ.get('LOD','0'));sg=lambda n:max(5,int(round(n*(1,.45,.22)[LOD])))
random.seed(4)
def hm(n):M[n]=mat(n,(.8,.8,.8))
def fine(P,F,U,N,mx):  # cuts long edges in half until none is longer than mx, so that shading has places to live. Neighbours stay joined
    P=[V(p) for p in P];U=None if U is None else [tuple(u) for u in U];N=None if N is None else [V(n) for n in N]
    if not any((P[f[i]]-P[f[i-1]]).length>mx for f in F for i in range(len(f))):return P,F,U,N
    if U is not None and len(U)!=len(P):return P,F,U,N
    F=[tuple(f) for f in F]
    for _ in range(7):
        mid={};G=[];hit=0
        def cut(a,b):
            k=(a,b) if a<b else (b,a)
            if k in mid:return mid[k]
            if (P[a]-P[b]).length<=mx:return None
            P.append((P[a]+P[b])/2)
            if U is not None:U.append(tuple((x+y)/2 for x,y in zip(U[a],U[b])))
            if N is not None:n=N[a]+N[b];N.append(n.normalized() if n.length>1e-9 else N[a])
            mid[k]=len(P)-1;return mid[k]
        for f in F:
            c=[cut(f[i],f[(i+1)%len(f)]) for i in range(len(f))]
            if not any(x is not None for x in c):G.append(f);continue
            hit=1
            if len(f)==4:
                a,b,d,e=f;w=[x is not None for x in c]
                if w[0] and w[2] and not w[1] and not w[3]:G+=[(a,c[0],c[2],e),(c[0],b,d,c[2])];continue
                if w[1] and w[3] and not w[0] and not w[2]:G+=[(a,b,c[1],c[3]),(c[3],c[1],d,e)];continue
                if all(w):
                    P.append((P[a]+P[b]+P[d]+P[e])/4);o=len(P)-1
                    if U is not None:U.append(tuple(sum(U[q][t] for q in f)/4 for t in range(2)))
                    if N is not None:N.append((N[a]+N[b]+N[d]+N[e]).normalized())
                    G+=[(a,c[0],o,c[3]),(c[0],b,c[1],o),(o,c[1],d,c[2]),(c[3],o,c[2],e)];continue
            if len(f)==3:
                a,b,d=f;x,y,z=c;n=sum(q is not None for q in c)
                if n==3:G+=[(a,x,z),(x,b,y),(z,y,d),(x,y,z)]
                elif n==1:G+=[(a,x,d),(x,b,d)] if x is not None else [(a,b,y),(a,y,d)] if y is not None else [(a,b,z),(z,b,d)]
                else:G+=[(x,b,y),(a,x,y),(a,y,d)] if z is None else [(a,x,z),(x,b,z),(z,b,d)] if y is None else [(z,y,d),(a,b,y),(a,y,z)]
                continue
            r=[]  # more corners: keep the outline with its new points, cut it as a fan from its middle
            for i,q in enumerate(f):
                r.append(q)
                if c[i] is not None:r.append(c[i])
            P.append(sum((P[q] for q in f),V((0,0,0)))/len(f));o=len(P)-1
            if U is not None:U.append(tuple(sum(U[q][t] for q in f)/len(f) for t in range(2)))
            if N is not None:N.append(sum((N[q] for q in f),V((0,0,0))).normalized())
            G+=[(r[i],r[(i+1)%len(r)],o) for i in range(len(r))]
        F=G
        if not hit:break
    return P,F,U,N
class H(A):
    def __init__(s):super().__init__();s.nn={};s.tf=None;s.raw=False;s.pk={};s.pv=(1,1,1,1)  # tf: paints by place, tf(p) gives a tint; pv: four numbers that go with every corner
    def add(s,m,verts,faces,uv=None,smooth=True,normals=None):
        if m not in M:hm(m)
        if LOD<2 and not s.raw:verts,faces,uv,normals=fine(verts,faces,uv,normals,(.32,.8)[LOD])
        o=len(s.p[m][0]) if m in s.p else 0;super().add(m,verts,faces,uv,smooth);k=len(verts)
        if s.tf:s.t[m][-k:]=[tuple(s.tf(V(p))) for p in verts]
        s.pk.setdefault(m,[]).extend(s.pv if isinstance(s.pv,list) else [s.pv]*k)
        if normals is not None:
            R=s.X.to_3x3() if s.X is not None else None
            for i,n in enumerate(normals):s.nn.setdefault(m,{})[o+i]=(R@V(n) if R else V(n)).normalized()
    def make(s,name,parent=None,origin=(0,0,0)):
        obs=super().make(name,parent,origin)
        for ob,m in zip(obs,s.p):
            if any(x!=(1,1,1,1) for x in s.pk[m][:3]):a=ob.data.color_attributes.new('pv','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.array(s.pk[m],np.float32).ravel())
            d=s.nn.get(m)
            if not d:continue
            me=ob.data;n=len(me.loops);vi=np.empty(n,int);me.loops.foreach_get('vertex_index',vi);c=np.empty(n*3,np.float32);me.corner_normals.foreach_get('vector',c);c=c.reshape(-1,3)
            for i,v in enumerate(vi):
                if v in d:c[i]=d[v]
            me.normals_split_custom_set(c.tolist())
        return obs
    # a curved sheet. f(u,v) gives the place, the shading follows the true curve
    def surf(s,m,f,us,vs,uv=None,flip=False,two=0,c=None):  # c: a place behind the sheet, so that it faces away from there
        e=1e-3;P=[];N=[];U=[];us=list(us);vs=list(vs);lu=lv=0
        for i,u in enumerate(us):
            for j,v in enumerate(vs):
                p=V(f(u,v));a=V(f(u+e,v))-V(f(u-e,v));b=V(f(u,v+e))-V(f(u,v-e));n=a.cross(b)
                if n.length<1e-12:n=V(f(u+e,v+e*2)).cross(p)
                n=n.normalized()*(-1 if flip else 1);P.append(p);N.append(n)
        if c is not None and sum((p-V(c)).dot(n) for p,n in zip(P,N))<0:N=[-n for n in N];flip=not flip
        # texture runs in metres along both directions
        k=len(vs);cu=[0];cv=[0];jm=k//2;im=len(us)//2
        for i in range(1,len(us)):cu.append(cu[-1]+(P[i*k+jm]-P[(i-1)*k+jm]).length)
        for j in range(1,k):cv.append(cv[-1]+(P[im*k+j]-P[im*k+j-1]).length)
        ou,ov=random.random()*3,random.random()*3;U=[(uv(us[i],vs[j]) if uv else (cv[j]+ou,cu[i]+ov)) for i in range(len(us)) for j in range(k)]
        F=[]
        for i in range(len(us)-1):
            for j in range(k-1):
                q=(i*k+j,(i+1)*k+j,(i+1)*k+j+1,i*k+j+1);F.append(q[::-1] if flip else q)
        s.add(m,P,F,U,True,N)
        if two:s.add(m,[p-n*two for p,n in zip(P,N)],[f[::-1] for f in F],U,True,[-n for n in N])
    # a flat drawing (x,y) with holes and coloured zones, laid over a curved shape f(x,y). zones: [(tint, test(x,y))], lines: extra edges [(a,b)] that zones follow
    def panel(s,m,f,outer,holes=(),zones=None,lines=(),step=.16,flip=False,two=0,two_m=None,two_tint=None):
        step=step*(1,2,9)[LOD];pts=[];ed=[]
        def loop(L):
            o=len(pts);L=[V((*q,)) for q in L];R=[]
            for i,a in enumerate(L):
                b=L[(i+1)%len(L)];n=max(1,int((b-a).length/step))
                for k in range(n):R.append(a.lerp(b,k/n))
            pts.extend(R);n=len(R);ed.extend((o+i,o+(i+1)%n) for i in range(n))
        loop(outer)
        for h in holes:loop(h)
        for a,b in lines:
            a,b=V(a),V(b);n=max(1,int((b-a).length/step));o=len(pts);pts.extend(a.lerp(b,k/n) for k in range(n+1));ed.extend((o+k,o+k+1) for k in range(n))
        def ins(p,L):
            c=False;n=len(L)
            for i in range(n):
                a,b=L[i],L[(i+1)%n]
                if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]:c=not c
            return c
        xs=[p[0] for p in outer];ys=[p[1] for p in outer];B=list(pts)
        y=min(ys)+step*.5
        while y<max(ys):
            x=min(xs)+step*.5
            while x<max(xs):
                q=V((x,y))
                if ins(q,outer) and not any(ins(q,h) for h in holes) and min((q-p).length for p in B)>step*.45:pts.append(q)
                x+=step
            y+=step
        vs,_,fs,*_=delaunay_2d_cdt(pts,ed,[],0,1e-5);e=1e-3;G={}
        for t in fs:
            c=sum((vs[i] for i in t),V((0,0)))/3
            if not ins(c,outer) or any(ins(c,h) for h in holes):continue
            z=next((k for k,(tt,te) in enumerate(zones) if te(*c)),None) if zones else None;G.setdefault(z,[]).append(t)
        t0=s.tint;ou,ov=random.random()*3,random.random()*3
        for z,T in G.items():
            ix={};P=[];N=[];U=[]
            for t in T:
                for i in t:
                    if i in ix:continue
                    ix[i]=len(P);x,y=vs[i];p=V(f(x,y));n=(V(f(x+e,y))-V(f(x-e,y))).cross(V(f(x,y+e))-V(f(x,y-e))).normalized()*(-1 if flip else 1);P.append(p);N.append(n);U.append((x+ou,y+ov))
            F=[]
            for t in T:
                q=[ix[i] for i in t];n=(P[q[1]]-P[q[0]]).cross(P[q[2]]-P[q[0]]);F.append(tuple(q) if n.dot(N[q[0]])>0 else tuple(q[::-1]))
            s.tint=zones[z][0] if z is not None else t0;s.add(m,P,F,U,True,N)
            if two:
                s.tint=two_tint or s.tint;s.add(two_m or m,[p-n*two for p,n in zip(P,N)],[q[::-1] for q in F],U,True,[-n for n in N])
        s.tint=t0
    def bar(s,m,a,b,w,h=None,tint=None,up=(0,0,1)):s.rbar(m,a,b,w,h,tint,up,.002)
    def lathe(s,m,o,ax,prof,n=24,ref=None,sharp=35):  # turned shape. Corners sharper than `sharp` degrees stay crisp
        n=sg(n);ax=V(ax).normalized();u=ax.orthogonal().normalized() if ref is None else V(ref);w=ax.cross(u);o=V(o);prof=[V(p) for p in prof];S=[prof[i+1]-prof[i] for i in range(len(prof)-1)];L=0;Rm=max(p[1] for p in prof)
        nr=[V((-d[1],d[0])).normalized() if d.length>1e-9 else V((0,1)) for d in S]
        for i,d in enumerate(S):
            if d.length<1e-9:continue
            a=nr[i];b=nr[i]
            if i and a.dot(nr[i-1])>math.cos(math.radians(sharp)):a=(a+nr[i-1]).normalized()
            if i<len(S)-1 and b.dot(nr[i+1])>math.cos(math.radians(sharp)):b=(b+nr[i+1]).normalized()
            P=[];N=[];U=[]
            for j in range(n+1):
                c_,s_=math.cos(2*pi*j/n),math.sin(2*pi*j/n);r=u*c_+w*s_
                for q,nn,l in((prof[i],a,L),(prof[i+1],b,L+d.length)):P.append(o+ax*q[0]+r*q[1]);N.append(ax*nn[0]+r*nn[1]);U.append((j/n*2*pi*Rm,l))
            F=[]
            for j in range(n):
                q=(j*2,j*2+2,j*2+3,j*2+1);A,B_,C_=P[q[0]],P[q[1]],P[q[2]]
                k=[t for t in((q[0],q[1],q[2]),(q[0],q[2],q[3])) if (P[t[1]]-P[t[0]]).cross(P[t[2]]-P[t[0]]).length>1e-9]
                for t in k:nf=(P[t[1]]-P[t[0]]).cross(P[t[2]]-P[t[0]]);F.append(t if nf.dot(N[t[0]]+N[t[2]])>0 else t[::-1])
            s.add(m,P,F,U,True,N);L+=d.length
    def tube(s,m,pts,r,n=10,closed=False,cap=True,uvs=1):
        q=max(r) if hasattr(r,'__len__') else r
        if LOD and q<(0,.012,.05)[LOD]:return
        n=max(3,sg(n));pts=[V(p) for p in pts]
        if LOD==2 and len(pts)>6:pts=pts[::3]+([] if closed else [pts[-1]]);r=r if not hasattr(r,'__len__') else q
        B.tube(s,m,pts,r,n,closed,cap,uvs)
    def rbox(s,m,c,sz,R=None,tint=None,bev=.012):
        if tint is not None:s.tint=tint
        R=R or Matrix.Identity(3);c=V(c);k=max(range(3),key=lambda i:sz[i]);L=sz[k]/2;n=max(1,int(sz[k]/(.34,.8,9)[LOD]))
        if LOD and n==1:return s.bx(m,c,sz,R)
        # swept along its longest side, with bevelled edges and enough cuts for the soft shading
        i,j=(k+1)%3,(k+2)%3;x,y=sz[i]/2,sz[j]/2;q=min(bev,x*.9,y*.9,L*.9) if not LOD else 0
        O=[(x-q,-y),(x,-y+q),(x,y-q),(x-q,y),(-x+q,y),(-x,y-q),(-x,-y+q),(-x+q,-y)] if q else [(x,-y),(x,y),(-x,y),(-x,-y)];h=len(O);ou,ov=random.random()*3,random.random()*3
        rg=([(-L,1)] if q else [])+[(t,0) for t in lin(-L+q,L-q,n)]+([(L,1)] if q else []);P=[];F=[];U=[]
        def at(t,sh,e):v=[0,0,0];v[k]=t;f=lambda a,h_:a*(1-q*sh/h_);v[i],v[j]=f(O[e][0],x),f(O[e][1],y);return c+R@V(v)
        cu=[0]
        for e in range(h):cu.append(cu[-1]+math.dist(O[e],O[(e+1)%h]))
        for e in range(h):
            o=len(P)
            for t,sh in rg:P+=[at(t,sh,e),at(t,sh,(e+1)%h)];U+=[(cu[e]+ou,t+ov),(cu[e+1]+ou,t+ov)]
            F+=[(o+2*g,o+2*g+1,o+2*g+3,o+2*g+2) for g in range(len(rg)-1)]
        for t,d in((-L,-1),(L,1)):o=len(P);P+=[at(t,1 if q else 0,e) for e in range(h)];U+=[(O[e][0]+ou,O[e][1]+ov) for e in range(h)];F.append(tuple(range(o,o+h)) if d>0 else tuple(range(o+h-1,o-1,-1)))
        s.add(m,P,F,U,False)
    def rbar(s,m,a,b,w,h=None,tint=None,up=(0,0,1),bev=.01):
        a,b=V(a),V(b);d=b-a;l=d.length;x=d/l;u=V(up)
        if abs(x.dot(u))>.98:u=V((1,0,0))
        y=u.cross(x).normalized();z=x.cross(y);s.rbox(m,(a+b)/2,(l,w,h or w),Matrix((x,y,z)).transposed(),tint,bev)
    def dome(s,m,p,n,r,h=None,k=6):  # rivet or bolt head
        if LOD:return
        h=h or r*.7;n=V(n).normalized();u=n.orthogonal().normalized();w=n.cross(u);p=V(p);P=[p+n*h];N=[n]
        for rr,hh,t in((.72,.62,.6),(1,0,.0)):
            for j in range(k):d=u*math.cos(2*pi*j/k)+w*math.sin(2*pi*j/k);P.append(p+d*r*rr+n*h*hh);N.append(d*(1-t)+n*t)
        s.add(m,P,[(0,1+j,1+(j+1)%k) for j in range(k)]+[(1+j,1+k+j,1+k+(j+1)%k,1+(j+1)%k) for j in range(k)],None,True,N)
    def bolt(s,m,p,n,r=.014,h=.012):
        if LOD:return
        s.lathe(m,p,n,[(0,r),(h,r),(h,0)],6)
    def text(s,m,t,o,x,y,size,depth,tint=None,ex=.0,sx=1):  # raised letters. x: reading direction, y: up, on the face x cross y
        if LOD>1:return
        if tint is not None:s.tint=tint
        cu=bpy.data.curves.new('t','FONT');cu.body=t;cu.size=size;cu.extrude=depth/2;cu.offset=ex;cu.align_x='CENTER';cu.align_y='CENTER';cu.resolution_u=2;ob=bpy.data.objects.new('t',cu);sc.collection.objects.link(ob);me=bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(ob)
        x=V(x).normalized();y=V(y).normalized();z=x.cross(y);o=V(o)
        for p in me.polygons:
            vs=[me.vertices[i].co for i in p.vertices];s.add(m,[o+x*v[0]*sx+y*v[1]+z*(v[2]+depth/2) for v in vs],[tuple(range(len(vs)))],None,False)
def rrect(x0,y0,x1,y1,r,n=5):  # rounded rectangle, counter-clockwise
    r=r if hasattr(r,'__len__') else [r]*4;o=[];n=(n,2,1)[LOD]
    for (cx,cy,a0),q in zip(((x1,y0,-90),(x1,y1,0),(x0,y1,90),(x0,y0,180)),r):
        kx=cx-q if cx==x1 else cx+q;ky=cy-q if cy==y1 else cy+q
        for i in range(n+1):a=math.radians(a0+90*i/n);o.append((kx+q*math.cos(a),ky+q*math.sin(a)))
    return o
def rpoly(P,r,n=5):  # any polygon with its corners rounded
    o=[];k=len(P);n=(n,2,1)[LOD];r=r if hasattr(r,'__len__') else [r]*k
    for i in range(k):
        p,a,b=V(P[i]),V(P[i-1]),V(P[(i+1)%k]);d1=(a-p).normalized();d2=(b-p).normalized();q=min(r[i],(a-p).length*.45,(b-p).length*.45)
        for t in range(n+1):t/=n;o.append(tuple((p+d1*q)*(1-t)**2+p*2*t*(1-t)+(p+d2*q)*t*t))
    return o
lin=lambda a,b,n:[a+(b-a)*i/n for i in range(n+1)]
def hdone(b,name):
    e=empty(name);b.make(name,parent=e);t=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in sc.objects if o.type=='MESH');print('TRIS',name,LOD,t,{o.name.split('_',1)[-1]:len(o.data.polygons) for o in sc.objects if o.type=='MESH'});bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'out/{name}_{LOD}.blend'))
