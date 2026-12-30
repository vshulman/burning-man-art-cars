# lace_hook.py <site folder>: soft shadows inside the ground dust. Run once, after ground_hook.py. Changes kickup.js; checks every edit before it writes
import sys
p=sys.argv[1]+'/kickup.js';s=open(p).read()
def rp(a,b):
    global s;assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
rp("float tr=1.,ph=","""// thin things (Lucy's wire frame, railings) would print sharp stripes into the dust, so each step looks at three spots within a metre or so
    vec2 sx=vec2(0.),sy=vec2(0.);if(uShOn>.5){vec3 e1=normalize(vec3(uKd.y,-uKd.x,1e-5)),e2=cross(uKd,e1);sx=(uShM*vec4(e1,0.)).xy*.8;sy=(uShM*vec4(e2,0.)).xy*.8;}
    float tr=1.,ph=""")
rp("T*=texture(tSh,vec3(u3.xy,u3.z-.0015));}","{float a3=(float(i)*.618+j)*6.2832,sh=0.;for(int m=0;m<3;m++){float r3=sqrt((float(m)+fract(j+float(i)*.618))/3.);sh+=texture(tSh,vec3(u3.xy+(sx*cos(a3)+sy*sin(a3))*r3,u3.z-.0015));a3+=2.4;}T*=sh/3.;}}")
open(p,'w').write(s)
