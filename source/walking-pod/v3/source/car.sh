# car.sh [TEX=0]: builds the pod, bakes shading, packs, puts model and pictures into ~/n35 (a copy of the site)
set -e; cd ~/work/source3; n=walking-pod; p=walkingpod; python3 $p.py 2>&1 | grep -E "TRIS|ATLAS|Error|line|BAD|OUT" ; python3 bake.py out/${p}_raw.blend out/$n.glb 1.2 > out/bake.log 2>&1 || tail -5 out/bake.log
~/three/node_modules/.bin/gltf-transform quantize out/$n.glb out/${n}_q.glb --quantize-position 14 --quantize-normal 10 --quantize-texcoord 14 --quantize-color 8 >/dev/null 2>&1
ln -sfn ~/three/node_modules node_modules; python3 - <<P
import base64,json; json.dump({'glb':base64.b64encode(open('out/$n'+'_q.glb','rb').read()).decode()},open('out/$n.raw.json','w'))
P
node pack-models.mjs out/$n.raw.json out/$n.pack.glb; rm -rf sh_; mkdir -p sh_/in; python3 - <<P
import gzip; open('sh_/in/$n.bin','wb').write(gzip.compress(open('out/$n.pack.glb','rb').read(),9))
P
node share.mjs sh_/in sh_/out >/dev/null; python3 - <<P
import json,os,re
from PIL import Image
S=os.path.expanduser('~/n35/'); L=json.load(open('sh_/out/list.json')); b=L['SIZE']['$n']; pics=L['LIST']['$n']; os.system('cp sh_/out/models/$n.json '+S+'models/')
t=0
for f in pics: q={'wpda_c':84,'wpda_n':82,'wpda_orm':74}[f]; Image.open(f'tex/{f}.png').save(S+f'tex/cars/{f}.webp','WEBP',quality=q,method=4); t+=os.path.getsize(S+f'tex/cars/{f}.webp'); print(f,os.path.getsize(S+f'tex/cars/{f}.webp'))
p=S+'load.js'; s=open(p,encoding='utf8').read(); s=re.sub(r"'walking-pod':\[[^\]]*\]","'walking-pod':"+json.dumps(pics,separators=(',',':')).replace('"',"'"),s); open(p,'w',encoding='utf8').write(s)
p=S+'app.js'; s=open(p,encoding='utf8').read(); s,k=re.subn(r"'models/walking-pod.json':\d+","'models/walking-pod.json':%d"%b,s); assert k==1; open(p,'w',encoding='utf8').write(s); print('model',b,'pictures',t)
P
