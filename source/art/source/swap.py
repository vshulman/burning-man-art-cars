# the light and the detailed version side by side at the distance where they change over, the opening view, and a long drive to see detailed versions load and go again
import shot,re
src=open('shotart.py').read();wait=re.search(r"\('_wait',\"(.*?)\"\)",src).group(1);go=re.search(r"\('_go',\"\"\"(.*?)\"\"\"\)",src,re.S).group(1)
st=[('_wait',wait),('_t','()=>{for(let i=0;i<4;i++)__app.tick(.05)}'),('sw_open','()=>{}'),('_go',go)]
I=[('ursa-mater',79),('shrumen-lumen',84),('rose-wonders',82),('steampunk-tree-house',82),('pulse-and-bloom',86),('black-rock-lighthouse',90)]
for k,(i,d) in enumerate(I):
    h=21 if k in(1,4,5) else 15
    st+=[(f'swn{k}',f"A('{i}',{h},20,{d},1.7,5,16)"),(f'swf{k}',f"()=>{{const P=__app.art.list.find(p=>p.id=='{i}');P.near.visible=false;P.far.visible=true;const u=__app.art.update;__app.art.update=()=>{{}};__app.tick(.01);__app.art.update=u}}")]
st.append(('_mem',"()=>__app.art.list.map(p=>p.id.slice(0,8)+':'+p.has+(p.isNear?'n':'')).join(' ')"))
shot.run(st,700,450,q='?still')
from PIL import Image
S=Image.new('RGB',(2100,1050))
for k in range(6):
    for j,c in enumerate('nf'):S.paste(Image.open(f'out/sw{c}{k}.png').convert('RGB').crop((175,90,525,440)),((k*2+j)%6*350,(k*2+j)//6*350))
S.paste(Image.open('out/sw_open.png').convert('RGB').resize((544,350)),(0,700));S.save('/tmp/sw.png')
