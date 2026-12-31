# from the smooth head to the cloth-covered one: folds under the hole, ribs, stretched planes, holes; then lighter versions -> skin_<level>.npz
import numpy as np,json,sys,cv2
sys.argv.append('-t') if '-t' not in sys.argv else 0
from rend import *
from fair import gridF,CUR,X,to,SLIT
from lids import spline
from scipy.spatial import cKDTree
import scipy.sparse as sp
D=np.load('dense.npz');cam=json.loads(str(D['cam']));nr,nt=map(int,D['sh']);P=D['P'].copy();F=gridF(nr,nt)
def onhead(m,k,q):
    o,R,U,Fw,f=view(cam[k]);q=np.array(q,float);d=Fw+((q[:,0]-PP[k][0])/f)[:,None]*R-((q[:,1]-PP[k][1])/f)[:,None]*U;p,t,_,_=m.cast(np.repeat(o[None],len(d),0),d);return (o+d*t[:,None])[p>=0]
def dens(L,n=60):
    L=np.array(L,float);l=np.r_[0,np.cumsum(np.linalg.norm(L[1:]-L[:-1],axis=1))];s=np.linspace(0,l[-1],n);return np.c_[np.interp(s,l,L[:,0]),np.interp(s,l,L[:,1])]
def bump(P,m,k,L,w,d,fade=.35,mir=0):
    q=onhead(m,k,dens(spline([list(a)+[0] for a in L],40)[:,:2],420))
    if mir:q=q*[1,-1,1]
    t=cKDTree(q);r,i=t.query(P,distance_upper_bound=w*3.2);g=np.isfinite(r);e=np.minimum(i,len(q)-1-i)/len(q);a=np.zeros(len(P));a[g]=np.exp(-(r[g]/w)**2)*np.clip(e[g]/fade*2+.25,0,1);return a*d
m=M(P,F);N=m.N;off=np.zeros(len(P))
for k,L,w,d in [('A',[(832,418),(868,438),(908,440)],.26,-.23),('A',[(922,442),(952,476),(985,506)],.22,-.22),('A',[(705,488),(745,464),(778,444)],.15,-.20),('A',[(612,546),(655,556),(700,548)],.12,-.16),('D',[(842,655),(870,655)],.07,-.10),
  ('A',[(690,436),(752,414),(782,384),(812,366)],.17,.13),('A',[(826,392),(872,402),(912,420),(950,452)],.14,.20),('A',[(797,415),(795,470),(800,520)],.20,.12),('A',[(915,470),(930,520)],.2,.10),('A',[(1000,460),(1030,500),(1035,545)],.2,.10),
  # the fold from the wing of the nose to the corner of the mouth
  ('A',[(372,628),(405,670),(432,715),(448,770),(452,812)],.13,-.07),('A',[(330,640),(372,690),(405,745)],.25,.03),
  # torn hollow under the lower lip
  ('A',[(150,960),(165,1010),(150,1050)],.22,-.18)]:off+=bump(P,m,k,L,w,d)
fw=np.zeros(len(P))
# the lids stand out like shutters, hollow above and below; the hollow of the chin under the lower lip; the wing of the nose
for L,w,d in [([(442,492),(488,470),(532,466),(582,488)],.30,.27),([(427,560),(525,567),(600,560)],.13,-.15),([(362,495),(412,447),(463,420),(549,425)],.24,-.10),([(352,598),(368,640),(356,676)],.14,-.13),([(130,975),(190,985),(255,990),(320,985)],.50,-.38),([(120,905),(200,885),(300,868),(385,850)],.17,.09)]:
    for mir in(0,1):fw=fw+bump(P,m,'A',L,w,d,mir=mir)
# ribs of the frame that show through the cloth
RIB=[('D',[(168,398),(330,392),(490,392),(610,396),(735,398)]),('D',[(505,175),(500,260),(488,392)]),('D',[(505,175),(545,110),(588,60)]),('D',[(505,175),(560,195),(630,235),(703,264)]),('D',[(268,185),(400,172),(505,175)]),('D',[(268,185),(276,290),(268,398)]),('D',[(470,405),(500,440),(545,500),(552,560),(560,612)]),('D',[(425,415),(385,458),(368,490),(395,545),(400,600)]),('D',[(265,405),(272,470),(290,540)]),
 ('C',[(265,425),(440,420),(700,415),(985,425)]),('C',[(455,430),(450,560)]),('C',[(712,430),(715,610),(985,625)]),('A',[(1010,300),(1035,420),(1025,560)]),('A',[(395,175),(395,300)]),('B',[(1142,668),(1145,740),(1140,900)]),('A',[(1016,690),(1012,800),(1002,960)]),('A',[(700,628),(790,632),(900,655),(1010,668),(1100,665)])]
