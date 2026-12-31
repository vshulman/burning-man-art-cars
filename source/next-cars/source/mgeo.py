# shared between the picture (mtex.py) and the model (maria.py): outlines traced from the 1959 El Camino drawings. y is half width on the drawing times .935 (drawing is wider than the real 2.03 m)
W=.935
def smooth(P,k=6):
    n=len(P); o=[]
    for i in range(n):
        a,b,c,d=P[i-1],P[i],P[(i+1)%n],P[(i+2)%n]
        for j in range(k):
            t=j/k; o.append(tuple(.5*(2*b[q]+(c[q]-a[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t*t+(3*b[q]-a[q]-3*c[q]+d[q])*t**3) for q in(0,1)))
    return o
EYE=smooth([(y*W,z) for y,z in[(.42,.712),(.60,.755),(.78,.795),(.92,.805),(1.02,.785),(1.045,.735),(1.02,.695),(.92,.685),(.75,.69),(.58,.70)]])
# brows: y and q, q = height on the front face (drawing z)
BROWZ=smooth([(y*W,z) for y,z in[(.125,.853),(.19,.885),(.50,.890),(.75,.880),(.90,.868),(1.0,.852),(.90,.836),(.75,.825),(.50,.815),(.19,.820)]])
NOSE=1.40 # metres of skin from the windscreen to the crease above the brows; the front face follows below it
FZ=lambda z:NOSE+(.915-z)
BROW=[(y,FZ(z)) for y,z in BROWZ]
tg_uv=lambda y,z:(3.25+y,2.34+(1.06-z))
ho_uv=lambda y,q:(q,3.42+y)
