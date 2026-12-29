import sys
p=sys.argv[1].rstrip('/')+'/cars.js'; s=open(p).read(); i=s.index("{id:'mayan-warrior-galaxyer'"); j=s.index("\n {id:",i); c=s[i:j]
for a,b in(("w:22.5","w:25.5"),("size:7.3e6","size:SIZE"),("view:[5.5,2.2,-26],ty:4.9,tall:11.8,wb:9.5,R:.47,hit:4.6,top:10","view:[9,2.2,-28],ty:5.4,tall:13.6,wb:14.2,R:.52,hit:5.2,top:11"),("chase:27,seat:[5.55,5.7,.45],box:[-.2,8.1,1.5]","chase:30,seat:[6.65,5.92,.7],box:[.2,11,1.8]"),
 ("flame:[0,9.6,-1]","flame:[0,10.6,-1.45]"),("lz:[[-5.72,7.75,-.9],[5.72,7.75,-.9],[-2.45,3.0,-1.75],[2.45,3.0,-1.75]],mid:[0,2.0,.85]","lz:[[-6.24,8.4,-1.75],[6.44,8.4,-1.75],[-1.95,3.65,-3.05],[1.95,3.65,-3.05]],mid:[0,2.6,1.95]"),
 ("head:[0xdfe8ff,30,[10.8,2.2,0],[26,-.2,0]],neck:[0xffa040,42,[0,7.5,-4.5],[0,1,-5]],a:[0xff8a28,30,[-4.5,1.6,-3.6]],b:[0xff8a28,30,[4.5,1.6,-3.6]],c:[0xffb060,8,[0,4.6,-1.6]],d:[0xffa050,8,[8.8,4.6,-2.6]]","head:[0xdfe8ff,30,[12.4,1.6,0],[27,-.2,0]],neck:[0xffa040,42,[0,8.2,-5.5],[0,1,-6]],a:[0xff8a28,30,[-5,1.8,-4.8]],b:[0xff8a28,30,[5,1.8,-4.8]],c:[0xffb060,8,[0,5,-1.9]],d:[0xffa050,10,[9.6,3.4,-4]]")):
    assert c.count(a)==1,a; c=c.replace(a,b)
c=c.replace("two flame jets and an animal guide at the front","two flame jets and a golden face at the front").replace("SIZE",sys.argv[2] if len(sys.argv)>2 else "8.7e6")
open(p,'w').write(s[:i]+c+s[j:]); print('ok')
