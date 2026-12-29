import bpy, math, numpy as np, sys, random
from mathutils import Vector as V, Matrix, Quaternion
random.seed(3); pi=math.pi
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
# ---------- materials
def img(n,data=False):
    i=bpy.data.images.load(f'//tex/{n}' if False else f'/root/work/tex/{n}' if False else __import__('os').path.abspath('tex/'+n)); 
    if data:i.colorspace_settings.name='Non-Color'
    return i
def mat(name,col=(.8,.8,.8),rough=.5,metal=0,tex=None,nor=None,orm=None,emit=None,alpha=False,ns=1):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; L=nt.links.new
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if tex:
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=img(tex); L(t.outputs[0],b.inputs['Base Color'])
        if alpha:
            r=nt.nodes.new('ShaderNodeMath'); r.operation='GREATER_THAN'; r.inputs[1].default_value=.5; L(t.outputs[1],r.inputs[0]); L(r.outputs[0],b.inputs['Alpha'])
    if orm:
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=img(orm,1); s=nt.nodes.new('ShaderNodeSeparateColor'); L(t.outputs[0],s.inputs[0]); L(s.outputs[1],b.inputs['Roughness']); L(s.outputs[2],b.inputs['Metallic'])
    if nor:
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=img(nor,1); n=nt.nodes.new('ShaderNodeNormalMap'); n.inputs[0].default_value=ns; L(t.outputs[0],n.inputs[1]); L(n.outputs[0],b.inputs['Normal'])
    if emit: b.inputs['Emission Color'].default_value=(*emit,1); b.inputs['Emission Strength'].default_value=1
    return m
