import numpy as np
from scipy.optimize import least_squares
R=.33
A=dict(sz=(864,1068),side=-1,w=dict(FR=(347.6,874.5,33.3),FL=(464.7,869.5,30.3),RR=(188.6,854.5,29.3),RL=(297.4,849.5,27.6)))
B=dict(sz=(480,640),side=1,w=dict(FL=(310.5,539.4,28),FR=(207.7,531,25),RL=(398.6,519.2,22.3)))
def cam(p):
    f,cx,cy,cz,yaw,pit,rol=p; fw=np.array([np.cos(yaw)*np.cos(pit),np.sin(yaw)*np.cos(pit),np.sin(pit)]); r=np.cross(fw,[0,0,1]); r/=np.linalg.norm(r); u=np.cross(r,fw); c,s=np.cos(rol),np.sin(rol); return f,np.array([cx,cy,cz]),fw,r*c+u*s,-r*s+u*c
def pr(p,X,sz):
    f,C,fw,r,u=cam(p); d=np.asarray(X,float)-C; z=d@fw; return np.stack([sz[0]/2+f*(d@r)/z,sz[1]/2-f*(d@u)/z],-1)
def wp(n,wb,tr): return np.array([wb/2*(1 if n[0]=='F' else -1),tr/2*(1 if n[1]=='L' else -1),R])
def res(q):
    wb,tr=q[:2]; o=[(wb-2.6)*.3,(tr-1.6)*2]
    for P,p in((A,q[2:9]),(B,q[9:16])):
        for n,(x,y,r) in P['w'].items():
            c=wp(n,wb,tr); a=pr(p,[c,c+[0,0,R],c-[0,0,R]],P['sz']); o+=[a[0][0]-x,a[0][1]-y,((a[2]-a[1])[1]/2-r)*1.5]
        o+=[p[6]*60,(p[3]-1.6)*2]
    return o
best=None
for fa in(900,1500,2500):
  for ya in(110,130,150):
    for yb in(-150,-130,-110):
      za=fa*R/33;zb=fa*.6*R/28
      ya_,yb_=np.radians(ya),np.radians(yb)
      q=[2.6,1.6,fa,-za*np.cos(ya_)+0,-za*np.sin(ya_),1.6,ya_,-.0,0,fa*.6,-zb*np.cos(yb_),-zb*np.sin(yb_),1.6,yb_,0,0]
      try:s=least_squares(res,q,x_scale=np.maximum(np.abs(q),.1),max_nfev=600)
      except Exception as e: continue
      if best is None or s.cost<best.cost: best=s
q=best.x; print('cost',best.cost); np.set_printoptions(precision=2,suppress=True)
print('wb,tr',q[:2],'\nA',q[2:9],np.degrees(q[6]),'\nB',q[9:16],np.degrees(q[13])); print(np.array(res(q)))
np.save('/root/work/cams.npy',q)
def at(P,p,u,v,plane,val):
    f,C,fw,r,uu=cam(p); d=fw+r*(u-P['sz'][0]/2)/f-uu*(v-P['sz'][1]/2)/f; t=(val-C['xyz'.index(plane)])/d['xyz'.index(plane)]; return C+d*t
if __name__=='__main__':
    for n,u,v,pl,val in[('back top',290,608,'y',0),('booth top rear',215,638,'y',-.85),('booth top fr',350,628,'y',-.85),('booth bot rear',215,752,'y',-.85),('booth bot fr',352,752,'y',-.85),('divider',318,640,'y',-.85),('rump',190,690,'y',-.4),('nose tip',567,695,'y',0),('chin',520,732,'y',0),('head top',505,583,'y',0),('eye',492,655,'y',-.4),('chest low',455,825,'y',0),('chest front',500,745,'y',0),('horn R elbow',398,583,'x',1.9),('horn L elbow',590,597,'x',1.9),('horn R tip',350,522,'x',1.9),('horn L tip',614,556,'x',1.9),('burner R',351,452,'x',1.9),('burner L',615,492,'x',1.9),('belly',330,800,'y',-.5),('post r',290,555,'y',0),('post f',403,535,'y',0),('postbase',290,608,'y',0),('umb top',435,503,'y',0)]: print('A',n,at(A,q[2:9],u,v,pl,val))
    for n,u,v,pl,val in[('booth top fr',310,335,'y',.85),('booth top rear',444,358,'y',.85),('bot rear',446,448,'y',.85),('nose',150,400,'y',0),('head top',222,292,'y',0),('elbow L',395,268,'x',1.9),('elbow R',178,312,'x',1.9),('tip L',423,222,'x',1.9),('tip R',152,262,'x',1.9),('burner L',423,180,'x',1.9)]: print('B',n,at(B,q[9:16],u,v,pl,val))
