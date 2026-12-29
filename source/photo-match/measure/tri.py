import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as R
d=np.load('ba.npz'); C=d['C']; pp=np.array([1280,853.])
def ray(c,px): 
    v=R.from_rotvec(C[c][:3]).as_matrix().T@np.array([(px[0]-pp[0])/(C[c][6]*1000),(px[1]-pp[1])/(C[c][6]*1000),1]); return C[c][3:6],v/np.linalg.norm(v)
def tri(obs):
    A=np.zeros((3,3)); b=np.zeros(3)
    for c,px in obs: o,v=ray(c,px); M=np.eye(3)-np.outer(v,v); A+=M; b+=M@o
    X=np.linalg.solve(A,b); e=[np.linalg.norm(np.cross(X-ray(c,px)[0],ray(c,px)[1])) for c,px in obs]; return X.round(2),np.round(max(e),2)
zh=lambda x,y:(0,(380+x/2,940+y/2)); h1=lambda x,y:(1,(230+x/2,1000+y/2)); h2=lambda x,y:(2,(130+x/2,1130+y/2)); zt=lambda x,y:(0,(1730+x/2.5,940+y/2.5)); d6=lambda x,y:(1,(x*1.28,y*1.28)); d2=lambda x,y:(2,(x*1.28,y*1.28))
def on(o,axis,val): p,v=ray(*o); return (p+v*(val-p[axis])/v[axis]).round(2)
if __name__=='__main__':
    T=dict(tip=[zh(37,255),h1(0,235)],nose=[zh(220,822),h1(105,650)],coptopL=[zt(720,470),d2(1722,935),d6(1655,897)],coptopR=[zt(815,475),d2(1790,935),d6(1700,900)],copbotL=[zt(478,805),d2(1575,1057),d6(1560,1018)],copbotR=[zt(630,805),d2(1685,1057),d6(1640,1018)],footL=[zt(505,735),d2(1600,1035)],footR=[zt(565,735),d2(1640,1035)],wtop=[zt(822,458),d2(1846,925)],wtop6=[zt(822,458),d6(1748,893)],wtopL=[zt(650,455),d2(1690,925)],waist=[zt(690,870),d2(1775,1065)],
     shR0=[zt(640,438),d6(1622,895)],flag=[zt(640,438),d2(1722,925)],pillL=[(0,(350+660,200+660)),d6(910,665)])
    for k,o in T.items(): print(k,*tri(o))
    for y in(1.55,.8,.4,0): print('y',y,'wheel contact rear',on((0,(350+1497,200+1275)),1,y),'front wheel',on((0,(350+556,200+1328)),1,y),'waist',on(zt(690,870),1,y),'low out',on(zt(890,1268),1,y),'low copper TL',on(zt(290,865),1,y),'TR',on(zt(615,865),1,y),'BR',on(zt(832,1280),1,y),'BL',on(zt(628,1288),1,y),'black BL',on(zt(515,1298),1,y),'lat bot L',on((0,(1150,1492)),1,y))
