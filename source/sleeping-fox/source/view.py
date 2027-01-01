# python3 view.py <view> <day|night> <width> <spp>: look at the shape
import sys,importlib,time
from kit import *
import post,foxgeo as G
S=G.S;v,tm,w,spp=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);night=tm=='night';t0=time.time();ground()
W=wood('cedar',(1,1,1),(.78,.72,.68),.7,vcol=True,grain=.35);R=rng(2);V=[];F=[];C=[];U=[];nv=0;th=.115
for z,rings in G.layers():
    rings=[G.ccw(r,i==0) for i,r in enumerate(rings)];p,tr=G.tri(rings);n=len(p);V+=[np.c_[p,np.full(n,z)]*S,np.c_[p,np.full(n,z+th)]*S];F+=[tr[:,::-1]+nv,tr+n+nv];s0=0
    for r in rings:k=len(r);i=np.arange(k)+s0;j=np.roll(i,-1);F+=[np.c_[i,j,j+n]+nv,np.c_[i,j+n,i+n]+nv];s0+=k
    q=np.c_[p,np.full(n,z)];c=G.paint(q,G.tail(q),R)*R.uniform(.88,1.08);C+=[c,c];U+=[p*.35+R.random(2)*9]*2;nv+=2*n
V=np.concatenate(V);F=np.concatenate(F);mesh('fox',V,F,W,np.concatenate(U),np.concatenate(C));print('tris',len(F),'size',np.ptp(V,0),'max',V.max(0),'min',V.min(0),time.time()-t0)
dk=plain('eye',(.012,.010,.010),.6)
for e in G.eyes():polybeam('eye',e*S,.26*S if len(e)>2 else .13*S,.22*S,dk,tuple(G.FW))
H=G.HEART*S
if night:
    for a in range(150,-60,-30):x,y=G.arc(8.8,a);lamp((x*S,y*S,2.2*S),700,(1,.44,.13),.6)
    lamp(tuple(H),4200,(1,.40,.12),.8);lamp(tuple(G.hw(0,0,0)*S),800,(1,.48,.16),.5);lamp(tuple(G.hw(3,0,-.8)*S),160,(1,.5,.18),.3)
    for s in(-1,1):lamp(tuple(G.hw(-.6,s*2.1,2.9)*S),110,(1,.42,.12),.15)
    for a in range(180,246,13):x,y=G.arc(12.2+(a-180)*.03,a);lamp((x*S,y*S,1.9*S),330,(1,.45,.14),.4)
    dots('heart',[H],.9,glow('h',(1,.33,.08),4))
    spot((-16,-36,.3),tuple(G.hw(1,0,.5)*S),4200,(1,.72,.50),38,.8);spot((20,-30,.3),(8,-4,8),2600,(1,.62,.36),60,.8);spot((-30,-12,.3),(-9,0,8),2600,(1,.62,.36),60,.8)
VW=dict(wide=((-13,-46,4.6),(1,0,5),29),head=((-9,-34,3),(1.5,-14,4.5),35),left=((-42,-22,5),(0,0,5),30),back=((18,44,5),(0,0,5),30),right=((46,4,4),(0,0,5),30),ins=((10,2,1.8),(-3,-2,6),15),top=((-10,-40,45),(0,0,2),35),game=((-20,-70,7),(0,0,6),35))
c,to,ln=VW[v];crowd([(-12,-34,70,'stand'),(-11,-33.7,80,'stand'),(-3.6,-24,58,'stand'),(10,-26,120,'walk'),(22,-14,150,'stand'),(5,3,210,'stand'),(-4,6,-70,'stand')])
if night:sky_night()
else:sky_day(sun_el=12,sun_az=-130)
n=f'v_{v}_{tm}';shoot(n,cam=c,to=to,lens=ln,w=w,spp=spp);post.go(n,night,1);print('DONE',time.time()-t0)
