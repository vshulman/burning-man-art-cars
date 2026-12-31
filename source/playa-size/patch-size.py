# python3 patch-size.py <site> [size]: the size of the playa, 1.35 unless told otherwise (2026-12-31). 1 is the first version's
import sys
S=sys.argv[1]+'/';D=sys.argv[2] if len(sys.argv)>2 else '1.35'
open(S+'size.js','w').write("""// How large the playa is: 1 = the first version (the Man to the Esplanade 430 m), 1.77 = the real one (2,500 ft).
// Places in art.js are written for size 1. Everything that has a place grows apart with PS; nothing itself changes size.
export const PS=%s;
const W=Math.min(1,(PS-1)*3);
// where a place of size 1 is now, and da: how far it turned around the Man. Inside the Esplanade places also turn into the empty half towards 6:00
export function grow(x,z){let r=Math.hypot(x,z)*PS,a=Math.atan2(x,-z),da=0;if(r<430*PS){da=a*.32*W;a+=da;r=Math.min(r*(1+.9*W*Math.max(0,-Math.cos(a))),Math.max(r,390*PS))}return{x:Math.sin(a)*r,z:-Math.cos(a)*r,da}}
"""%D)
def ed(f,*P):
    t=open(S+f,encoding='utf8').read()
    for a,b,*n in P:
        n=n[0] if n else 1;assert t.count(a)==n,(f,a,t.count(a));t=t.replace(a,b)
    open(S+f,'w',encoding='utf8').write(t)
