# less_hook.py <site folder>: less dust from slow driving and pivoting, and it clears sooner. Patches app.js and kickup.js; checks everything before writing
import sys
F={n:open(sys.argv[1]+'/'+n).read() for n in('app.js','kickup.js')}
def rp(n,a,b):
    assert F[n].count(a)==1,(n,F[n].count(a),a[:90]);F[n]=F[n].replace(a,b)
A,K='app.js','kickup.js'
# wheels: hardly anything at walking pace, growing with speed; sideways slip and bumps count for less
rp(A,"v=Math.abs(S.v)+Math.abs(S.slip||0)*2.5,hit=S.rat;if(kd.lw","v=Math.abs(S.v)+Math.abs(S.slip||0)*1.2,go=clamp((v-1)/19,0,1.1),hit=S.rat*Math.min(1,v/12);if(kd.lw")
rp(A,"clamp(.05+v*.040+hit*.35+(i>1?S.load*.10:0),0,1)","clamp(go*.80+hit*.2+(i>1?S.load*.04*Math.min(1,v/3):0),0,1)")
# body scrapes: a soft touch is a wisp, a hard one still bursts; dragging depends on speed
rp(A,"clamp(.28+sink*.45+v*.012,0,1)","clamp(sink*.5*Math.min(1,.3+v/8)+v*.01,0,1)")
rp(A,"clamp(.18+g*2.4+Math.max(0,sink)*.5,0,1)*Math.min(1,v/4)","clamp(.05+g*1.3+Math.max(0,sink)*.5,0,1)*clamp((v-.8)/8,0,1)")
rp(K,"(.35+.65*D.m)*(.35+.9*pow)","(.35+.65*D.m)*(.10+1.15*pow)")
# bass: the same kick, but it must not feed the trail of a moving car
rp(K,"s[1].set(1.15,D.m*.70*pow","pow*=1-.8*Math.min(1,this.roll||0);s[1].set(1.15,D.m*.70*pow")
# air that is already dusty takes on less, so turning on the spot does not build a fog bank
rp(K,"float k=texture(uNz,P*.13+sB[i].w*.002).r*.7+texture(uNz,P*.31+uT*.7).r*.6;k=.12+1.7*k*k;","float k=texture(uNz,P*.13+sB[i].w*.002).r*.7+texture(uNz,P*.31+uT*.7).r*.6;k=(.12+1.7*k*k)*(1.-smoothstep(.15,1.,s.x));")
# it rises less and settles sooner once the wheels stop
rp(K,"(.46+.20*sp)","(.27+.20*sp)");rp(K,"thin:0,g:.8,life:3.2}","thin:0,g:.8,life:2.3}");rp(K,"this.live=D.life*2.2;this.roll=2;","this.live=D.life*3;this.roll=Math.max(this.roll||0,1);")
rp(K,"Math.max(this.roll||0,1.2)","Math.max(this.roll||0,.8)")
for n in F:open(sys.argv[1]+'/'+n,'w').write(F[n])
