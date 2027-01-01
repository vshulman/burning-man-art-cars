# install.py <site> [1|2|3] : new clouds, glowing rims and the warm haze in front of the mountains. Run once on a copy. Changes sky.js, mud.js, app.js; no new files
# 1 = scattered evening clouds, 2 = cloud bank with glowing rims (default), 3 = heavy broken sky
import sys
S=sys.argv[1].rstrip('/')+'/';V=int(sys.argv[2]) if len(sys.argv)>2 else 2;W={}
def R(f,*ab):
    s=W.get(f) or open(S+f,encoding='utf8').read()
    for a,b in ab: assert s.count(a)==1,(f,s.count(a),a[:90]); s=s.replace(a,b)
    W[f]=s
sky=open(S+'sky.js',encoding='utf8').read()
i=sky.index("    // scattered high cloud, lit from below"); j=sky.index("    if(uDisc>.5){float mu=dot(d,uSunDir);float sd=")
OLD=sky[i:j]
NEW='''    // clouds: thickness comes from a picture drawn once at the start (cloudPic), light is worked out here. Thin edges near the sun glow, thick parts stay dark
    float thru=1.;if(uCloud>0.&&d.y>.002){float wetK=0.,el=asin(d.y)*57.29578,az=atan(d.z,d.x);vec2 uv=vec2(az*.15915494+.5+uTime*6e-6,sqrt(el/90.));
     vec2 e2=vec2(az*57.29578+uTime*.00216,el*1.7);float fine=vn(e2*2.6)*.6+vn(e2*6.1+3.7)*.4-.5;
     vec4 k=textureLod(tCloud,uv,0.);float edge=1.-smoothstep(.05,.55,k.r);float th=max(0.,k.r+fine*.16*edge*smoothstep(0.,.10,k.r)+wetK*.22*smoothstep(.0,.3,k.r));
     float mu=dot(d,uSunDir),mp=max(mu,0.),low=smoothstep(.34,.0,uSunDir.y);
     // the way to the sun inside the picture: is there less cloud on that side? then this side is lit
     vec3 rt=normalize(vec3(-d.z,0.,d.x)),upv=cross(rt,d);upv*=sign(upv.y);vec2 sd=vec2(dot(uSunDir,rt),dot(uSunDir,upv));sd/=max(length(sd),.15);
     vec2 st=vec2(sd.x/360.,sd.y*.5/90./max(uv.y,.08));float t1=textureLod(tCloud,uv+st*.55,0.).r,t2=textureLod(tCloud,uv+st*1.6,0.).r;
     float lit=clamp(.5+(th-t1)*1.6+(th-t2)*.9,0.,1.5)*exp(-t2*1.3);
     float fw=.05+2.1*pow(mp,9.)+12.*pow(mp,40.)+22.*pow(mp,400.),bk=.5-.5*mu;
     vec3 air=skyAt(vec3(d.x,max(d.y,.05),d.z)),top=skyAt(normalize(vec3(d.x*.6,.75,d.z*.6)));
     float rim=th*exp(1.-th*13.)*13.*smoothstep(.02,.07,th)*clamp(.85+(th-t2)*1.8,.15,1.);
     vec3 body=(top*.62+air*.14)*mix(1.,.50,smoothstep(.1,.8,th)*low*(1.-.75*smoothstep(-.02,-.11,uSunDir.y)))+uCSun*(lit*mix(.34,.060+.105*bk+.05*pow(mp,6.),low)+.010);
     vec3 cl=body+uCSun*exp(-th*3.6)*fw*.05*low;
     float a=(1.-exp(-th*th*60.-th*3.))*uCloud*smoothstep(.0,.012,d.y);
     // high thin ice cloud: never dark, catches the color around the sun
     float ci=k.g*uCloud;vec3 cc=top*.55+air*.45+uCSun*(.035+.05*bk+.26*pow(mp,4.)+.8*pow(mp,30.));c=mix(c,cc,ci*.62);
     // distance: clouds low over the mountains fade into the air
     a*=mix(.55,1.,smoothstep(.01,.09,d.y));cl+=vec3(.0010,.0013,.002)*uNight;c=mix(c,cl,a)+uCSun*rim*fw*%s*uCloud*mix(.35,1.,low)*smoothstep(.0,.03,d.y);thru=exp(-th*15.*uCloud*uCloud)*(1.-.35*ci);}
'''
NEW=NEW.replace('fw*%s*','fw*'+{1:'.24',2:'.44',3:'.44'}[V]+'*')
R('sky.js',(OLD,NEW),
 ("uniform float uNight,uTime,uDisc,uCloud;'+SKYLOOK","uniform float uNight,uTime,uDisc,uCloud;uniform sampler2D tCloud;uniform vec3 uCSun;'+SKYLOOK"),
 ("c+=uSunCol*sd*190.;c+=uSunCol*(","c+=uSunCol*sd*190.*thru;c+=uSunCol*mix(.30,1.,thru)*("),
 ("uDisc:{value:1},uCloud:{value:1}},","uDisc:{value:1},uCloud:{value:1},tCloud:{value:cloudPic(renderer)},uCSun:this.cs={value:new THREE.Color()}},"),
 ('vec3 skyFull(vec3 rd){vec3 c=atmo(rd);float h=max(rd.y,0.);','vec3 skyFull(vec3 rd){vec3 c=atmo(rd);float h=max(rd.y,0.);{float s=uSunDir.y,g=smoothstep(.0,.06,s)*(1.-smoothstep(.12,.34,s))*(1.-uStorm),m=max(0.,dot(rd,uSunDir));g*=exp(-h*3.2)*(.25+.75*m*m);c*=mix(vec3(1.),vec3(1.20,.84,.52),g);}'),
 # the lowest rows of the sky picture are never read as sky: they hold the haze in front of the mountains, color and amount per direction
 ("float a=(vUv.x-.5)*6.2831853;float e=","float a=(vUv.x-.5)*6.2831853;if(vUv.y<.0209){vec3 q=vec3(cos(a),.035,sin(a));vec3 h=skyFull(normalize(q));float m=max(0.,dot(normalize(q),uSunDir)),l=dot(h,vec3(.25,.6,.15));h=mix(h,vec3(l)*vec3(1.55,.86,.42),.6*uHz.w)*(.34+.22*m)+uHz.rgb*(.010+.035*pow(m,3.)+.05*pow(m,24.));gl_FragColor=vec4(h,uHz.w*(.55+.45*m*m)*(.72+.38*sin(a*3.+1.)*sin(a*7.3+.4)+.25*sin(a*17.+2.)));return;}float e="),
 ("'varying vec2 vUv;'+ATMO","'varying vec2 vUv;uniform vec4 uHz;'+ATMO"),
 ("uCity:{value:new THREE.Color(.020,.0115,.0085)}};","uCity:{value:new THREE.Color(.020,.0115,.0085)},uHz:{value:new THREE.Vector4()}};"),
 (" bake(ground){const r=this.r,"," bake(ground){{const el=Math.asin(shared.uSunDir.value.y)*180/Math.PI,ss=THREE.MathUtils.smoothstep,st=shared.uStorm.value,mix_=e=>e<14?e*.55+1.2:e-5.1,k=ss(el,-5.5,-.5)*(1-.9*st),c=Sky.sunColor(Math.max(mix_(el),.3),this.u.uDust.value);this.cs.value.copy(c).lerp(new THREE.Color(.50,.34,.36).multiplyScalar(c.r),.45*ss(-el,-.5,2.5)).multiplyScalar(3.2*k);this.u.uHz.value.set(c.r*3*k,c.g*3*k,c.b*3*k,HZ*ss(el,-7,-1)*(1-.72*ss(el,9,26))*(1-st))}const r=this.r,"),
 ("export class Sky{",'''// what the clouds are like: scattered clumps, the bank over the sunset, thin ice cloud, haze at the mountains
const CL=%s,HZ=%s;
// the clouds' thickness all around (r: solid cloud, g: thin ice cloud), drawn once on the card. Across: direction, up: root of the height
function cloudPic(r){const ph=/iPhone|iPad|iPod|Android/.test(navigator.userAgent)||navigator.maxTouchPoints>1&&/Mac/.test(navigator.platform),rt=new THREE.WebGLRenderTarget(ph?2048:4096,ph?512:1024,{wrapS:THREE.RepeatWrapping,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,depthBuffer:false});
 const m=new THREE.ShaderMaterial({depthTest:false,depthWrite:false,toneMapped:false,uniforms:{K:{value:new THREE.Vector4(...CL)}},vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 vUv;uniform vec4 K;'+NOISE+`
 float h3(ivec3 i){uvec3 q=uvec3(i)*uvec3(1597334673u,3812015801u,2798796415u);uint n=(q.x^q.y^q.z)*1597334673u;n^=n>>15u;n*=2246822519u;return float(n>>8u)*(1./16777216.);}
 float v3(vec3 p){vec3 g=floor(p),f=p-g;ivec3 i=ivec3(g);f=f*f*(3.-2.*f);vec4 a=vec4(h3(i),h3(i+ivec3(1,0,0)),h3(i+ivec3(0,1,0)),h3(i+ivec3(1,1,0))),b=vec4(h3(i+ivec3(0,0,1)),h3(i+ivec3(1,0,1)),h3(i+ivec3(0,1,1)),h3(i+1));a=mix(a,b,f.z);vec2 c=mix(a.xy,a.zw,f.y);return mix(c.x,c.y,f.x);}
 const mat3 M=mat3(0.,.8,.6,-.8,.36,-.48,-.6,-.48,.64);
 float f3(vec3 p,int o){float s=0.,a=.5;for(int i=0;i<o;i++){s+=a*v3(p);p=M*p*2.03+5.3;a*=.5;}return s;}
 float puff(vec3 p){float s=0.,a=.5;for(int i=0;i<6;i++){s+=a*(1.-abs(2.*v3(p)-1.));p=M*p*2.07+3.1;a*=.52;}return s;} // round heads
 void main(){float a=(vUv.x-.5)*6.2831853,el=vUv.y*vUv.y*90.;vec3 P=vec3(cos(a)*57.3,sin(a)*57.3,el);
  // W: 1 towards the sunset, 0 towards the sunrise
  float W=.5+.5*dot(vec2(cos(a),sin(a)),normalize(vec2(-.82,.57)));
  vec3 w=vec3(f3(P*.16,3),f3(P*.16+31.,3),f3(P*.16+57.,3))-.44;P+=w*vec3(5.,5.,2.);
  float pf=puff(P*vec3(.16,.16,.34)),big=f3(P*vec3(.030,.030,.07)+9.,3),n=f3(P*vec3(.11,.11,.30)+21.,6);
  // the bank: a flat foot, a heaped top, holes
  float foot=3.9+5.*(f3(vec3(P.xy*.035,3.),3)-.44),head=foot+1.3+7.5*smoothstep(.30,.62,f3(vec3(P.xy*.030,8.),3))*K.y;
  float s=min((P.z-foot)*.75,(head-P.z)*.42)+(pf-.56)*2.6+(n-.47)*2.4-1.9*(1.-smoothstep(.45,.9,W))-(1.-K.y)*3.;
  float th=smoothstep(-.1,2.6,s);
  // loose clumps higher up and all around, larger overhead
  vec3 d=vec3(cos(a)*cos(radians(el)),sin(radians(el)),sin(a)*cos(radians(el)));vec2 p=d.xz/(d.y+.16);
  float cov=fbm(p*.55+4.),q=fbm(p*1.9+vec2(3.,9.)+cov*1.4),q2=puff(vec3(p*3.1,1.))*.5+fbm(p*5.3)*.3;
  float c2=cov*.60+q*.55+q2*.34+.10*K.x-.03*W-.875;c2=smoothstep(.0,.26,c2)*.72*smoothstep(1.6,4.5,el)*(1.-.6*smoothstep(35.,75.,el));
  float c3=big*.9+n*.75+pf*.30-1.03+.10*K.x;c3=smoothstep(.0,.30,c3)*.75*smoothstep(1.,2.4,el)*(1.-smoothstep(13.,20.,el));
  th=max(th,max(c2,c3)*min(1.,K.x*1.5));
  // ice cloud: long combed threads with a few bends
  vec2 r=mat2(.83,.56,-.56,.83)*p;r+=vec2(fbm(r*.8),fbm(r*.8+17.))*.75;float ci=fbm(vec2(r.x*.9,r.y*5.))*.55+fbm(vec2(r.x*3.,r.y*17.))*.30+fbm(r*.6+40.)*.55;ci=smoothstep(.56,.98,ci)*K.z*smoothstep(3.,9.,el);
  gl_FragColor=vec4(th,ci,0.,1.);}`});
 const q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),m),s=new THREE.Scene();q.frustumCulled=false;s.add(q);const o=r.getRenderTarget();r.setRenderTarget(rt);const oc=new THREE.OrthographicCamera(-1,1,1,-1,0,1);r.render(s,oc);
 // the same once more, tiny, for the sun's light on the ground: is the sun behind a cloud? Comes back in its own time, nothing waits for it
 const lo=new THREE.WebGLRenderTarget(256,64,{depthBuffer:false}),D=new Uint8Array(65536);r.setRenderTarget(lo);r.render(s,oc);r.setRenderTarget(o);m.dispose();q.geometry.dispose();
 r.readRenderTargetPixelsAsync(lo,0,0,256,64,D).then(()=>{COVER.d=D;COVER.on&&COVER.on()}).catch(()=>{}).then(()=>lo.dispose());return rt.texture}
// 0 to 1: how much cloud is in front of the sun (d: way to the sun)
export const COVER={d:null,on:null,at(d){const D=this.d,el=Math.asin(d.y)*180/Math.PI;if(!D||el<-1)return 0;const x=((Math.atan2(d.z,d.x)*.15915494+.5+shared.uTime.value*6e-6)%%1+1)%%1*256-.5,y=Math.sqrt(Math.max(el,.3)/90)*64-.5,i=Math.floor(x),j=Math.max(0,Math.floor(y)),u=x-i,v=Math.max(0,y-j),g=(a,b)=>D[(Math.min(63,b)*256+(a+256)%%256)*4]/255,t=(g(i,j)*(1-u)+g(i+1,j)*u)*(1-v)+(g(i,j+1)*(1-u)+g(i+1,j+1)*u)*v;
 return(1-Math.exp(-t*6))*(1-shared.uStorm.value)*(1-THREE.MathUtils.smoothstep(el,20,30))}};
export class Sky{'''%({1:'[.9,.0,.7,0]',2:'[.55,1,.8,0]',3:'[1.,1.25,1.,0]'}[V],{1:'.55',2:'.75',3:'.85'}[V])),
 # haze drawn over everything far off: thick at the foot of the mountains, thin at their tops
 ("fogAmt(vFogDir)));if(uOut>0.)","fogAmt(vFogDir)));{float L_=length(vFogDir);if(L_>350.){vec3 q_=vFogDir/L_;vec4 h_=textureLod(tSky,vec2(atan(q_.z,q_.x)*.15915494+.5,.0078),0.);gl_FragColor.rgb=mix(gl_FragColor.rgb,h_.rgb,h_.a*smoothstep(350.,4200.,L_)*exp(-max(q_.y,0.)*max(q_.y,0.)*420.));}}if(uOut>0.)"))
