# The Bull (The Bull Crew, Kerrville, Texas). Metres, +x forward, +y left, +z up.
# Shape: two photos (one from each front corner) solved together from the four wheels, tyre radius taken as .33 m. The back is in no photo: it is the plain hide carried round.
from lib2 import *
import os
from PIL import Image
from scipy.ndimage import gaussian_filter, map_coordinates, distance_transform_edt
from skimage import measure
I=np.interp; D=math.radians; TS=int(os.environ.get('TS',2048))
YB=lambda x: .86+(1.45-x)*.085          # half width of the booth box, a little wider at the back
BX0,BX1,BXD=-.66,1.45,1.17; ZB,ZS,ZT=1.52,2.30,2.80
# ---------------------------------------------------------------- the animal: soft shapes blended together
smin=lambda a,c,k:(lambda h:np.minimum(a,c)-h*h*k*.25)(np.maximum(k-np.abs(a-c),0)/k)
smax=lambda a,c,k:-smin(-a,-c,k)
def sstep(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def ell(X,Y,Z,c,r): q=np.sqrt(((X-c[0])/r[0])**2+((Y-c[1])/r[1])**2+((Z-c[2])/r[2])**2); return (q-1)*min(r)
def loft(X,Y,Z,T,p,wf=None):
    T=np.array(T,float); C=cat(T,12); f=lambda k:np.interp(X,C[:,0],C[:,k]); zt,zb,w=f(1),f(2),f(3)
    if wf is not None: w=w*wf(X,Z,zb,zt)
    zc,h=(zt+zb)/2,np.maximum((zt-zb)/2,.05); d=((np.abs(Y)/w)**p+(np.abs(Z-zc)/h)**p)**(1/p)-1; return smax(d*np.minimum(w,h),np.maximum(T[0,0]-X,X-T[-1,0]),.25)
def cone(X,Y,Z,a,c,ra,rb):
    a,c=np.array(a,float),np.array(c,float); d=c-a; t=np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1]+(Z-a[2])*d[2])/(d@d),0,1); return np.sqrt((X-a[0]-t*d[0])**2+(Y-a[1]-t*d[1])**2+(Z-a[2]-t*d[2])**2)-(ra+(rb-ra)*t)
def bx(X,Y,Z,lo,hi): return np.maximum.reduce([lo[0]-X,X-hi[0],lo[1]-Y,Y-hi[1],lo[2]-Z,Z-hi[2]])
BODY=[(-2.02,2.60,2.0,.42),(-1.88,2.85,1.60,.62),(-1.6,3.05,1.32,.78),(-1.15,3.17,1.30,.86),(-.6,3.19,1.40,.88),(0,3.14,1.34,.88),(.6,3.10,1.18,.88),(1.2,3.10,1.0,.86),(1.6,3.14,.86,.82),(1.95,3.17,.79,.75),(2.25,3.14,.98,.64),(2.55,3.04,1.42,.52),(2.85,2.92,1.85,.42)]
HEAD=[(2.48,2.95,2.3,.35),(2.73,3.14,2.0,.42),(2.97,3.235,1.83,.46),(3.2,3.19,1.75,.46),(3.38,3.03,1.79,.385),(3.50,2.81,1.88,.312),(3.57,2.61,1.93,.27),(3.62,2.42,1.94,.245),(3.66,2.28,1.97,.22)]
PAD=((3.515,0,2.052),(.175,.268,.198)) # the nose is its own squared-off pad
def sup(X,Y,Z,c,r,p): return ((np.abs((X-c[0])/r[0])**p+np.abs((Y-c[1])/r[1])**p+np.abs((Z-c[2])/r[2])**p)**(1/p)-1)*min(r)
EYE=V((3.32,.385,2.47)); EARC=V((2.80,.64,2.68)); EARL=V((-.12,.90,.34)).normalized(); EARN=V((.93,.22,-.10)); EARN=(EARN-EARL*EARN.dot(EARL)).normalized(); EARS=EARL.cross(EARN); EA,EB=.33,.215
def ear(X,Y,Z):
    dx,dy,dz=X-EARC.x,Y-EARC.y,Z-EARC.z; l=dx*EARL.x+dy*EARL.y+dz*EARL.z; n=dx*EARN.x+dy*EARN.y+dz*EARN.z; s=dx*EARS.x+dy*EARS.y+dz*EARS.z
    return l,s,n
