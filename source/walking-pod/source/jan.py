# Theo Jansen's leg, the numbers Walking Pod's legs were traced from. Leg reaches towards -x from its crank at 0,0; units: see SC
import math
SC=.0122
def ci(p,r,q,s,sg):
    dx,dy=q[0]-p[0],q[1]-p[1]; d=math.hypot(dx,dy); a=(r*r-s*s+d*d)/(2*d); h=math.sqrt(max(0,r*r-a*a)); return (p[0]+(a*dx-sg*h*dy)/d,p[1]+(a*dy+sg*h*dx)/d)
B_=(-38,-7.8)
def leg(t):
    P=(15*math.cos(t),15*math.sin(t)); C=ci(P,50,B_,41.5,-1); D=ci(P,61.9,B_,39.3,1); E=ci(B_,40.1,C,55.8,1); F=ci(E,39.4,D,36.7,-1); H=ci(F,65.7,D,49,-1); return dict(P=P,B=B_,C=C,D=D,E=E,F=F,H=H)
if __name__=='__main__':
    for i in range(0,360,45): print(i,{k:(round(v[0]),round(v[1])) for k,v in leg(math.radians(i)).items()})
    S=[leg(math.radians(i))['H'] for i in range(360)]; m=min(y for x,y in S); print('foot low',m,'top',max(y for x,y in S),'C max',max(leg(math.radians(i))['C'][1] for i in range(360)))
    print('stance',[(i,round(S[i][0])) for i in range(0,360,10) if S[i][1]<m+3])
