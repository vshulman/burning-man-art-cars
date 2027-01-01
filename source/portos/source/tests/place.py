# picks places for the banks by chance, by the game's own needs only. obst.json: what stands on the playa (obst.js)
import json,math,random
d=json.load(open('/root/w/obst.json'));R=random.Random(2027)
P=[(x,z,r+4) for _,x,z,r in d['pieces']]+[(793,-714,10)]+[(x,z,r) for x,z,r in d['solid']]+[(x,z,3) for x,z in d['lights']]
PS=1.35;pad=(-160*PS,-520*PS,55)
def seg(px,pz,a,b):
    dx,dz=b[0]-a[0],b[1]-a[1];t=max(0,min(1,((px-a[0])*dx+(pz-a[1])*dz)/(dx*dx+dz*dz)));return math.hypot(px-a[0]-dx*t,pz-a[1]-dz*t)
def ray(x,z,h,L):h=math.radians(h);return((x-25*math.cos(h),z+25*math.sin(h)),(x+L*math.cos(h),z-L*math.sin(h)))
# kept open: the two starts straight ahead, and the long view from the Man to the Temple and on to 6:00
LN=[(*ray(122,-52,186,300),16),(*ray(128,-28,183,300),16),((0,40),(0,-700),30),((-35,-500),(-35,-640),60),((35,-500),(95,-560),25)]
out=[]
def ok(x,z,h,r,gap):
    c,s=math.cos(r),math.sin(r);pts=[(x+u*c,z-u*s) for u in(-h,-h/2,0,h/2,h)]
    for px,pz in pts:
        if any(math.hypot(px-a,pz-b)<q+gap for a,b,q in P):return 0
        if any(seg(px,pz,a,b)<w for a,b,w in LN) or math.hypot(px-pad[0],pz-pad[1])<pad[2]+15:return 0
    return all(math.hypot(x-o[0],z-o[1])>170 for o in out)
def at(clock,rad):a=clock/6*math.pi;return math.sin(a)*rad,-math.cos(a)*rad
for name,n,(c0,c1),(r0,r1),gap in[('man',16,(0,12),(58,92),11),('inner-1',16,(2.3,5),(230,430),20),('inner-2',16,(7,9.7),(230,430),20),('inner-3',12,(10,12),(200,430),20),('temple',16,(10,12),(480,760),22),('deep-1',12,(10.3,13.7),(780,1120),25),('deep-2',12,(10.3,13.7),(780,1120),25)]:
    for t in range(200000):
        x,z=at(R.uniform(c0,c1),R.uniform(r0,r1));r=R.uniform(0,math.pi)
        if name=='temple' and not 70<math.hypot(x,z+580.5)<130:continue
        if ok(x,z,n*1.185/2+1,r,gap):out.append((round(x),round(z),round(r,2),n,name));break
    else:print('none for',name)
for o in out:print(o)
json.dump(out,open('/root/w/banks.json','w'))