def animal(X,Y,Z):
    A=np.abs(Y); f=loft(X,Y,Z,BODY,2.6,lambda X,Z,b,t:1-(sstep(1.1,1.9,X)*.62*(1-sstep(b,b+1.0,Z))**1.3))
    h=loft(X,Y,Z,HEAD,2.35); h=smin(h,ell(X,A,Z,(3.12,.33,2.15),(.36,.20,.36)),.18)                                    # cheeks
    h=smin(h,ell(X,A,Z,(3.24,.32,2.62),(.22,.12,.09)),.12)    # brow
    lip=sup(X,Y,Z,(3.37,0,1.862),(.225,.205,.048),2.5); h=smin(h,lip,.05)                                              # lower lip and chin
    h=smin(h,sup(X+.10*(Z-PAD[0][2]),Y,Z,*PAD,3.0),.028); h=smax(h,-(np.maximum(np.abs(Z-1.872+.10*(3.6-X))-.007,3.45-X)),.014)   # the pad, and the mouth line under it
    n=np.sqrt(((A-.135)/.050)**2+((Z-2.085-.6*(A-.135)+9*(A-.135)**2)/.024)**2); h=smin(h,np.maximum((np.abs(n-1.7)-.4)*.025,np.abs(X-3.655+.55*np.maximum(A-.08,0))-.03),.022); h=smax(h,-np.maximum((n-1)*.024,3.645-X),.016)   # nostrils with a raised rim
    h=smax(h,-ell(X,A,Z,(EYE.x,EYE.y+.07,EYE.z),(.13,.13,.068)),.03)
    f=smin(f,h,.22)
    # legs
    for ch in([(1.55,.46,1.35,.20),(1.62,.43,1.0,.135),(1.68,.41,.72,.115)],[(-1.32,.60,1.62,.38),(-1.48,.62,1.15,.24),(-1.47,.61,.80,.19),(-1.45,.60,.62,.17)]):
        g=None
        for a,c in zip(ch,ch[1:]): k=cone(X,A,Z,a[:3],c[:3],a[3],c[3]); g=k if g is None else smin(g,k,.08)
        f=smin(f,g,.16)
    for x,y in((1.76,.41),(-1.32,.60)):   # flared hooves
        t=np.clip((.80-Z)/.34,0,1); r=.115+.135*t; q=np.sqrt(((X-x-.05*t)/1.15)**2+((A-y)/.86)**2)-r; f=smin(f,np.maximum(np.maximum(q*.8,.455-Z),Z-.80),.06)
    # painted cloth runs out over the box, above and below it
    yb=.86+(1.45-X)*.085; f=smin(f,np.maximum.reduce([BX0-.02-X,X-BX1-.03,A-yb-.02,ZT-Z,Z-ZT-.06]),.16); f=smin(f,np.maximum.reduce([BX0-.02-X,X-BX1-.03,A-yb,ZB-.05-Z,Z-ZB]),.12)
    f=smin(f,np.maximum.reduce([BX1-X,X-BX1-.07,A-yb+.0,ZB-.05-Z,Z-ZT-.05]),.20)
    f=np.maximum(f,-np.maximum.reduce([BX0-X,X-BX1,A-1.4,ZB-Z,Z-ZT]))
    # ears: a dish that opens forward
    l,s,n=ear(X,A,Z); r=np.sqrt((l/EA)**2+(s/(EB*(1-.16*l/EA)))**2); e=np.maximum((r-1)*.17,np.abs(n+.05*(1-np.minimum(r,1.2)**2)*1.0)-.024); f=smin(f,e,.05)
    f=np.maximum(f,-(np.maximum.reduce([-1.50-X,X+.55,A-.42,.3-Z,Z-1.50])))                                          # engine bay under the belly
    return f
H=float(os.environ.get('HH',.024)); lo,hi=(-2.36,-1.24,.40),(4.12,1.24,3.36); ax=[np.arange(l,u+H,H) for l,u in zip(lo,hi)]; F=animal(*np.meshgrid(*ax,indexing='ij')).astype(np.float32); v,f,_,_=measure.marching_cubes(F,0,spacing=(H,)*3); v+=np.array(lo)
a,c,d=v[f[:,0]],v[f[:,1]],v[f[:,2]]; f=f if np.einsum('ij,ij->i',a,np.cross(c,d)).sum()>0 else f[:,::-1]
me=bpy.data.meshes.new('hide'); me.from_pydata(v.tolist(),[],f.tolist()); hide=bpy.data.objects.new('body_bulhide',me); sc.collection.objects.link(hide); bpy.context.view_layer.objects.active=hide; hide.select_set(True)
m=hide.modifiers.new('d','DECIMATE'); m.ratio=min(1,62000/len(f)); bpy.ops.object.modifier_apply(modifier='d'); me=hide.data
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=D(62),island_margin=.0025,area_weight=0,correct_aspect=True,scale_to_bounds=False); bpy.ops.object.mode_set(mode='OBJECT')
me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); print('hide',len(f),'>',len(me.polygons))
# ---------------------------------------------------------------- the paint: every pixel knows where on the animal it sits
me.calc_loop_triangles(); T=np.empty(len(me.loop_triangles)*3,int); me.loop_triangles.foreach_get('loops',T); T=T.reshape(-1,3); uv=np.empty(len(me.loops)*2); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,2)*TS
li=np.empty(len(me.loops),int); me.loops.foreach_get('vertex_index',li); co=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); no=np.empty(len(me.vertices)*3); me.vertices.foreach_get('normal',no); no=no.reshape(-1,3)
P=np.full((TS,TS,3),np.nan,np.float32); N=np.zeros((TS,TS,3),np.float32)
for t in T:
    q=uv[t]; x0,y0=np.floor(q.min(0)-1).astype(int); x1,y1=np.ceil(q.max(0)+1).astype(int); x0,y0=max(x0,0),max(y0,0); x1,y1=min(x1,TS-1),min(y1,TS-1); gx,gy=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5)
    (ax_,ay),(bx_,by),(cx,cy)=q; de=(by-cy)*(ax_-cx)+(cx-bx_)*(ay-cy)
    if abs(de)<1e-9: continue
    w0=((by-cy)*(gx-cx)+(cx-bx_)*(gy-cy))/de; w1=((cy-ay)*(gx-cx)+(ax_-cx)*(gy-cy))/de; w2=1-w0-w1; e=-.02; k=(w0>=e)&(w1>=e)&(w2>=e)
    if not k.any(): continue
    W=np.stack([w0[k],w1[k],w2[k]],1); j,i=(gy[k]-.5).astype(int),(gx[k]-.5).astype(int); P[j,i]=W@co[li[t]]; N[j,i]=W@no[li[t]]
