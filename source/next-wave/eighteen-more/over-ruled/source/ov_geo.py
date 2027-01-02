# NO DANCING (Over Ruled): outlines of the nine letters, paths of the nine stories, places of posts and boxes, measured on a drone photo taken straight from the front (132.9 px = 1 m)
import numpy as np,math
S=132.9;PX=lambda x:(x-2510)/S;PZ=lambda y:2.438+(646-y)/S
P=lambda L:[(PX(x),PZ(y)) for x,y in L];C=lambda L:P([(x*2.4855,y*2.4855) for x,y in L])
def arc(cx,cy,rx,ry,a0,a1,n):return [(cx+rx*math.sin(math.radians(a0+(a1-a0)*i/n)),cy-ry*math.cos(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]   # clock angles, 0 up, clockwise, in picture px
ang=lambda cx,cy,x,y:math.degrees(math.atan2(x-cx,-(y-cy)))%360
LET=[
('N',P([(143,158),(262,157),(470,404),(469,157),(601,157),(604,645),(490,645),(277,391),(278,645),(145,645)]),[]),
('O',P(arc(923.5,402,264,257,0,360,28)[:-1]),[P(arc(923.5,404,128,129,0,360,26)[:-1])]),
('D',P([(1476,161)]+arc(1697,402,249,242,0,180,15)+[(1478,645)]),[P([(1612,276)]+arc(1686,401,125,125,0,180,13)+[(1612,526)])]),
('A',P([(2190,161),(2320,161),(2531,649),(2391,649),(2359,569),(2161,569),(2127,650),(1990,650)]),[P([(2257,325),(2311,461),(2203,461)])]),
('N',P([(2584,160),(2710,160),(2908,407),(2916,160),(3047,161),(3046,645),(2927,645),(2722,397),(2715,645),(2583,645)]),[]),
('C',P([(3601,253),(3553,206)]+arc(3388,402,252,252,38,-234,21)+arc(3402,399,131,131,-233,52,17)),[]),
('I',P([(3654,163),(3787,162),(3784,648),(3652,648)]),[]),
('N',P([(3886,163),(4014,163),(4207,410),(4217,164),(4345,165),(4340,647),(4222,647),(4022,399),(4011,647),(3881,647)]),[]),
('G',P([(4880,366),(4879,586)]+arc(4658,405,252,252,139,397,21)+[(4836,192),(4880,226)]+arc(4677,405,136,136,412,166,15)+[(4752,521),(4752,460),(4658,460),(4659,366)]),[])]
def rnd(pts,r=.10,n=5):  # soften the corners of a path
    o=[np.array(pts[0])]
    for a,b,c in zip(pts,pts[1:],pts[2:]):
        a,b,c=map(np.array,(a,b,c));u=a-b;v=c-b;k=min(r,np.linalg.norm(u)*.45,np.linalg.norm(v)*.45);p=b+u/np.linalg.norm(u)*k;q=b+v/np.linalg.norm(v)*k;o+=[(1-t)**2*p+2*t*(1-t)*b+t*t*q for t in np.linspace(0,1,n)]
    return o+[np.array(pts[-1])]
TXT=[
(0,rnd(C([(83,243),(83,88),(92,84),(208,238),(217,232),(218.5,74)]),.13),"I was facing a 10 year mandatory minimum my lawyer told me, even though I hadn’t hurt anyone. At night, I dreamt of losing my family, career, and all my joy in life."),
(1,C(arc(371.5,161.8,80,79,1,352,70)),"I have OCD. My wonderful brain has developed a myriad of rules I have to follow. I feel out of balance most of the time like I can’t simply be."),
(2,rnd(C([(621,236),(621,88)]+arc(684,161.8,74,74,0,180,30)+[(632,236)]),.07),"I told myself I could never transition. Too much career and personal risk. But something inside me wouldn’t be silenced. I did it anyway."),
(3,rnd(P([(2081,600),(2222,232),(2262,214),(2298,236),(2433,591)]),.16),"My love of dancing was as bad as his cheating and abuse, my religious leaders told me. But I broke free."),
(3,P([(2175,505),(2336,505)]),"Now, I teach dance."),
(4,rnd(C([(1201,84),(1201,236),(1194,241),(1077,90)]),.06),"It became a political thing, the Three Strikes law. They hit me with the Death Penalty. I had to take the plea deal."),
(4,C([(1066,87),(1066,236)]),"I was 21; my kid was 2. I was locked up for 35 years."),
(5,C(arc(1363,161.8,79,79,139,402,50)),"I was locked up for eight months, for a lie. I tried to explain many times, but no one in power listened to me."),
(6,C([(1497,238),(1497,89)]),"As a Black woman, I have to educate. It’s exhausting."),
(7,rnd(C([(1588,239),(1588,90),(1595,86),(1714,238),(1722,234),(1723.5,84)]),.13),"As firstborn son, I was never allowed any weakness. Without help, my anxiety & depression gets heavier. But now, with medical treatment, I have hope."),
(8,rnd(C([(1887,166),(1938,166),(1938,200)]+arc(1874,163,79,79,126,402,50)),.06),"In coming out as lesbian, I lost my family. I tried to deny and hide from myself for a long time. Living freely & choosing myself is liberating.")]
POST=[-17.84,-14.23,-10.23,-7.81,-4.52,-1.27,1.44,5.13,9.05,13.80,17.60];ZB=(3.08,5.47)
BOX=[-15.36,-11.67,-5.68,-1.67,2.1,6.10,8.28,10.95,15.05];YB=-7.1;WORD=["Don’t","let","what’s","wrong","blind","you","to","what’s","right"]
# where each letter lies: two pictures of 1024 px, 8.35 m each
K=1024/8.35;TILE=[[[0,4,6],[7,1]],[[2,3],[5,8]]];AT={};TL={}
bb=[(min(p[0] for p in o),min(p[1] for p in o),max(p[0] for p in o),max(p[1] for p in o)) for _,o,_ in LET]
for t,R in enumerate(TILE):
    for r,q in enumerate(R):
        x=.05
        for i in q:AT[i]=(x-bb[i][0],.10+r*4.10-bb[i][1]);TL[i]=t;x+=bb[i][2]-bb[i][0]+.06
        assert x<8.37,x
UV=lambda i,x,z:((x+AT[i][0])*K/1024,(z+AT[i][1])*K/1024)
