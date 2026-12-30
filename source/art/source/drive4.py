# pushes the car into every piece and checks that it is kept out; dust and mud pictures
import shot,re
src=open('shotart.py').read();wait=re.search(r"\('_wait',\"(.*?)\"\)",src).group(1);go=re.search(r"\('_go',\"\"\"(.*?)\"\"\"\)",src,re.S).group(1).replace('a.world.solid.length=0;','')
J="""()=>{const a=__app,o=[];a.set(21);a.setMode('drive');a.quick=true;for(const P of a.art.list){const h=P.hit[0],[X,Z]=P.wx(h[0],h[1]);a.S.pos.set(X-h[2]*(P.s||1)-.5,0,Z);a.S.h=0;a.S.v=6;let m=1e9;for(let i=0;i<4;i++){a.S.v=6;a.tick(.05);m=Math.min(m,Math.hypot(a.S.pos.x-X,a.S.pos.z-Z))}o.push([P.id,+m.toFixed(1),'r',h[2],'v',+a.S.v.toFixed(1)])}a.quick=false;return o}"""
import sys
if sys.argv[1]=='d':shot.run([('_wait',wait),('_d',J)],500,300,q='?still')
if sys.argv[1]=='w':shot.run([('_wait',wait),('_go',go),('_a',"A('dream-slide',18.9,120,10,1.7,3,55)"),('we0',"()=>{__app.set(18.9,.55);for(let i=0;i<3;i++)__app.tick(.03)}"),('_b',"A('mariposa',18.9,-28,11,1.7,3.5,60)"),('we1',"()=>{__app.set(18.9,.6);for(let i=0;i<3;i++)__app.tick(.03)}"),('_c',"A('dream-slide',21,120,9,1.7,2.6,60)"),('we2',"()=>{__app.set(19.4);__app.mud.wet=__app.mud.to=1;for(let i=0;i<4;i++)__app.tick(.03)}"),('_d2',"A('mariposa',21,-28,11,1.7,3,60)"),('we3',"()=>{__app.set(21);__app.mud.wet=__app.mud.to=1;for(let i=0;i<4;i++)__app.tick(.03)}")],700,450,q='?still')
if sys.argv[1]=='n':
    N=open('nan.py').read();j=re.search(r'J="""(.*?)"""',N,re.S).group(1)
    G="(P)=>{}"
    shot.run([('_wait',wait),('_go',go)]+[(f'_{i}',f"(async()=>{{await A('{i}',21,20,{d},1.7,5,55);return await ({j.replace('[19.84,20.6,21.8]','[21]').replace('k<4','k<1').replace('A.','__app.')})}})()") for i,d in [('mariposa',9),('dream-slide',8)]],600,380,q='?still')