ok=~np.isnan(P[...,0]); print('texture used',ok.mean().round(3)); p=P[ok]; n=N[ok]
rg=np.random.default_rng(11); VOL=[gaussian_filter(rg.standard_normal((96,)*3),1.0,mode='wrap') for _ in range(3)]; VOL=[(q/q.std()).astype(np.float32) for q in VOL]
nz=lambda q,k=0:map_coordinates(VOL[k],(q*2.4).T,order=1,mode='grid-wrap')
def paint(p,n):
    x,y,z=p.T; ay=np.abs(y); X=p.astype(np.float64)
    # brush strokes: short along the ground, long down the body, bent by slow swirls; on the head they fan out from the crown
    hd=sstep(2.75,3.05,x)*sstep(1.6,1.9,z); wx=nz(X*1.15,1)*.09+nz(X*3.6+2,2)*.022; wy=nz(X*1.15+7,2)*.07+nz(X*3.6+9,0)*.022; wz=nz(X*1.3+3,0)*.06+nz(X*3.6+5,1)*.03
    lean=I(x,[-2,0,1.5,2.4],[-.45,-.25,.12,.35]); sh=lambda q,o:np.stack([q[0]+o,q[1]+o*1.7,q[2]+o*.6],1)
    xx,yy,zz=x+wx*.75-lean*(z-1.8)*.6,y+wy*.75,z+wz*.8
    a=nz(sh((xx*23,yy*23,zz*7.6),0),0)+.40*nz(sh((xx*42,yy*42,zz*15),5),1)
    h=nz(sh((xx*21+y*3,yy*21,zz*9.5-(x-3)*4),11),2)+.42*nz(sh((xx*40,yy*40,zz*18),9),1)
    top=sstep(.6,.9,n[:,2])*(1-hd); t3=nz(sh((xx*7.5,yy*25,zz*12),4),1)+.4*nz(sh((xx*16,yy*44,zz*16),2),0)
    s=a*(1-hd)*(1-top)+h*hd+t3*top; fine=nz(sh((x*42,y*42,z*42),1),0)*.10+nz(sh((x*70,y*70,z*16),2),2)*.16; s=s+fine
    cut_=.06+.16*hd+.35*top-.06*sstep(2.6,1.6,z)*sstep(1.4,2.2,x)*(1-hd)+.12*nz(X*.9,2)
    k=1-sstep(cut_-.13,cut_+.17,s)
    # what the photos show in set places
    e=np.sqrt(((x-EYE.x+.01)/.20)**2+((z-EYE.z-.06)/.155)**2); m=(ay>.18)&(x>2.9); k=np.where(m,k*sstep(.80,1.12,e+fine*.8),k)
    k=np.where(m,np.maximum(k,(1-sstep(.02,.04,np.abs(z-(EYE.z-.125)+.12*(x-EYE.x))))*(np.abs(x-EYE.x)<.16)),k)            # pale lower lid
    k=np.where(m,k*(1-.9*np.exp(-((x-EYE.x-.02+.55*(z-EYE.z-.12))/.045)**2)*sstep(.05,.12,z-EYE.z)*sstep(.42,.30,z-EYE.z)),k)  # dark line up from the eye
    m=(x>3.30)&(z<2.32); q=np.sqrt(((ay-.135)/.050)**2+((z-2.085-.6*(ay-.135)+6*(ay-.135)**2)/.034)**2)
    w=.5+.5*np.cos((q*.52+fine*.75+nz(X*5,1)*.10)*2*pi); on=m&(x>3.50)&(z>1.885); fo=sstep(4.2,2.8,q)*on; k=k*(1-fo)+fo*sstep(.26,.52,w); k=np.where(on&(q<.72),0,k)   # thin rings round the nostril
    k=np.where(m,k*(1-.92*np.exp(-((z-1.872+.10*(3.6-x)+fine*.02)/.016)**2)*sstep(3.34,3.42,x)),k)                                                                  # mouth line
    e2=((np.abs((x-PAD[0][0]+.1*(z-PAD[0][2]))/PAD[1][0])**3+np.abs(y/PAD[1][1])**3+np.abs((z-PAD[0][2])/PAD[1][2])**3)**(1/3)); k=np.where(m&(x>3.36)&(x<3.60)&(ay>.2),k*(1-.8*np.exp(-((e2-1.10+fine*.12)/.06)**2)),k); k=np.where((ay>.2)&(z>1.90)&(z<2.24),np.maximum(k,.95*np.exp(-((x-3.50+fine*.05)/.022)**2)),k)   # shadowy edge behind the pad
    l,s_,n_=ear(x,ay,z); fr=(n@np.array(EARN)*0+(n[:,0]*EARN.x+np.sign(y)*n[:,1]*EARN.y+n[:,2]*EARN.z)); r=np.sqrt((l/EA)**2+(s_/EB)**2); m=(r<1.08)&(np.abs(n_)<.09)&(l>-.20)
    w=.5+.5*np.sin((l*1.0+s_*.30+.018*np.sin(s_*26+l*9)+fine*.03)*2*pi/.074); st=sstep(.64,.80,w); inn=sstep(.80,.88,r); k=np.where(m&(fr>.2),st*(1-inn)+.9*inn,k)
    k=np.where((z<.52)&(x>9),k*.5+.2,k)
    cr=np.array((.735,.665,.565)); br=np.array((.040,.029,.024)); g=(1+nz(X*2.2,1)*.05+nz(X*24,0)*.05+nz(np.stack([x*46,y*46,z*7],1),1)*.045)[:,None]
    col=(br+(cr-br)*k[:,None])*g; du=(sstep(1.25,.5,z)*.32+.05)[:,None]; return col*(1-du)+np.array((.45,.375,.29))*du