M={
 'copper':mat('copper',tex='copper_c.jpg',orm='copper_orm.jpg',nor='copper_n.jpg'),
 'perf':mat('perf',tex='perf_c.png',orm='copper_orm.jpg',alpha=True),
 'scale':mat('scale',tex='scale_c.jpg',orm='scale_orm.jpg',nor='scale_n.jpg'),
 'black':mat('black',(.018,.016,.015),.42,.75),
 'brass':mat('brass',(.78,.52,.2),.26,1),
 'pipe':mat('pipe',(.72,.33,.18),.3,1),
 'chrome':mat('chrome',(.75,.75,.74),.12,1),
 'rubber':mat('rubber',(.03,.028,.026),.88,0),
 'leather':mat('leather',(.16,.022,.016),.46,0,nor='leather_n.jpg'),
 'strap':mat('strap',(.09,.04,.02),.6,0),
 'floor':mat('floor',(.10,.055,.03),.7,0),
 'glass':mat('glass',(.9,.85,.7),.08,0),
 'knob':mat('knob',(.9,.9,.9),.2,0,emit=(1,1,1)),
 'lamp':mat('lamp',(1,.8,.5),.3,0,emit=(1,.6,.25)),
 'tail':mat('tail',(.4,.01,.01),.3,0,emit=(1,.05,.02)),
}
# ---------- mesh builder
class B:
    def __init__(s): s.p={}
    def add(s,m,verts,faces,uv=None,smooth=True):
        q=s.p.setdefault(m,[[],[],[],[]]); o=len(q[0]); q[0]+= [tuple(v) for v in verts]
        if uv is None: uv=[(v[0]*.8+v[1]*.8,v[2]*.8) for v in verts]
        q[2]+=[tuple(u) for u in uv]
        for f in faces: q[1].append(tuple(i+o for i in f)); q[3].append(smooth)
    def grid(s,m,P,uv=None,close_u=False,close_v=False,flip=False,smooth=True,mask=None):
        nu,nv=len(P),len(P[0]); vs=[v for r in P for v in r]; fs=[]
        for i in range(nu-(0 if close_u else 1)):
            for j in range(nv-(0 if close_v else 1)):
                if mask and not mask(i,j): continue
                a,b,c,d=i*nv+j,((i+1)%nu)*nv+j,((i+1)%nu)*nv+(j+1)%nv,i*nv+(j+1)%nv
                fs.append((a,d,c,b) if flip else (a,b,c,d))
        s.add(m,vs,fs,[u for r in uv for u in r] if uv else None,smooth)
    def tube(s,m,pts,r,n=10,closed=False,cap=True,uvs=1):
        pts=[V(p) for p in pts]; k=len(pts); rs=r if hasattr(r,'__len__') else [r]*k; up=None; P=[];UV=[];l=0
        for i,p in enumerate(pts):
            t=(pts[(i+1)%k]-pts[i-1]) if closed else (pts[min(i+1,k-1)]-pts[max(i-1,0)]); t.normalize()
            if up is None: up=t.orthogonal().normalized()
            up=(up-t*up.dot(t)).normalized(); sd=t.cross(up)
            if i:l+=(p-pts[i-1]).length
            P.append([p+(up*math.cos(2*pi*j/n)+sd*math.sin(2*pi*j/n))*rs[i] for j in range(n)]); UV.append([(l*uvs,j/n*.2) for j in range(n)])
        s.grid(m,P,UV,close_u=closed,close_v=True)
        if cap and not closed: s.add(m,P[0],[tuple(range(n))],smooth=False); s.add(m,P[-1],[tuple(reversed(range(n)))],smooth=False)
    def lathe(s,m,o,ax,prof,n=24,ref=None):
        ax=V(ax).normalized(); u=ax.orthogonal().normalized() if ref is None else V(ref); w=ax.cross(u)
        s.grid(m,[[V(o)+ax*h+(u*math.cos(2*pi*j/n)+w*math.sin(2*pi*j/n))*r for h,r in prof] for j in range(n)],[[(j/n,h) for h,r in prof] for j in range(n)],close_u=True)
    def box(s,m,c,sz,rot=None,bev=.012):
        x,y,z=[a/2 for a in sz]; b=min(bev,x*.9,y*.9,z*.9); R=rot or Matrix.Identity(3); c=V(c)
        vs=[];ix={}
        for sx in(-1,1):
            for sy in(-1,1):
                for sz_ in(-1,1):
                    for a,v in enumerate([(x,y-b,z-b),(x-b,y,z-b),(x-b,y-b,z)]):
                        ix[(sx,sy,sz_,a)]=len(vs); vs.append(c+R@V((sx*v[0],sy*v[1],sz_*v[2])))
        fs=[]
        for a in range(3):
            o=[k for k in range(3) if k!=a]
            for sg in(-1,1):
                q=[]
                for p,r in((-1,-1),(1,-1),(1,1),(-1,1)):
                    k=[0,0,0];k[a]=sg;k[o[0]]=p;k[o[1]]=r;q.append(ix[(*k,a)])
                fs.append(tuple(q))
        for a in range(3):
            o=[k for k in range(3) if k!=a]
            for p in(-1,1):
                for r in(-1,1):
                    def K(e,ax): k=[0,0,0];k[a]=e;k[o[0]]=p;k[o[1]]=r;return ix[(*k,ax)]
                    fs.append((K(-1,o[0]),K(1,o[0]),K(1,o[1]),K(-1,o[1])))
        for k in[(i,j,l) for i in(-1,1) for j in(-1,1) for l in(-1,1)]: fs.append(tuple(ix[(*k,a)] for a in range(3)))
        # orient outward
        F=[]
        for f in fs:
            p=[V(vs[i]) for i in f]; n=(p[1]-p[0]).cross(p[2]-p[0]); F.append(f if n.dot(sum(p,V())/len(p)-c)>0 else f[::-1])
        s.add(m,vs,F,smooth=False)
    def rivet(s,m,p,n,r=.011):
        n=V(n).normalized(); u=n.orthogonal().normalized(); w=n.cross(u); p=V(p)
        vs=[p+n*r*.75]; 
        for rr,h in((.66,.55),(1,0)): vs+=[p+n*r*h+(u*math.cos(j*pi/3)+w*math.sin(j*pi/3))*r*rr for j in range(6)]
        s.add(m,vs,[(0,1+j,1+(j+1)%6) for j in range(6)]+[(1+j,7+j,7+(j+1)%6,1+(j+1)%6) for j in range(6)])
    def torus(s,m,c,ax,R,r,n=28,k=8):
        ax=V(ax).normalized();u=ax.orthogonal().normalized();w=ax.cross(u)
        s.tube(m,[V(c)+(u*math.cos(2*pi*i/n)+w*math.sin(2*pi*i/n))*R for i in range(n)],r,k,closed=True)
    def make(s,name,parent=None,origin=(0,0,0)):
        obs=[]
        for m,(v,f,uv,sm) in s.p.items():
            me=bpy.data.meshes.new(name+'_'+m); o=V(origin); me.from_pydata([V(x)-o for x in v],[],f); me.materials.append(M[m])
            l=me.uv_layers.new(name='UVMap'); vi=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',vi); l.data.foreach_set('uv',np.array(uv)[vi].ravel())
            me.polygons.foreach_set('use_smooth',sm); me.update()
            ob=bpy.data.objects.new(name+'_'+m,me); sc.collection.objects.link(ob)
            ob.parent=parent; 
            if parent is None: ob.location=o
            obs.append(ob)
        return obs
def cat(pts,n):  # catmull through tuples of any dim
    p=np.array(pts,float); p=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); out=[]
    for i in range(1,len(p)-2):
        for t in np.linspace(0,1,n,endpoint=False):
            a,b,c,d=p[i-1:i+3]; out.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    out.append(p[-2]); return np.array(out)
def sm(a,b,x): t=max(0,min(1,(x-a)/(b-a))); return t*t*(3-2*t)
b=B()
# ---------- shell: golden spiral, r grows by phi every quarter turn
PHI=(1+5**.5)/2; g=math.log(PHI)/(pi/2); R=2.23; C=V((-.55,0,1.10)); A0=math.radians(33); TW=2*pi
rad=lambda s:R*math.exp(-g*s)
def Fl(r): return .70+.17*(1-r/R)
def H(s,t):
    ro=rad(s);ri=rad(s+TW);r=ri+(ro-ri)*t
    if s<TW:
        W=.93-.05*sm(0,3,s); e=Fl(ro)*sm(5.0,TW,s); t0=.40
        fi=Fl(ri); W=max(W-.10*sm(3.5,TW,s),fi+.02)
        if t<t0: return fi+(W-fi)*math.sin(pi/2*t/t0)
        q=(t-t0)/(1-t0); return e+(W-e)*max(0,1-q**2.5)**(1/2.5)
    f=Fl(r); return f+.075*min(1,(ro-ri)/.3)*max(0,math.sin(pi*t))**.7
