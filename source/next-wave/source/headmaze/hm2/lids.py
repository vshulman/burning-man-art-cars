# the parts of the face that must be right: eyelids and lips as fine surfaces on curves through the marked corners
import numpy as np
def spline(P,n):
    # n+1 places at even steps on a smooth curve through P (centripetal Catmull-Rom)
    P=np.array(P,float);Q=np.r_[[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]];o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3];t=[0];[t.append(t[-1]+max(np.linalg.norm(q-p),1e-6)**.5) for p,q in((a,b),(b,c),(c,d))]
        for k in range(24):
            u=t[1]+(t[2]-t[1])*k/24;L=lambda p,q,s,e:(p*(e-u)+q*(u-s))/(e-s);A,B,C=L(a,b,t[0],t[1]),L(b,c,t[1],t[2]),L(c,d,t[2],t[3]);o.append(L(L(A,B,t[0],t[2]),L(B,C,t[1],t[3]),t[1],t[2]))
    o=np.array(o+[P[-1]]);l=np.r_[0,np.cumsum(np.linalg.norm(o[1:]-o[:-1],axis=1))];s=np.linspace(0,l[-1],n+1);return np.c_[[np.interp(s,l,o[:,k]) for k in range(3)]].T
NE,NL,NN=12,18,14
def curves(X):
    C={}
    for s in('','_'):
        g=lambda t:[X[n+s] for n in t.split()]
        C['E'+s]=spline(g('e1 e2 e3 e4 e5 e6'),NE);C['K'+s]=spline(g('k1 k2 k3 k4'),NE)
    f=lambda t:[X[n+'_'] for n in t.split()[::-1]]+[None]+[X[n] for n in t.split()]
    def both(t,m):r=f(t);r[len(r)//2]=X[m];return r
    C['U']=spline(both('u1 u2 u3 cT','u0'),NL);C['B']=spline(both('b1 b2 cB','b0'),NL);C['L']=spline(both('l1 l2 l3 cB','l0'),NL);C['R']=spline(both('tBs r2 r3 r4','tB'),NN);C['S']=spline(both('s2 s1 r4','sM'),NN)
    # one place for the ends that curves share
    C['L'][0],C['L'][-1]=C['B'][0],C['B'][-1];C['S'][0],C['S'][-1]=C['R'][0],C['R'][-1]
    return C
def eye(X,C,s):
    """rows from the top of the lid to the cheek; first and last row lie on the outline"""
    m=-1 if s else 1;g=lambda n:np.array(X[n+s]);n=NE;E,K=C['E'+s],C['K'+s];t=np.linspace(0,1,n+1)[:,None];ax=E[-1]-E[0];ax/=np.linalg.norm(ax)
    out=np.cross(ax,[0,0,1.])*m;out/=np.linalg.norm(out);out=out if out[0]>0 else -out
    L=spline([E[0],g('em')+out*.24,E[-1]],n);h=np.sin(np.pi*t);W=spline([g('w1'),g('wm')+out*.20,g('w2')],n);V=spline([g('w4'),g('wn')+out*.20,g('w3')],n);rows=[E]
    for a in(.10,.24,.42,.62,.82):rows.append(E*(1-a)+L*a+out*.20*h**.6*np.sin(np.pi*a)**.8+np.array([0,0,.07])*h**.6*np.sin(np.pi*a))
    rows+=[L+out*.03*h,L-[0,0,.07]*h**.4+out*.0]                       # the rolled edge of the upper lid
    rows+=[(L+W)/2-out*(.06+.24*h**.5)-[0,0,.02]]                            # the slit
    e=h**.35;rows+=[W-out*.05*e,W+out*.05*e-[0,0,.03]*h,V+out*.05*e,V-out*.03*e-[0,0,.03]*e]     # the lower lid, a ledge
    rows+=[V*.62+K*.38-out*(.10+.26*h**.6),V*.25+K*.75-out*(.05+.16*h**.6),K];return rows
CREASE_E=(5,7,9,10,11)
def lips(X,C):
    t=np.linspace(-1,1,NL+1)[:,None];h=np.sqrt(np.clip(1-t*t,0,1));f=np.array([1.,0,0]);U,B,L=C['U'],C['B'],C['L']
    up=[U]+[U*(1-a)+B*a+f*.20*np.sin(np.pi*a)*h-np.array([0,0,.05])*h*np.sin(np.pi*a) for a in(.22,.45,.7,.9)]+[B]
    lo=[B-f*.0]+[B*(1-a)+L*a+np.array([.05,0,.16])*np.sin(np.pi*a)*h for a in(.3,.62,.88)]+[L];return up,lo