C=np.zeros((TS,TS,3)); C[ok]=np.clip(paint(p,n),0,1); ix=distance_transform_edt(~ok,return_distances=False,return_indices=True); C=C[ix[0],ix[1]]
s=np.where(C<=.0031308,C*12.92,1.055*np.maximum(C,1e-6)**(1/2.4)-.055); Image.fromarray((s[::-1]*255).astype('uint8')).save('tex/bulhide_c.jpg',quality=93)
M.update(bulhide=mat('bulhide',tex='bulhide_c.jpg',rough=.86),buleye=mat('buleye',(.42,.34,.32),.18,0,emit=(1,.2,.15)),bulled=mat('bulled',(.8,.8,.8),.4,0,emit=(1,1,1)),bulflood=mat('bulflood',(.8,.85,1),.3,0,emit=(1,1,1)),cloth=mat('cloth',(.72,.66,.56),.85,0,nor='canvas_n.jpg'),pvc=mat('pvc',(.78,.74,.66),.45,0),hoop=mat('hoop',(.30,.31,.32),.8,.2))
me.materials.append(M['bulhide'])
# ---------------------------------------------------------------- everything that is built, not sculpted
b=B2(); W1=(1,1,1); CR=(1.0,.92,.80)
def eachside():
    for s in(1,-1): yield s
def quad(m,a,c,d,e,t=.012,nrm=None): # thin board through four corners
    a,c,d,e=map(V,(a,c,d,e)); n=(c-a).cross(e-a).normalized()*t/2; vs=[p+n for p in(a,c,d,e)]+[p-n for p in(a,c,d,e)]; b.add(m,vs,[(0,1,2,3),(7,6,5,4),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],[((p-a).dot((c-a).normalized()),(p-a).dot((e-a).normalized())) for p in vs],smooth=False)
def beam(m,a,c,w,h):
    a,c=V(a),V(c); d=c-a; R=d.to_track_quat('X','Z').to_matrix(); b.box(m,(a+c)/2,(d.length,w,h),R,.006)
def spk(p,ax_,r):
    b.tint=(.35,.33,.31); b.lathe('dark',p,ax_,[(0,r),(.012,r),(.014,r*.92),(.004,r*.55),(.012,r*.2),(.014,0)],26)
WD=(.62,.46,.34)
for s in eachside():
    y=lambda x,o=0:s*(YB(x)+o); 
    # frame of the booth
    b.tint=WD
    for x,zb in((BX0+.02,ZB),(BXD,ZB),(BX1-.02,ZS)): beam('wood',(x,y(x),zb),(x,y(x),ZT),.045,.045)
    for z in(ZT-.02,ZB+.02): beam('wood',(BX0,y(BX0),z),(BX1,y(BX1),z),.045,.045)
    b.tint=(.95,.80,.62) if s<0 else (.80,.55,.36); beam('wood',(BX0,y(BX0,.02),ZS),(BXD,y(BXD,.02),ZS),.11,.05)     # the counter
    # white panel with a speaker at each end
    x0,x1=BX0+.10,BXD-.03; z0,z1=ZB+.10,ZS-.10; o=.0; b.tint=(1.02,1.0,.98); quad('pvc',(x0,y(x0,o),z0),(x1,y(x1,o),z0),(x1,y(x1,o),z1),(x0,y(x0,o),z1),.02); d=V((.085,s,0)).normalized()
    for x in(x0+.17,x1-.12): spk(V((x,y(x,.014),(z0+z1)/2+.02)),d,.105)
    b.tint=(.02,.018,.016); quad('dark',(BX0,y(BX0,-.05),ZB+.02),(BXD,y(BXD,-.05),ZB+.02),(BXD,y(BXD,-.05),ZS),(BX0,y(BX0,-.05),ZS),.01); b.tint=WD
    for x in np.linspace(x0+.1,x1-.1,6): beam('wood',(x,y(x,-.01),z0-.09),(x,y(x,-.01),z0),.03,.02); beam('wood',(x,y(x,-.03),z1),(x+.05,y(x,-.01),z1+.10),.02,.015)
    if s<0:  # stickers and the white box under the small window are only on this side
        for k,(dx,dz,c) in enumerate(((.04,.05,(.08,.07,.07)),(.10,.05,(.10,.10,.12)),(.18,.05,(.30,.05,.05)),(.26,.05,(.35,.07,.06)),(.33,.06,(.28,.05,.05)),(.27,.17,(.10,.14,.16)))): xx=x0+dx; b.tint=c; quad('pvc',(xx,y(xx,.013),z0+dz),(xx+.045,y(xx+.045,.013),z0+dz),(xx+.045,y(xx+.045,.013),z0+dz+.075),(xx,y(xx,.013),z0+dz+.075),.004)
        xx=(BXD+BX1)/2; b.tint=W1; b.box('pvc',(xx,y(xx,.03),ZS+.0),(.25,.09,.17),Matrix.Rotation(s*-.085,3,'Z'),.015); b.lathe('chrome',(xx,y(xx,.075),ZS-.01),d,[(0,.045),(.02,.04),(.05,.03),(.055,0)],16)