def P(s,t,sd,off=0):
    ro=rad(s);ri=rad(s+TW);r=ri+(ro-ri)*t; a=A0+s
    p=C+V((r*math.cos(a),sd*H(s,t),r*math.sin(a)))
    if off:
        n=N(s,t,sd); p+=n*off
    return p
def N(s,t,sd):
    e=1e-3; t1=min(t,1-2e-3)
    ds=P(s+e,t1,sd)-P(s-e,t1,sd); dt=P(s,min(t1+e,1),sd)-P(s,max(t1-e,0),sd); n=ds.cross(dt)
    ref=V((0,sd,0))*.6+(V((math.cos(A0+s),0,math.sin(A0+s))) if t>.4 else V((0,0,0)))
    if t>.998 and s<5: return V((math.cos(A0+s),0,math.sin(A0+s)))
    n.normalize(); return n if n.dot(ref)>0 else -n
Tn=lambda q:q  # t samples
RING=math.radians(15); nr=int((TW*2.55)/RING)
bands=[0,.30,.70,1]
def tq(a,c,n): # finer near the outer rim where the section curls over
    x=np.linspace(0,1,n); 
    if c==1: x=np.sin(x*pi/2)
    return a+(c-a)*x
for sd in(1,-1):
    for k in range(nr):
        s0,s1=k*RING,(k+1)*RING; w1=s0<TW-1e-6
        for bi in range(3):
            if not w1 and bi==0: ts=np.linspace(0,1,9 if s0<TW*1.7 else 6)
            elif not w1: continue
            else: ts=tq(bands[bi],bands[bi+1],[6,8,14][bi])
            ns=7 if w1 else 5
            perf=(w1 and bi==1 and 1<=k<=9) or (not w1 and k<nr-14)
            ou,ov=random.random(),random.random(); rot=random.random()<.5; G=[];U=[]
            sc_=.75 if not perf else 1.9
            for i in range(ns):
                s=s0+(s1-s0)*i/(ns-1); row=[];ur=[]; l=0;pv=None
                for j,t in enumerate(ts):
                    pf=.011*math.sin(pi*i/(ns-1))*math.sin(pi*min(1,max(0,j/(len(ts)-1))))*min(1,rad(s)/1.0)
                    p=P(s,t,sd,pf) if pf>1e-5 else P(s,t,sd)
                    if pv is not None:l+=(p-pv).length
                    pv=p; row.append(p); a,c=(s-s0)*(rad(s)*.6),l; ur.append(((c if rot else a)*sc_+ou,(a if rot else c)*sc_+ov))
                G.append(row);U.append(ur)
            b.grid('perf' if perf else 'copper',G,U,flip=sd>0)
# underside strip where the last quarter whorl leaves the outer rim open
G=[[P(s,1,1),P(s,1,-1)] for s in np.linspace(4.9,TW,16)]; b.grid('copper',G)
# ribbon along a path on the shell
def ribbon(m,f,n,w,th,sd,rv=0,rr=.010):
    pts=[f(i/(n-1)) for i in range(n)]; G=[];acc=0;pv=None
    Ps=[P(s,t,sd) for s,t in pts]; Ns=[N(s,t,sd) for s,t in pts]
    for i in range(n):
        T=(Ps[min(i+1,n-1)]-Ps[max(i-1,0)]).normalized(); S=T.cross(Ns[i]).normalized(); p=Ps[i];nn=Ns[i]
        G.append([p-S*w/2-nn*.004,p-S*w/2+nn*th,p-S*(w/2-.004)+nn*(th+.003),p+S*(w/2-.004)+nn*(th+.003),p+S*w/2+nn*th,p+S*w/2-nn*.004])
    b.grid(m,G,flip=True)
    if rv:
        nxt=rv/2
        for i in range(1,n):
            d=(Ps[i]-Ps[i-1]).length
            while acc+d>=nxt:
                q=(nxt-acc)/d; b.rivet(m,Ps[i-1].lerp(Ps[i],q)+Ns[i].normalized()*(th+.002),Ns[i-1].lerp(Ns[i],q),rr); nxt+=rv
            acc+=d
for sd in(1,-1):
    for k in range(1,nr+1):
        s=k*RING; w1=s<TW-1e-6; sc_=max(.35,min(1,rad(s)/1.1))
        ribbon('black',lambda q:(s,math.sin(q*pi/2) if w1 else q),40 if w1 else 14,.052*sc_,.012*sc_+.002,sd,rv=.085*max(.5,sc_),rr=.0115*max(.5,sc_))
    for t in(.30,.70): ribbon('black',lambda q:(q*(TW-.05),t),120,.030,.007,sd)
    b.tube('black',[P(s,0,sd,.012) for s in np.linspace(0,TW*1.55,150)],[.024*max(.3,min(1,rad(s)/1.2)) for s in np.linspace(0,TW*1.55,150)],8)
