# the rhino's head: sections measured from the photos, and one flat layout (metres) for its plate picture
import numpy as np,math
A=lambda *p:np.array(p,float); HM=2.75
def cat_(P,k):
    P=np.array(P,float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for i in range(1,len(Q)-2):
        for t in np.linspace(0,1,k,endpoint=False):
            a,b,c,d=Q[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[P[-1]])
def res(P,n):
    P=cat_(P,10); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; t=np.linspace(0,L[-1],n); return np.stack([np.interp(t,L,P[:,i]) for i in range(P.shape[1])],1)
HS=[(2.90,[(.74,2.13),(.83,1.90),(.84,1.60),(.80,1.30),(.62,1.03),(.32,.87),(0,.83)]),
(3.25,[(.70,1.95),(.78,1.75),(.78,1.48),(.73,1.20),(.58,.95),(.30,.79),(0,.76)]),
(3.65,[(.63,1.72),(.71,1.55),(.72,1.32),(.68,1.08),(.55,.87),(.30,.745),(0,.72)]),
(4.00,[(.52,1.60),(.60,1.47),(.61,1.27),(.59,1.05),(.49,.86),(.28,.73),(0,.70)]),
(4.30,[(.36,1.52),(.49,1.38),(.55,1.18),(.56,.98),(.50,.80),(.28,.66),(0,.62)]),
(4.58,[(.33,1.43),(.46,1.28),(.55,1.09),(.61,.89),(.63,.70),(.54,.585),(0,.56)]),
(4.82,[(.32,1.32),(.43,1.20),(.53,1.03),(.60,.86),(.63,.70),(.58,.575),(0,.545)]),
(4.98,[(.28,1.25),(.38,1.14),(.46,.99),(.52,.85),(.55,.70),(.51,.575),(0,.55)]),
(5.08,[(.22,1.18),(.30,1.08),(.36,.96),(.41,.83),(.43,.69),(.40,.58),(0,.555)]),
(5.14,[(.13,1.10),(.18,1.02),(.21,.93),(.24,.82),(.25,.69),(.23,.59),(0,.565)])]

HQ=[res([(x,y,z) for y,z in P],20) for x,P in HS]; HU=np.stack([res(np.array(HQ)[:,j],46) for j in range(20)],1)
c=A(5.175,0,.85); TOP=A(5.14,0,1.125); E0=np.vstack([TOP[None],HU[-1]])
RW=np.stack([E0]+[c+(E0-c)*A(1-q,q2,q2) for q,q2 in((.45,.82),(.75,.55),(.93,.27),(1,.0))])
arc=lambda r:np.r_[0,np.cumsum(np.linalg.norm(np.diff(r,axis=0),axis=1))]
U=np.r_[0,np.cumsum(np.linalg.norm(np.diff(HU,axis=0),axis=2).mean(1))]+.04
UV=np.stack([np.stack([np.full(20,U[i]),.30+arc(HU[i])],1) for i in range(len(HU))])
UR=np.stack([.55+RW[...,1],2.40-(RW[...,2]-.85)],-1) # the nose end lies flat in the free lower part of the picture
