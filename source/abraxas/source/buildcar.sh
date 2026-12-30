# buildcar.sh <script> <id> <bake distance>: Blender file, baked shading, packed model in ~/site/models. ~1 min
set -e; cd ~/work/source; n=$1; python3 $n.py 2>&1 | grep -E "TRIS|Error|line" ; python3 bake.py out/${n}_raw.blend out/${n}_b.glb $3 > out/$n.bake.log 2>&1; tail -1 out/$n.bake.log
~/three/node_modules/.bin/gltf-transform quantize out/${n}_b.glb out/${n}_q.glb --quantize-position 14 --quantize-normal 10 --quantize-texcoord 12 --quantize-color 8 >/dev/null 2>&1
python3 -c "
import base64,json,sys; json.dump({'glb':base64.b64encode(open(f'out/$n'+'_q.glb','rb').read()).decode()},open('out/$2.raw.json','w'))"
ln -sfn ~/three/node_modules node_modules; node pack-models.mjs out/$2.raw.json out/$2.pack.glb
python3 -c "
import base64,json,gzip,os,re; z=gzip.compress(open('out/$2.pack.glb','rb').read(),9); open('out/$2.bin','wb').write(z); open(os.path.expanduser('~/site/models/$2.json'),'w').write(json.dumps({'glb':base64.b64encode(z).decode()}))
p=os.path.expanduser('~/site/app.js'); s=open(p).read(); s=re.sub(r\"'models/$2.json':\d+,\",'',s); s=s.replace('const PACK={',\"const PACK={'models/$2.json':%d,\"%len(z),1); open(p,'w').write(s); print('PACK',len(z))"