ribbon('black',lambda q:(q*4.9,1.0),110,.06,.013,1,rv=.09)
# aperture lip
ts=np.sin(np.linspace(0,pi/2,30)); lip=[P(0,t,1) for t in ts]+[P(0,t,-1) for t in ts[::-1][1:]]; b.tube('black',lip,.034,12); 
for t in ts[2:-1:2]:
    for sd in(1,-1): b.rivet('brass',P(0,t,sd,.034),N(0,t,sd),.013)
# umbilicus boss
for sd in(1,-1):
    s=TW*2.55; c=C+V((0,sd*(Fl(0)+.0),0)); b.lathe('brass',c,(0,sd,0),[(-.02,.055),(.02,.05),(.04,.03),(.047,0.0005)],20)
# porthole on the left (door) and matching one on the right
for sd in(1,-1):
    s,t=.62,.36; p=P(s,t,sd);n=N(s,t,sd); b.torus('brass',p+n*.02,n,.17,.022,32,10); b.lathe('glass',p+n*.012,n,[(0,.165),(.012,.1),(.016,.0005)],28)
    u=n.orthogonal().normalized();w=n.cross(u)
    for j in range(10): b.rivet('brass',p+n*.036+(u*math.cos(j*pi/5)+w*math.sin(j*pi/5))*.17,n,.012)
# door outline and hinge straps, left side
def onside(s,t): return (s,t)
ds=[(.12,.10),(.12,.52),(.20,.60),(1.0,.60),(1.08,.52),(1.08,.10)]
path=[]
for a,c in zip(ds,ds[1:]):
    path+=[P(a[0]+(c[0]-a[0])*q,a[1]+(c[1]-a[1])*q,1,.014) for q in np.linspace(0,1,14,endpoint=False)]
b.tube('black',path+[P(*ds[-1],1,.014)],.012,6)
for t in(.17,.53): ribbon('brass',lambda q:(.1+q*.55,t),16,.045,.014,1,rv=.07)
h=P(1.0,.36,1,.05); b.tube('brass',[P(1.0,.30,1,.01),P(1.0,.31,1,.055),P(1.0,.41,1,.055),P(1.0,.42,1,.01)],.011,8)
# ---------- body: scaled hull, neck and head swept along one spine  (x,z,halfwidth,halfheight)
SP=cat([(-2.30,.38,.03,.02),(-2.02,.43,.19,.10),(-1.5,.53,.42,.21),(-.8,.60,.56,.29),(0,.62,.60,.33),(.65,.64,.58,.36),(1.12,.78,.46,.42),(1.46,1.06,.33,.34),(1.68,1.42,.255,.265),(1.86,1.74,.235,.235),(2.08,1.95,.27,.245),(2.30,1.98,.235,.205),(2.43,1.94,.11,.10)],10)
ns=len(SP); L=[0]
for i in range(1,ns): L.append(L[-1]+math.hypot(*(SP[i]-SP[i-1])[:2]))
def spine(l):
    x=[np.interp(l,L,SP[:,k]) for k in range(4)]; e=.03; a=[np.interp(l+e,L,SP[:,k]) for k in(0,1)]; c=[np.interp(l-e,L,SP[:,k]) for k in(0,1)]
    T=V((a[0]-c[0],0,a[1]-c[1])).normalized(); U=V((-T.z,0,T.x)); return x,T,U
def body(l,a,off=0): # a=0 top, +left
    (x,z,w,h),T,U=spine(l); ca,sa=math.cos(a),math.sin(a); q=2/2.3
    y=math.copysign(abs(sa)**q,sa)*w; u=math.copysign(abs(ca)**q,ca)*h
    flare=1+.18*max(0,-ca)*(1-sm(.9,1.6,x)); p=V((x,y*flare,z))+U*u
    n=(V((0,sa/w,0))+U*(ca/h)).normalized(); return p+n*off,n,T
def cockpit(p,n): return .02<p.x<1.12 and n.z>.25 and abs(p.y)<.50
def inshell(p):
    d=p-C; r=math.hypot(d.x,d.z)
    if r<.05: return True
    a=math.atan2(d.z,d.x); s=(a-A0)%TW
    if r>rad(s): return False
    while r<rad(s+TW): s+=TW
    t=(r-rad(s+TW))/(rad(s)-rad(s+TW)); return abs(p.y)<H(s,t)-.10
nl,na=90,40; ll=np.linspace(0,L[-1],nl); G=[[body(l,2*pi*j/na)[0] for j in range(na)] for l in ll]
def mk(i,j):
    p,n,_=body((ll[i]+ll[min(i+1,nl-1)])/2,2*pi*(j+.5)/na); return not cockpit(p,n)
