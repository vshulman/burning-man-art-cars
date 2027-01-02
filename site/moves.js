// Dance moves made here, four beats each, so that they stay on the beat at any speed. people.js plays each one on every body once, at the start.
// Lengths are shares of a leg, hands are shares of an arm away from the shoulder: [forward, up, outward].
import{Vector3 as V,Quaternion as Q}from'three';
const PI=Math.PI,TAU=PI*2,S=Math.sin,C=Math.cos,fr=x=>x-Math.floor(x),cl=(x,a,b)=>x<a?a:x>b?b:x,sm=x=>{x=cl(x,0,1);return x*x*(3-2*x)},mix=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t);
export const BEATS=4;
// 1 on the beat, 0 between two beats, quick to hit and slow to let go
const hit=(b,k=.40)=>{const u=fr(b+k);return u<k?sm(u/k):1-sm((u-k)/(1-k))};
// off the ground and back: u 0 is the landing. Gives the height (0 to 1) and how far the knees give (0 to 1)
const hop=(b,g=.44)=>{const u=fr(b);return u>g?{y:4*(u-g)/(1-g)*(1-(u-g)/(1-g)),d:0}:{y:0,d:S(PI*u/g)}};
const side=b=>S(PI*b/2);                                  // over to one side and back in four beats
// b: the beat, r: six numbers from 0 to 1 that make each body do it in its own way. All parts left out are at rest
const M={
 // up and down with everyone else, both arms in the air
 jump(b,r){const h=hop(b),p=hit(b+.5,.35),w=.10*S(PI*b/2+r[0]*6);return{up:h.y*(.13+.05*r[1]),dn:h.d*(.10+.05*r[2])+.045,toe:h.y,tuck:h.y*.03*r[3],cl:.10-.10*h.y+.05*h.d,hl:-.16+.20*h.d,cy:w,
  L:mix([.30,.62,.20+.2*r[4]],[.14,1.02,.14+.2*r[4]],p),R:mix([.30,.66,.24+.2*r[5]],[.10,1.02,.18+.2*r[5]],p),pole:[.45,-.2,1],wide:.02+.05*r[0]}},
 // jumping with one fist in the air
 pogo(b,r){const h=hop(b),p=hit(b+.45,.4);return{up:h.y*(.12+.05*r[1]),dn:h.d*(.11+.05*r[2])+.045,toe:h.y,tuck:h.y*.03,cl:.16-.08*h.y,hl:-.10+.22*h.d,cy:-.22+.08*S(PI*b),L:mix([.46,-.12,.06],[.50,.10,.10],p),R:mix([.34,.52,.12],[.16,.97,.06+.12*r[4]],p),pole:[.3,-.5,1],wide:.05*r[0]}},
 // one big leap every two beats: down low, then up with the knees pulled in and both arms thrown up
 leap(b,r){const h=hop(b/2,.5),v=fr(b/2),p=sm((v-.27)/.40)*(1-sm((v-.79)/.34))+(v<.13?1-sm((v+.21)/.34):0);return{up:h.y*(.27+.06*r[1]),dn:h.d*(.21+.05*r[2])+.04,toe:h.y*.8,tuck:h.y*(.10+.08*r[3]),cl:.06+.26*h.d-.08*h.y,hl:-.12+.06*h.d-.06*h.y,cy:.06*S(PI*b/2),
  L:mix([.42,-.50,.20],[.12,1.0,.26+.2*r[4]],p),R:mix([.42,-.50,.20],[.12,1.0,.26+.2*r[5]],p),pole:[.1,-.5,1],wide:.05+.05*r[0]}},
 // hopping from one leg to the other, the free leg kicks forward, the arms take turns in the air
 skip(b,r){const h=hop(b,.40),u=C(PI*(b-.20)),a=sm(Math.max(0,u)),c=sm(Math.max(0,-u)),k=.32+.10*r[1],q=(1+u)/2;return{up:h.y*(.11+.04*r[2]),dn:h.d*.09+.045,toe:h.y*.7,hz:.085*(a-c),pr:-.05*(a-c),cr:.06*(a-c),cl:-.03,hl:-.08+.14*h.d,cy:-.16*u,
  feet:[[k*a,.19*a,0,.25*a],[k*c,.19*c,0,.25*c]],L:mix([.20,.97,.16],[.42,.26,.28],q),R:mix([.42,.26,.28],[.20,.97,.16],q),pole:[.2,-.4,1],wide:.02}},
 // fist pump: feet stay, knees give, one arm drives up on every beat
 fist(b,r){const p=hit(b),s=side(b+r[0]);return{dn:.035+.055*hit(b+.5),hz:.05*s,pr:-.05*s,cr:.05*s,cl:.05+.05*(1-p),hl:-.14+.16*(1-p),cy:-.28-.12*p,sh:[0,.03*p],L:[.42,-.46-.14*p,.14],R:mix([.40,.36,.24],[.24,.96,.06+.12*r[4]],p),pole:[-.25,-.8,.7],wide:.05+.05*r[1],heel:[.25*p*r[3],0]}},
 // both arms up, waving from side to side with the whole body
 wave(b,r){const s=side(b),t=side(b-.35),h=hit(b+.5,.4);return{dn:.03+.045*h,hz:.10*s,pr:-.10*s,cr:.13*t,cl:-.02,hr:.14*side(b-.6),hl:-.16,cy:.10*t,L:[.12,1.0-.05*t,.22-.36*t],R:[.12,1.0+.05*t,.22+.36*t],pole:[.4,-.1,1],wide:.07+.04*r[0],heel:[.5*Math.max(0,s),.5*Math.max(0,-s)]}},
 // pushing the roof up with both palms
 roof(b,r){const p=hit(b),s=side(b+r[0]);return{dn:.03+.075*(1-p),hz:.05*s,pr:-.05*s,cl:.09-.10*p,hl:-.06-.16*p,cy:.10*s,sh:[.03*p,.03*p],L:mix([.36,.22,.16],[.22,.86,.14+.14*r[4]],p),R:mix([.36,.22,.16],[.22,.86,.14+.14*r[4]],p),pole:[.1,-.5,1],wide:.06+.04*r[1]}},
 // running on the spot, knees high, arms working
 stomp(b,r){const u=S(PI*b),a=Math.max(0,u),c=Math.max(0,-u),h=Math.abs(C(PI*b));return{dn:.055*h+.02,hz:.035*(c-a)*-1,cl:.16,hl:-.02+.07*h,cy:.20*u,py:-.10*u,feet:[[.10*a+.03*a,.20*a,0,-.55*a],[.10*c+.03*c,.20*c,0,-.55*c]],L:[.40-.32*u,-.30-.20*u*.6,.12],R:[.40+.32*u,-.30+.20*u*.6,.12],pole:[-1,-.5,.35],wide:.02}},
 // ---- the odd ones: a few people dance like nobody is watching
 // the tube man in front of a car dealer: the whole upper body swings round, the arms trail behind in the air
 tube(b,r){const t=PI*b/2+r[0]*6,w=S(PI*b+1);return{dn:.07+.06*hit(b+.5),hz:.10*S(t),hx:.05*C(t),cl:.10+.38*C(t),cr:.40*S(t),cy:.30*S(t+.8),hl:.25*C(t-.9),hr:.35*S(t-.9),L:[.42*C(t-1.1),.86+.10*w,.10+.55*S(t-1.1)],R:[.42*C(t-1.5),.86-.10*w,.10-.55*S(t-1.5)],pole:[.5*S(t),-.2,1],wide:.12,heel:[.4*Math.max(0,S(t)),.4*Math.max(0,-S(t))]}},
 // the robot: everything jumps from one stop to the next, right on the beat
 robot(b,r){const k=Math.floor(b)%4,u=sm(fr(b)/.16),P=[[[.55,-.05,.10],[.10,-.62,.22],-.5,.25],[[.55,.50,.10],[.55,-.05,.10],.0,.0],[[.10,-.62,.22],[.55,.50,.10],.5,-.25],[[.30,-.10,.50],[.30,-.10,.50],.0,.0]],A=P[(k+3)%4],B=P[k],m=(x,y)=>x+(y-x)*u,o=.03*S(PI*Math.min(1,fr(b)*5));return{dn:.05+o,cy:m(A[2],B[2]),hz:m(A[3],B[3])*.25,hr:m(A[3],B[3])*.6,cl:.06+.2*(k==3?u:k==0?1-u:0),hl:-.05,L:mix(A[0],B[0],u),R:mix(A[1],B[1],u),pole:[-.2,-1,.9],wide:.05}},
 // the chicken: deep knees, elbows flap, the head pecks
 bird(b,r){const f=hit(b*2),p=hit(b),s=side(b);return{dn:.20+.06*hit(b+.5),hz:.06*s,cl:.34+.06*p,hl:-.34+.42*p,hx:-.05,cy:.10*s,L:[.02,-.18+.22*f,.34+.30*f],R:[.02,-.18+.22*f,.34+.30*f],pole:[-.9,.5,1],wide:.14,feet:[[.10,.16*Math.max(0,s),.05,-.2*Math.max(0,s)],[.10,.16*Math.max(0,-s),-.05,-.2*Math.max(0,-s)]]}},
 // leaning far back with the arms wide, like under a limbo pole
 limbo(b,r){const t=PI*b/2,h=hit(b);return{dn:.24+.05*h,hx:.20,pr:0,cl:-.62-.10*h,hl:.10,cr:.12*S(t),cy:.12*S(t),hz:.05*S(t),L:[.10+.15*S(PI*b),.30+.22*S(PI*b),.88],R:[.10-.15*S(PI*b),.30-.22*S(PI*b),.88],pole:[-.2,-1,.3],wide:.16}},
 // swimming through the air: both arms go round like mill wheels
 swim(b,r){const t=PI*b,s=side(b);return{dn:.07+.05*hit(b),cl:.22,hl:-.20,cy:-.40*S(t),hr:.15*S(t),hz:.05*s,L:[.86*C(t),.86*S(t),.16],R:[-.86*C(t),-.86*S(t),.16],pole:[.1,-.3,1],wide:.09,heel:[.4*Math.max(0,s),.4*Math.max(0,-s)]}},
 // turning round and round with open arms. night.js turns the whole person
 whirl(b,r){const t=PI*b/2,l=Math.abs(C(PI*b));return{dn:.05+.03*l,toe:.5,cr:.10*S(t),cl:-.08,hl:-.15,hr:.25,L:[.05,.42+.10*S(t),.86],R:[.05,-.02-.10*S(t),.90],pole:[-.3,-1,.3],wide:-.02}},
 // head and shoulders on the beat, knees loose, hands low
 nod(b,r){const p=hit(b),s=side(b);return{dn:.02+.045*p,hz:.035*s,pr:-.04*s,cl:.07+.05*p,hl:.02+.26*p,hr:.05*s,cy:.08*s,sh:[.022*(1-p),.022*(1-p)],L:[.52+.06*p,-.50+.10*p,.10+.10*r[3]],R:[.46+.06*p,-.58+.10*p,.12+.10*r[4]],pole:[-1,-.6,.35],wide:.04,heel:[0,.45*p*(r[5]>.5?1:0)]}},
 // a step to the side, a touch, and back
 step(b,r){const u=b/2,k=fr(u),right=Math.floor(u)%2==0,go=sm(k/.42),x=(right?go:1-go)*2-1,a=right?0:1,lift=S(PI*cl(k/.42,0,1)),cls=sm((k-.5)/.36),l2=S(PI*cl((k-.5)/.36,0,1)),W=.13,h=hit(b);
  // the leading foot goes first, the other follows and touches beside it
  const zR=right?-W+2*W*go:-W*-1+(-2*W)*cls,zL=right?-W+2*W*cls:W-2*W*go,f=(z,l)=>[0,.07*l,z,-.3*l];return{dn:.035+.045*h,hz:W*(right?-1+2*sm(k/.7):1-2*sm(k/.7)),cl:.07,cr:-.06*x,hl:.04+.10*h,cy:.16*S(PI*b),feet:[f(zL,right?l2:lift),f(zR,right?lift:l2)],abs:1,L:[.42+.22*S(PI*b),-.40+.12*h,.14],R:[.42-.22*S(PI*b),-.40+.12*h,.14],pole:[-1,-.5,.35]}},
 // easy: weight from one foot to the other, arms loose
 sway(b,r){const s=side(b),t=side(b-.4),h=hit(b+.5,.5);return{dn:.025+.022*h,hz:.085*s,pr:-.07*s,py:.10*t,cr:.07*t,cl:.03,cy:.18*t,hl:.03+.05*h,hr:.09*side(b-.7),L:[.34+.16*t,-.72+.06*h,.16+.05*t],R:[.34-.16*t,-.72+.06*h,.16-.05*t],pole:[-1,-.3,.7],wide:.03,heel:[.45*Math.max(0,s),.45*Math.max(0,-s)]}},
 // easy, with both hands floating at chest height
 float(b,r){const s=side(b),t=side(b-.5),h=hit(b+.5,.5);return{dn:.03+.03*h,hz:.07*s,pr:-.07*s,py:-.12*t,cy:.26*t,cr:.06*t,cl:.02,hl:-.05,hr:.10*t,L:[.48+.10*t,.02+.20*S(PI*b/2-1),.20],R:[.48-.10*t,.02-.20*S(PI*b/2-1),.20],pole:[-.3,-1,.7],wide:.04,heel:[.4*Math.max(0,s),.4*Math.max(0,-s)]}}};
