import re
s=open('bsheet.py').read();i=s.index('JS="""');j=s.index('with sync');JS='''(()=>{const o={};const J=(row,b)=>{const x0=(row%F.tw)*60+b*3,y=Math.floor(row/F.tw),e=(y*1020+x0)*4,M=F.mat;return e};
for(const k in F.mv){const c=F.mv[k];let mx=0,at='',low=9,hi=-9;for(let pi=0;pi<10;pi++){const RE=F.H.people[pi].rest,P=(f,b)=>{const e=J(pi*F.fr+c.at+(f+c.n)%c.n,b),M=F.mat,g=RE[b];return[0,1,2].map(i=>M[e+i*4]*g[0]+M[e+i*4+1]*g[1]+M[e+i*4+2]*g[2]+M[e+i*4+3])};
for(let f=0;f<c.n;f++){for(let b=0;b<20;b++){const a=P(f,b),d=P(f+1,b),e=P(f+2,b),q=Math.hypot(...a.map((v,i)=>v-2*d[i]+e[i]));if(!(q<=mx)){mx=q;at=pi+':'+F.H.bones[b]+'@'+f}}const y=Math.min(P(f,12)[1]-RE[12][1],P(f,19)[1]-RE[19][1]);low=Math.min(low,y);hi=Math.max(hi,y)}}o[k]=[+mx.toFixed(3),at,'foot',+low.toFixed(3),+hi.toFixed(3)]}return o})()'''
open('bnum_.py','w').write((s[:i]+'JS='+repr(JS)+'\n'+s[j:]).replace('print(pg.evaluate(JS))','[print(k,v) for k,v in pg.evaluate(JS).items()]'))