b.tint=(.03,.026,.022); b.box('dark',((BX0+BX1)/2,0,ZB+.02),(BX1-BX0-.04,1.75,.03)); b.box('dark',((BX0+BX1)/2,0,ZT+.012),(BX1-BX0-.02,1.8,.02))
b.tint=(.16,.10,.07); b.box('dark',(BX0+.03,0,(ZB+ZT)/2),(.03,1.9,ZT-ZB)); b.box('dark',(BX1-.02,0,(ZB+ZT)/2),(.03,1.7,ZT-ZB)); b.tint=(.42,.24,.15); 
for s in eachside(): b.box('wood',(BX0+.42,s*.55,ZS+.13),(.40,.05,.58),bev=.01); spk(V((BX0+.42,s*.58,ZS+.16)),(0,s,0),.12)
b.tint=(.05,.05,.055); b.box('dark',(.35,0,ZS-.02),(.9,.6,.06)); b.box('dark',(.35,0,ZS+.05),(.5,.32,.08))
# painted column beside the panel: same hide, drawn as part of the box
def column(s):
    V_=[];U=[];Fc=[]; xs=np.linspace(BXD+.02,BX1+.01,7); zt=ZS-.10 if s<0 else ZS+.05; zs=np.linspace(ZB+.02,zt,18)
    for x in xs:
        for z in zs: V_.append((x,s*(YB(x)+.012+.006*math.sin(z*17+x*30)),z))
    for i in range(6):
        for j in range(17): q=(i*18+j,(i+1)*18+j,(i+1)*18+j+1,i*18+j+1); Fc.append(q if s<0 else q[::-1])
    return V_,Fc
# eyes: a pale ball with red light behind it and a dark pupil
for s in eachside():
    c=V((EYE.x,s*(EYE.y-.045),EYE.z)); d=V((.42,s*.9,-.02)).normalized(); b.tint=W1; b.lathe('buleye',c,d,[(.115*math.cos(t),.115*math.sin(t)) for t in np.linspace(0,pi*.55,12)],26); o=b.t['buleye']; vs=b.p['buleye'][0]
    pd=(d+V((.30,0,-.05))).normalized()
    for i in range(len(vs)-26*12,len(vs)): o[i]=(.05,.02,.02) if (V(vs[i])-c).normalized().dot(pd)>.985 else (1,1,1)
# brown leather halter: over the nose, back along the jaw, up behind the ear
from mathutils.bvhtree import BVHTree
bv=BVHTree.FromPolygons([V(q) for q in co],[tuple(q.vertices) for q in me.polygons])
def onskin(q,s):
    q=V(q); r=bv.find_nearest(q); return r[0]+r[1]*.016,r[1]
LE=(.135,.052,.024)
def strap(pts,w,thick=1):
    C_=cat(pts,9); L=[];n_=len(C_)
    pr_=[onskin(c[:3],1) for c in C_]
    for i,(q,nn) in enumerate(pr_):
        t=(pr_[min(i+1,n_-1)][0]-pr_[max(i-1,0)][0]).normalized(); sd=t.cross(nn).normalized(); wd=C_[i][3]; row=[]
        for a in(-1,-.5,0,.5,1): r=bv.find_nearest(q+sd*wd*a); row.append(r[0]+r[1]*(.018 if abs(a)<1 else .010))
        L.append(row)
    fl=(L[1][2]-L[0][2]).cross(L[0][3]-L[0][2]).dot(pr_[0][1])<0; b.grid('strap',L,[[(i*.06,j*.05) for j in range(5)] for i in range(n_)],flip=fl)
