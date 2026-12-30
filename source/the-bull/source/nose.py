from tri import *
import numpy as np
np.set_printoptions(precision=3,suppress=True)
for n,R in dict(ring=[a(487,695,-1),b(216.6,390)],padTopRear=[a(525,683,-1),b(186,381)],padLowRear=[a(524,712,-1),b(193.5,408)],eye=[a(492,655,-1),b(205,363)]).items(): X,e=tri(R);print(n,X,'off',round(e,3))
# silhouettes on the middle plane and at the side the camera sees last
for n,u,v in[('forehead',555.6,640.4),('strap low',558.5,680.5),('front',567.5,693),('front low',566.7,712),('chin',557,722),('jaw',541,729),('nostril',545,698.5)]:
  print('A',n,[at(A,q[2:9],u,v,'y',y).round(2)[[0,2]].tolist() for y in(0,-.15,-.25,.2)])
for n,u,v in[('strap top',157.5,364.7),('pad top',154,380),('front',148.6,391),('front low',151.5,407.5),('chin',158,413.5),('jaw',193.5,423),('pad side top',186,381)]:
  print('B',n,[at(B,q[9:16],u,v,'y',y).round(2)[[0,2]].tolist() for y in(0,.15,.25,-.2)])
print(q[2:16])
