# pictures of one piece at chosen moments: tm.py prefix id hour az dist eye look fov t1 t2 ...
import sys,shot,re
src=open('shotart.py').read();g={}
import types
a=sys.argv;i=src.index('st=[(');j=src.index('for i,v in');ns={};exec(src[i:j],ns);st=ns['st'];p,id_,*f=a[1:9]
for k,t in enumerate(a[9:]):
    st.append((f'_t{k}',f"()=>{{__app.clk=0;__app.T0={t}}}"));st.append((f'{p}{k}',f"(async()=>{{const u=__app.art.beat;const sh=(await import('./sky.js')).shared;sh.uTime.value={t};await A('{id_}',{','.join(f)})}})()"))
shot.run(st,1280,800,q='?still')
