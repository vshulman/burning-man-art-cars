# python3 install.py <site folder> [1|2|3]: bikes that hit potholes and choppy ground. Needs grounding/bikes (rides.js). Checks every spot first and changes nothing if one is missing. Run once.
import sys,os
S=sys.argv[1].rstrip('/')+'/';W=sys.argv[2] if len(sys.argv)>2 else '1';H=os.path.dirname(os.path.abspath(__file__))+'/'
E={'night.js':[
("import {jolt} from './rides.js';","import {jolt} from './bounce.js';"),
("this.B.a[o+11]=a.bp}","this.B.a[o+11]=a.bp;this.B.a[o+24]=a.st||0}"),
# the fork, front wheel and bar turn about the head tube
("float cp=cos(k1.w),sp=sin(k1.w);p.xy=mat2(cp,sp,-sp,cp)*p.xy;","float st=L(6).x;if(st!=0.&&(b==2||b==0&&(p.x>.345+(.75-p.y)*.25||p.y>.97&&p.x>.0))){float ax=.39-.25*(p.y-.60),dx=p.x-ax;p.x=ax+dx*cos(st)+p.z*sin(st);p.z=p.z*cos(st)-dx*sin(st);}float cp=cos(k1.w),sp=sin(k1.w);p.xy=mat2(cp,sp,-sp,cp)*p.xy;"),
("lean:a.k=='ride'?a.lean+(a.wob||0):0,","lean:a.k=='ride'?a.lean+(a.wob||0):0,j:a.k=='ride'?a:null,"),
],'people.js':[
("i0,i1,i2,i3,i4,i5;attribute vec2 aE","i0,i1,i2,i3,i4,i5,i6;attribute vec2 aE"),
("for(let i=0;i<6;i++){const a=new THREE.InstancedBufferAttribute","for(let i=0;i<7;i++){const a=new THREE.InstancedBufferAttribute"),
# i6: the bike's nose, then the upper body against it: up, forward, sideways. Hands and feet stay where the bike is
(" p*=i2.y;float c0"," p*=i2.y;if(i6!=vec4(0.)){float k=smoothstep(.95,1.34,p.y)*smoothstep(.05,.30,distance(vec3(p.xy,abs(p.z)),vec3(.115,1.125,.275))),u=max(0.,p.y-1.)*k;p.y+=i6.y*k;p.x-=i6.z*u;p.z+=i6.w*u;float c1=cos(i6.x),s1=sin(i6.x);p.xy=mat2(c1,s1,-s1,c1)*p.xy;}float c0"),
("S(5,...a.tint,a.glow);","S(5,...a.tint,a.glow);const J=a.j;if(J)S(6,J.bp||0,J.sag||0,J.nod||0,J.sway||0);else S(6,0,0,0,0);"),
],'rides.js':[
("export class Rides{","jolt.n2=n2; // bounce.js puts its bumps where the wisps fly\nexport class Rides{"),
# the holes a near bike is about to meet are worn into the map of tracks before it gets there, and a struck one gives a puff
("if(!w)this.w.set(a,w={on:0,o:0});","if(!w)this.w.set(a,w={on:0,o:0});if(a.hit&&d<D&&RIDE.dust)for(const o of[1,2])if(a.hit&o)this.wisp(o>1?X:FX,o>1?Z:FZ,c*a.v*.35+(random()-.5)*.5,s*a.v*.35+(random()-.5)*.5,RIDE.dust*(.22+.5*a.hk)*a.fade,.20+.14*a.hk);"),
("const m=hypot(X-w.x,Z-w.z);if(m<.22)continue;","const m=hypot(X-w.x,Z-w.z);if(m<.22)continue;if(d<D)for(let u=w.on==1?1:7;u<7.3;u+=.3){const h=jolt.holeAt?.(a.x+c*u,a.z+s*u);if(h&&!(this.now-this.hs.get(h[3])<12)){this.hs.set(h[3],this.now);if(this.hs.size>900)this.hs.clear();this.hq.push(h)}}w.on=2;"),
("this.w=new Map();this.q=[];","this.w=new Map();this.hs=new Map();this.hq=[];this.q=[];"),
("const q=this.q,A={},B={},t=this.t,","const q=this.q,A={},B={},t=this.t;for(const h of this.hq){t.dent(h[0],h[1],h[2],h[3]);h[4]=(h[4]||0)+1}this.hq=this.hq.filter(h=>h[4]<(this.low?2:4));const "),
],'tracks.js':[
# a pothole in the map of tracks: a round, uneven hollow with a crumbled rim
("void main(){float u=abs(vU.x),w=vU.w;","void main(){if(vU.z>0.){float g=atan(vU.y,vU.x),r=length(vU.xy)*1.5*(1.+.13*sin(g*2.+vU.z*40.)+.09*sin(g*5.+vU.z*90.)+.05*sin(g*11.+vU.z*60.)),b=smoothstep(1.,.62,r),m=smoothstep(.85,1.05,r)*smoothstep(1.48,1.08,r)*(.6+.4*sin(g*3.+vU.z*70.));gl_FragColor=vec4(.502-.48*b*vU.w+.34*m*vU.w,min(1.,1.1*vU.w),0.,max(b,m)*.55);return;}float u=abs(vU.x),w=vU.w;"),
("this.U[u+2]=0;","this.U[u+2]=this.dn||0;"),
(" line(f,n,w,d){"," dent(x,z,l,i,d=1){const r=l*2.;this.dn=.01+(Math.abs(i)%97)/100;this.quad(x-r,z+r,x-r,z-r,x+r,z+r,x+r,z-r,-1,1,d);this.dn=0}\n line(f,n,w,d){"),
],'app.js':[
("import {Rides,RIDE as BIKES} from './rides.js';","import {Rides,RIDE as BIKES} from './rides.js';import {readGround,FEEL} from './bounce.js';"),
("groundPack(R,x.image,gt)","{groundPack(R,x.image,gt);readGround(R,gt)}"),
("window.__app.bikes=BIKES;","window.__app.bikes=BIKES;window.__app.feel=FEEL;"),
]}
O={}
for f,L in E.items():
    t=open(S+f,encoding='utf8').read();assert 'bounce.js' not in t,f+' already has it'
    for a,b in L:assert t.count(a)==1,(f,t.count(a),a);t=t.replace(a,b)
    O[f]=t
j=open(H+'bounce.js',encoding='utf8').read();assert j.count('RIDE.way=3;')==1
# the rougher ground of round3 reads the dust map lower: feel what it draws
if 'mA-0.13+' in open(S+'world.js',encoding='utf8').read():assert j.count('ss(mA+e*.96,')==1;j=j.replace('ss(mA+e*.96,','ss(mA-.13+e*.96,')
for f,t in O.items():open(S+f,'w',encoding='utf8').write(t)
open(S+'bounce.js','w',encoding='utf8').write(j.replace('RIDE.way=3;','RIDE.way=%s;'%W));print('bikes feel the ground: ok, way',W)
