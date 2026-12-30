cd ~/work; G=~/three/node_modules/.bin/gltf-transform; $G quantize out/valyrian_b.glb out/valyrian_q.glb --quantize-position 14 --quantize-normal 10 --quantize-texcoord 12 --quantize-color 8 >/dev/null 2>&1
python3 -c "
import base64,json; json.dump({'glb':base64.b64encode(open('out/valyrian_q.glb','rb').read()).decode()},open('out/v_raw.json','w'))"
ln -sfn ~/three/node_modules node_modules; node pack-models.mjs out/v_raw.json out/v_pack.glb
python3 -c "
import base64,json,gzip,os; z=gzip.compress(open('out/v_pack.glb','rb').read(),9); d=json.dumps({'glb':base64.b64encode(z).decode()}); open(os.path.expanduser('~/site/models/valyrian-steel.json'),'w').write(d); print('PACK bytes',len(z),'json',len(d))"