b.tint=(LE[0]/.09*1.0,LE[1]/.04*1.0,LE[2]/.02)
rs=lambda s:(3.40,s*.46,2.09)
strap([(*rs(-1),.035),(3.50,-.38,2.155,.055),(3.58,-.29,2.265,.080),(3.63,-.17,2.355,.088),(3.65,0,2.375,.082),(3.63,.17,2.355,.088),(3.58,.29,2.265,.080),(3.50,.38,2.155,.055),(*rs(1),.035)],0)
for s in eachside(): strap([(*rs(s),.035),(3.23,s*.50,2.18,.07),(3.04,s*.52,2.29,.10),(2.86,s*.50,2.39,.10),(2.70,s*.46,2.47,.08)],0)
b.tint=(1.15,.95,.8)
for s in eachside(): q,nn=onskin(rs(s),s); b.lathe('pvc',q,nn,[(-.01,.062),(.022,.062),(.03,.05),(.034,0)],22); b.tint=(1.6,1.3,1.1); b.torus('strap',q+nn*.016,nn,.066,.012,24,6); b.tint=(1.15,.95,.8)
# horns: white boxed-in beam, bent up at the ends, LED strips along it, a burner on each tip
HZ=3.265; HX=2.96; EL=(HX,1.27,3.15); TP=(HX-.05,1.74,3.65); BT=(HX-.06,1.75,4.34)
def ledline(a,c,n_,off=0):
    a,c=V(a),V(c); d=(c-a); t=d.normalized(); u=V((1,0,0)); w=t.cross(u).normalized(); L=d.length; h=.011
    vs=[a-w*h,c-w*h,c+w*h,a+w*h]; b.tint=W1; b.add('bulled',vs,[(0,1,2,3)] if (vs[1]-vs[0]).cross(vs[3]-vs[0]).x>0 else [(3,2,1,0)],[(off,0),(off+L,0),(off+L,1),(off,1)],smooth=False); return off+L
for s in eachside():
    c=lambda q,dz=0:V((q[0],s*q[1],q[2]+dz)); b.tint=CR; O=V((HX,s*.05,HZ)); E_=c(EL); T_=c(TP)
    P_=[O,O.lerp(E_,.5),O.lerp(E_,.96),E_.lerp(T_,.05),E_.lerp(T_,.5),T_]; R_=[.088,.084,.080,.078,.062,.030]
    b.tube('pvc',P_,R_,12)
    f_=.088; o=ledline(O+V((f_,0,.02)),E_+V((.082,0,.0)),0); ledline(E_+V((.082,0,.0)),T_+V((.034,0,-.01)),0,o); ledline(O.lerp(E_,.22)+V((.05,0,-.075)),O.lerp(E_,.80)+V((.05,0,-.072)),0,o+3)
    # burner: two thin pipes, valve, coil of hose, dish
    B_=c(BT); b.tint=(.30,.19,.12); b.tube('pvc',[T_,T_+V((0,0,.06)),B_-V((0,0,.05))],.016,8); b.tube('pvc',[T_+V((-.045,0,-.02)),T_+V((-.05,0,.32)),B_-V((.03,0,.08))],.010,6)
    b.tint=(.24,.18,.14); b.box('dark',T_+V((.02,0,.20)),(.07,.07,.08)); b.lathe('steel',B_-V((0,0,.06)),(0,0,1),[(0,.02),(.01,.062),(.022,.062),(.024,.03),(.055,.034),(.06,.026),(.03,.02),(.03,0)],16)
    b.tint=(.55,.45,.36); b.tube('rubber' if 0 else 'steel',[T_+V((.03,0,.24))]+[T_+V((.03+.01*k,s*(.09*math.sin(k*.5)),.24+.026*k)) for k in range(1,7)]+[T_+V((.01,0,.42))],.007,5)
    empty('fire_'+('L' if s>0 else 'R'),B_)
b.tint=(.95,.90,.84); b.box('pvc',(HX,0,HZ+.085),(.15,.62,.012)); b.tint=(.34,.20,.12); b.box('wood',(HX+.01,0,HZ+.11),(.16,.20,.035)); b.tint=(.4,.25,.16); b.tube('steel',[(HX,-.08,HZ+.13),(HX,0,HZ+.17),(HX,.08,HZ+.13)],.014,6); b.box('wood',(HX-.25,-.35,HZ+.13),(.03,.10,.13),Matrix.Rotation(.3,3,'X'))
b.tint=(.35,.24,.18); b.tube('steel',[(HX,0,3.0),(HX,0,HZ)],.05,8)
# grey bin behind the horns, closed umbrella, rail over the back
b.tint=W1; b.box('hoop',(2.10,0,3.24),(.36,.78,.25),bev=.02); 
UM=V((1.93,0,3.05)); b.tint=(.8,.7,.6); b.tube('steel',[UM,UM+V((0,0,1.14))],.014,6); b.tint=CR; PR=[(-.02,.02),(0,.05),(.06,.035),(.16,.045),(.21,.05),(.24,.115),(.28,.118),(.42,.080),(.58,.045),(.72,.012),(.74,0)]; b.grid('cloth',[[UM+V((0,0,.42+h-.03*(j%4==0)*(r>.1)))+V((math.cos(j*pi/16),math.sin(j*pi/16),0))*r*(1-(.34 if j%4==2 else .14 if j%2 else 0)*(r>.02)) for h,r in PR] for j in range(32)],[[(j*.05,h) for h,r in PR] for j in range(32)],close_u=True)
RZ=3.81; 
for x,z0 in((-.59,3.12),(1.54,3.08)): b.tint=(.62,.52,.44); b.tube('pvc',[(x,0,z0),(x,0,RZ)],.020,8); b.tube('pvc',[(x-.10,0,z0),(x,0,z0+.11)],.012,6)
random.seed(5); b.tint=(.24,.15,.10); RP=[(x,.015*math.sin(x*9),RZ+.012*math.sin(x*7)-.02*math.sin((x+.8)/2.6*pi)) for x in np.linspace(-.85,1.72,30)]; b.tube('strap',RP,.022,7)
for i in range(46): x=rr(-.8,1.4); p_=V((x,0,RZ-.01)); d=V((rr(-.5,.5),rr(-1,1),rr(-1,.7))).normalized()*rr(.04,.10); b.tint=(.30,.18,.12); b.tube('strap',[p_,p_+d*.6,p_+d],.010,4)
b.tint=(.6,.4,.3); b.box('steel',(1.80,0,RZ+.005),(.26,.10,.03)); b.tint=W1; b.box('red',(1.80,0,RZ-.014),(.22,.07,.012))
# string of small coloured bulbs on the right side window and down its post
def bulbs(P_,k0=0):
    for i,q in enumerate(P_): b.tint=[(1,.08,.04),(.1,.25,1),(1,.55,.25),(.15,1,.35)][(i+k0)%4]; b.rivet('bulled',q,(0,-1,0),.012)
