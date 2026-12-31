FACEW=.0015
across('b1 b2 cB','b0',3,.6)
across('u1 u2 u3 cT','u0',2,.5);across('l1 l2 l3 cB','l0',2,.5);across('lg','lf',1,.2)
CUR.append((np.array([X['uf']+[.05,0,0]]),1,0))
across('tTs r2 r3 r4','tT',2,.4);across('tBs','tB',2,.3)
across('s2 s1 r4','sM',2,.4);both('n1 n2 n3 n4 n1',2,.3)
both('e1 e2 e3 e4 e5 e6',2,.5);both('e1 em e6',2,.6);both('w1 wm w2',2,.6);both('w4 wn w3',2,.4);both('k1 k2 k3 k4',1,0)
both('b_1 b_2 b_3 b_4',2,.7);both('c1 c2 c3',1,.3);both('c3 e1',1,.3);both('p1 p2',1,.0);add('m1 m2 m3 m4 tT',2,0);both('g1 g2 g3',1.5,.4)
for q in('sk','v1','v2'):
    for s_ in('','_'):CUR.append((np.array([X[q+s_] if q+s_ in X else X[q]*[1,-1,1]]),1,0))
# the chin: it stands on the ground, a hollow under the lip
CUR.append((np.array([[5.55,0,1.15],[5.32,0,.85],[5.35,0,.45],[5.5,0,0.0],[5.6,0,-.5]]),1.5,0))
def slt(names,mid=None):
    k=names.split();return [spline([X[a+'_'] for a in k[::-1]]+[X[mid]]+[X[a] for a in k],96)] if mid else [spline([X[a+s_] for a in k],48) for s_ in('','_')]
SLIT=[(p,.10,.035) for p in slt('b1 b2 cB','b0')]+[(p-np.array([0,0,.05]),.16,.05) for p in slt('e1 em e6')]
