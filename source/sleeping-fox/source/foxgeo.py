# The Sleeping Fox: one blended shape, cut into horizontal wooden layers. Everything here is in "fox units"; S makes metres of it. x right, y back, z up; the face looks to -y, a little to -x
import numpy as np,math
from skimage import measure
import shapely.geometry as sg,mapbox_earcut as ec
S=1.3;pi=math.pi
nz=lambda v:v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def cap(P,a,b,r0,r1,sc=(1,1,1)):
    a=np.array(a,float);b=np.array(b,float);ab=b-a;t=np.clip(((P-a)@ab)/(ab@ab),0,1);d=P-(a+t[...,None]*ab);return np.linalg.norm(d/np.array(sc),axis=-1)-(r0+(r1-r0)*t)
def arc(R,a):a=math.radians(a);return np.array([math.cos(a)*R,math.sin(a)*R*.92])
H0=np.array([3.1,-9.9,2.95]);FW=nz(np.array([-.72,-.69,0]));SD=np.array([-FW[1],FW[0],0]);HS=1.20
def hl(P):L=(np.asarray(P)-H0)/HS;return np.stack([L@FW,L@SD,L[...,2]],-1)   # the head's own axes: forward, side, up
def hw(f,s,u):return H0+HS*(f*FW+s*SD+np.array([0,0,u]))
NOSE=(6.15,0,-.86)
def head(P):
    l=hl(P);e=lambda c,r:(np.linalg.norm((l-np.array(c))/np.array(r),axis=-1)-1)*min(r)
    h=e((0,0,.15),(2.7,3.15,2.45));h=smin(h,cap(l,(1.4,0,-.45),(5.7,0,-1.42),1.60,.50,(1,1.0,.92)),1.15)
    for s in(-1,1):
        h=smin(h,e((.5,s*2.35,-.95),(1.7,1.55,1.35)),.8)     # the ruff of the cheeks
        h=smin(h,cap(l,(-.5,s*1.75,1.2),(-.75,s*2.85,5.55),1.85,.05,(.52,1,1)),.30)   # ears
        h=np.maximum(h,-cap(l,(.66,s*1.92,1.9),(.16,s*2.68,4.6),1.12,.05,(.52,1,1)))  # their hollows
    h=smin(h,e(NOSE,(.55,.66,.47)),.10);return h*HS
SP=[(155,8.3,4.3,5.4),(118,8.6,5.0,7.0),(82,8.7,4.95,7.3),(45,8.8,4.45,6.3),(10,8.9,4.05,5.4),(-20,9.0,3.75,5.0),(-42,8.9,3.4,4.8)]
TL=((160,9.6,1.3),(178,11.2,2.0),(196,12.5,2.5),(212,13.3,2.65),(226,13.8,2.45),(239,14.1,1.95),(250,14.2,1.25),(257,14.1,.35))
def body(P):
    d=None;pr=None
    for a,r,rad,z in SP:
        q=(*arc(r,a),z*.60)
        if pr is not None:e=cap(P,pr[0],q,pr[1],rad,(1,1,1.16));d=e if d is None else smin(d,e,1.6)
        pr=(q,rad)
    x,y=arc(9.6,150);d=smin(d,cap(P,(x,y,2.6),(x+1.4,y-1.8,2.4),3.9,3.2,(1,1,1.2)),1.4)   # haunch
    d=smin(d,cap(P,(*arc(8.9,-50),3.6),(H0[0]+.6,H0[1]+1.4,4.1),3.4,2.6),1.3)            # neck
    c=(np.linalg.norm((P-np.array([0,-.5,1.5]))/np.array([7.5,7.5,5.7]),axis=-1)-1)*5.7;return smin(d,c,1.2)   # the hollow the fox curls around is roofed over, lower than the back
def tail(P):
    pr=None;t=None
    for a,r,rad in TL:
        q=(*arc(r,a),rad*.80)
        if pr is not None:f=cap(P,pr[0],q,pr[1],rad);t=f if t is None else smin(t,f,.8)
        pr=(q,rad)
    return t
