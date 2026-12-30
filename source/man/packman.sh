# packman.sh <id> [sitedir]: build one figure, shrink it, wrap it for the page
cd ~/work; python3 man_new.py $1 2>&1 | grep -E "TRIS|glow|Err|line "; G=~/three/node_modules/.bin/gltf-transform
$G quantize out/man-$1_b.glb out/man-$1.glb --quantize-position 14 --quantize-normal 8 --quantize-texcoord 12 --quantize-color 8 >/dev/null 2>&1
python3 -c "import base64,json,sys;t=json.dumps({'glb':base64.b64encode(open('out/man-$1.glb','rb').read()).decode()});open(sys.argv[1]+'/models/man-$1.json','w').write(t);print('$1',round(len(t)/1e6,2),'MB')" ${2:-$HOME/site}