def imp(f,after):ed(f,(after,after+"\nimport {PS} from './size.js';"))
imp('world.js',"import {PIECES} from './art.js';")
ed('world.js',('CITY_R=430,','CITY_R=430*PS,'),('*(ri>4?1.5:1);','*(ri>4?1.5:1)*(ri>1?PS:1);'),('at(12,430)','at(12,CITY_R)'),('*1150,','*1150*PS,'),('*1150]','*1150*PS]'),('N=low?2600:5200,','N=Math.round((low?2600:5200)*PS),'))
t=open(S+'art.js',encoding='utf8').read();j=t.index('// when each player of Dance Dance');assert t.count('// when each player of Dance Dance')==1
t=t[:j]+"// the playa grows: pieces move apart, and the parts of the Sonic Runway move as one. x0, z0: the place in size 1, da: how far it turned\n{const run=PIECES.filter(p=>p.id.startsWith('sonic-runway')),a=run.find(p=>p.run==1),b=run.find(p=>p.run==2),cx=a?(a.x+b.x)/2*(PS-1):0,cz=a?(a.z+b.z)/2*(PS-1):0;for(const p of PIECES){p.x0=p.x;p.z0=p.z;p.da=0;if(run.includes(p)){p.x+=cx;p.z+=cz}else{const g=grow(p.x,p.z);p.x=g.x;p.z=g.z;p.da=g.da;p.r-=g.da}}}\n"+t[j:]
k=t.index('import ');t=t[:k]+"import {PS,grow} from './size.js';\n"+t[k:]
open(S+'art.js','w',encoding='utf8').write(t)
imp('traffic.js',"import {at,CITY_R} from './world.js';")
ed('traffic.js',('z:-385','z:45-CITY_R',2),('R(520,760)','R(520,760)*PS'),('const k=Math.random();let g;','const k=!home&&Math.random()<(deep?.5:.25)*WILD?.9:Math.random();let g;'),('export const SOUND=','// on a larger playa more cars head for deep playa, and stay there longer\nconst WILD=Math.min(1,(PS-1)*3);\nexport const SOUND='),('CITY_R-8-X.hit:900','CITY_R-8-X.hit:900*PS'))
imp('app.js',"import {Art,PIECES} from './art.js';")
ed('app.js',('CITY_R-8-C.hit:910','CITY_R-8-C.hit:910*PS'),('rr>820||','rr>820*PS||'),('?CITY_R-9:880}','?CITY_R-9:880*PS}'),('x=S.pos.x+Math.cos(a)*d,z=S.pos.z-Math.sin(a)*d,m=CARS[i].hit+5;if(Math.hypot(x,z)>CITY_R-40||','far=PS>1&&i%6==0&&!PAL.includes(i),fa=(Math.random()-.5)*1.1,fr=(500+Math.random()*320)*PS,x=far?Math.sin(fa)*fr:S.pos.x+Math.cos(a)*d,z=far?-Math.cos(fa)*fr:S.pos.z-Math.sin(a)*d,m=CARS[i].hit+5;if(!far&&Math.hypot(x,z)>CITY_R-40||'),('d=75+Math.random()*260','d=75+Math.random()*260*PS'))
imp('drones.js',"import * as THREE from 'three';")
ed('drones.js',('PAD={x:-160,z:-520','PAD={x:-160*PS,z:-520*PS'))
LINKFN='''// the last number of a spot in a link is the size of the playa it was made on, in hundredths. Links without it are from size 1: the spot moves along with the piece it was near, or else with the ground
const SZ=Math.round(PS*100);
function moved(x,z,h){let b=null,d=1e9;for(const p of PIECES){const q=Math.hypot(p.x0-x,p.z0-z)-p.rad;if(q<d){d=q;b=p}}const T0=Math.hypot(x,z+430)-12;let X,Z,a=0;
 if(T0<35&&T0<d){X=x;Z=z+430-CITY_R}else if(b&&d<35){a=b.da;const u=x-b.x0,v=z-b.z0,c=Math.cos(a),s=Math.sin(a);X=b.x+u*c-v*s;Z=b.z+u*s+v*c}else if(Math.hypot(x,z)<45){X=x;Z=z}else{const R=Math.hypot(x,z);if(R>365&&R<432&&!(z<0&&Math.abs(x)<-z*1.7)){const k=(R+CITY_R-430)/R;X=x*k;Z=z*k}else{const g=grow(x,z);X=g.x;Z=g.z;a=g.da}}return{x:X,z:Z,h:h-a}}
'''
ed('link.js',("import {at,CITY_R} from './world.js';","import {at,CITY_R} from './world.js';"+"\nimport {PS,grow} from './size.js';"))
ed('link.js',('at(12,430)','at(12,CITY_R)'),('at(12.7,660)','at(12.7,660*PS)'),('880/','880*PS/'),('const m=/^(-?\\d{1,3}),(-?\\d{1,3})(?:,(-?\\d{1,3}))?$/.exec(s.trim());if(m){const x=+m[1],z=+m[2],k=','const m=/^(-?\\d{1,4}),(-?\\d{1,4})(?:,(-?\\d{1,3})(?:,(\\d{3}))?)?$/.exec(s.trim());if(m){let x=+m[1],z=+m[2],h=(+m[3]||0)*Math.PI/180;if(+m[4]!=SZ)({x,z,h}=moved(x,z,h));const k='),('h:(+m[3]||0)*Math.PI/180}}','h}}'),("((n(s.h*180/Math.PI)%360)+360)%360].join()","((n(s.h*180/Math.PI)%360)+360)%360,SZ].join()"),('export function where(s)',LINKFN+'export function where(s)'),('<890','<890*PS'),(':890)',':890*PS)'))
imp('tour.js',"import {CITY_R} from './world.js';")
ed('tour.js',('CITY_R-m:880','CITY_R-m:880*PS'))
ed('map.js',('EDGE=600','EDGE=CITY_R+170'))
ed('root.js',('<475)','<CITY_R+45)'))
r=open(S+'root.js',encoding='utf8').read()
if 'CITY_R}' not in r and 'CITY_R,' not in r: ed('root.js',('<CITY_R+45)','<430*PS+45)'));imp('root.js',"import {shared} from './sky.js';")
