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
