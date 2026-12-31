#!/usr/bin/env python3
# wear.py <site folder>: run once. Bass from a parked car scuffs the ground at its speakers: loose dust is blown off the crust and settles as a soft rim farther out.
import sys
D=sys.argv[1];T={}
def ed(f,a,b):
    if f not in T: T[f]=open(D+'/'+f,encoding='utf8').read()
    if T[f].count(a)!=1: sys.exit('%s changed (%d), nothing written: %s'%(f,T[f].count(a),a[:70]))
    T[f]=T[f].replace(a,b)
# the track map: height in red as before, green now says "worn by bass". A wheel or the wind clears it
ed('tracks.js',"gl_FragColor=vec4(h,w,0.,a);}`","gl_FragColor=vec4(h,0.,0.,a);}`")
ed('tracks.js'," line(f,n,w,d){",""" // one kick from speakers between a and b (n points out), wearing the ground a little further: r metres of reach, k 0..1 how deep it can get, q how much of that this kick adds
 wear(a,b,n,r,k,q,noise,y){if(!this.ws){const v=()=>({value:new THREE.Vector4()});this.wm=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.ShaderMaterial({transparent:true,depthTest:false,depthWrite:false,toneMapped:false,side:THREE.DoubleSide,uniforms:{uA:v(),uB:v(),uD:v(),uS:v(),uE:v(),uNz:{value:noise}},
   vertexShader:'uniform vec4 uA,uB,uD;varying vec2 vL,vP;void main(){vL=vec2(position.x*(uB.x+9.),mix(-1.6,uB.y*2.7,position.y+.5));vP=uA.xy+uA.zw*vL.x+uB.zw*vL.y;gl_Position=vec4((vP/uD.z-uD.xy)*2.-1.,0.,1.);}',
   fragmentShader:`uniform vec4 uA,uB,uD,uS,uE;uniform sampler2D uNz;varying vec2 vL,vP;void main(){float s=dot(vP,uA.zw),L=uB.x*.5;
    // every stretch of the wall blows a tongue of its own length; past the ends it wraps round
    float o=dot(vP,uB.zw);vec2 wp=vec2(texture2D(uNz,vP*.043).r,texture2D(uNz,vP*.043+.41).r)-.5;
    float to=texture2D(uNz,vec2(s*.055,.31+o*.006)).r,fi=texture2D(uNz,vec2(s*.23+wp.x*.5,o*.035)).r,gr=texture2D(uNz,vP*.31+wp).r,br=texture2D(uNz,vP*.12+wp*.6).r*.55+texture2D(uNz,vP*.47).r*.45;
    // one kick only lifts dust here and there, somewhere else each time
    float km=smoothstep(.38,.60,texture2D(uNz,vec2(s*.085+uE.x,uE.y+vL.y*.03)).r*.7+texture2D(uNz,vP*.23+uE.yx).r*.3);
    float st=smoothstep(.42,.60,texture2D(uNz,vec2(s*.40+wp.y*.7,o*.045+wp.x*.3)).r),pa=smoothstep(.34,.56,br);
    float e=max(0.,abs(vL.x)-L+.6),d=length(vec2(e*uB.y/2.4,max(vL.y,0.)))/(uB.y*(.45+to))+(fi-.5)*.7+(br-.5)*.5;float in_=smoothstep(-1.6,-.2,vL.y);
    float bare=smoothstep(1.,.15,d)*in_*mix(1.,pa,uS.w)*mix(1.,.25+.75*st,uS.z),rim=smoothstep(.45,1.05,d)*smoothstep(1.9,.95,d)*in_*mix(1.,st,uS.z)*mix(1.,smoothstep(.68,.44,br),uS.w*.8);
    float ed=smoothstep(L+4.4,L+2.6,abs(vL.x))*smoothstep(uB.y*2.65,uB.y*1.9,vL.y);bare*=ed*uS.x;rim*=ed*uS.y;
    float h=.502-.46*bare*uD.w+.42*rim*uD.w,w=clamp(max(bare,rim)*1.5,0.,1.);gl_FragColor=vec4(h,w,0.,uK*km*smoothstep(0.,.25,w));}`.replace('void main','uniform float uK;void main')}));this.wm.material.uniforms.uK={value:0};this.wm.frustumCulled=false;this.ws=new THREE.Scene();this.ws.add(this.wm)}
  const u=this.wm.material.uniforms,s=this.size,dx=b.x-a.x,dz=b.z-a.z,L=Math.hypot(dx,dz)||1,cx=(a.x+b.x)/2,cz=(a.z+b.z)/2,R=L/2+5+r*2.8;u.uA.value.set(cx,cz,dx/L,dz/L);u.uB.value.set(L,r,n.x,n.z);u.uK.value=q;u.uS.value.set(...y);u.uE.value.set(Math.random(),Math.random(),0,0);
  for(let i=Math.floor((cx-R)/s);i<=Math.floor((cx+R)/s);i++)for(let j=Math.floor((cz-R)/s);j<=Math.floor((cz+R)/s);j++){u.uD.value.set(i,j,s,k);this.draw(this.ws,500)}}
 line(f,n,w,d){""")
