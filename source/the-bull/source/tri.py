import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from fit import *
def ray(P,p,u,v,m=1):
    f,C,fw,r,uu=cam(p); d=fw+r*(u-P['sz'][0]/2)/f-uu*(v-P['sz'][1]/2)/f; d/=np.linalg.norm(d); M=np.array([1,m,1]); return C*M,d*M
def tri(rays):
    S=np.zeros((3,3));b=np.zeros(3)
    for C,d in rays: Q=np.eye(3)-np.outer(d,d); S+=Q;b+=Q@C
    X=np.linalg.solve(S,b); return X,max(np.linalg.norm((np.eye(3)-np.outer(d,d))@(X-C)) for C,d in rays)
a=lambda u,v,m=1:ray(A,q[2:9],u,v,m); b=lambda u,v,m=1:ray(B,q[9:16],u,v,m)
if __name__=='__main__':
  # everything folded onto the left side (+y): a right side points mirrored (m=-1)
  for n,R in dict(
   elbow=[a(398,583,-1),a(590,597),b(395,268),b(178,312,-1)], tip=[a(350,522,-1),a(614,556),b(423,222),b(152,262,-1)], burner=[a(351,452,-1),a(615,492),b(423,180),b(152,222,-1)],
   boothTR=[a(215,638,-1),b(444,358)], boothTF=[a(350,628,-1),b(310,335)], boothBR=[a(215,752,-1),b(446,448)], boothBF=[a(352,752,-1),b(312,449)], divTop=[a(318,640,-1),b(332,345)], sillR=[a(215,683,-1),b(444,398)], 
   eye=[a(492,655,-1),b(205,363)], nose=[a(565,695),b(150,400)], headtop=[a(505,581),b(222,290)], ring=[a(486,693,-1),b(213,391)], eartip=[a(424,625,-1),b(275,325)], earbase=[a(455,650,-1),b(238,340)],
   postf=[a(403,535),b(249,277)], postr=[a(290,553),b(316,300)], postrBase=[a(290,608),b(320,342)], boxfront=[a(420,592,-1),b(270,320)],
   footF=[a(395,866,-1),b(335,531)], barF=[a(460,833),b(190,508,-1)]).items():
    X,e=tri(R); print(f'{n:10}',X.round(2),'off',round(e,2))