R('mud.js',(".replace('smoothstep(.56,.80,','smoothstep(.56-.13*uWet,.80-.07*uWet,').replace('de*.72','de*(.72+.18*uWet)')",".replace('float wetK=0.','float wetK=uWet')"))
# looking into a low sun the camera closes a little, as a real one does: dark figures, clouds with color instead of white
R('app.js',("grade.uniforms.uTint.value.set(1+.13*k,1-.05*k,1+.07*k)","TN[0]=1+.13*k;TN[1]=1-.05*k;TN[2]=1+.07*k;grade.uniforms.uTint.value.set(...TN)"),("const sunV=new V3();","const sunV=new V3(),TN=[1,1,1];"),("u.uSunC.value.copy(shared.uSunCol.value).multiplyScalar(.62)}","u.uSunC.value.copy(shared.uSunCol.value).multiplyScalar(.62);{const q=shared.uSunDir.value,e=cam.matrixWorld.elements,m=-(e[8]*q.x+e[9]*q.y+e[10]*q.z),k=ss(m,.35,.95)*ss(el,-.03,.03)*(1-ss(el,.22,.42))*(1-state.dust);u.toneMappingExposure.value=L.exp*(1-(.40+.20*ss(el,.03,.10))*k);u.uSunC.value.multiplyScalar(1-.62*k);const w=k*ss(el,.01,.07);u.uTint.value.set(TN[0]*(1+.10*w),TN[1]*(1-.055*w),TN[2]*(1-.12*w))}}"))
# while the sun is behind a cloud its light on the ground is weaker and the shadows are paler
CLD="const cld=useSun?COVER.at(s):0;if(key.shadow.intensity>0)key.shadow.intensity=1-.40*cld;"
R('app.js',("const useSun=el>-1.2;","const useSun=el>-1.2;"+CLD),("key.userData=key.position.clone().normalize();","key.userData=key.position.clone().normalize();key.userData.sh=1-.40*cld;"),("*lerp(1,.62,day)}else","*lerp(1,.62,day)*(1-.22*cld)}else"),("l.shadow.intensity=on?1:0;","l.shadow.intensity=on?l.userData.sh??1:0;"),("TN=[1,1,1];","TN=[1,1,1];COVER.on=()=>applyTime();"))
R('app.js',("import {Sky,shared,","import {Sky,COVER,shared,"))
for f in W: open(S+f,'w',encoding='utf8').write(W[f])
print('sunset sky',V,'in')
