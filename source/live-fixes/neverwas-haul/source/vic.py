# helpers for walls with openings: clapboard, planks, windows, straps
from lib2 import *
M['cloth']=mat('cloth',(1,1,1),.95,0,nor='canvas_n.jpg'); M['win']=mat('win',(.30,.24,.17),.6,0,emit=(1,.58,.22))
Z_=V((0,0,1))
class Wall:
    def __init__(s,p0,p1,flip=False):
        s.p=V((*p0,0)); d=V((*p1,0))-s.p; s.L=d.length; s.d=d/s.L; s.n=s.d.cross(Z_)*(-1 if flip else 1); s.R=Matrix((s.d,s.n,Z_)).transposed()
    def at(s,a,z,o=0): return s.p+s.d*a+s.n*o+Z_*z
def quad(b,m,w,a0,a1,z0,z1,o0=0,o1=None,uv=None):
    o1=o0 if o1 is None else o1; v=[w.at(a0,z0,o0),w.at(a1,z0,o0),w.at(a1,z1,o1),w.at(a0,z1,o1)]
    f=(0,1,2,3) if (v[1]-v[0]).cross(v[3]-v[0]).dot(w.n)>0 else (3,2,1,0); b.add(m,v,[f],uv,smooth=False)
def cut(a0,a1,z,ops,ax=0):
    seg=[(a0,a1)]
    for o in ops:
        lo,hi,p,q=(o[0],o[1],o[2],o[3]) if ax==0 else (o[2],o[3],o[0],o[1])
        if p<z<q: seg=[t for s in seg for t in((s[0],min(s[1],lo)),(max(s[0],hi),s[1])) if t[1]-t[0]>.012]
    return seg
def clap(b,w,z0,z1,ops=(),col=(.80,.74,.62),h=.105,a0=0,a1=None):
    a1=w.L if a1 is None else a1; n=max(1,round((z1-z0)/h)); h=(z1-z0)/n
    for i in range(n):
        for s in cut(a0,a1,z0+(i+.5)*h,ops):
            k=rr(.80,1.05); j=rr(0,.05); b.tint=tuple(c*k-j*.3 for c in col); quad(b,'paint',w,s[0],s[1],z0+i*h,z0+(i+1)*h,.024,.004,[(s[0]*.35+i*.37,z0+i*h),(s[1]*.35+i*.37,z0+i*h),(s[1]*.35+i*.37,z0+i*h+h),(s[0]*.35+i*.37,z0+i*h+h)])
            b.tint=tuple(c*.35 for c in col); quad(b,'paint',w,s[0],s[1],z0+i*h-.001,z0+i*h,.004,.024)
    b.tint=(1,1,1)
def plank(b,w,z0,z1,ops=(),col=(.42,.20,.11),pw=.135):
    n=max(1,round(w.L/pw)); pw=w.L/n
    b.tint=(.05,.03,.02)
    for i in range(n):
        for s in cut(z0,z1,(i+.5)*pw,ops,1):
            k=rr(.6,1.15); g=rr(0,.12); b.tint=tuple(c*k+g*.35 for c in col); o=rr(.012,.02); u=rr(0,9)
            quad(b,'wood',w,i*pw+.004,(i+1)*pw-.004,s[0],s[1],o,None,[(s[0]*.5+u,i*.13),(s[0]*.5+u,i*.13+.12),(s[1]*.5+u,i*.13+.12),(s[1]*.5+u,i*.13)])
            b.tint=(.05,.03,.02); quad(b,'dark',w,i*pw-.004,i*pw+.004,s[0],s[1],.002)
    b.tint=(1,1,1)
def bar(b,m,w,a,z,o,sa,so,sz,bev=.008): b.box(m,w.at(a,z,o),(sa,so,sz),w.R,bev)
def strap(b,w,a0,z0,a1,z1,wd=.09,o=.03,col=(.10,.10,.11),riv=.16):
    b.tint=col; v=abs(a1-a0)<abs(z1-z0); L=max(abs(a1-a0),abs(z1-z0)); bar(b,'steel',w,(a0+a1)/2,(z0+z1)/2,o,wd if v else L,.018,L if v else wd,.004)
    n=int(L/riv); b.tint=tuple(c*1.8 for c in col)
    for i in range(n): t=(i+.5)/n; b.rivet('steel',w.at(a0+(a1-a0)*t,z0+(z1-z0)*t,o+.009),w.n,.014)
    b.tint=(1,1,1)
