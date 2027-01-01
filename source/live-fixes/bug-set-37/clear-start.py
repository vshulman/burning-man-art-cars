# python3 clear-start.py <site>: a link to an open place (deep playa, Esplanade, a clock position) starts the car with a clear way ahead. Only link.js. Before or after patch-size.py
import sys
p=sys.argv[1]+'/link.js';s=open(p,encoding='utf8').read()
if 'clearWay' in s:sys.exit('already in')
a="q={x,z,h:Math.atan2(Math.sin(h),Math.cos(h))};first=first||q;"
b="q={x,z,h:clearWay(Math.atan2(Math.sin(h),Math.cos(h)),x,z)};first=first||q;"
c=" const sd=c.sf||(c.view[2]<0?-1:1);let first=null;"
d=""" // an open place, driving at once: turned as little as needed for a clear way ahead
 const near=PIECES.flatMap(q=>{const C=Math.cos(q.r||0),S=Math.sin(q.r||0);return q.hit?q.hit.filter(h=>!h[3]).map(h=>[q.x+h[0]*C+h[1]*S,q.z-h[0]*S+h[1]*C,h[2]]):[]}).concat(block),clearWay=(h,x,z)=>{if(!drive||p.r)return h;const way=t=>{const u=Math.cos(t),v=-Math.sin(t);let m=130;for(const k of near){const a=k[0]-x,b=k[1]-z,f=a*u+b*v,s=Math.abs(a*v-b*u),r=k[2]+c.hit*.6+1.5;if(f>0&&s<r)m=Math.min(m,f-Math.sqrt(r*r-s*s))}return m};let best=h,l=way(h);for(let i=1;i<25&&l<130;i++)for(const t of[i*.06,-i*.06]){const w=way(h+t);if(w>l+15){l=w;best=h+t}}return Math.atan2(Math.sin(best),Math.cos(best))};
"""
assert s.count(a)==1 and s.count(c)==1
open(p,'w',encoding='utf8').write(s.replace(a,b).replace(c,d+c));print('clear start in')
