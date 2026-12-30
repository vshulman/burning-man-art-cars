# art3.py in out : adds Embrace and Dance Dance Immolation to the page's art.js (made against the shared site of 2026-12-30, 14:00 Pacific). Every text must be found exactly once
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:90]);s=s.replace(a,b)
assert 'dance-dance' not in s
r("pool:[[0,9,0,44,60,'b2']]}];","""pool:[[0,9,0,44,60,'b2']]},
 {id:'embrace',n:'Embrace',y:2014,by:'Matthew Schultz and The Pier Group',d:"Two figures seven stories tall. Stairs wound up inside to look out through their eyes. Burned at dawn.",x:-180,z:-142,r:.72,rad:13,h:22,hit:[[-7,0,4.9],[-3.4,0,4.6],[3.6,0,4.3],[7.4,0,4.2],[-7,4.6,2.9],[-3.6,5.4,2.4],[-.2,5.6,2.3],[-3,-6.4,2.6],[1,-6,2.4],[4.8,-6,2],[-6.6,-7.4,1.4],[8.6,4.2,2.4],[5,5,2.2],[8,-3.6,2.2],[-15.4,7.5,1],[-16,-5.4,1],[-6.2,-14.2,1],[14.6,8.4,1],[14.8,-7.2,1],[3.6,-13.8,1],[5.6,13.4,1]],lamps:[[-3,1,15,30,C(10.5,4.6,8.2)],[3,1,-15,30,C(9.5,4.2,8.4)],[.8,7,0,11,C(3.4,2.5,1.5)]],pool:[[-4,1.6,9,26,34,'e'],[4,1.6,-9,26,30,'e'],[8,1.6,8,22,20,'e']]},
 {id:'dance-dance-immolation',n:'Dance Dance Immolation',y:2005,by:'Interpretive Arson',d:"A dance game played in fireproof suits. Miss a step and a flamethrower fires in your face.",x:172,z:-134,r:-.62,rad:8.5,h:5.2,hit:[[-2.05,3.8,1.35],[2.05,3.8,1.35],[-3.4,3.9,.6],[3.4,3.9,.6],[-2.05,-.35,1.2],[2.05,-.35,1.2],[0,1.5,.7],[-2.05,1.5,1],[2.05,1.5,1],[-2.2,-7,.8],[-.75,-7,.8],[.75,-7,.8],[2.2,-7,.8],[-4.6,5,.7],[4.6,5,.7],[-3.6,-6.4,.5],[3.6,-6.4,.5]],lamps:[[-2.05,2.4,1.9,9,C(1.7,.72,.20)],[2.05,2.4,1.9,9,C(1.7,.72,.20)],[0,3.4,6.4,12,C(2.4,1.05,.32)]],pool:[[-2.05,2.2,2.2,22,60,'f'],[2.05,2.2,2.2,22,60,'f'],[0,2.4,5,18,22,'f'],[0,2.4,-5.4,14,10,'s']]}];
// when each player of Dance Dance Immolation gets the fire, the same for the flames and for their light
const JET='float jet(float t,float p){float x=fract(t*.127+p);return smoothstep(0.,.025,x)*smoothstep(.24,.17,x);}\\n',jet=(t,p)=>{const x=(t*.127+p)%1,s=(a,b,v)=>{v=Math.min(1,Math.max(0,(v-a)/(b-a)));return v*v*(3-2*v)};return s(0,.025,x)*s(.24,.17,x)};""")
r(".replace('#include <roughnessmap_fragment>','float roughnessFactor=clamp(vPk.r",".replace('#include <roughnessmap_fragment>',`float gnt=0.;if(abs(vPk.b-.08)<.02){float cx=floor(vAu.x/.34),ch=fract(sin(cx*91.7)*437.5),cv=vAu.y/2.1+ch*7.,h1=fract(sin(dot(vec2(cx,floor(cv)),vec2(12.99,78.23)))*43758.5),fa=smoothstep(330.,150.,dn);vec2 q=vec2(fract(vAu.x/.34),fract(cv));float gp=max(smoothstep(.10,.0,min(q.x,1.-q.x)),smoothstep(.03,.0,min(q.y,1.-q.y)));diffuseColor.rgb*=mix(.92,(.62+.75*h1)*(1.-.55*gp),fa);gnt=step(.55,h1)*smoothstep(.14,.04,q.x)*step(.2,q.y)*step(q.y,.2+.45*fract(h1*17.));diffuseColor.rgb*=1.-.8*gnt*fa;}float roughnessFactor=clamp(vPk.r")
r("vPk.g,.04,1.);').replace('#include <metal","vPk.g,.04,1.);`).replace('#include <metal")
r("`if(em>.01){vec3 c=vColor.rgb*vColor.rgb;float k=1.;","`totalEmissiveRadiance+=vec3(1.,.55,.22)*gnt*uNight*.9;if(em>.01){vec3 c=vColor.rgb*vColor.rgb;float k=1.;")
# dark gaps that light up from inside, and the game on the screen
r("else k=1.1;totalEmissiveRadiance+=c*k","""else if(em>.3)k=1.1;else if(em>.2){vec2 o=(vAu-.5)*vec2(1.4,1.);float T=uTime,rr=length(o),w=.5+.5*sin(atan(o.y,o.x)*6.+T*.8+sin(rr*14.-T*2.)*1.5);c=mix(vec3(.42,.02,.10),vec3(1.,.40,.03),w)*(.22+.5*rr);
      float g=step(.5,vAu.x),u=(fract(vAu.x*2.)-.08)/.21,id=floor(u);if(u>0.&&u<4.){vec2 p=vec2(fract(u)-.5,0.);float y=vAu.y/.147;for(int j=0;j<2;j++){float yy=j==0?y-5.35:y-T*1.5,row=j==0?0.:floor(yy);p.y=j==0?yy-.5:fract(yy)-.5;if(j==0&&abs(p.y)>.5)continue;if(j==1&&fract(sin(dot(vec2(row,id+g*4.),vec2(12.99,78.23)))*43758.5)<.74)continue;if(j==1&&y>6.3)continue;vec2 a=id<.5?vec2(p.y,-p.x):id<1.5?-p:id<2.5?p:vec2(p.y,p.x);float hd=max(abs(a.x)+a.y-.40,.10-abs(a.x)-a.y),d=min(max(hd,abs(a.x)-.36),max(abs(a.x)-.085,abs(a.y+.02)-.34));float e=smoothstep(.04,-.02,d);c=mix(c,vec3(.02),smoothstep(.11,.05,d)*.8);c=mix(c,j==0?vec3(.75):mod(row,2.)<.5?vec3(1.,.12,.45):vec3(.10,.65,1.),e);}}
      if(vAu.y<.06)c=vec3(1.,.72,.06)*step(.25,fract(vAu.x*24.))*step(.012,vAu.y)*step(.4,fract(sin(floor(vAu.x*24.)*7.7+floor(T*3.))*91.7));if(vAu.y>.955)c=mix(vec3(.08,.7,.15),vec3(.05),step(.72+.2*sin(T*.4),abs(vAu.x-.5)*2.));k=.52;}else{k=2.*smoothstep(.02,.4,uNight);diffuseColor.rgb=vec3(.013,.010,.007);}totalEmissiveRadiance+=c*k""")