def arcpts(a,z,wd,h,rise,n=12): # outline of an arched opening, counter clockwise from bottom left
    P=[(a-wd/2,z),(a+wd/2,z)]; zs=z+h-rise
    for i in range(n+1): t=pi*i/n; P.append((a+wd/2*math.cos(t),zs+rise*math.sin(t)))
    return P
def poly(b,m,w,P,o,uv=None):
    v=[w.at(p[0],p[1],o) for p in P]; n=(v[1]-v[0]).cross(v[-1]-v[0]); f=tuple(range(len(P))); b.add(m,v,[f if n.dot(w.n)>0 else f[::-1]],uv or [(p[0],p[1]) for p in P],smooth=False)
def window(b,w,a,z,wd,h,trim=(.44,.33,.30),rise=.12,glass=True,back=.10,sash=True,win=True,case=.075,curt=True,o=.0):
    P=arcpts(a,z,wd,h,rise); 
    if win: # lit room behind, with curtains painted by uv
        poly(b,'win',w,P,o-back,[((p[0]-a)/wd+.5,(p[1]-z)/h) for p in P])
        b.tint=(.10,.08,.07)
        for i in range(len(P)): 
            p,q=P[i],P[(i+1)%len(P)]; b.add('dark',[w.at(*p,o),w.at(*q,o),w.at(*q,o-back),w.at(*p,o-back)],[(0,1,2,3),(3,2,1,0)],smooth=False)
    if glass: poly(b,'glass',w,P,o+.012)
    b.tint=trim; pt=[w.at(p[0],p[1],o+.03) for p in P[1:]]+[w.at(*P[0],o+.03)]
    # casing: flat band around the arch, filled out to the rectangle the siding was cut to
    I=P[1:]+[P[0]]; O=[]
    for i,p in enumerate(I):
        if i==0: O.append((a+wd/2+case,z))
        elif i==len(I)-1: O.append((a-wd/2-case,z))
        else: t=pi*(i-1)/12; r=max(abs(math.cos(t))/(wd/2+case),abs(math.sin(t))/(rise+case)); O.append((a+math.cos(t)/r,z+h-rise+math.sin(t)/r))
    G=[[w.at(p[0],p[1],o+.045) for p in I],[w.at(p[0],p[1],o+.045) for p in O]]; fl=(G[1][3]-G[0][3]).cross(G[0][4]-G[0][3]).dot(w.n)<0
    b.grid('paint',G,flip=fl,smooth=False); b.grid('paint',[[w.at(p[0],p[1],o+.045) for p in O],[w.at(p[0],p[1],o-.0) for p in O]],smooth=False); b.grid('paint',[[w.at(p[0],p[1],o+.045) for p in I],[w.at(p[0],p[1],o-.02) for p in I]],smooth=False)
    b.tint=tuple(c*.8 for c in trim); bar(b,'paint',w,a,z-.03,o+.06,wd+2*case+.06,.13,.055)
    b.tint=tuple(c*.55 for c in trim)
    if sash: bar(b,'paint',w,a,z+h*.48,o+.02,wd,.035,.05); 
    for s in(-1,1): bar(b,'paint',w,a+s*(wd/2-.018),z+(h-rise)/2,o+.02,.036,.03,h-rise)
    bar(b,'paint',w,a,z+.02,o+.02,wd,.03,.04); b.tint=(1,1,1)
    return (a-wd/2-case,a+wd/2+case,z-.03,z+h+case)
def op(a,z,wd,h,case=.075): return (a-wd/2-case+.01,a+wd/2+case-.01,z-.03,z+h+case-.01)
def scroll(b,c,u,v,r,m='black',t=.010,turns=1.6,sg=1):
    P=[c+u*(r*(1-k/22*.8)*math.cos(sg*k/22*turns*2*pi))+v*(r*(1-k/22*.8)*math.sin(sg*k/22*turns*2*pi)) for k in range(23)]; b.tube(m,P,t,5)
def rail(b,p,q,h=.95,step=.13,scr=True):
    p,q=V(p),V(q); d=q-p; L=d.length; u=d/L
    for z in(0.06,h): b.tube('black',[p+Z_*z,q+Z_*z],.018,6)
    n=max(1,round(L/step))
    for i in range(n+1): b.tube('black',[p+d*i/n+Z_*.0,p+d*i/n+Z_*h],.010 if i%n else .018,5)
    if scr:
        k=max(1,int(L/.42))
        for i in range(k):
            c=p+d*(i+.5)/k
            for z,s in((h*.28,1),(h*.60,-1)): scroll(b,c+Z_*z+u*.07,u,Z_,.075,sg=s); scroll(b,c+Z_*z-u*.07,-u,Z_,.075,sg=s)