b.grid('black',G,close_v=True,flip=True,mask=mk)
b.add('black',G[-1],[tuple(range(na))])
nsc=0; l=.05; row=0
while l<L[-1]-.03:
    (x,z,w,h),T,U=spine(l); per=pi*(3*(w+h)-math.sqrt((3*w+h)*(w+3*h))); size=.085+.105*min(1,(w+h)/.8); cnt=max(5,int(per/(size*.80))); 
    for j in range(cnt):
        a=2*pi*(j+.5*(row%2))/cnt; p,n,T=body(l,a)
        if cockpit(p,n) or inshell(p) or (n.z<-.75 and x<1.4): continue
        jit=random.uniform(-.05,.05); S=n.cross(T).normalized(); T2=(T+S*jit).normalized(); S=n.cross(T2)
        hw=size*.54; ln=size*1.25; tilt=random.uniform(.10,.17); cols=[]
        # leaf outline, tip toward the tail
        prof=[(0,.80),(.35,1),(.62,.90),(.84,.58),(1.0,.12)]
        vs=[];uv=[];ou,ov=random.random(),random.random()
        for (u,wd) in prof:
            for v in(-1,-.5,0,.5,1):
                y=v*wd*hw; sag=-(y*y)/(2*max(.12,w*.9)); 
                vs.append(p-T2*(u*ln)+S*y+n*(.010+u*ln*tilt+sag+.006*(1-v*v))); uv.append((u*.22+ou,v*.11+ov))
        nn=5; fs=[(i*nn+k,i*nn+k+1,(i+1)*nn+k+1,(i+1)*nn+k) for i in range(4) for k in range(4)]
        b.add('scale',vs,fs,uv); 
        # thickness lip along the tip
        ed=[0,5,10,15,20,21,22,23,24,19,14,9,4]; e=[V(vs[i]) for i in ed]; b.add('scale',e+[q-n*.006 for q in e],[(i,i+1,i+1+len(e),i+len(e)) for i in range(len(e)-1)],[(ou+i*.02,ov) for i in range(len(e))]*2,smooth=False)
        if size>.12: b.rivet('brass',V(vs[7])-T2*0+n*.002,n,.007)
        nsc+=1
    l+=size*.62; row+=1
print('scales',nsc)
# cockpit coaming
co=[]
for x,y in cat([(.06,.0),(.06,.40),(.25,.48),(.7,.47),(1.02,.38),(1.13,.0),(1.02,-.38),(.7,-.47),(.25,-.48),(.06,-.40),(.06,0)],6)[:-1]:
    z=.93+.14*sm(.7,1.13,x); co.append((x,y,z))
b.tube('strap',co,.030,10,closed=True)
# keel running boards
for sd in(1,-1):
    b.box('floor',(.05,sd*.80,.36),(1.55,.26,.035)); b.tube('black',[(-.72,sd*.93,.36),(.82,sd*.93,.36)],.022,8)
    for x in(-.5,0,.5): b.tube('black',[(x,sd*.5,.33),(x,sd*.92,.34)],.018,6)
# head: brow band, mouth, lower feelers
def ring(l,m,r,off): b.tube(m,[body(l,2*pi*j/32,off)[0] for j in range(32)],r,8,closed=True)
ring(L[-1]-.60,'brass',.014,.022); ring(L[-1]-1.18,'brass',.014,.028)
p,n,T=body(L[-1]-.12,pi,0); b.tube('brass',[body(L[-1]-.09,pi+a,.012)[0] for a in np.linspace(-1.1,1.1,16)],.013,8)
EY={}
for sd in(1,-1):
    f=[(2.30,sd*.10,1.86),(2.42,sd*.17,1.80),(2.45,sd*.23,1.72)]; q=cat(f,6); b.tube('brass',q,np.linspace(.024,.012,len(q)),8); b.lathe('brass',f[-1],(.2,sd*.5,-.7),[(-.018,.004),(-.01,.02),(.008,.022),(.022,.012),(.025,.0005)],12)
    e=cat([(2.06,sd*.10,2.14),(2.10,sd*.16,2.34),(2.12,sd*.27,2.54),(2.18,sd*.37,2.74),(2.27,sd*.42,2.88)],8)
    b.tube('black',e,np.linspace(.040,.024,len(e)),12)
    for i in(2,10,18,26): b.torus('brass',e[i],V(e[i+1])-V(e[i-1]),.042-.0006*i,.010,16,6)
    ax=(V(e[-1])-V(e[-2])).normalized(); ax=(ax+V((0,0,1.2))).normalized(); c=V(e[-1])+ax*.02
    b.lathe('pipe',c,ax,[(-.02,.02),(0,.045),(.03,.085),(.07,.108),(.115,.115),(.118,.108),(.07,.098),(.03,.07),(.012,.03),(.01,.0005)],28)
    b.torus('brass',c+ax*.118,ax,.111,.010,28,8); EY[sd]=c+ax*.12
    # 1/4in copper gas line spiralling up the stalk, globe valve and leather rein
    cl=[]
    for i in range(0,len(e)-1):
        T=(V(e[i+1])-V(e[i])).normalized(); u=T.orthogonal().normalized(); w=T.cross(u); a=i*.55; cl.append(V(e[i])+(u*math.cos(a)+w*math.sin(a))*.052)
    b.tube('pipe',cl,.007,6)
    v0=V((1.98,sd*.13,2.17)); b.lathe('brass',v0,(0,0,1),[(-.05,.02),(-.02,.032),(.02,.032),(.04,.014),(.075,.012),(.078,.0005)],14); b.torus('brass',v0+V((0,0,.08)),(0,0,1),.035,.006,16,6)
    r=cat([tuple(v0+V((-.03,0,.08))),(1.72,sd*.19,1.90),(1.42,sd*.20,1.60),(1.10,sd*.20,1.38),(.80,sd*.16,1.30)],8); S=V((0,1,0))*.013
    b.grid('strap',[[V(q)-S,V(q)+S] for q in r]); b.grid('strap',[[V(q)-S-V((0,0,.003)),V(q)+S-V((0,0,.003))] for q in r],flip=True)
    b.tube('pipe',[body(l,sd*.42,.055)[0] for l in np.linspace(L[-1]-1.55,L[-1]-.42,26)],.0085,6)