# the ground reads it from the sample it already takes
ed('world.js',"float gTrk;vec2 gRut;`)","uniform vec4 uWv;float gTrk,gWear,gBare,gPile;vec2 gRut;`)")
ed('world.js',"float h=texture2D(uTrk,tuv).r;","vec2 hw=texture2D(uTrk,tuv).rg;float h=hw.r;gWear=min(1.,hw.g*1.25)*m*2.*(1.-uWet);")
ed('world.js',"gTrk*=pk;gRut*=pk;}","pk=mix(pk,1.,gWear);gTrk*=pk;float gn=texture2D(uNz,p*.19+.21).r*.5+s*.5;gWear*=smoothstep(gn*.45-.12,gn*.45+.25,gWear);gRut*=pk*(1.+gWear*uWv.z);}")
ed('world.js'," float bk=0.;{vec2 q=p*mat2("," gBare=gWear*smoothstep(.0,.22,-gTrk)*uWv.x;gPile=gWear*smoothstep(.0,.20,gTrk)*uWv.y;if(gWear>.004){float cr=dot(a,vec3(.4,.4,.2))/dot(texture2D(uC,p*.24,5.).rgb,vec3(.4,.4,.2));c0*=mix(vec3(1.),vec3(.74,.70,.65)*pow(cr,1.6),gBare);c0=mix(c0,vec3(.55,.43,.305)*(.84+.32*n2),gPile*.78);}\n float bk=0.;{vec2 q=p*mat2(")
ed('world.js',"*(1.-tk.w*clamp(-gTrk,0.,1.))+","*(1.-tk.w*clamp(-gTrk,0.,1.)*(1.-gWear)+1.1*gBare-.72*gPile)+")
ed('world.js',"const u={uC:{value:texC},","const u={uWv:{value:new THREE.Vector4(.5,.5,2,0)},uC:{value:texC},")
# every kick of a car that stands still
ed('app.js',"dirF.set(0,0,sd).transformDirection(r.root.matrixWorld);kd.thump(","dirF.set(0,0,sd).transformDirection(r.root.matrixWorld);if(still&&!(c.sf&&sd!=c.sf)){const y=WEAR.y;gr.u.uWv.value.set(...y[1]);tracks.wear(tmp,tmp2,dirF,WEAR.r*y[2]*(.55+.45*sb)*(1-.7*Math.exp(-r.wn/22)),Math.min(1,WEAR.k*(.5+.5*sb)),WEAR.q*Math.min(1,p*sb),nzT,y[0])}kd.thump(")
ed('app.js',"function dustKick(r,d,p){const c=r.c,","// WEAR, how a parked sound car scuffs the ground. r: metres, k: how deep, q: share added per kick (the reach grows over the first 20 to 30 kicks). It fades like tire tracks do\n// y: the look (Crust and ripples). First four: how much bare crust, how much settled dust, streaky, patchy. Next: how dark, how pale, how much relief. Last: reach\nconst WEAR={r:3.4,k:1,q:.26,y:[[1,.8,.55,.6],[.75,.6,1.7,0],1.15]};\nfunction dustKick(r,d,p){const o=r.root.position,w=r.wearAt,still=w&&Math.hypot(o.x-w[0],o.z-w[1])<.12;r.wearAt=[o.x,o.z];r.wn=still?(r.wn||0)+1:0;const c=r.c,")
for f in T: open(D+'/'+f,'w',encoding='utf8').write(T[f])
