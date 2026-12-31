# python3 install.py <site folder>: bikes that sit on the ground. Checks every spot first and changes nothing if one is missing. Run once.
import sys,os,shutil
S=sys.argv[1].rstrip('/')+'/';H=os.path.dirname(os.path.abspath(__file__))+'/'
E={'night.js':[
("import {haze,shared} from './sky.js';","import {haze,shared} from './sky.js';\nimport {jolt} from './rides.js';"),
# the bike's nose goes up and down (kept in the spare slot of its paint)
("float cl=cos(X.x),sl=sin(X.x);p.yz=mat2(cl,sl,-sl,cl)*p.yz;","float cp=cos(k1.w),sp=sin(k1.w);p.xy=mat2(cp,sp,-sp,cp)*p.xy;n.xy=mat2(cp,sp,-sp,cp)*n.xy;float cl=cos(X.x),sl=sin(X.x);p.yz=mat2(cl,sl,-sl,cl)*p.yz;"),
("this.bk[a.b].v=a.v;this.bikeAt(a.b,a.x,a.z,a.h,ln,a.spin,a.crank,a.fade,a.fade)}","this.bk[a.b].v=a.v;jolt(a,dt);ln=a.lean+a.wob;this.bikeAt(a.b,a.x,a.z,a.h,ln,a.spin,a.crank,a.fade,a.fade);const o=a.b*this.B.w*4;this.B.a[o+1]=a.by;this.B.a[o+11]=a.bp}"),
("const y2=y*cl-z*sl,z2=y*sl+z*cl;return o.set(","const y2=y*cl-z*sl+(rd?a.by:0),z2=y*sl+z*cl;return o.set("),
("F.add({pi:a.pi,x:a.x,z:a.z,h:a.h,lean:a.k=='ride'?a.lean:0,","F.add({pi:a.pi,x:a.x,y:a.k=='ride'?a.by:0,z:a.z,h:a.h,lean:a.k=='ride'?a.lean+(a.wob||0):0,"),
],'app.js':[
("import {Tracks} from './tracks.js';","import {Tracks} from './tracks.js';\nimport {Rides,RIDE as BIKES} from './rides.js';let rides=null;"),
("gr.u.uMir.value=mir.rt.texture;","rides=new Rides(tracks,dustP.m.uniforms,n3t,kd.w.uniforms.uKd,low);scene.add(rides.mesh);window.__app.bikes=BIKES;gr.u.uMir.value=mir.rt.texture;"),
("contacts();wearTracks(dt);tracks.flush();","contacts();wearTracks(dt);if(rides)rides.update(dt,life,cam.position,mud.dry,state.wind*.75+state.dust*3,state.wind*.25+state.dust);tracks.flush();"),
]}
O={}
for f,L in E.items():
    t=open(S+f,encoding='utf8').read();assert 'rides.js' not in t,f+' already has it'
    for a,b in L:assert t.count(a)==1,(f,t.count(a),a);t=t.replace(a,b)
    O[f]=t
for f,t in O.items():open(S+f,'w',encoding='utf8').write(t)
shutil.copy(H+'rides.js',S+'rides.js');print('bikes: ok')
