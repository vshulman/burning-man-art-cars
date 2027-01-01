# Dust that hangs behind your own car by day: python3 hang.py <site folder>. Changes kickup.js only. Run once, on live-next/33-sunset-and-jumps or later.
import sys
p=sys.argv[1]+'/kickup.js';s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
assert 'HANG' not in s
r("const G=60,NS=14","""// Fine dust that stays in the air behind your own car by day: m how fast the trail turns into it, l how long (s), up how fast it rises, top height where that slows, out how fast it spreads.
// Smooth and thin on purpose. Nothing of it after dark
export const HANG={m:1.1,l:10,up:.85,top:2.2,out:1.5},hang=()=>HANG.m*(1-dark());
const G=60,NS=14""")
# the simulation carries it in a third picture: amount, amount x height. Only the patch around your own car has one
r("this.more=[];this.lite=lite;","this.more=[];this.lite=lite;this.vw=new THREE.Vector2();const V=lite?'':'#define VEIL\\n';")
r("{count:2,type","{count:lite?2:3,type")
r("fragmentShader:`precision highp float;in vec2 vU;","fragmentShader:V+`precision highp float;in vec2 vU;\n#ifdef VEIL\nlayout(location=2) out vec4 o2;uniform sampler2D t2;uniform vec4 uV;uniform vec2 uV2;\n#endif\n")
r("t1:{value:null},uC:{value:new THREE.Vector2()},uO","t1:{value:null},t2:{value:null},uV:{value:new V4()},uV2:{value:new THREE.Vector2()},uC:{value:new THREE.Vector2()},uO")
r("o1=dot(abs(f),vec4(1.))<1e4?f:vec4(0.);}","""o1=dot(abs(f),vec4(1.))<1e4?f:vec4(0.);
#ifdef VEIL
    if(uV2.x<=0.){o2=vec4(0.);return;}// after dark only: a car that stops keeps its dust in the air
    vec2 vq=P-(s.zw*.6+uW)*uDt,ve=vec2(2.*c,0.);vec2 v=hz(vq),va=(hz(vq-ve)+hz(vq+ve)+hz(vq-ve.yx)+hz(vq+ve.yx))*.25;v=mix(v,va,min(.5,uDt*uV2.y));
    v.y+=v.x*uDt*uV.z*exp(-v.y/max(v.x,1e-4)/uV.w);v*=exp(-uDt/uV.y)*smoothstep(0.,.0006,v.x);
    {float w=texture(uNz,P*.083+.19).r*.6+texture(uNz,P*.21+.53).r*.4;v+=s.xy*min(1.,.2/max(s.x,1e-3))*uDt*uV.x*(.15+1.9*smoothstep(.3,.75,w))*max(0.,1.-v.x/.3);}// the trail thins out into it, so there is none at the wheels yet. Capped, so a fast car does not leave a wall, and circles in one spot do not fill up
    v.x=min(v.x,1.);v.y=clamp(v.y,0.,v.x*3.5);o2=vec4(v,0.,0.);
#endif
    }""")
r("   void main(){vec2 P=uC+(vU-.5)*G;","#ifdef VEIL\n   vec2 hz(vec2 p){vec2 u=(p-uO)/G+.5,e=smoothstep(vec2(.5),vec2(.47),abs(u-.5)),v=textureLod(t2,u,0.).xy;return abs(v.x)+abs(v.y)<1e3?v*e.x*e.y:vec2(0.);}\n#endif\n   void main(){vec2 P=uC+(vU-.5)*G;")
# drawing: summed up during the quick look along the ray that is made anyway, so it costs one more texture read per step there
r("fragmentShader:`precision highp sampler3D;precision highp sampler2DShadow;","fragmentShader:V+`precision highp sampler3D;precision highp sampler2DShadow;")
r("t1:{value:null},uC:{value:this.C}","t1:{value:null},t2:{value:null},uVe:{value:0},uVw:{value:new THREE.Vector2()},uC:{value:this.C}")
r("   vec4 sm(vec2 p)","#ifdef VEIL\nuniform sampler2D t2;uniform float uVe;uniform vec2 uVw;\n#endif\n   vec4 sm(vec2 p)")
r("float lod=clamp(","""float vt=1.,vz=0.,vw=0.;
#ifdef VEIL
    // fine dust shows mostly with the sun behind it
    float vs=uVe*mix(.42,1.,smoothstep(.35,.9,dot(rd,uKd)));
#endif
    float lod=clamp(""")
