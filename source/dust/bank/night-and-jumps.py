"""night-and-jumps.py <bank.js>: after install.py. Two faults of the full check of 37: striped columns of light at night, and a shared link or a jump left the bank far away."""
import sys
f=sys.argv[1];s=open(f,encoding='utf8').read()
for a,b in [("if(uNight>.02){vec2 g=(p.xz-uGC.xy)*uGC.z;if(max(abs(g.x),abs(g.y))<.5)lm+=tr*k*textureLod(uGL,g+.5,0.).rgb*exp(-p.y*.16);}",
"// lamps on the ground: three looks within each step, because a pool of light is smaller than a far step, and low over the ground, or every lamp becomes a tall striped column\n     if(uNight>.02)for(int e=0;e<3;e++){float w=mix(r0,r1,(float(e)+j)/3.);vec3 o=ro+rd*w*w;vec2 g=(o.xz-uGC.xy)*uGC.z;if(max(abs(g.x),abs(g.y))<.5)lm+=tr*k*.333*textureLod(uGL,g+.5,0.).rgb*exp(-max(o.y,0.)*.55);}"),
("if(zw<.002)return;lt/=zw;","if(zw<.002)return;lt/=zw;lm*=uGC.w*3./zw;lm/=1.+max(lm.r,max(lm.g,lm.b))*2.;"),("+lm/zw*uGC.w*5.);","+lm);"),
("this.time=(this.time+dt)%3000;","if(this.o!=null&&Math.abs(o-this.o)>60&&this.to)this._start(cam);this.o=o;// the viewer jumped, or a shared link has just put the car in its place: the bank starts from there\n  this.time=(this.time+dt)%3000;")]:
    assert s.count(a)==1,a[:50];s=s.replace(a,b)
open(f,'w',encoding='utf8').write(s)
