# clear747.py <site>: other cars keep clear of a long vehicle's whole length and wings, and drive off when it comes too close. After hooks747.py; before or after patch-size.py. Neutral for cars without `ln`
import sys; S=sys.argv[1].rstrip('/')+'/'
def R(f,*ab):
    s=open(S+f,encoding='utf8').read()
    for a,b in ab: assert s.count(a)==1,(f,s.count(a),a[:80]); s=s.replace(a,b)
    open(S+f,'w',encoding='utf8').write(s)
H='(X.ht||X.hit)'
R('cars.js',('ln:[-14,0,14]','ln:[-14,-7,0,7,14]'))
R('traffic.js',
 ("export const traffic={on:false,","// a long vehicle (`ln`) takes up room all along its length, and its wings reach further than its body\nconst wide=c=>c.hit+(c.ln?2.5:0),spots=(c,x,z,h)=>c.ln?c.ln.map(o=>[x+Math.cos(h)*o,z-Math.sin(h)*o]):[[x,z]];\nexport const traffic={on:false,"),
 # turning away: from every part of a long vehicle; nobody stops in front of it to give way, they get out of the way
 (f"const m=o.c.hit+{H},x=o==me?S.pos.x:o.x,z=o==me?S.pos.z:o.z,l=dodge(x,z,m,9);",f"const m=wide(o.c)+{H};let l=0;for(const[x,z]of spots(o.c,o==me?S.pos.x:o.x,o==me?S.pos.z:o.z,o==me?S.h:o.h)){{const q=dodge(x,z,m,9);if(q&&(!l||q<l))l=q}}if(o.c.ln)l=0;"),
 # too close to a long vehicle, also while parked: drive off, away from it and to the side it is already on
 ("   a.v+=cl(go-a.v,-3.5*dt,acc*dt);","""   let shy=0;if(!X.ln)for(const j in rigs){const o=rigs[j],my=o==me;if(o==r||!o.c.ln||!my&&this.t0<12)continue;const ox=my?S.pos.x:o.x,oz=my?S.pos.z:o.z,oh=my?S.h:o.h;let b=1e9,ex=0,ez=0;for(const[x,z]of spots(o.c,ox,oz,oh)){const l=Math.hypot(r.x-x,r.z-z);if(l<b){b=l;ex=(r.x-x)/(l||1);ez=(r.z-z)/(l||1)}}
    const n=wide(o.c)+X.hit+(!my&&this.A[j]?.held>1?9:1.5);if(b<n){const px=Math.sin(oh),pz=Math.cos(oh),sd=(r.x-ox)*px+(r.z-oz)*pz>=0?1:-1;ex+=px*sd*1.2;ez+=pz*sd*1.2;const l=Math.hypot(ex,ez)||1;shy=[ex/l,ez/l,cl(n-b,0,1),my?Math.abs(S.v):0];a.wait=0;a.rev=0;want=Math.atan2(-ez,ex);go=5;acc=3}}
   a.v+=cl(go-a.v,-3.5*dt,acc*dt);"""),
 # a long vehicle that drives itself and is held up by you: back up, turning, then go round
 ("if((a.stuck+=dt)>14){","if(a.back)a.stuck=0;else if(X.ln&&a.held>4.5&&a.stuck>5){a.rev=12;a.back=a.sd||1;a.stuck=0;a.best=1e9}else if((a.stuck+=dt)>14){"),
 ("if(a.rev>0){a.rev-=dt;const e=a.q[0];","if(a.rev>0&&a.back){a.rev-=dt;go=-1.6;want=r.h+a.back*1.1;if(a.rev<=0)a.back=0}else if(a.rev>0){a.rev-=dt;const e=a.q[0];"),
 ("near=l;want=r.h+(s>0?1:-1)*1.1;","near=l;want=r.h+(a.sd=s>0?1:-1)*1.1;"),
 ("   const push=(x,z,m)=>{const ox=x-r.x,oz=z-r.z,l=Math.hypot(ox,oz);if(l<m&&l>.01){r.x=x-ox/l*m;r.z=z-oz/l*m}};","   if(shy){const v=shy[2]*(2.5+shy[3])*dt;r.x+=shy[0]*v;r.z+=shy[1]*v}\n   const push=(x,z,m,o=0)=>{const px=r.x+Math.cos(r.h)*o,pz=r.z-Math.sin(r.h)*o,ox=x-px,oz=z-pz,l=Math.hypot(ox,oz);if(l<m&&l>.01){r.x+=x-ox/l*m-px;r.z+=z-oz/l*m-pz}},away=(c,x,z,h,k)=>{for(const o of X.ln||[0])for(const[u,w]of spots(c,x,z,h))push(u,w,(wide(X)+wide(c))*k,o)};"),
 (f"push(S.pos.x,S.pos.z,{H}+me.c.hit);","if(!me.c.ln)away(me.c,S.pos.x,S.pos.z,S.h,1);"),
 (f"push(o.x,o.z,({H}+o.c.hit)*.88)","away(o.c,o.x,o.z,o.h,.88)"))