def solid(P):b=smin(body(P),head(P),.35);t=tail(P);return np.minimum(b,t),t
DOORS=[(4,4.1,2.35),(118,4.1,2.35)]   # direction, height, half width
OCU=(0,-.5,2.15)                     # round opening over the heart
HEART=np.array([0,-.5,5.05])
def dcoord(P,a):q=np.array([math.cos(math.radians(a)),math.sin(math.radians(a))]);return P[...,0]*q[0]+P[...,1]*q[1],-P[...,0]*q[1]+P[...,1]*q[0]
def arch(o,z,h,w):return np.where(z<h-w,np.abs(o)-w,np.hypot(o,np.maximum(z-(h-w),0))-w)
def cut(P,sh0=.58):
    d,t=solid(P);z=P[...,2];sh=sh0+.80*np.clip((z-4.0)/1.8,0,1);s=np.maximum(d,-(d+sh))
    for a,h,w in DOORS:l,o=dcoord(P,a);s=np.maximum(s,-np.maximum(arch(o,z,h,w),3-l))
    return np.maximum(s,-np.maximum(np.hypot(P[...,0]-OCU[0],P[...,1]-OCU[1])-OCU[2],3-z)),t
CR=np.array([.90,.79,.60]);RED=np.array([.60,.150,.022]);DK=np.array([.035,.026,.024])
def paint(q,t,R):   # q points in fox units, t distance to the tail
    n=len(q);col=np.tile(RED,(n,1));mx=lambda c,m,k:c*(1-np.clip(m,0,1)[:,None])+np.array(k)*np.clip(m,0,1)[:,None]
    z=q[:,2];col=mx(col,np.clip((z-5.5)/4,0,1)*.35,[.40,.075,.012]);inner=col.copy()
    aa=np.degrees(np.arctan2(q[:,1]/.92,q[:,0]))%360;ta=(np.abs(t)<.75)&(aa>150)&(aa<262)&(z<5.6);col=mx(col,((aa-222+R.normal()*2.5)/6)*ta,CR)
    l=hl(q);hd=(head(q)<.35)&~ta&(l[:,0]>-2.6);f,s,u=l[:,0],np.abs(l[:,1]),l[:,2]
    # white mask: sides of the muzzle and cheeks, up to just under the eyes, a red bridge runs down to the nose
    edge=-.20-.16*np.clip(f-1,0,9)+.42*np.clip(s-1.5,0,1.6);mask=np.clip((edge-u)/.12,0,1)*np.clip((f+1.2)/.5,0,1);col=mx(col,mask*hd,CR)
    br=np.clip((u-(-.15-.24*np.clip(f-1,0,9)))/.1,0,1)*np.clip((.95-s)/.15,0,1)*(f>1);col=mx(col,br*hd,RED*.92)
    
    col=mx(col,np.clip((u-3.75)/.25,0,1)*hd,DK)                                                   # ear tips
    inn=(u>1.6)&(u<4.2)&hd&(f>-.45);k=np.minimum(cap(np.stack([f,s,u],-1),(.66,1.92,1.9),(.16,2.68,4.6),1.12,.05,(.52,1,1)),9);col=mx(col,(k<.10)*inn*1.,CR*.95)
    col=mx(col,(np.linalg.norm((l-np.array(NOSE))/[1,1.1,1],axis=1)<.74)*1.,[.012,.010,.010]);k=np.clip((-solid(q)[0]-.16)/.26,0,1)[:,None];return col*(1-k)+inner*k   # white paint only on the outside, inside the wood stays orange
def fine(p,ds):  # shorter steps where the paint changes quickly: the face
    l=hl(p);f=(l[0]>.2)&(abs(l[1])<3.4)&(l[2]<1.6);return min(ds,.13 if np.linalg.norm(l-NOSE)<1.3 else .2) if f and ds<.5 else ds
