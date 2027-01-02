from PIL import Image,ImageDraw,ImageFilter
import random,math
S=1024
def save(im,n): im.resize((512,512),Image.LANCZOS).save(f'icons/{n}.png')
def bez(p,n=24):
    o=[]
    for a,b,c,d in p:
        for i in range(n):
            t=i/n;u=1-t
            o.append(tuple(u**3*a[k]+3*u*u*t*b[k]+3*u*t*t*c[k]+t**3*d[k] for k in(0,1)))
    return o
im=Image.new('L',(S,S));d=ImageDraw.Draw(im)
f=[((530,120),(560,300),(760,400),(760,620)),((760,620),(760,790),(650,890),(512,890)),((512,890),(370,890),(264,790),(264,630)),((264,630),(264,520),(320,450),(350,380)),((350,380),(370,450),(390,480),(430,500)),((430,500),(420,360),(450,220),(530,120))]
d.polygon(bez(f),fill=255)
g=[((525,560),(545,640),(620,680),(620,760)),((620,760),(620,830),(570,860),(512,860)),((512,860),(450,860),(404,830),(404,765)),((404,765),(404,690),(500,650),(525,560))]
d.polygon(bez(g),fill=0);save(im,'flame')
# worn dust noise
random.seed(3);n=Image.new('L',(S,S))
for k in range(6):
    s=4*2**k;m=Image.new('L',(s,s));m.putdata([random.randrange(256) for _ in range(s*s)]);n=Image.blend(n,m.resize((S,S),Image.BICUBIC),.45)
save(n,'noise')
def face(mode,n):
    im=Image.new('L',(S,S));d=ImageDraw.Draw(im);R=S/15
    G={0:['....','..']}
    pat={ 'smile':["...........","...........","..##...##..","..##...##..","...........","...........",".#.......#.","..#.....#..","...#####...","...........","..........."],
     'wow':["...........","..##...##..",".####.####.","..##...##..","...........","....###....","...#...#...","...#...#...","....###....","...........","..........."]}[mode]
    c=S/11
    for y,r in enumerate(pat):
        for x,q in enumerate(r):
            X=(x+.5)*c;Y=(y+.5)*c;w=c*.38
            d.ellipse([X-w,Y-w,X+w,Y+w],fill=255 if q=='#' else 22)
    save(im,n)
face('smile','face0');face('wow','face1')
