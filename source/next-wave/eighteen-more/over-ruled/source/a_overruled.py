# Over Ruled (NO DANCING), Cody Smith and Looking Up Arts, 2023. Nine letters, 12 ft high, 8 ft up on a steel frame, a true story on each. Shapes from ov_geo.py
# LOD=0,1,2 python3 a_overruled.py
import os;LOD=int(os.environ.get('LOD','0'));os.environ['FAR']='far' if LOD==2 else ''
from artlib import *
import ov_geo as g,json
from mathutils.geometry import delaunay_2d_cdt
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
HQ=LOD==0;NEAR=LOD==1;FARV=LOD==2;pick=lambda h,n,f:(h,n,f)[LOD];random.seed(3)
MEAN=dict(ovred0=(.505,.024,.024),ovred1=(.505,.024,.024),ovply=(.574,.436,.276),frame=(.095,.097,.10),ink=(1,1,1),lamw=(1,1,1),lamh=(1,1,1),blackp=(.5,.5,.5))
for k in MEAN:mm(k,(1,1,1),.6,0)
class E_(A):
    def add(s,m,*a,**k):
        t=s.tint;s.tint=tuple(min(2,x/y) for x,y in zip(t,MEAN[m]));super().add(m,*a,**k);s.tint=t
b=E_();TH=.13;Y0=-.12           # letters are 13 cm deep and hang in front of the posts
RED=(.505,.016,.018);HM=[np.load(f'tex/ovred{t}_h.npy') for t in(0,1)];RD=lambda i:f'ovred{g.TL[i]}' if not FARV else 'ovred0'
def hgt(i,x,z,k=1.7):
    u,v=g.UV(i,x,z);return float(HM[g.TL[i]][min(511,int(v*512)),min(511,int(u*512))])*k
def inside(p,o,hs):
    def pip(p,q):
        c=False
        for (x0,y0),(x1,y1) in zip(q,q[1:]+q[:1]):
            if (y0>p[1])!=(y1>p[1]) and p[0]<(x1-x0)*(p[1]-y0)/(y1-y0)+x0:c=not c
        return c
    return pip(p,o) and not any(pip(p,h) for h in hs)
def split(q,st):
    o=[]
    for a,c in zip(q,q[1:]+q[:1]):
        n=max(1,round(math.dist(a,c)/st));o+=[(a[0]+(c[0]-a[0])*i/n,a[1]+(c[1]-a[1])*i/n) for i in range(n)]
    return o
def ebd(p,loops):
    return min(math.dist(p,(a[0]+(c[0]-a[0])*t,a[1]+(c[1]-a[1])*t)) for q in loops for a,c in zip(q,q[1:]+q[:1]) for t in[max(0,min(1,((p[0]-a[0])*(c[0]-a[0])+(p[1]-a[1])*(c[1]-a[1]))/max(1e-9,math.dist(a,c)**2)))])
def tri(pts,edges):
    v,e,f,*_=delaunay_2d_cdt([V(p).to_2d() if len(p)>2 else __import__('mathutils').Vector(p) for p in pts],edges,[],0,1e-5);return [(p.x,p.y) for p in v],f