# flames: serpent_fire.json has x, y, z, size; longer entries add a direction and a kind
r("async fire(P,g){const F=await fetch('models/art/serpent_fire.json')","async fire(P,g,url='models/art/serpent_fire.json'){const F=await fetch(url)")
r("b=new Float32Array(n*2);","b=new Float32Array(n*2),e=new Float32Array(n*4);")
r("b.set([i/n,(i*.6180339)%1],i*2)});","b.set([i/n,(i*.6180339)%1],i*2);e.set(f.length>4?[f[4],f[6],-f[5],f[7]]:[0,1,0,0],i*4)});G.setAttribute('ic',new THREE.InstancedBufferAttribute(e,4));")
r("vertexShader:`attribute vec4 ia;attribute vec2 ib;","vertexShader:JET+`attribute vec4 ia,ic;attribute vec2 ib;")
r("s=ia.w*(.55+1.25*k);vF=","s=ia.w*(.55+1.25*k);if(ic.w>2.5){k=.5+.12*sin(t*11.+ib.y*20.);s=ia.w*(.9+.2*sin(t*7.+ib.y*30.));}else if(ic.w>.5){k=jet(t-ib.y*.12,ic.w<1.5?0.:.43);s=ia.w*k*(.9+.15*sin(t*13.+ib.y*20.));}vF=")
r("d.y=0.;d=normalize(d);vec3 r=vec3(d.z,0.,-d.x);","vec3 up=normalize(mat3(modelMatrix)*ic.xyz);if(ic.w<.5)d.y=0.;d=normalize(d);vec3 r=normalize(cross(up,d)+vec3(1e-4,0.,0.));if(ic.w>3.5)vF.z=2.;")
r("vec3 p=b+r*position.x*2.17*s+vec3(.06*sin(t*1.3),1.,.0)*position.y*5.183*s*.62-vec3(0.,.12*s,0.);","vec3 p=b+r*position.x*2.17*s+(up+(ic.w<.5?vec3(.06*sin(t*1.3),0.,0.):vec3(0.)))*(position.y*3.213-.12)*s;")
r("(1.-smoothstep(.02,.07,vU.y))*.7);","(1.-smoothstep(.02,.07,vU.y))*.7);if(vF.z>1.5)c=vec3(.06,.20,1.)*(.3+1.4*h);")
r("if(P.id=='serpent-mother')await this.fire(P,G);","if(P.id=='serpent-mother')await this.fire(P,G);if(P.id=='dance-dance-immolation')await this.fire(P,G,'models/art/ddi_fire.json');")
r("b2:[1.7,.75,.28]}","b2:[1.7,.75,.28],e:[1.25,.62,.72],s:[1.3,.66,.22]}")
r("if(P.fl){const fk=","if(P.fl){const J=P.id=='dance-dance-immolation'?[jet(t,0),jet(t,.43)]:null,fk=")
r("P.lc.forEach((c,i)=>P.U.uAC.value[i].copy(c).multiplyScalar(fk));for(const e of P.pl)e[0][4].copy(e[1]).multiplyScalar(fk);","P.lc.forEach((c,i)=>P.U.uAC.value[i].copy(c).multiplyScalar(J?i<2?.03+J[i]*(.85+.15*Math.sin(t*17)):1:fk));P.pl.forEach((e,i)=>e[0][4].copy(e[1]).multiplyScalar(J?i<2?.05+J[i]*(.85+.15*Math.sin(t*17)):1:fk));")
open(sys.argv[2],'w').write(s)
