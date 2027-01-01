# python3 install.py <site folder>: groups the garage by kind of car. Writes nothing if a spot has changed.
import sys,os,re,json
me=os.path.dirname(os.path.abspath(__file__));D=sys.argv[1];rd=lambda p:open(p,encoding='utf8').read()
KIND=json.load(open(os.path.join(me,'kinds.json')))
def sub(s,a,b,f):
    if s.count(a)!=1: sys.exit(f'{f}: found {s.count(a)} times, nothing written: {a[:70]}')
    return s.replace(a,b)
G,H,K=(rd(os.path.join(D,f)) for f in('garage.js','index.html','cars.js'))
if 'KINDS' in G: sys.exit('already in, nothing written')
G=sub(G,"const $=q=>","import {KINDS} from './kinds.js';\nconst $=q=>",'garage.js')
G=sub(G,"gar.append(hd,list);","const kn=el('nav','kn');kn.setAttribute('aria-label','Kinds of cars');gar.append(hd,kn,list);",'garage.js')
G=sub(G,"w.append(b,sh);list.append(w);","w.append(b,sh);cells.push(w);",'garage.js')
G=sub(G," let up=0;"," const cells=[];let up=0;",'garage.js')
G=sub(G,"count();\n","""count();
 // one heading per kind, its cars by year, and a button that jumps to it
 const ids=new Set(KINDS.map(k=>k[0])),secs=[];for(const[id,name]of[...KINDS,['','More cars']]){const m=CARS.map((c,i)=>i).filter(i=>id?CARS[i].kind==id:!ids.has(CARS[i].kind)).sort((a,b)=>(CARS[a].y||9999)-(CARS[b].y||9999)||a-b);if(!m.length)continue;
  const h=el('h3','',name),b=el('button','',name);h.tabIndex=-1;b.onclick=()=>{want={h,b};mark();h.focus({preventScroll:true});h.scrollIntoView({block:'start',behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})};kn.append(b);list.append(h,...m.map(i=>cells[i]));secs.push({h,b})}
 // the last groups can't always reach the top, so the button you pressed stays lit until you scroll yourself
 let cur,want;const mark=()=>{const t=kn.getBoundingClientRect().bottom+24,end=gar.scrollTop+gar.clientHeight>=gar.scrollHeight-2;let s=secs[0];for(const q of secs)if(q.h.getBoundingClientRect().top<=t)s=q;if(end&&gar.scrollTop>2)s=secs.at(-1);if(want)s=want;if(cur&&s.h==cur.h)return;cur&&cur.b.removeAttribute('aria-current');cur=s;s.b.setAttribute('aria-current','true');kn.scrollLeft=s.b.offsetLeft-kn.offsetLeft-(kn.clientWidth-s.b.offsetWidth)/2};gar.addEventListener('scroll',mark,{passive:true});for(const t of['wheel','touchmove','keydown'])gar.addEventListener(t,()=>want=0,{passive:true});
""",'garage.js')
G=sub(G,"if(e){e.focus({preventScroll:true});e.scrollIntoView({block:'nearest'})}","if(e)e.focus({preventScroll:true});gar.scrollTop=0;want=0;mark()",'garage.js')
for i,k in KIND.items(): K=sub(K,"{id:'"+i+"',","{id:'"+i+"',kind:'"+k+"',",'cars.js')
H=sub(H,'/* corner icons */',rd(os.path.join(me,'kinds.css'))+'/* corner icons */','index.html')
H=sub(H,'<link rel="modulepreload" href="garage.js">','<link rel="modulepreload" href="garage.js"><link rel="modulepreload" href="kinds.js">','index.html')
left=[i for i in re.findall(r"\n \{id:'([^']+)'",K) if i not in KIND]
for f,t in(('garage.js',G),('index.html',H),('cars.js',K),('kinds.js',rd(os.path.join(me,'kinds.js')))): open(os.path.join(D,f),'w',encoding='utf8').write(t)
print('groups are in. Cars without a kind, shown under More cars:',left or 'none')