ST=pick(.085,.24,9)
for i,(nm,o,hs) in enumerate(g.LET):
    L_=[split([tuple(p) for p in q],ST) if not FARV else [tuple(p) for p in q][::(2 if len(q)>20 else 1)] for q in[o]+hs];pts=[];ed=[]
    for q in L_:k=len(pts);pts+=q;ed+=[(k+j,k+(j+1)%len(q)) for j in range(len(q))]
    if not FARV:
        x0,z0,x1,z1=g.bb[i];nx=int((x1-x0)/ST)+1;r=0
        zz=z0+ST*.5
        while zz<z1:
            for k in range(nx):
                p=(x0+(k+.5*(r%2))*ST,zz)
                if inside(p,L_[0],L_[1:]) and ebd(p,L_)>ST*.55:pts.append(p)
            zz+=ST*.87;r+=1
    v,f=tri(pts,ed);f=[t for t in f if inside((sum(v[j][0] for j in t)/3,sum(v[j][1] for j in t)/3),L_[0],L_[1:])]
    f=[t if (v[t[1]][0]-v[t[0]][0])*(v[t[2]][1]-v[t[0]][1])-(v[t[1]][1]-v[t[0]][1])*(v[t[2]][0]-v[t[0]][0])>0 else t[::-1] for t in f]
    w=[max(0,1-ebd(p,L_)/.03) if not FARV else 0 for p in v];b.tint=RED if HQ else mul(RED,.92)
    b.add(RD(i),[V((p[0],Y0-TH/2-(0 if FARV else hgt(i,*p))+q*.012,p[1])) for p,q in zip(v,w)],f,[(.5,.5)]*len(v) if FARV else [g.UV(i,*p) for p in v],not FARV)
    # the sides, and the back: the same vinyl folded over (the back was never photographed, so it is plain)
    for q in L_:
        vs=[];fs=[];uv=[];n=len(q)
        ar=sum(a[0]*c[1]-c[0]*a[1] for a,c in zip(q,q[1:]+q[:1]));sg=1 if (ar>0)==(q is L_[0]) else -1
        for a,c in zip(q,q[1:]+q[:1]):
            k=len(vs);e0=Y0-TH/2+(0 if FARV else .010-hgt(i,*a));e1=Y0-TH/2+(0 if FARV else .010-hgt(i,*c));vs+=[V((a[0],e0,a[1])),V((c[0],e1,c[1])),V((c[0],Y0+TH/2,c[1])),V((a[0],Y0+TH/2,a[1]))];uv+=[g.UV(i,*a),g.UV(i,*c),g.UV(i,c[0]+.02,c[1]+.1),g.UV(i,a[0]+.02,a[1]+.1)];fs.append((k,k+3,k+2,k+1) if sg>0 else (k,k+1,k+2,k+3))
        b.tint=mul(RED,.70);b.add(RD(i),vs,fs,[(.5,.5)]*len(vs) if FARV else uv,False)
    v2,f2=tri([p for q in L_ for p in q],ed if FARV else ed);f2=[t for t in f2 if inside((sum(v2[j][0] for j in t)/3,sum(v2[j][1] for j in t)/3),L_[0],L_[1:])];f2=[t if (v2[t[1]][0]-v2[t[0]][0])*(v2[t[2]][1]-v2[t[0]][1])-(v2[t[1]][1]-v2[t[0]][1])*(v2[t[2]][0]-v2[t[0]][0])<0 else t[::-1] for t in f2]
    b.tint=mul(RED,.42);b.add(RD(i),[V((p[0],Y0+TH/2,p[1])) for p in v2],f2,[(.5,.5)]*len(v2) if FARV else [g.UV(i,*p) for p in v2],False)
