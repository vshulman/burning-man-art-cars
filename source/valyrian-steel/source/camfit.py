# fits both of the owner's photos to one set of car dimensions, so any pixel can be read off as metres
import numpy as np
from scipy.optimize import least_squares
def proj(c,P):  # c: x,y,z,yaw,pitch,roll,f ; W,H
    x,y,z,yaw,pit,rol,f,W,H=c; d=np.array(P,float)-[x,y,z]
    F=np.array([np.cos(pit)*np.cos(yaw),np.cos(pit)*np.sin(yaw),np.sin(pit)]); R=np.array([np.sin(yaw),-np.cos(yaw),0]); U=np.cross(R,F)
    R,U=R*np.cos(rol)+U*np.sin(rol),U*np.cos(rol)-R*np.sin(rol)
    q=d@F; return np.array([W/2+f*(d@R)/q,H/2-f*(d@U)/q])
RF,RR=.475,.665
def pts(v):
    wb,tf,tr=v; xf=wb/2; xr=-wb/2
    A=[((xf,tf+.21,RF),(340,1180)),((xr,tr+.24,RR),(2012,1203)),((xf,tf+.17,0),(345,1279)),((xr,tr+.25,0),(2020,1361)),((xf+RF,tf+.17,RF),(249,1180)),((xr+RR,tr+.25,RR),(1838,1200)),((xr-RR,tr+.25,RR),(2186,1200)),((xf,-tf+.17,0),(590,1222)),((xr,tr+.25,2*RR),(2005,1046))]
    B=[((xf,tf+.21,RF),(805,1633)),((xf,-tf+.17,0),(345,1687)),((xf,tf+.17,0),(790,1812)),((xr,tr+.25,RR),(1613,1370)),((xr,tr+.25,0),(1600,1492)),((xr,tr+.25,2*RR),(1615,1262)),((xf,-tf+.17,RF),(322,1573))]
    return A,B
def res(v):
    A,B=pts(v[:3]); f=v[3]; c1=[*v[4:10],f,2576,1932]; c2=[*v[10:16],f,1932,2576]; r=[]
    for S,c in((A,c1),(B,c2)):
        for P,p in S: r+=list((proj(c,P)-p)/6)
    r+=[(v[0]-7.1)/.12,(v[1]-1.07)/.04,(v[2]-1.02)/.05,(f-1860)/150,v[9]/.02,v[15]/.02]; return r
v0=[7.1,1.07,1.02,1860,0,9,1.6,-1.45,0,0,  7.,5.,1.8,np.radians(215),-.1,0]
s=least_squares(res,v0,loss='soft_l1',max_nfev=4000); v=s.x
C1=[*v[4:10],v[3],2576,1932]; C2=[*v[10:16],v[3],1932,2576]
def un(c,px,py,axis,val):  # ray through a pixel, cut with plane axis=val
    x,y,z,yaw,pit,rol,f,W,H=c
    F=np.array([np.cos(pit)*np.cos(yaw),np.cos(pit)*np.sin(yaw),np.sin(pit)]); R=np.array([np.sin(yaw),-np.cos(yaw),0]); U=np.cross(R,F); R,U=R*np.cos(rol)+U*np.sin(rol),U*np.cos(rol)-R*np.sin(rol)
    d=F*f+R*(px-W/2)-U*(py-H/2); o=np.array([x,y,z]); t=(val-o[axis])/d[axis]; return o+d*t
if __name__=='__main__':
    print('dims',v[:4].round(3),'\nC1',np.round(C1,3),'\nC2',np.round(C2,3)); A,B=pts(v[:3])
    for S,c in((A,C1),(B,C2)):
        for P,p in S: print(np.round(P,2),p,proj(c,P).round())
