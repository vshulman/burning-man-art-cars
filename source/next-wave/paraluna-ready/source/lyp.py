# crowd(site folder, need): the changes for the crowd of Paraluna in people.js, night.js and app.js, as {file: new text}
import os
def crowd(d,need):
    out={}
    def put(f,pairs):
        s=open(os.path.join(d,f)).read()
        for a,b in pairs:
            need(s.count(a)==1,f'{f}: {s.count(a)} x {a[:70]}');s=s.replace(a,b)
        out[f]=s
    put('people.js',[("import{model,next,again,bite}from'./load.js';","import{model,next,again,bite}from'./load.js';\nimport{REST,dark,rest,seed}from'./lying.js';"),
 ("this.ride={kind:'ride',n:33,at:r};r+=33;","this.ride={kind:'ride',n:33,at:r};r+=33;this.lie={kind:'lie',n:REST,at:r};r+=REST;"),
 ("this.write(pi*this.fr+this.ride.at+f,RE,qs,jp)}}","this.write(pi*this.fr+this.ride.at+f,RE,qs,jp)}\n   for(let f=0;f<REST;f++){rest(this,RE,f>>1,f&1,qs,at,jp,L_,R_);this.write(pi*this.fr+this.lie.at+f,RE,qs,jp)}}"),
 ("  for(const m of this.mesh.flat())this.group.add(m)}","  for(const m of this.mesh.flat())this.group.add(m);this.group.add(this.dark=dark(this.o.low?70:200),this.still=seed(this))}"),
 # no sharp shadows from this crowd: a soft dark spot under each does it, for much less work
 ("replace('#include <begin_vertex>','pose();vec3 transformed=gP;')};m.customProgramCacheKey","replace('#include <begin_vertex>','if(i5.w<0.)gP=vec3(0.,-90.,0.);else pose();vec3 transformed=gP;')};m.customProgramCacheKey"),
 ("vF=mix(i3.rgb*.6+i4.rgb*.4,","vF=mix(i5.w<0.?i3.rgb*.12+i4.rgb*.88:i3.rgb*.6+i4.rgb*.4,"),
 ("vec3(.75,.68,.6),.30)*i5.w","vec3(.75,.68,.6),i5.w<0.?.08:.30)*i5.w"),
 # light that comes from above, for a glow below 0
 ("*(.62-.38*wn.y)+.30*pow(1.-abs(dot(normal,normalize(vViewPosition))),3.))","*(vF.r<0.?-(.50+.62*wn.y):.62-.38*wn.y)+(vF.r<0.?-.10:.30)*pow(1.-abs(dot(normal,normalize(vViewPosition))),3.))"),
 ("if(vX.y>.5)totalEmissiveRadiance+=diffuseColor.rgb*vF*.9*vX.x;","if(vX.y>.5)totalEmissiveRadiance+=diffuseColor.rgb*abs(vF)*.9*vX.x;")])
    put('night.js',[("import * as THREE from 'three';","import * as THREE from 'three';\nimport{Lying}from'./lying.js';"),
 ("  if(F)F.end();","  if(F){(this.lie||(this.lie=new Lying(this.o.low,this.o.solid))).tick(F,e,dt,uN.value,wet);F.end()}")])
    put('app.js',[("for(const m of f.mesh.flat()){for(const x of v)jobs.push(prebuild(R,scene,x,m));await next()}","for(const m of[...f.mesh.flat(),f.dark,f.still]){for(const x of v)jobs.push(prebuild(R,scene,x,m));await next()}")])
    return out