# ---------- running gear
WR=.33
WH={'FL':(1.25,.78),'FR':(1.25,-.78),'RL':(-1.15,.78),'RR':(-1.15,-.78)}
for k,(x,y) in WH.items():
    sd=1 if y>0 else -1; arc=np.radians(np.linspace(-8,196,34)); r0=.425; G=[];U=[]
    prof=[(-.20,.0),(-.19,.012),(-.10,.030),(0,.036),(.10,.030),(.17,.008),(.20,-.035),(.205,-.085)]
    for i,a in enumerate(arc):
        G.append([V((x+math.cos(a)*(r0+d),y+sd*o,WR+math.sin(a)*(r0+d)*1.0)) for o,d in prof]); U.append([(i*.045+x,o*.8+y) for o,d in prof])
    b.grid('copper',G,U,flip=sd<0); 
    for o,d,rr in((.205,-.085,.013),(-.20,0,.011)): b.tube('black',[(x+math.cos(a)*(r0+d),y+sd*o,WR+math.sin(a)*(r0+d)) for a in arc],rr,8)
    b.tube('black',[(x+math.cos(a)*(r0+.034),y+sd*.06,WR+math.sin(a)*(r0+.034)) for a in arc],.012,6)
    for a in arc[::2]:
        n=V((math.cos(a),0,math.sin(a))); b.rivet('black',V((x,y+sd*.115,WR))+n*(r0+.028),n+V((0,sd*.25,0)),.012)
        b.rivet('black',V((x,y-sd*.17,WR))+n*(r0+.016),n,.012)
    for a in(.35,pi/2,pi-.35): b.tube('black',[(x+math.cos(a)*(r0-.01),y-sd*.15,WR+math.sin(a)*(r0-.01)),(x+math.cos(a)*.25,y-sd*.35,WR+.06)],.014,6)
    b.tube('black',[(x,0,WR),(x,y-sd*.08,WR)],.035,8)
for sd in(1,-1): b.tube('black',[(-1.9,sd*.36,.30),(1.45,sd*.30,.30)],.035,8)
for z in(.29,.41): b.tube('black',[(1.32,-.62,z),(1.32,.62,z)],.032,10)
b.box('black',(-.1,0,.285),(2.5,.95,.03))
# headlights (1947 International) on the front fenders, tail lamps, exhaust
HL={}
for sd in(1,-1):
    c=V((1.44,sd*.79,.90)); HL[sd]=c+V((.10,0,0))
    b.lathe('black',c,(1,0,0),[(-.20,.0005),(-.19,.03),(-.14,.075),(-.06,.108),(.03,.118),(.055,.120)],28); b.lathe('chrome',c,(1,0,0),[(.045,.122),(.06,.128),(.08,.122),(.085,.108),(.07,.102)],28)
    b.lathe('lamp',c,(1,0,0),[(.072,.104),(.095,.07),(.104,.0005)],24); b.tube('black',[c+V((-.03,0,-.1)),c+V((-.05,0,-.16))],.03,10)
    c=V((-1.60,sd*.80,.58)); b.lathe('brass',c,(-1,0,0),[(-.06,.0005),(-.05,.03),(0,.045),(.03,.047)],16); b.lathe('tail',c,(-1,0,0),[(.028,.043),(.045,.028),(.05,.0005)],16)
    ex=cat([(-1.5,sd*.2,.27),(-1.9,sd*.24,.25),(-2.2,sd*.27,.29),(-2.34,sd*.29,.36)],6); b.tube('chrome',ex,.032,12,cap=False); b.tube('black',ex,.027,12,cap=False)
