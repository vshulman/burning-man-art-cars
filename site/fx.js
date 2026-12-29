// Fire, dust and the engine sound.
import * as THREE from 'three';
import {shared,SKYLOOK} from './sky.js';
export class Puffs{
 constructor(n,tex,fire){this.n=n;this.i=0;this.fire=fire;this.p=Array.from({length:n},()=>({a:9,l:1,x:0,y:0,z:0,vx:0,vy:0,vz:0,s:1,g:1,r:0,o:1}));
  const g=new THREE.InstancedBufferGeometry(),q=new THREE.PlaneGeometry(1,1);g.index=q.index;g.attributes.position=q.attributes.position;g.attributes.uv=q.attributes.uv;
  this.A=new THREE.InstancedBufferAttribute(new Float32Array(n*4),4);this.B=new THREE.InstancedBufferAttribute(new Float32Array(n*4),4);this.A.setUsage(THREE.DynamicDrawUsage);this.B.setUsage(THREE.DynamicDrawUsage);g.setAttribute('ia',this.A);g.setAttribute('ib',this.B);g.instanceCount=n;
  this.m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,toneMapped:false,...(fire?{blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor}:{}),uniforms:{t:{value:tex},tSky:shared.tSky,uAmb:{value:new THREE.Color()},uKey:{value:new THREE.Color()},uSunDir:shared.uSunDir,uTime:shared.uTime},
   vertexShader:'attribute vec4 ia,ib;varying vec2 vU;varying vec4 vB;varying vec3 vV,vW;void main(){vU=uv;vB=ib;float c=cos(ib.y),s=sin(ib.y);vec2 q=mat2(c,-s,s,c)*position.xy*ia.w;vec4 v=viewMatrix*vec4(ia.xyz,1.);vV=(vec4(v.xyz,0.)*viewMatrix).xyz;v.xy+=q;vW=(vec4(v.xyz,0.)*viewMatrix).xyz+cameraPosition;gl_Position=projectionMatrix*v;}',
   fragmentShader:'uniform sampler2D t;varying vec2 vU;varying vec4 vB;varying vec3 vV,vW;uniform float uTime;uniform vec3 uAmb,uKey,uSunDir;'+(fire?`
    float h31(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
    float n3(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}
    void main(){float a=vB.x;vec3 q=vW*2.1;q.y-=uTime*7.;q+=1.3*vec3(n3(q*.7+3.),n3(q*.7+9.),n3(q*.7+17.));float n=n3(q)*.52+n3(q*2.1+5.)*.30+n3(q*4.4+11.)*.18;
     float r=length(vU-.5)*2.;float d=(1.-r*r)*(1.05-.55*a)-(.62-n)*(1.1+2.2*a);float k=smoothstep(.0,.38,d)*smoothstep(1.,.8,r);if(k<.004)discard;float h=clamp(d*1.25-a*.32,0.,1.);
     vec3 col=mix(vec3(.55,.025,.002),vec3(1.,.17,.012),smoothstep(.0,.22,h));col=mix(col,vec3(1.,.36,.045),smoothstep(.18,.5,h));col=mix(col,vec3(1.,.66,.24),smoothstep(.45,.95,h));
     float al=k*vB.w*(.55-.3*a);gl_FragColor=vec4(col*al*(.35+2.6*h*h),al*.85);}`:`
    void main(){float f=vB.z;vec2 c=vec2(mod(f,2.),floor(f*.5+.01))*.5;float a=vB.x;float m=texture2D(t,clamp(vU,.01,.99)*.5+c).a*smoothstep(1.,.35,length(vU-.5)*2.);float o=m*smoothstep(0.,.12,a)*pow(1.-a,1.5)*vB.w;if(o<.003)discard;float s=max(0.,dot(normalize(vV),uSunDir));
     vec3 col=vec3(.62,.52,.41)*(uAmb+uKey*(.10+.30*(1.-vU.y*.4)+.9*pow(s,6.)));gl_FragColor=vec4(col,o);}`)});
  this.mesh=new THREE.Mesh(g,this.m);this.mesh.frustumCulled=false;this.mesh.renderOrder=fire?6:5;}
 emit(o){const p=this.p[this.i=(this.i+1)%this.n];Object.assign(p,{a:0,r:Math.random()*6.3,w:(Math.random()-.5)*1.6,f:Math.floor(Math.random()*4),o:1,d:1.5,u:0},o)}
 update(dt){const A=this.A.array,B=this.B.array;let on=false;this.p.forEach((p,i)=>{if(p.a<1){on=true;p.a+=dt/p.l;const k=Math.exp(-p.d*dt);p.vx*=k;p.vy=p.vy*k+p.u*dt;p.vz*=k;p.x+=p.vx*dt;p.y+=p.vy*dt;p.z+=p.vz*dt;p.r+=p.w*dt;A.set([p.x,p.y,p.z,p.s+p.g*Math.pow(Math.min(1,p.a),this.fire?.85:.5)],i*4);B.set([Math.min(p.a,1),p.r,p.f,p.o],i*4)}else{A[i*4+3]=0}});this.mesh.visible=on;this.A.needsUpdate=this.B.needsUpdate=true}
}
export class Sound{
 constructor(){this.on=false}
 start(){if(this.c){this.c.resume();this.set(true);return}const c=this.c=new(window.AudioContext||window.webkitAudioContext)();const G=(v,to)=>{const g=c.createGain();g.gain.value=v;g.connect(to);return g};this.m=G(0,c.destination);
  const nb=c.createBuffer(1,c.sampleRate*2,c.sampleRate),d=nb.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;const noise=()=>{const s=c.createBufferSource();s.buffer=nb;s.loop=true;s.start();return s};const F=(ty,f,q,to)=>{const b=c.createBiquadFilter();b.type=ty;b.frequency.value=f;b.Q.value=q;b.connect(to);return b};
  // air-cooled flat four: two detuned pulse trains, a chuffing noise band and a little rasp
  this.eg=G(0,this.m);const lp=this.lp=F('lowpass',420,1.2,this.eg);this.o=[1,.5,2.01].map((k,i)=>{const o=c.createOscillator();o.type=i==1?'square':'sawtooth';o.connect(G([.30,.34,.07][i],lp));o.start();return[o,k]});
  const ch=G(.0,this.eg);noise().connect(F('bandpass',900,.8,ch));this.am=c.createOscillator();this.am.type='square';const ag=G(.10,ch.gain);this.am.connect(ag);this.am.start();
  this.wg=G(.02,this.m);noise().connect(this.wf=F('lowpass',300,.4,this.wg));this.fg=G(0,this.m);noise().connect(this.ff=F('lowpass',700,.5,this.fg));noise().connect(F('bandpass',110,.8,G(2.2,this.fg)));
  // a sound camp far away, heard through the dust
  this.bg=G(0,F('lowpass',150,.6,this.m));const beat=()=>{if(this.c.state=='running'&&this.on){const t=c.currentTime+.05;for(let i=0;i<2;i++){const o=c.createOscillator(),g=G(0,this.bg),s=t+i*.5;o.frequency.setValueAtTime(120,s);o.frequency.exponentialRampToValueAtTime(42,s+.09);g.gain.setValueAtTime(.9,s);g.gain.exponentialRampToValueAtTime(.001,s+.32);o.connect(g);o.start(s);o.stop(s+.34);const b=c.createOscillator(),h=G(0,this.bg);b.type='triangle';b.frequency.value=[55,55,65.4,49][(Math.floor(t)+i)%4];h.gain.setValueAtTime(0,s+.24);h.gain.linearRampToValueAtTime(.4,s+.27);h.gain.linearRampToValueAtTime(0,s+.47);b.connect(h);b.start(s+.2);b.stop(s+.5)}}};setInterval(beat,1000);this.set(true)}
 set(v){this.on=v;if(this.c)this.m.gain.setTargetAtTime(v?.55:0,this.c.currentTime,.15)}
 tick(rpm,load,v,fire,bass,drive){if(!this.c)return;const t=this.c.currentTime,s=(p,x,k=.05)=>p.setTargetAtTime(x,t,k);const f=22+rpm*78;for(const[o,k]of this.o)s(o.frequency,f*k);s(this.am.frequency,f*.5);s(this.lp.frequency,240+rpm*900+load*500);s(this.eg.gain,drive?.13+.12*load+.05*rpm:0,.12);s(this.wg.gain,.018+Math.min(.12,v*.006),.2);s(this.wf.frequency,260+v*30);s(this.fg.gain,fire?.75:0,fire?.02:.16);s(this.bg.gain,bass,.4)}
 horn(){if(!this.c)return;const c=this.c,t=c.currentTime;for(const f of[311,392]){const o=c.createOscillator(),g=c.createGain();o.type='sawtooth';o.frequency.setValueAtTime(f*.8,t);o.frequency.linearRampToValueAtTime(f,t+.07);o.frequency.linearRampToValueAtTime(f*.72,t+.55);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.16,t+.03);g.gain.linearRampToValueAtTime(0,t+.58);const b=c.createBiquadFilter();b.type='bandpass';b.frequency.value=900;b.Q.value=.9;o.connect(b);b.connect(g);g.connect(this.m);o.start(t);o.stop(t+.6)}}
}
