import re,shot,sys
src=open('shotbig.py').read();ns={};i=src.index('st=[(');j=src.index('for i,v in');exec(src[i:j],ns);st=ns['st']
st.append(('_a',"(async()=>{const sh=(await import('./sky.js')).shared;sh.uTime.value=9;await A('mariposa',21,-24,11.5,1.6,3.5,58)})()"))
for k in range(100):st.append((f'cl{k:03d}',"()=>{__app.freecam=[Math.sin(-.42+.0045*%d)*11.5,1.6,Math.cos(-.42+.0045*%d)*11.5,3.5,58];__app.tick(.05)}"%(k,k)))
shot.run(st,960,600,q='?still')