export const NAMES=Object.keys(M);
const E=(y,l,r)=>new Q().setFromAxisAngle(new V(0,1,0),y).multiply(new Q().setFromAxisAngle(new V(0,0,1),-l)).multiply(new Q().setFromAxisAngle(new V(1,0,0),r));
// one picture of one move. F: people.js (limb, fk), RE: where the joints are at rest, pi: whose body. Every second body does it the other way round
export function pose(F,RE,pi,name,b,qs,jp,at,L_,R_){const n=NAMES.indexOf(name),r=[1,2,3,4,5,6].map(k=>fr(S((pi+1)*12.9898*k+(n+1)*78.233)*43758.5453)),m=M[name](b,r),flip=(pi+n)&1,g=flip?-1:1,lg=RE[L_.th].y-RE[L_.fo].y,sp=(pi%3)*.02;
 const q0=E((m.py||0)*g,.02,(m.pr||0)*g),q3=E((m.cy||0)*g,m.cl||0,(m.cr||0)*g),q=(a,t)=>a.clone().slerp(q3,t);
 at.set((m.hx||0)*lg-.25*(m.cl||0)*lg,RE[0].y+((m.up||0)-(m.dn||0))*lg,(m.hz||0)*lg*g);qs[0].copy(q0);qs[1].copy(q(q0,.35));qs[2].copy(q(q0,.7));qs[3].copy(q3);const hd=E((m.cy||0)*.35*g,m.hl||0,(m.hr||0)*g);qs[4].copy(q3.clone().slerp(hd,.5));qs[5].copy(hd);
 const sides=[[L_,-1,flip?1:0],[R_,1,flip?0:1]];for(const[s,o,i]of sides){qs[s.cla].copy(q3).multiply(E(0,0,-o*((m.sh?m.sh[i]:0)*6+Math.max(0,(i?m.R:m.L)[1])*.30)));for(const k of['up','lo','ha','th','ca','fo'])qs[s[k]].identity()}F.fk(RE,qs,at,jp);
 for(const[s,o,i]of sides){const H=i?m.R:m.L,A=RE[s.up].distanceTo(RE[s.lo])+RE[s.lo].distanceTo(RE[s.ha]),to=new V(H[0],H[1],H[2]*o).multiplyScalar(A).applyQuaternion(q3).add(jp[s.up]),pl=new V(m.pole[0],m.pole[1],m.pole[2]*o).applyQuaternion(q3);F.limb(RE,qs,jp,s,s.up,s.lo,s.ha,to,pl);qs[s.ha].copy(qs[s.lo]);
  const f=m.feet?m.feet[i]:null,hl=m.heel?m.heel[i]:0,up=m.up||0,z0=m.abs?RE[s.fo].z*.72:RE[s.fo].z*(1+sp)+(m.wide||0)*lg*o,tk=(m.tuck||0)*lg,tp=f?f[3]||0:-(.6*(m.toe||0)+hl*.55),an=RE[s.fo].y;
  // on the toes the ankle comes up and forward with it
  const lift=-tp*.10,foot=new V(RE[s.fo].x+(f?f[0]*lg:0)+.02*-tp,an+up*lg*.80+tk+lift+(f?f[1]*lg:0),z0+(f?f[2]*lg*g:0));F.limb(RE,qs,jp,s,s.th,s.ca,s.fo,foot,new V(1,0,(.22+.1*r[2])*o));qs[s.fo].setFromAxisAngle(new V(0,0,1),tp).premultiply(E(-.16*o,0,0))}}
