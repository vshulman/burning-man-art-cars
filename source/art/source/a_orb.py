from artlib import *
b=A();R=12.5;C=V((0,0,4.2+R))
b.tint=(1,1,1);b.lathe('mir',C,(0,0,1),[(-math.cos(a)*R,math.sin(a)*R) for a in np.linspace(0,pi,49)],96)
# leaning lattice mast: four corner tubes, braces between them
A0=V((-5.4,0,.25));A1=C+V((-1.6,0,-R*.93));d=(A1-A0).normalized();s=V((0,1,0));u=s.cross(d).normalized();w0,w1=.95,.80;dk=(.30,.31,.33);N=5
P=lambda k,q:A0.lerp(A1,k)+(s*q[0]+u*q[1])*(w0+(w1-w0)*k)
Q=[(-1,-1),(1,-1),(1,1),(-1,1)]
for q in Q:b.bar('stl',P(0,q),P(1.12,q),.15,.15,tint=dk)
for i in range(N+1):
    for j in range(4):b.bar('stl',P(i/N,Q[j]),P(i/N,Q[(j+1)%4]),.08,.08,tint=dk)
    if i<N:
        for j in range(4):e=(Q[j],Q[(j+1)%4]) if (i+j)%2 else(Q[(j+1)%4],Q[j]);b.bar('stl',P(i/N,e[0]),P((i+1)/N,e[1]),.07,.07,tint=dk)
b.bx('stl',(-5.4,0,.13),(5.0,4.4,.05),tint=(.24,.23,.22))
for y in(-2.1,0,2.1):b.bx('stl',(-5.4,y,.13),(5.2,.18,.26),tint=(.2,.2,.2))
for x in(-7.9,-5.4,-2.9):b.bx('stl',(x,0,.13),(.18,4.4,.26),tint=(.2,.2,.2))
done(b,'the-orb')