# ---- the stories: outlines of a font, one mesh per glyph, set along the paths
F=instantiateVariableFont(TTFont('/tmp/f_merr.ttf'),{'wght':470}) if 'fvar' in TTFont('/tmp/f_merr.ttf') else TTFont('/tmp/f_merr.ttf')
GS=F.getGlyphSet();CM=F.getBestCmap();UP=F['head'].unitsPerEm;XH=F['OS/2'].sxHeight/UP;adv=lambda c:GS[CM[ord(c)]].width/UP
EM=1.178/(sum(adv(c) for c in 'Now, I teach dance.'));NQ=pick(4,1,1);GL={}
def glyph(c):
    if c in GL:return GL[c]
    pen=DecomposingRecordingPen(GS);GS[CM[ord(c)]].draw(pen);cs=[];cur=None
    for op,a in pen.value:
        if op=='moveTo':cs.append([a[0]]);cur=a[0]
        elif op=='lineTo':cs[-1].append(a[0]);cur=a[0]
        elif op=='qCurveTo':
            a=list(a)
            if a[-1] is None:continue
            on=[];
            for j in range(len(a)-1):on.append((a[j],a[j+1] if j==len(a)-2 else ((a[j][0]+a[j+1][0])/2,(a[j][1]+a[j+1][1])/2)))
            for q,e in on:
                n=NQ if math.dist(cur,e)>60 else max(1,NQ//2);cs[-1]+=[((1-t)**2*cur[0]+2*t*(1-t)*q[0]+t*t*e[0],(1-t)**2*cur[1]+2*t*(1-t)*q[1]+t*t*e[1]) for t in[(k+1)/n for k in range(n)]];cur=e
        elif op=='curveTo':
            p1,p2,e=a;n=NQ+1;cs[-1]+=[tuple((1-t)**3*cur[k]+3*t*(1-t)**2*p1[k]+3*t*t*(1-t)*p2[k]+t**3*e[k] for k in(0,1)) for t in[(k+1)/n for k in range(n)]];cur=e
    cs=[[tuple(x/UP for x in p) for p in q] for q in cs];L2=[]
    for q in cs:
        q=[p for p,r in zip(q,q[1:]+q[:1]) if math.dist(p,r)>.004]
        if NEAR and len(q)>6:   # light version: leave out points that hardly bend the line
            k=True
            while k and len(q)>5:
                k=False
                for j in range(len(q)):
                    a,p,c_=q[j-1],q[j],q[(j+1)%len(q)];ar=abs((p[0]-a[0])*(c_[1]-a[1])-(p[1]-a[1])*(c_[0]-a[0]))/2
                    if ar<.0016:q.pop(j);k=True;break
        L2.append(q)
    def wind(p):
        w=0
        for q in L2:
            for (x0,y0),(x1,y1) in zip(q,q[1:]+q[:1]):
                if (y0>p[1])!=(y1>p[1]) and p[0]<(x1-x0)*(p[1]-y0)/(y1-y0)+x0:w+=1 if y1>y0 else -1
        return w
    pts=[];ed=[]
    for q in L2:k=len(pts);pts+=q;ed+=[(k+j,k+(j+1)%len(q)) for j in range(len(q))]
    if not pts:GL[c]=([],[]);return GL[c]
    v,f=tri(pts,ed);f=[t for t in f if wind((sum(v[j][0] for j in t)/len(t),sum(v[j][1] for j in t)/len(t)))]
    f=[t if (v[t[1]][0]-v[t[0]][0])*(v[t[2]][1]-v[t[0]][1])-(v[t[1]][1]-v[t[0]][1])*(v[t[2]][0]-v[t[0]][0])>0 else t[::-1] for t in f];GL[c]=(v,f);return GL[c]
nt=0
if not FARV:
    for li,path,txt in g.TXT:
        P_=[np.array(p,float) for p in path];sl=[0]
        for a,c in zip(P_,P_[1:]):sl.append(sl[-1]+float(np.linalg.norm(c-a)))
        at=lambda s:(lambda s:(lambda j:(P_[j]+(P_[j+1]-P_[j])*(s-sl[j])/max(1e-9,sl[j+1]-sl[j])))(min(len(sl)-2,max(0,next((j for j in range(len(sl)-1) if sl[j+1]>=s),len(sl)-2)))))(max(0,min(sl[-1],s)))
        nat=sum(adv(c) for c in txt)*EM;ex=sl[-1]-nat;em=EM
        if ex<0:em=EM*sl[-1]/nat*1.0;ex=0
        sp=txt.count(' ');es=min(ex*.72/max(1,sp),.10*1);el=(ex-es*sp)/len(txt);print('TEXT',txt[:14],round(ex,2),round(em,3));s=0
        for c in txt:
            w=adv(c)*em
            if c!=' ':
                m=s+w/2;p=at(m);d=at(m+.06)-at(m-.06);d/=max(1e-9,np.linalg.norm(d));n=np.array([-d[1],d[0]]);v,f=glyph(c);o=p-d*w/2-n*XH*em/2;vs=[]
                for q in v:r=o+d*q[0]*em+n*q[1]*em;vs.append(V((r[0],Y0-TH/2-hgt(li,*r)-pick(.008,.013,0),r[1])))
                b.tint=mul((.62,.50,.545),rr(.93,1.05));b.add('ink',vs,f,[(0,0)]*len(vs),False);nt+=len(f)
            s+=w+el+(es if c==' ' else 0)
print('INFO text triangles',nt,{c:(len(v),len(f)) for c,(v,f) in GL.items()})
# ---- posts, rails, back braces, cables
def steel(a,c,w,h=None,dust=0,tn=1,up=(0,0,1)):
    a,c=V(a),V(c);n=max(1,int((c-a).length/.8)) if not FARV else 1;k=rr(.9,1.1)
    for j in range(n):
        p,q=a.lerp(c,j/n),a.lerp(c,(j+1)/n);zc=(p.z+q.z)/2;t=max(0,1-zc/1.1)*.55+.10;col=tuple(x*(1-t)+y*t for x,y in zip((.088,.090,.094),(.30,.265,.215)));b.tint=mul(col,k*tn);b.bar('frame',p,q,w,h,up=up)
W=.10;YP=.0+W/2;ends=[(g.POST[0],g.POST[2]),(g.POST[3],g.POST[10])]
for x in g.POST:
    steel((x,YP,0),(x,YP,g.ZB[1]+.05),W)
    steel((x,YP+W/2,g.ZB[1]-.10),(x,2.92,.0),W*.8)
    if not FARV:
        b.tint=(.19,.17,.145);b.bx('frame',(x,YP,.012),(.24,.24,.024));b.bx('frame',(x,2.9,.012),(.22,.22,.024));b.tint=(.10,.10,.10);b.bx('frame',(x,YP+W/2+.01,g.ZB[1]-.14),(.16,.02,.22))
    if HQ:
        for z in g.ZB:
            for s in(-1,1):b.tint=(.30,.29,.27);b.lathe('frame',V((x+s*.10,YP-W/2-.012,z)),V((0,-1,0)),[(0,0),(0,.017),(.012,.017),(.012,0)],6)
        # ground anchor and its chain
        for yy,sx in((YP+.02,.17),(2.86,.17)):
            A_=V((x+(.05 if yy<1 else .04),yy,.62 if yy<1 else .55));B_=V((x+sx,yy-.03,.02))
            for j in range(13):
                p=A_.lerp(B_,j/13);q=A_.lerp(B_,(j+1.25)/13);b.tint=(.36,.35,.33);b.bar('frame',p,q,.022 if j%2 else .007,.007 if j%2 else .022)
            b.tint=(.22,.18,.13);b.lathe('frame',V((x+sx,yy-.03,0)),V((0,0,1)),[(0,.03),(.05,.03),(.06,0)],8)
for a,c in ends:
    for z in g.ZB:
        steel((a,YP-.0,z),(c,YP-.0,z),.075,.075)
def cable(p,q,sag,n,r=.006,tn=(.30,.29,.28)):
    p,q=V(p),V(q);P_=[p.lerp(q,j/n)-V((0,0,sag*4*(j/n)*(1-j/n))) for j in range(n+1)];b.tint=tn
    for a,c in zip(P_,P_[1:]):b.rod('frame',a,c,r,3)
if not FARV:
    cable((g.POST[2],YP,g.ZB[1]),(g.POST[3],YP,g.ZB[1]),.05,pick(24,6,1),.007 if HQ else .010)
    if HQ:
        for j in range(1,24):   # barbs of knotted wire, as on the photo
            x=g.POST[2]+(g.POST[3]-g.POST[2])*j/24;z=g.ZB[1]-.05*4*(j/24)*(1-j/24);b.tint=(.25,.24,.23);b.bar('frame',(x-.025,YP,z-.02),(x+.025,YP,z+.02),.005)
    for s,x in((-1,g.POST[0]),(1,g.POST[10])):cable((x,YP,g.ZB[1]-.05),(x+s*1.45,YP-.05,.03),.0,pick(8,1,1));b.tint=(.22,.18,.13);b.lathe('frame',V((x+s*1.47,YP-.05,0)),V((0,0,1)),[(0,.035),(.06,.035),(.07,0)],6)
# ---- nine lamp boxes: plywood hexagons with a red painted word on top, holes under the lid and above the ground, and a slot towards the sign
HX,HB=.46,.64
for bi,x in enumerate(g.BOX):
    rz=rr(-.12,.12)+(0 if bi%2 else pi/6*0);c=V((x,g.YB+rr(-.06,.06),0));cs=[V((math.cos(pi/3*k+rz),math.sin(pi/3*k+rz),0))*HX for k in range(6)];ou=rr(0,1)
    for k in range(6):
        p,q=cs[k],cs[(k+1)%6];m=(p+q)/2;n=m.normalized();b.tint=mul((.60,.455,.285),rr(.93,1.06));e=(q-p).normalized();u0=(ou+k*.47)%1
        zs=[(0,.10,.80),(.10,.30,.95),(.30,HB,1.02)] if not FARV else [(0,HB,1)]
        for z0,z1,t in zs:b.tint=tuple(a*t*(1 if z0 else .97) for a in(.60,.455,.285));b.add('ovply',[c+p+V((0,0,z0)),c+q+V((0,0,z0)),c+q+V((0,0,z1)),c+p+V((0,0,z1))],[(0,1,2,3)],[(.5,.5)]*4 if FARV else [(u0,z0),(u0+HX,z0),(u0+HX,z1),(u0,z1)],False)
        if FARV:continue
        if n.y>.75 or (n.y>.3 and False):   # the slot, faces the letters
            b.tint=(.40,.315,.20);b.add('lamw',[c+p+e*.05+n*.004+V((0,0,.05)),c+q-e*.05+n*.004+V((0,0,.05)),c+q-e*.05+n*.004+V((0,0,.20)),c+p+e*.05+n*.004+V((0,0,.20))],[(0,1,2,3)],[(0,0)]*4,False)
        for z in((HB-.085,) if NEAR else (HB-.085,.075)):
            if n.y>.3 and z<.3:continue
            for j in range(pick(8,0,0)):
                r=.0125;o=c+p+e*(HX*(.14+.72*j/7))+n*.0015+V((0,0,z));K=pick(8,4,4);b.tint=(.075,.011,.004) if z>.3 else (.03,.02,.013);b.add('lamh' if z>.3 else 'blackp',[o+(e*math.cos(a)+V((0,0,1))*math.sin(a))*r for a in[2*pi*i_/K for i_ in range(K)]],[tuple(range(K))],[(0,0)]*K,False)
            if NEAR:b.tint=(.045,.008,.003);o=c+p+e*HX*.14+n*.002+V((0,0,z));b.add('lamh',[o-V((0,0,.005)),o+e*HX*.72-V((0,0,.005)),o+e*HX*.72+V((0,0,.005)),o+V((0,0,.005))],[(0,1,2,3)],[(0,0)]*4,False)
    # lid
    top=[c+p*1.035+V((0,0,HB+.022)) for p in cs];lo=[c+p*1.035+V((0,0,HB-.002)) for p in cs];uvt=[(.3+.02*math.cos(k),.1+.02*math.sin(k)) for k in range(6)];i_=1
    U=lambda p:g.UV(1,g.PX(923)+(p.x-c.x)*.55-1.45,g.PZ(402)+(p.y-c.y)*.55)
    b.tint=(.43,.020,.024);b.add('ovred0',top,[tuple(range(6))],[(.5,.5)]*6 if FARV else [U(p) for p in top],False)
    b.tint=(.30,.05,.035)
    for k in range(6):q=(k+1)%6;b.add('ovred0',[lo[k],lo[q],top[q],top[k]],[(0,1,2,3)],[(.5,.5)]*4 if FARV else [U(top[k]),U(top[q]),U(top[q]),U(top[k])],False)
    if not FARV:
        t=g.WORD[bi];w=sum(adv(h) for h in t);em=min(.62/w,.27);a=.38;d=V((math.cos(a),math.sin(a),0));n=V((-math.sin(a),math.cos(a),0));s=-w*em/2
        for h in t:
            v,f=glyph(h);b.tint=(.60,.47,.42);b.add('ink',[c+d*(s+q[0]*em)+n*((q[1]-XH/2)*em)+V((0,0,HB+.0245)) for q in v],f,[(0,0)]*len(v),False);s+=adv(h)*em
done(b,f'overruled_{LOD}')
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'out/over-ruled_{LOD}.blend'))
