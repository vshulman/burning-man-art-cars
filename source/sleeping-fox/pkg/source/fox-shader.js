/*FOX*/// The Sleeping Fox. Its light is worked out beforehand and kept in _pack: red what the heart throws, green the lanterns inside, blue the lamps around it. The heart glows and fades as slowly as a sleeper breathes, and the glow runs outwards to nose and tail
const FOXB='float foxB(float d,float t){float k=fract(t/7.-d*.011);return smoothstep(0.,.42,k)*(1.-smoothstep(.46,.98,k));}\n';
const foxLit=(f,hi)=>{const a='bool cl_=abs(em-.15)<.03&&uCl.y>1.5;if(cl_)',q=hi?'q0':'vColor.rgb*vColor.rgb';
 f=f.replace(HOLE,HOLE+'\nuniform vec4 uFox;'+FOXB).replace(a,`{vec3 w_=vAw-vec3(uFox.x,6.4,uFox.y);float b_=foxB(length(w_),uTime),fc=abs(dot(normal,normalize(vViewPosition)));
  if(${hi?'em>.267':'em>.336'}){vec3 g=mix(vec3(1.,.13,.012),vec3(1.,.50,.17),fc*fc)*(.16+1.5*fc*fc*fc);bool h_=length(w_)<2.;totalEmissiveRadiance+=g*(h_?.55+.75*b_:.7+.12*sin(uTime*3.1+vAw.x*5.)*sin(uTime*4.7+vAw.z*3.))*(uNight*1.5+.10);diffuseColor.rgb*=mix(.9,.1,uNight);}
  else if(${hi?'em>.2647&&em<.269':'em>.322&&em<.33'}){// the cloth between the layers: lit from behind, and where the heart is behind it a soft bright spot
   vec3 L=vPk.rgb*vPk.rgb*vec3(4.2,3.2,.60),v_=normalize(vAw-cameraPosition),hp=vec3(uFox.x,6.565,uFox.y+.65)-cameraPosition;float th=dot(hp,v_),dr=length(hp-v_*th),sp=(exp(-dr*dr*.30)*2.6+exp(-dr*.42)*.9)*step(0.,th)*step(length(vAw-cameraPosition),th);
   vec3 hc=mix(vec3(1.,.20,.035),vec3(1.,.36,.09),b_)*(.42+.95*b_);totalEmissiveRadiance+=(L.r*hc*.72+min(L.g,1.5)*vec3(1.,.215,.03)*(.66+.85*b_)+hc*sp*.62)*(.6+.4*fc)*uNight;diffuseColor.rgb=mix(vec3(.30,.115,.040)*(.5+vColor.r),vec3(.03),uNight);}
  else{vec3 L=vPk.rgb*vPk.rgb*vec3(4.2,3.2,.60),c=L.r*mix(vec3(1.,.20,.035),vec3(1.,.36,.09),b_)*(.42+.95*b_)*.66+L.g*vec3(1.,.40,.10)*.27,o=L.b*vec3(1.,.66,.42)*mix(.09,.34,smoothstep(6.,13.5,vAw.y));c*=mix(1.,.17,smoothstep(.05,.45,dot(normalize(vAn),normalize(w_*vec3(1.,.4,1.)))));vec3 q_=${q};
  ${hi?'':`if(vPk.a>.3155){float y=(vAw.y-.117)/.2925,fw=fwidth(y),k=fract(y),s=smoothstep(0.,fw+.02,k)*(1.-smoothstep(.511-fw*.5,.511+fw*.5+.02,k));s=mix(s,.52,smoothstep(.20,.60,fw));s=mix(s,1.,smoothstep(.55,.9,normalize(vAn).y));diffuseColor.rgb*=mix(.13,1.12,s);vec3 d_=vAw-cameraPosition,v_=normalize(d_),hp=vec3(uFox.x,6.565,uFox.y+.65)-cameraPosition;float th=dot(hp,v_),dr=length(hp-v_*th),sp=(exp(-dr*dr*.20)*2.+exp(-dr*.34)*1.1)*step(length(d_),th);
   vec3 hc=mix(vec3(1.,.20,.035),vec3(1.,.36,.09),b_)*(.42+.95*b_);totalEmissiveRadiance+=(L.r*hc*.72+min(L.g,1.5)*vec3(1.,.215,.03)*(.66+.85*b_)+hc*sp*.62)*(1.-s)*(.66+.22*smoothstep(120.,420.,length(d_)))*uNight*mix(.06,1.,smoothstep(.004,.05,max(q_.r,q_.g)));c*=s;o*=s;}`}
  totalEmissiveRadiance+=min(q_,vec3(1.2))*(c+o)*uNight;}}
 bool cl_=abs(em-.15)<.03&&uCl.y>1.5;if(true){}else if(cl_)`);
 // at the thin edges of a triangle values run past those of its corners: without this single dots burn
 f=f.replace(/\bvPk\b/g,'cPk').replace('varying vec4 cPk','varying vec4 vPk').replace(/\bvColor\b/g,'cCo').replace(HOLE,HOLE+'\n#define cPk clamp(vPk,0.,1.)\n#define cCo clamp(vColor,0.,1.)');
 return hi?f.replace('if(em>.350&&em<.356)','if(false){}else if(false)').replace('else if(em>.01&&em<.30&&!cl_)','else if(false)').replace('else if(em>.305&&em<.32)','else if(false)').replace('else if(em>.32&&em<.35)','else if(false)').replace('else if(em>.01&&!cl_)','else if(false)'):f};
// the light the fox throws on the ground, from its own map: r the heart, g the lanterns, b the lamps outside
const DENL=`varying vec2 vP;uniform float uNight,uTime,uK;uniform sampler2D uM;vec3 denL(vec2 p,out vec2 q){q=clamp(vec2(p.x+36.,36.-p.y)/72.,.004,.996);vec3 l=texture2D(uM,vec2(q.x*.5,q.y)).rgb;l*=l*vec3(2.2,2.4,.9);float b=foxB(length(p),uTime),a=texture2D(uM,vec2(.5+q.x*.5,q.y)).g,o=smoothstep(12.,15.5,length(p*vec2(1.,1.06)));
  // outside, the glow falls through the gaps in soft stripes that follow the fox
  float st=o*smoothstep(.0,.55,1.-a)*(.45+.55*cos(a*62.)*smoothstep(1.2,.5,fwidth(a*62.)));
  vec3 v=(mix(vec3(1.,.20,.035),vec3(1.,.36,.09),b)*(.42+.95*b)*(1.4*l.r+.20*st)+min(l.g,1.1)*vec3(1.,.42,.11)*.36+l.b*vec3(1.,.70,.47)*.07)*6.;return v/(1.+v.r*.55);}`;
