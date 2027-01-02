# build.sh beater|ebike : mesh, baked shading, packed model -> site/models, site/tex/cars, cars/<id>.json
set -e; cd ~/work/source; p=$1; n=$([ $p = beater ] && echo beater-bike || echo e-bike); python3 bike.py $p 2>&1 | grep -E "TRIS|Error|line"
python3 bake.py out/${p}_raw.blend out/$n.b.glb .45 > out/$n.log 2>&1 || tail -5 out/$n.log; tail -1 out/$n.log
~/three/node_modules/.bin/gltf-transform quantize out/$n.b.glb out/$n.q.glb --quantize-position 14 --quantize-normal 10 --quantize-texcoord 12 --quantize-color 8 >/dev/null 2>&1
ln -sfn ~/three/node_modules node_modules; O=~/work/site; mkdir -p $O/models $O/tex/cars cars
python3 -c "import base64,json; json.dump({'glb':base64.b64encode(open('out/$n.q.glb','rb').read()).decode()},open('out/$n.raw.json','w'))"
node pack-models.mjs out/$n.raw.json out/$n.pack.glb; rm -rf sh_$n; mkdir -p sh_$n/in; python3 -c "
import gzip; open('sh_$n/in/$n.bin','wb').write(gzip.compress(open('out/$n.pack.glb','rb').read(),9))"
node share.mjs sh_$n/in sh_$n/out >/dev/null; python3 -c "
import glob;from PIL import Image
for f in glob.glob('sh_$n/out/tex/cars/*.webp'):
    k=f[:-5].split('/')[-1]
    if k.endswith(('_n','_orm')) and k!='bktyre_n': Image.open(f).convert('RGB').resize((512,512),Image.LANCZOS).save(f,quality=84,method=6)
    else: Image.open(f).convert('RGB').save(f,quality=82,method=6)"; cp sh_$n/out/models/$n.json $O/models/; cp sh_$n/out/tex/cars/* $O/tex/cars/; python3 -c "
import json; L=json.load(open('sh_$n/out/list.json')); json.dump({'bytes':L['SIZE']['$n'],'pics':L['LIST']['$n']},open('cars/$n.json','w')); print('PACK $n',L['SIZE']['$n'],L['LIST']['$n'])"
