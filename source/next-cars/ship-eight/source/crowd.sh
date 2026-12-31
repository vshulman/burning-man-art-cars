# crowd.sh <site> : light far versions of all cars, made from the cars in that site folder. Needs three, @gltf-transform, meshoptimizer, sharp next to far.mjs
set -e; S=$1; H=$(cd "$(dirname "$0")"; pwd); T=$(mktemp -d)
python3 - "$S" $T <<'P'
import sys,json,base64,re
S,T=sys.argv[1:]
for i in re.findall(r"\{id:'([\w-]+)'",open(S+'/cars.js',encoding='utf8').read()):
    f=re.search(r"\{id:'"+i+r"'.*?file:'models/([\w-]+)\.json'",open(S+'/cars.js',encoding='utf8').read(),re.S)[1]; open(f'{T}/{i}.bin','wb').write(base64.b64decode(json.load(open(f'{S}/models/{f}.json'))['glb']))
P
cd $H; node far.mjs $T "$S/tex/cars" $T/crowd.bin 2>&1 | grep "^file"; cp $T/crowd.json "$S/models/crowd.json"; rm -r $T