r("{A=min(A,t-ds);B=max(B,t+ds);}}if(B<=0.)return;","""{A=min(A,t-ds);B=max(B,t+ds);}
#ifdef VEIL
     if(uVe>0.){float tv=t0_+(float(i)+j)*ds;p=ro+rd*tv;vec2 vu=(p.xz-uC)/G+.5,h=textureLod(t2,vu,lod*.5).xy;if(h.x>.0008){float H=max(h.y/h.x,.15),y=p.y/H;vec2 e=smoothstep(vec2(.5),vec2(.36),abs(vu-.5));float nz=texture(uN,vec3(p.x-uVw.x,p.y*1.7-uT*.1,p.z-uVw.y)*.085).g,k=1.-exp(-h.x/H*(.12+1.75*smoothstep(.3,.72,nz-.10*y))*exp(-y*y*.75)*smoothstep(4.6,2.6,p.y)*e.x*e.y*vs*smoothstep(2.,14.,tv)*ds);vz+=vt*k*tv;vw+=vt*k;vt*=1.-k;}}
#endif
    }if(B<=0.&&vw<.003)return;if(B<=0.){A=t0_;B=t0_;}""")
r("if(k<=0.)","if(k<=0.)",0)
r("for(int i=0;i<N;i++){float t=A+(float(i)+j)*ds;vec3 p=ro+rd*t;vec4 s=sm(p.xz);","for(int i=0;i<N&&ds>0.;i++){float t=A+(float(i)+j)*ds;vec3 p=ro+rd*t;vec4 s=sm(p.xz);")
r("    if(zw<.003)return;float dy","""#ifdef VEIL
    if(vw>.003){vec3 e=uAmb*1.45+uKey*.8*ph*1.45;float a=1.-tr,f=vz/vw<(zw>.003?zd/zw:1e9)?1.:0.;f=clamp(.5+(zd/max(zw,1e-3)-vz/vw)*.12,0.,1.);if(zw<.003)f=1.;
     c=c*mix(1.,vt,f)+e*vw*mix(1.,tr,1.-f);zd+=vz;zw+=vw;tr*=vt;}
#endif
    if(zw<.003)return;float dy""")
# the clock: keep going until the hanging dust is gone, not only the trail
r("this.live=D.life*3;if(other)","this.live=D.life*3;if(!this.lite&&!other)this.vl=Math.max(this.live,hang()>0?HANG.l*3:0);if(other)")
r("get on(){return this.st>0&&this.q>0&&this.live>0}","get on(){return this.st>0&&this.q>0&&(this.live>0||this.vl>0)}")
r("this.live-=dt;","this.live-=dt;if(this.vl>0)this.vl-=dt;")
r("if(!i){this.live=0;","if(!i){this.live=this.vl=0;")
r("u.t1.value=this.a.textures[1];this._draw(this.sim","u.t1.value=this.a.textures[1];if(!this.lite){const m=hang();this.vw.x+=wx*dt;this.vw.y+=wz*dt;u.t2.value=this.a.textures[2];u.uV.value.set(m*Math.min(1,Math.max(0,this.roll*5-3.5)),HANG.l*(.5+.5*Math.min(1,this.roll*1.25)),HANG.up,HANG.top);u.uV2.value.set(m,HANG.out)}this._draw(this.sim")
r("u.t1.value=this.a.textures[1];u.tDepth","u.t1.value=this.a.textures[1];if(!this.lite){u.t2.value=this.a.textures[2];u.uVe.value=this.vl>0?1-dark():0;u.uVw.value.copy(this.vw)}u.tDepth")
open(p,'w').write(s)