def resample(r,ds,z=0):  # a closed ring, points no further apart than ds
    r=np.asarray(r);n=np.roll(r,-1,0);L=np.linalg.norm(n-r,axis=1);o=[]
    for a,b,l in zip(r,n,L):k=max(1,int(math.ceil(l/fine(np.array([*(a+b)/2,z]),ds))));o.append(a+(b-a)*np.arange(k)[:,None]/k)
    return np.concatenate(o)
def layers(dz=.225,th=.115,g=.16,tol=.02,ds=.55,z1=12.5,sh=.58,top=True):
    """yields z, rings (outer first), for every piece of wood of every layer"""
    x=np.arange(-17,17,g);y=np.arange(-20,16,g);X,Y=np.meshgrid(x,y,indexing='ij')
    for z in np.arange(.09,z1,dz):
        P=np.stack([X,Y,np.full_like(X,z)],-1);s,_=cut(P,sh);cs=measure.find_contours(np.pad(s,1,constant_values=5),0)
        pol=[sg.Polygon((c-1)*g+[x[0],y[0]]).simplify(tol) for c in cs if len(c)>6];pol=[p.buffer(0) for p in pol if p.area>.04];pol.sort(key=lambda p:-p.area);out=[]
        for p in pol:
            for i,o in enumerate(out):
                if o.contains(p.representative_point()):out[i]=o.difference(p);break
            else:out.append(p)
        for o in out:
            for p in(o.geoms if hasattr(o,'geoms') else [o]):
                if p.is_empty or p.area<.035:continue
                yield z,[resample(np.array(r.coords)[:-1],ds,z) for r in(p.exterior,*p.interiors)]
def tri(rings):
    v=np.concatenate(rings);e=np.cumsum([len(r) for r in rings]).astype(np.uint32);t=ec.triangulate_float64(v,e).reshape(-1,3).astype(int);a,b,c=v[t[:,0]],v[t[:,1]],v[t[:,2]];f=((b-a)[:,0]*(c-a)[:,1]-(b-a)[:,1]*(c-a)[:,0])<0;t[f]=t[f][:,::-1];return v,t
def ccw(r,pos):a=(r[:,0]*np.roll(r[:,1],-1)-np.roll(r[:,0],-1)*r[:,1]).sum();return r if (a>0)==pos else r[::-1]
def surf_at(f,s,u,off=.0):  # the skin of the head, met from the front
    k=np.linspace(7,-1,500);q=H0+HS*(k[:,None]*FW+s*SD+np.array([0,0,u]));d=head(q);i=np.where(d<0)[0];i=i[0] if len(i) else 250;return q[i]+FW*off
def eyes():  # two closed lids, each a downward bow of thin charred wood lying on the face, two short lashes at its outer end
    o=[];y=lambda u:.46-.56*(1-u*u)+.16*u
    for s in(-1,1):
        o.append(np.array([surf_at(0,s*(1.72+.84*u),y(u),.035) for u in np.linspace(-1,1,19)]))
        for u,l in((.50,.25),(.90,.30)):o.append(np.array([surf_at(0,s*(1.72+.84*u+k*l*(.35+.45*u)),y(u)-.03-l*k*(1-.18*k),.035) for k in(0,.5,1)]))
    return o

# how far out a doorway's arch has to stand so that no slat sticks through it
def door_out(a,h,w):
    q=np.array([math.cos(math.radians(a)),math.sin(math.radians(a))]);s=np.array([-q[1],q[0]]);l=np.linspace(6,20,400);m=0
    for x in np.linspace(0,math.pi,9):
        o=-(w+.2)*math.cos(x);z=h-w+(w+.2)*math.sin(x);d=solid(np.c_[l[:,None]*q+s*o,np.full(400,z)])[0];i=np.where(d<0)[0];m=max(m,l[i.max()] if len(i) else 0)
    return m