y_=lambda x:-(YB(x)+.035); bulbs([(x,y_(x),ZT-.05-.17*math.sin((x-.05)/(BXD-.05)*pi)) for x in np.linspace(.05,BXD-.02,17)]); bulbs([(BXD-.02+.015*math.sin(z*11),y_(BXD)-.02,z) for z in np.linspace(ZB+.1,ZT-.06,17)],2)
# ---------------------------------------------------------------- frame, axles, engine
DK=(.10,.075,.06); b.tint=DK
for s in eachside(): beam('steel',(-1.95,s*.36,.46),(1.98,s*.36,.44),.06,.09)
for x in(-1.95,-.55,.6,1.96): beam('steel',(x,-.62 if x>1.9 or x<-1.9 else -.36,.45),(x,.62 if x>1.9 or x<-1.9 else .36,.45),.06,.06)
for x in(1.57,-1.57): b.tint=(.09,.075,.065); b.tube('steel',[(x,-.70,.33),(x,.70,.33)],.045,10); b.lathe('steel',(x,0,.33),(1,0,0),[(-.13,0),(-.13,.08),(0,.13),(.12,.08),(.12,0)],14)
b.tint=(.14,.09,.07); b.tube('steel',[(1.93,-.86,.74),(1.96,0,.745),(1.93,.86,.74)],.017,8)          # thin bar across the front
for s in eachside(): b.tube('steel',[(1.95,s*.5,.74),(1.96,s*.5,.46)],.014,6)
for s in eachside():
    b.tint=(.13,.10,.085); b.box('steel',(1.80,s*.41,.445),(.62,.36,.03)); b.box('steel',(-1.30,s*.60,.445),(.62,.32,.03))
# engine, seen through the gap in front of the back legs; its details are simplified
b.tint=(.34,.32,.31); b.box('alu',(-1.0,0,.72),(.62,.44,.42),bev=.05); b.tint=(.10,.095,.09); b.box('dark',(-1.05,0,1.0),(.5,.36,.20),bev=.04); b.tint=(.42,.39,.37)
for s in eachside():
    b.lathe('alu',(-.92,s*.22,.70),(0,s,0),[(0,.15),(.05,.15),(.055,.13),(.03,.12),(.03,.05),(.08,.045),(.08,0)],22); b.lathe('alu',(-1.22,s*.22,.62),(0,s,0),[(0,.08),(.04,.08),(.045,0)],16); b.lathe('alu',(-1.05,s*.20,.98),(0,s,0),[(0,.075),(.05,.075),(.055,0)],16)
    b.tint=(.05,.045,.04); b.tube('rubber',[(-.92,s*.27,.84),(-1.22,s*.265,.70),(-1.22,s*.265,.54),(-.92,s*.27,.56)],.010,5)
    for k in range(5): x=-1.3+.17*k; b.tube('rubber',[(x,s*.18,1.05),(x+rr(-.1,.1),s*rr(.28,.40),rr(.85,1.2)),(x+rr(-.15,.15),s*rr(.25,.40),1.42)],.011,5)
    b.tint=(.45,.42,.40); 
    for k in range(3): x=-1.35+.3*k; b.tube('steel',[(x,s*.22,.9),(x+.1,s*.40,1.05),(x+.05,s*.36,1.35)],.006,4)
    b.tint=(.42,.39,.37)
