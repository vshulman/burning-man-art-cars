# fans/install.py <site>: adds dancers with fire fans. Once per copy, before or after patch-size.py. New file fans.js; changes night.js and people.js.
import sys,shutil,os; S=sys.argv[1].rstrip('/')+'/'; W={}
def R(f,*ab):
    s=W.get(f) or open(S+f,encoding='utf8').read()
    for a,b in ab: assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    W[f]=s
R('night.js',
 ("import {jolt} from './rides.js';","import {jolt} from './rides.js';\nimport {Fans,FAN_WHO} from './fans.js';"),
 ("spin:low?1:3,...o.n}","spin:low?1:3,fan:low?1:3,...o.n}"),
 ("n.dance+n.spin+1,PK=","n.dance+n.spin+n.fan+1,PK="),
 ("this.poi();this.chain();","this.poi();this.fans=new Fans(this.group,n.fan,{uPx,uTime:uT},low);this.chain();"),
 ("add('spin',{fi:i});","add('spin',{fi:i});\n  // dancers with fire fans: two who dance together, mirrored, and one alone\n  {let m=null;for(let i=0;i<n.fan;i++){const a=add('spin',{fan:i+1,mir:i&1,duo:n.fan>1&&i<2?1:0});if(a.duo)if(m){a.mate=m;a.seed=m.seed}else m=a}}"),
 # she and her friend stand side by side; the first ones are not far from where the visit starts
 ("if(this.open(a.x,a.z,1.5)&&!this.inView(a.x,a.z,e))break}a.fade=any?1:0;","if(a.fan){if(any&&!a.mate){const r=13+rnd()*22;a.x=this.fx+Math.cos(w)*r;a.z=this.fz+Math.sin(w)*r}if(a.mate&&t<8){const q=rnd()*TAU;a.x=a.mate.x+Math.cos(q)*2.9;a.z=a.mate.z+Math.sin(q)*2.9}if(e.cars.some(c=>this.gap(a.x,a.z,c)[0]<4))continue;if(!this.open(a.x,a.z,3))continue}if(this.open(a.x,a.z,1.5)&&!this.inView(a.x,a.z,e))break}a.fade=any?1:0;a.gone=1;"),
 ("if(a.k=='spin'){dn=1;a.fh=","if(a.fan){dn=1;const b=Math.atan2(-(e.cam.z-a.z),e.cam.x-a.x);if((a.tt=(a.tt??6+a.seed*12)-dt)<0){a.tt=15+rnd()*12;a.tn=TAU}if(a.tn>0){a.tn-=Math.max(0,a.tr||0)*dt;a.fh=a.h+1.1}else if(a.fb==null||Math.abs(wrap(b-a.fb))>.75){a.fb=b+(rnd()-.5)*.5;a.fh=a.fb}else a.fh=a.fb+.28*Math.sin(uT.value*.55+a.i)}else if(a.k=='spin'){dn=1;a.fh="),
 ("for(const a of this.a){if(a.fade<=0){if(a.k=='spin'){","this.fans.begin();for(const a of this.a){if(a.fan&&(!F||a.fade<=0||a.R>130)){a.gone=1;continue}if(a.fade<=0){if(a.k=='spin'){"),
 ("if(night&&a.glow>.03){if(a.k=='spin')","if(a.fan){const k=Math.max(N,this.fans.lit*.35);if(k>.01&&a.gx!=null){const f=.88+.07*Math.sin(uT.value*19+a.i*5)+.05*Math.sin(uT.value*31+a.i);this.puddle(a.gx,a.gz,[1,.40,.09],k*1.05*f*a.fade*clamp(1.9-a.gy*.5,.6,1.3),6)}}else if(night&&a.glow>.03){if(a.k=='spin')"),
 ("for(const p of this.all){{const t=p.ws!=wet","this.fans.end();for(const p of this.all){{const t=p.ws!=wet"),
 ("ok=n.map((p,i)=>i).filter(i=>a.k=='ride'","ok=n.map((p,i)=>i).filter(i=>a.fan?FAN_WHO.includes(n[i].id):a.k=='ride'"),
 ("this.deal=this.deal||{};const d=this.deal[a.k]=this.deal[a.k]?.length?this.deal[a.k]:","this.deal=this.deal||{};const dk=a.fan?'fan':a.k,d=this.deal[dk]=this.deal[dk]?.length?this.deal[dk]:"),
 ("  else if(a.k=='spin'||a.k=='kite'){const sl=","  else if(a.fan){r0=r1=this.fans.pose(a,dt,F,this)-a.pi*F.fr;c=null}\n  else if(a.k=='spin'||a.k=='kite'){const sl="),
 ("glow:(a.k=='spin'?.8:","glow:(a.fan?.03:a.k=='spin'?.8:"),
 ("a.tint=[0,0,0].map(()=>.7+rnd()*.65);","a.tint=[0,0,0].map(()=>.7+rnd()*.65);if(a.fan){const t=.42+rnd()*.2;a.tint=[t*1.05,t,t*.95]}"),
 ("  if(a.k=='spin')this.spinner(","  if(a.k=='spin'&&!a.fan)this.spinner("),
)
R('people.js',
 ("import{REST,dark,rest,seed}from'./lying.js';","import{REST,dark,rest,seed}from'./lying.js';\nimport{Fans,FAN_U,FAN_MAX,FAN_SLOT}from'./fans.js';"),
 ("m.customDepthMaterial=this.depth(l,T);","m.customDepthMaterial=this.depth(l,T,pi);"),
 # fingers close around the grip, and the light of both fans falls on whoever holds them
 ("varying vec3 vE,vF,vT;varying vec4 vX;varying float vFd;vec3 gP,gN;${this.o.wire}","varying vec3 vE,vF,vT;varying vec4 vX;varying float vFd;vec3 gP,gN;flat varying int vFn;varying vec3 vFw;uniform vec3 uHo[2],uHf[2],uHn[2];uniform vec2 uHk[2];${this.o.wire}\nvec3 cP,cN;void grip(){cP=position;cN=normal.xyz;vFn=int(i1.x+.5)-${this.base+FAN_SLOT};if(vFn>=${FAN_MAX})vFn=-1;if(vFn<0)return;int b=int(aI.x+.5);if(b!=9&&b!=16||aW.x<.4)return;int k=b==9?0:1;vec3 d=position-uHo[k];float x=dot(d,uHf[k])-uHk[k].x,y=dot(d,uHn[k])-uHk[k].y,R=uHk[k].x/2.9;if(x<=0.)return;float a=min(x/R,3.1),q=max(R-y,.25*R);cP+=uHf[k]*(sin(a)*q-x)+uHn[k]*(R-q*cos(a)-y);float nf=dot(cN,uHf[k]),nn=dot(cN,uHn[k]);cN+=uHf[k]*(nf*cos(a)-nn*sin(a)-nf)+uHn[k]*(nf*sin(a)+nn*cos(a)-nn);}"),
 ("vec3 p=(M*vec4(position,1.)).xyz,n=mat3(M)*normal.xyz;","grip();vec3 p=(M*vec4(cP,1.)).xyz,n=mat3(M)*cN;"),
 ("gN=normalize(R*n);","gN=normalize(R*n);vFw=gP;"),
 ("Object.assign(s.uniforms,{tM:{value:this.tex},tV:{value:this.lt},...u});","Object.assign(s.uniforms,{tM:{value:this.tex},tV:{value:this.lt},...u,...this.hold(pi),...FAN_U});"),
 ("varying vec3 vE,vF,vT;varying vec4 vX;varying float vFd;vec4 nT;","varying vec3 vE,vF,vT;varying vec4 vX;varying float vFd;flat varying int vFn;varying vec3 vFw;uniform vec4 uFn[${FAN_MAX*2}];vec4 nT;"),
 ("if(vX.y>.5)totalEmissiveRadiance+=diffuseColor.rgb*abs(vF)*.9*vX.x;}`","if(vX.y>.5)totalEmissiveRadiance+=diffuseColor.rgb*abs(vF)*.9*vX.x;\n if(vFn>=0){vec3 E=vec3(0.);for(int i=0;i<2;i++){vec4 f=uFn[vFn*2+i];vec3 d=f.xyz-vFw;float q=dot(d,d);d/=sqrt(q);float nl=dot(wn,d);E+=f.w*(max(0.,nl)+.02)/(q+.05);}totalEmissiveRadiance+=diffuseColor.rgb*E*vec3(1.,.27,.04)*1.05;}}`"),
 ("depth(l,T){","// where the fingers of this body are\n hold(pi){const G=(this.gr||(this.gr=Fans.grips(this)))[pi],v=k=>({value:G.map(k)});return{uHo:v(g=>g.o),uHf:v(g=>g.f),uHn:v(g=>g.n),uHk:v(g=>new THREE.Vector2(g.len*.5,g.y0))}}\n depth(l,T,pi){"),
 ("tV:{value:this.lt},...this.o.u,uPx:{value:0}}","tV:{value:this.lt},...this.o.u,uPx:{value:0},...this.hold(pi)}"),
)
for f,s in W.items(): open(S+f,'w',encoding='utf8').write(s)
shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fans.js'),S+'fans.js')
print('fans installed in',S)
