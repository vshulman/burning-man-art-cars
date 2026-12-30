# Phones never load the fine flame (grades 9, 10): it needs about 550 MB while loading and iOS restarts the page. usage: patch5.py <site folder>
import sys
p=sys.argv[1]+'/app.js';s=open(p).read()
for a,b in[
 ("window.__app={};const $=","window.__app={};const small=/iPhone|iPad|iPod|Android/.test(navigator.userAgent)||navigator.maxTouchPoints>1&&/Mac/.test(navigator.platform)||new URLSearchParams(location.search).has('phone');const $="),
 ("['9',9],['10',10]]]","...(small?[]:[['9',9],['10',10]])]]"),
 ("function setFire(g){if(g>=9&&!fl.fine)","function setFire(g){if(small&&g>8)g=8;if(g>=9&&!fl.fine)"),
 ("try{await fine();const N","try{if(!small)await fine();const N"),
 ("for(const g of[3,5,6,7,8,9,10])","for(const g of small?[3,5,6,7,8]:[3,5,6,7,8,9,10])")]:
    assert s.count(a)==1,('missing',a[:80]);s=s.replace(a,b)
open(p,'w').write(s)