b.tint=(.07,.06,.055); b.torus('rubber',(-1.02,-.30,1.18),(0,1,0),.13,.016,20,6); b.tint=(.30,.28,.27); b.box('alu',(-.66,0,1.02),(.06,.50,.46),bev=.01); b.torus('alu',(-.60,0,1.02),(1,0,0),.19,.012,24,6)
# colour lamps low on the body
FL=[]
for k,(x,y0,z,dx,dy) in enumerate(((1.90,-.76,.84,.4,-.6),(1.90,.76,.84,.4,.6),(-1.28,-.52,1.02,-.6,-.6),(-1.28,.52,1.02,-.6,.6),(.35,-.93,1.44,0,-.3),(.35,.93,1.44,0,.3))):
    d=V((dx,dy,-.35)); R=Matrix.Rotation(math.atan2(dy,dx) if dx else pi/2*(1 if dy>0 else -1),3,'Z'); q=V((x,y0,z)); b.tint=(.12,.12,.13); b.box('dark',q,(.05,.19 if k<4 else .24,.075 if k<4 else .05),R,.01); b.tint=W1; b.box('bulflood',q+R@V((.027,0,0)),(.012,.165 if k<4 else .21,.055 if k<4 else .035),R,.004)
    if k<4: b.tint=(.12,.10,.09); b.tube('steel',[q,(x,y0*.8,.50 if k<2 else 1.3)],.012,5)
    FL.append((round(x,2),round(z,2),round(-y0,2)))
print('FLOODS',FL)
for s,k in((1,'L'),(-1,'R')): empty('head_'+k,(1.98,s*.76,.84))
b.tint=W1; b.make('body')
# column objects use the hide picture: borrow the patch of flank just in front of it
uvl=me.uv_layers[0].data
from mathutils import Vector
cv,cf,cu=[],[],[]
for s in eachside():
    V_,Fc=column(s); o=len(cv); cv+=V_; cf+=[tuple(i+o for i in q) for q in Fc]
    # own small picture region is not needed: the strokes are painted with the same rule in a second, smaller picture
cm=bpy.data.meshes.new('col'); cm.from_pydata(cv,[],cf); ul=cm.uv_layers.new(name='UVMap'); vi=np.empty(len(cm.loops),int); cm.loops.foreach_get('vertex_index',vi); cw=np.array(cv); cuv=np.stack([(cw[:,0]-BXD)/(BX1-BXD)*.48+(cw[:,1]>0)*.5+.01,(cw[:,2]-ZB)/(ZS+.06-ZB)],1); ul.data.foreach_set('uv',cuv[vi].ravel())
gx,gz=np.meshgrid(np.linspace(0,1,128),np.linspace(0,1,256)); im=[]
for s in(-1,1): pp=np.stack([BXD+gx*(BX1-BXD),np.full_like(gx,s*.93),ZB+gz*(ZS+.06-ZB)],-1).reshape(-1,3); im.append(paint(pp,np.tile([0,s,0],(len(pp),1))).reshape(256,128,3))
C=np.clip(np.concatenate(im,1),0,1); s_=np.where(C<=.0031308,C*12.92,1.055*np.maximum(C,1e-6)**(1/2.4)-.055); Image.fromarray((s_[::-1]*255).astype('uint8')).save('tex/bulcol_c.jpg',quality=92); M['bulcol']=mat('bulcol',tex='bulcol_c.jpg',rough=.86); cm.materials.append(M['bulcol']); cm.polygons.foreach_set('use_smooth',[True]*len(cm.polygons)); co_=bpy.data.objects.new('body_bulcol',cm); sc.collection.objects.link(co_)
def roadwheel(name,x,y,R,W):   # ordinary tyre with four grooves, steel rim with round holes
    e=empty('wheel_'+name,(x,y,R)); w=B2(); sd=1 if y>0 else -1; a=(0,sd,0); h=W/2; pr=[(-h*.8,R*.62),(-h,R*.72),(-h,R*.88),(-h*.86,R*.965)]
    for g in(-.55,-.18,.18,.55): pr+=[(h*(g-.10),R*.995),(h*(g-.06),R*.97),(h*(g+.06),R*.97),(h*(g+.10),R*.995)]
    w.lathe('rubber',(0,0,0),a,pr+[(h*.86,R*.965),(h,R*.88),(h,R*.72),(h*.8,R*.62)],40)
    w.tint=(.40,.34,.29); w.lathe('paint',(0,0,0),a,[(h*.8,R*.645),(h*.66,R*.61),(h*.15,R*.57),(h*.10,R*.50),(h*.32,R*.44),(h*.36,R*.34),(h*.22,R*.24),(h*.62,R*.20),(h*.66,R*.10),(h*.68,0)],32); w.tint=(.03,.028,.026)
    for i in range(10): t=2*pi*i/10; w.lathe('dark',(math.cos(t)*R*.39,sd*h*.345,math.sin(t)*R*.39),a,[(0,.021),(.004,0)],12)
    w.tint=(.5,.45,.4)
    for i in range(5): t=2*pi*(i+.5)/5; w.rivet('steel',(math.cos(t)*R*.27,sd*h*.27,math.sin(t)*R*.27),a,.013)
    w.make('wheel_'+name,parent=e)
for n_,x,s in(('FL',1.57,1),('FR',1.57,-1),('RL',-1.57,1),('RR',-1.57,-1)): roadwheel(n_,x,s*.765,.33,.205)
empty('steer',(1.3,0,2.3))
t={}
for o in sc.objects:
    if o.type=='MESH': o.data.calc_loop_triangles(); k=o.data.materials[0].name; t[k]=t.get(k,0)+len(o.data.loop_triangles)
print('TRIS',sum(t.values()),t); bpy.ops.wm.save_as_mainfile(filepath='out/bull_raw.blend')
