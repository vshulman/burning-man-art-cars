# python3 place.py cx cz turn: writes pieces.txt for a runway whose middle is at cx,cz. turn: degrees, 0 runs straight out from the Man towards 12:00
import math,json,sys
cx,cz,t=map(float,sys.argv[1:4]);r=math.radians(t);cs,sn=math.cos(r),math.sin(r);u=(-sn,-cs);C=(cx,cz);h=(C[0]-u[0]*(15.5*9.83+8),C[1]-u[1]*(15.5*9.83+8))
o=[""" {id:'sonic-runway',m:'sonic-mic',n:'Sonic Runway',y:2016,by:'Rob Jensen, Warren Trezevant and team',d:"Thirty-two rings of light, 1,000 feet long. Music played at one end races down them at the speed of sound.",x:%.2f,z:%.2f,r:%.5f,rad:3,h:3.6,hit:[],lamps:[],pool:[]},"""%(h[0],h[1],r)];hits=[]
for i in range(8):
    z=-(i-3.5)*9.83;hits+=[[-1.48,round(z,2),.2],[1.62,round(z,2),.32]]
for k in range(4):
    s=(k-1.5)*8*9.83;o.append(" {id:'sonic-runway-%d',m:'sonic-runway',run:%d,len:36,n:'',x:%.2f,z:%.2f,r:%.5f,rad:37,h:3.6,hq:['steel','frame','iron'],hit:%s,lamps:[[0,1.5,0,6.5,C(0,0,0)],[0,1.5,1,6.5,C(0,0,0)],[0,1.5,2,6.5,C(0,0,0)]],pool:[]},"%(k+1,k,C[0]+u[0]*s,C[1]+u[1]*s,r,json.dumps(hits,separators=(',',':'))))
open('pieces.txt','w').write('\n'.join(o)+'\n');print(h)