def crest(b,p,q,col=(.30,.56,.44),step=.10,h=.10):
    p,q=V(p),V(q); d=q-p; n=max(1,round(d.length/step)); b.tint=col
    b.tube('matte',[p,q],.022,6)
    for i in range(n+1): c=p+d*i/n; b.lathe('matte',c,(0,0,1),[(0,.012),(h*.5,.012),(h*.62,.032),(h*.8,.03),(h,.0)],6)
    b.tint=(1,1,1)
def sheet(b,P,seam=.36,col=(.52,.60,.55),m='matte',seams=True):
    # one roof plane given as quad: eave left, eave right, top right, top left
    P=[V(p) for p in P]; n=max(1,round((P[1]-P[0]).length/seam)); N=(P[1]-P[0]).cross(P[3]-P[0]).normalized()
    if N.z<0: N=-N
    for i in range(n):
        a,c=i/n,(i+1)/n; k=rr(.78,1.12); g=rr(-.04,.05); b.tint=(col[0]*k-g,col[1]*k+g*.3,col[2]*k)
        v=[P[0].lerp(P[1],a),P[0].lerp(P[1],c),P[3].lerp(P[2],c),P[3].lerp(P[2],a)]; f=(0,1,2,3) if (v[1]-v[0]).cross(v[3]-v[0]).dot(N)>0 else (3,2,1,0); L=(v[3]-v[0]).length; b.add(m,v,[f],[(a*3,0),(c*3,0),(c*3,L*.6),(a*3,L*.6)],smooth=False)
        if seams and i: b.tint=tuple(q*.9 for q in col); b.tube(m,[v[0]+N*.012,v[3]+N*.012],.012,5,cap=False)
    b.tint=(1,1,1)
def text(body,size,ext=.008,font=None):
    f=bpy.data.curves.new('t','FONT'); f.body=body; f.size=size; f.align_x='CENTER'; f.align_y='CENTER'; f.extrude=ext; f.resolution_u=3
    o=bpy.data.objects.new('t',f); sc.collection.objects.link(o); bpy.context.view_layer.update(); me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); v=[tuple(q.co) for q in me.vertices]; p=[tuple(q.vertices) for q in me.polygons]; bpy.data.objects.remove(o); return v,p
SPT=[(.44,.38,.33),(.40,.345,.30),(.24,.215,.20)]
def spoked(name,x,y,R,W=.13,n=14):
    e=empty('wheel_'+name,(x,y,R)); w=B2(); sd=1 if y>0 else -1; a=(0,sd,0); w.tint=SPT[0]
    w.lathe('steel',(0,0,0),a,[(-W/2,R-.10),(-W/2,R),(W/2,R),(W/2,R-.10),(-W/2,R-.10)],48); w.lathe('steel',(0,0,0),a,[(-.16,.10),(-.16,.17),(-.05,.20),(.05,.20),(.16,.17),(.20,.12),(.21,0)],24)
    w.tint=SPT[2]; w.lathe('steel',(0,0,0),a,[(.20,.09),(.27,.08),(.28,0)],16)
    w.torus('steel',(0,0,0),a,R*.62,.012,40,5)
    for i in range(n):
        t=2*pi*i/n
        for s in(-1,1): w.tint=SPT[1]; w.tube('steel',[(math.cos(t)*.17,s*.12,math.sin(t)*.17),(math.cos(t+.10*s)*(R-.09),s*.02,math.sin(t+.10*s)*(R-.09))],[.026,.017],6)
    for i in range(24): t=2*pi*i/24; w.rivet('steel',(math.cos(t)*(R-.05),sd*W/2,math.sin(t)*(R-.05)),a,.014)
    w.make('wheel_'+name,parent=e); return e
def finish_(name):
    bpy.context.view_layer.update(); print('TRIS',sum(len(p.vertices)-2 for o in sc.objects if o.type=='MESH' for p in o.data.polygons)); bpy.ops.wm.save_as_mainfile(filepath=f'/root/work/out/{name}_raw.blend')