# ---------- interior: benches, dash, column
def cushion(c,sz,rot=0,nt=6):
    X,Y,Z=sz; Rm=Matrix.Rotation(rot,3,'Y'); G=[]; m_=30;k=8
    for sgn in(1,):
        for i in range(k*2+1):
            u=i/(k*2)*2-1; row=[]
            for j in range(m_+1):
                v=j/m_*2-1; e=(max(0,1-abs(u)**6)*max(0,1-abs(v)**16))**.35; tuft=.5+.5*abs(math.sin((j/m_)*nt*pi))**.4
                row.append(V(c)+Rm@V((u*X/2,v*Y/2,Z*(-.5+e*(.72+.28*tuft)))))
            G.append(row)
    b.grid('leather',G,[[(q.y*2.5,(q.x+q.z)*2.5) for q in r] for r in G],flip=False); b.box('floor',V(c)-Rm@V((0,0,Z*.5+.02)),(X*.98,Y*.98,.05),Rm)
cushion((.30,0,.86),(.42,.86,.16)); cushion((.06,0,1.12),(.46,.86,.14),-1.35)
cushion((-.55,0,.95),(.44,1.05,.16)); cushion((-.80,0,1.22),(.46,1.05,.14),-1.35)
b.box('floor',(.45,0,.60),(1.2,.95,.03)); 
b.box('floor',(1.02,0,1.07),(.05,.78,.16),Matrix.Rotation(-.35,3,'Y'),.02)
for y in(-.24,-.12,0,.24): 
    b.lathe('brass',(.985,y,1.08),(-1,0,.35),[(0,.040),(.018,.042),(.022,.034)],18); b.lathe('glass',(.985,y,1.08),(-1,0,.35),[(.014,.034),(.018,.0005)],16)
b.tube('black',[(1.0,.0+.18,1.0),(.80,.18,1.20)],.02,8)
b.tube('brass',[(.62,-.10,.62),(.60,-.10,.86),(.55,-.10,1.0)],.010,8); b.lathe('brass',(.55,-.10,1.0),(0,0,1),[(-.025,.002),(-.015,.02),(0,.027),(.015,.02),(.025,.0005)],12)
# lanterns hung inside the shell
LN=[(-.10,.0,2.15),(-.85,.0,1.75)]
for x,y,z in LN:
    b.tube('black',[(x,y,z+.30),(x,y,z+.09)],.006,5); b.lathe('brass',(x,y,z),(0,0,1),[(-.10,.0005),(-.10,.05),(-.085,.055),(-.08,.03)],14); b.lathe('lamp',(x,y,z),(0,0,1),[(-.08,.028),(-.04,.046),(.02,.046),(.06,.026)],14); b.lathe('brass',(x,y,z),(0,0,1),[(.055,.05),(.075,.052),(.10,.012),(.11,.0005)],14)
# ---------- palanquin on top
pc=V((-.32,0,2.90)); px,py=1.30,1.02
b.box('floor',pc,(px,py,.03)); 
for i in range(8): b.box('floor',pc+V((-px/2+px*(i+.5)/8,0,.022)),(px/8-.012,py-.02,.018),bev=.004)
def rr(z,ex=0,rc=.14,n=6):
    o=[];X,Y=px/2+ex,py/2+ex
    for cx,cy,a0 in((X-rc,Y-rc,0),(-X+rc,Y-rc,90),(-X+rc,-Y+rc,180),(X-rc,-Y+rc,270)):
        for k in range(n+1): a=math.radians(a0+90*k/n); o.append((pc.x+cx+rc*math.cos(a),cy+rc*math.sin(a),z))
    return o
b.tube('black',rr(pc.z,.02),.024,8,closed=True); top=pc.z+.31
b.tube('brass',rr(top,.0),.017,10,closed=True); b.tube('black',rr(pc.z+.17,.0),.008,6,closed=True)
R0=rr(0,0); 
for i in range(0,len(R0),2):
    x,y,_=R0[i]; b.tube('black',[(x,y,pc.z),(x,y,top)],.010,6)
for sx in(-1,1):
    for sd in(1,-1):
        for u in(.0,.5):
            x=pc.x+sx*(.25+u*.55); y=sd*.42; d=V((x,0,0))-C; 
            z=pc.z-.02
            while not inshell(V((x,y*.8,z-.1))) and z>1.9: z-=.02
            b.tube('black',[(x,y,pc.z),(x,y*.9,z-.12)],.014,6)
for sd in(1,-1):   # straight rails between corners
    for k in range(5):
        x=pc.x-.42+.21*k; b.tube('black',[(x,sd*py/2,pc.z),(x,sd*py/2,top)],.008,6)
# navy spotlight
c=pc+V((px/2-.12,0,.36)); b.tube('black',[c-V((0,0,.34)),c-V((0,0,.12))],.018,8); b.tube('black',[c+V((0,.115,.0)),c+V((0,.115,-.08)),c+V((0,.0,-.13)),c+V((0,-.115,-.08)),c+V((0,-.115,0))],.010,6)
b.lathe('chrome',c,(1,0,0),[(-.13,.0005),(-.12,.05),(-.08,.085),(.06,.10),(.09,.104),(.09,.092)],24); b.lathe('lamp',c,(1,0,0),[(.075,.092),(.08,.0005)],24)
body_obs=b.make('body')
# doorknob LED housings: own object, one mesh per knob index stored in colour later
k=B(); KN=[]
RR=rr(pc.z-.045,.035,n=5); per=[]
pts=[V(p) for p in RR]; tot=sum((pts[(i+1)%len(pts)]-pts[i]).length for i in range(len(pts))); nk=34; d=0;nx=0
for i in range(len(pts)):
    a,c=pts[i],pts[(i+1)%len(pts)]; ln=(c-a).length
    while nx<d+ln-1e-6: KN.append(a.lerp(c,(nx-d)/ln)); nx+=tot/nk
    d+=ln
