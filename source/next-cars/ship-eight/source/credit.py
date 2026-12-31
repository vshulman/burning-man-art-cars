# python3 credit.py <site folder>: shows a car's `cr:[text, source link, license link]` in the "Who made these cars" list. Changes one line of app.js; cars without `cr` are untouched
import sys; f=sys.argv[1].rstrip('/')+'/app.js'; a=open(f,encoding='utf8').read()
if 'c.cr' in a: sys.exit('already in')
x="t.append(el('strong','',c.n),el('span','',c.by),a);"; assert a.count(x)==1,a.count(x)
y=x+"if(c.cr){t.append(el('span','',c.cr[0]));for(const[n,u]of[['Source',c.cr[1]],['License',c.cr[2]]]){const k=el('a','',n);k.href=u;k.target='_blank';k.rel='noopener';k.style.marginRight='14px';t.append(k)}}"
open(f,'w',encoding='utf8').write(a.replace(x,y)); print('credit in')