for k,L in RIB:off+=bump(P,m,k,L,.13,.055 if k!='A' else .035,.1)
E=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]];n=len(P);A=sp.csr_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),(n,n));A.data[:]=1;W=sp.diags(1/np.asarray(A.sum(1)).ravel())@A
for _ in range(5):off=.4*off+.6*(W@off)
for _ in range(8):fw=.4*fw+.6*(W@fw)
P=P+N*off[:,None]+fw[:,None]*np.array([.978,0,-.208])
for _ in range(3):P=P+(np.clip(np.abs(off)/.1,0,1)*.5)[:,None]*(W@P-P)
# ---- stretched planes: a coarse net of corners, flat between them, half mixed in
rng=np.random.default_rng(5);m=M(P,F);N=m.N
a,b,c=(P[F[:,i]] for i in range(3));ar=np.linalg.norm(np.cross(b-a,c-a),axis=1)/2;cum=np.cumsum(ar);pick=F[np.searchsorted(cum,rng.random(60000)*cum[-1]),0]
seeds=[];cu=[c_[0][::max(1,len(c_[0])//14)] for c_ in CUR if len(c_[0])>8 and len(c_[0])<130];t=cKDTree(P)
for q in cu:
    d,i=t.query(q);seeds+=[j for j,e in zip(i,d) if e<.15]
def rad(p):f=np.clip((p[0]-1.5)/2,0,1)*np.clip((3.6-abs(p[1]))/1,0,1);return (.95+.35*np.clip((p[2]-8)/3,0,1))*(1-f)+.50*f
S=[];SP=np.empty((0,3))
for j in seeds:
    if len(S)==0 or np.linalg.norm(SP-P[j],axis=1).min()>.24:S.append(j);SP=P[S]
for j in pick:
    if np.linalg.norm(SP-P[j],axis=1).min()>rad(P[j]):S.append(j);SP=P[S]
lab=cKDTree(SP).query(P)[1];L3=lab[F];g=(L3[:,0]!=L3[:,1])&(L3[:,1]!=L3[:,2])&(L3[:,0]!=L3[:,2]);T=np.unique(np.sort(L3[g],1),axis=0);T=L3[g][np.unique(np.sort(L3[g],1),axis=0,return_index=True)[1]]
low=M(SP,T);o=P+N*.8;p,tf,_,_=low.cast(o,-N);d=.8-tf;ok=(p>=0)&(np.abs(d)<.34);d=np.where(ok,d,0)
# keep lids and lips soft
key=np.concatenate([q for c_ in SLIT for q in [c_[0]]]);dk=cKDTree(key).query(P)[0];w=(.62-.22*np.clip((P[:,0]-1.5)/1.5,0,1)*np.clip((3.6-np.abs(P[:,1]))/1,0,1))*np.clip((dk-.05)/.35,.12,1)
n=len(P);E=np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]];A=sp.csr_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),(n,n));A.data[:]=1;W=sp.diags(1/np.asarray(A.sum(1)).ravel())@A
d=d*w;d[:nt*3]=0;d[-nt*5:]=0;off_=0
for _ in range(3):d=.5*d+.5*(W@d)
P=P+N*d[:,None];print('corners',len(S),'planes',len(T),'moved',np.abs(d).mean().round(3))
# the crown: rows close together, smoothed
g=np.zeros(n);g[-nt*26:]=np.linspace(0,1,26).repeat(nt)
for _ in range(120):P=P+(g*.6)[:,None]*(W@P-P)
R_=P[-nt*30:-nt*29].copy();c0=R_.mean(0);rz=R_[:,2].mean();zt=rz+.10
for q in range(29):
    t=(q+1)/29.6;x=c0+(R_-c0)*(1-t);x[:,2]=R_[:,2]*(1-t)+rz*t+(zt-rz)*(1-(1-t)**2);P[(nr-29+q)*nt:(nr-28+q)*nt]=x
print('crown radius',np.linalg.norm(R_-c0,axis=1).max().round(2))
m=M(P,F);rg=np.random.default_rng(2);ao=np.zeros(n)
for _ in range(40):
    r=rg.normal(size=(n,3));r/=np.linalg.norm(r,axis=1)[:,None];r=m.N+r*.98;r/=np.linalg.norm(r,axis=1)[:,None]+1e-9;p,t,_,_=m.cast(P+m.N*.03,r);ao+=np.where(p<0,1,np.clip(t/2.6,0,1))
ao/=40
for _ in range(6):ao=.4*ao+.6*(W@ao)
from scipy.ndimage import gaussian_filter
G_=P.reshape(nr,nt,3);n_=m.N.reshape(nr,nt,3);el=np.linalg.norm(G_[1:]-G_[:-1],axis=2).mean(),np.median(np.linalg.norm(G_[:,1:]-G_[:,:-1],axis=2));cav=0
for sg,w_ in((.35,1.6),(.8,1.)):
    q=np.stack([gaussian_filter(G_[...,a],(sg/el[0],sg/el[1]),mode=('nearest','wrap')) for a in range(3)],-1);cav=cav+np.clip(((q-G_)*n_).sum(-1),0,None)*w_
cav[-60:]=0;cav[:60]=0;cav=cav.ravel();print('hollow',np.percentile(cav,[50,80,90,95,99]).round(3));ao=ao*(1-.62*np.clip(cav/.42,0,1)**.8)
print('shade',np.percentile(ao,[1,5,20,50]).round(2));np.savez('cloth.npz',P=P,sh=D['sh'],cam=D['cam'],N=m.N,ao=ao)