# continue the string down the aperture lip and along the shell keel
for t in np.linspace(.05,1,15):
    KN.append(P(0,min(1,math.sin(t*pi/2)),1,.05)); KN.append(P(0,min(1,math.sin(t*pi/2)),-1,.05))
for s in np.linspace(1.9,4.4,14): KN.append(P(s,1.,1,.045))
for i,p in enumerate(KN):
    q=k.p.setdefault('knob',[[],[],[],[]]); 
    k.lathe('knob',p,(0,0,-1),[(-.022,.012),(-.012,.022),(.004,.026),(.018,.018),(.026,.0005)],8)
n=len(k.p['knob'][0])//len(KN); k.p['knob'][2]=[((i//n)/len(KN),.5) for i in range(len(k.p['knob'][0]))]
knob_obs=k.make('knobs')
# wheels
def wheel(name,x,y):
    e=bpy.data.objects.new('wheel_'+name,None); sc.collection.objects.link(e); e.location=(x,y,WR); sd=1 if y>0 else -1; w=B(); a=(0,sd,0)
    w.lathe('rubber',(0,0,0),a,[(-.06,.205),(-.082,.225),(-.088,.262),(-.082,.300),(-.066,.322),(-.045,.329),(.045,.329),(.066,.322),(.082,.300),(.088,.262),(.082,.225),(.06,.205)],48)
    for i in range(54): # tread blocks
        t=2*pi*i/54
        for o,ph in((-.045,0),(0,.5),(.045,0)):
            t2=t+ph*2*pi/54; w.box('rubber',(math.cos(t2)*.327,o,math.sin(t2)*.327),(.012,.036,.024),Matrix.Rotation(-t2,3,'Y'),.002)
    w.lathe('black',(0,0,0),a,[(-.07,.212),(-.05,.196),(.0,.190),(.045,.196),(.066,.214),(.070,.208),(.052,.186),(.030,.170),(.020,.120),(.034,.095),(.040,.07)],40)
    w.lathe('chrome',(0,0,0),a,[(.034,.100),(.046,.096),(.066,.066),(.076,.03),(.079,.0005)],32)
    for i in range(5):
        t=2*pi*i/5; w.lathe('chrome',(math.cos(t)*.145,sd*.022,math.sin(t)*.145),a,[(0,.012),(.014,.011),(.018,.0005)],8)
    return w.make('wheel_'+name,parent=e)
wobs=[o for n,(x,y) in WH.items() for o in wheel(n,x,y)]
# steering wheel on its own pivot
st=bpy.data.objects.new('steer',None); sc.collection.objects.link(st); st.location=(.80,.18,1.20); ax=V((-1,0,1)).normalized()
w=B(); w.torus('strap',(0,0,0),(0,0,1),.18,.013,32,8); w.lathe('brass',(0,0,0),(0,0,1),[(-.02,.03),(.015,.035),(.022,.0005)],14)
for i in range(4): t=i*pi/2+.4; w.tube('brass',[(0,0,0),(math.cos(t)*.18,math.sin(t)*.18,0)],.007,6)
st.rotation_mode='QUATERNION'; st.rotation_quaternion=V((0,0,1)).rotation_difference(ax); sobs=w.make('steer',parent=st)
# markers
def emp(n,p): e=bpy.data.objects.new(n,None); sc.collection.objects.link(e); e.location=p
emp('eye_L',EY[1]);emp('eye_R',EY[-1]);emp('head_L',HL[1]);emp('head_R',HL[-1]);emp('spot',c+V((.1,0,0)))
for i,p in enumerate(LN): emp(f'lantern_{i}',p)
allm=[o for o in sc.objects if o.type=='MESH']
# consistent normals where parts are closed, sharp edges by angle
for o in allm:
    for x in bpy.context.selected_objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.shade_smooth_by_angle(angle=math.radians(48),keep_sharp_edges=True)
# ---------- measure
mn=V((9,9,9));mx=-mn; tri=0
dg=bpy.context.evaluated_depsgraph_get(); bpy.context.view_layer.update()
for o in allm:
    for v in o.data.vertices:
        q=o.matrix_world@v.co; mn=V(map(min,mn,q));mx=V(map(max,mx,q))
    t=sum(len(p.vertices)-2 for p in o.data.polygons); tri+=t; print(o.name,len(o.data.vertices),t)
d=mx-mn; print('SIZE L %.2f W %.2f H %.2f (target 4.75 2.03 3.23) min z %.3f x %.2f..%.2f tris %d'%(d.x,d.y,d.z,mn.z,mn.x,mx.x,tri))
bpy.ops.wm.save_as_mainfile(filepath=__import__('os').path.abspath('out/snail_raw.blend'))
