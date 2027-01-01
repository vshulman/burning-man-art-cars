# rb.sh : fresh ~/site = live files + the rainbow truck from ~/work/pkg
set -e; cd ~/work/source; . ~/v/bin/activate; P=~/work/pkg; cp cars/rainbow-truck.* $P/cars/; mkdir -p $P/site/models $P/site/tex/cars; cp nextcars.js $P/site/; cp ~/work/site/models/rainbow-truck.json $P/site/models/; cp ~/work/site/tex/cars/rbw* $P/site/tex/cars/
rm -rf ~/site; cp -r ~/site0 ~/site; python $P/install.py ~/site | tail -3
if [ "$1" = far ]; then rm -rf shall; mkdir shall; python - <<'P'
import re,os,base64,json
S=os.path.expanduser('~/site/')
for i in re.findall(r"\{id:'([\w-]+)'",open(S+'cars.js').read()): open(f'shall/{i}.bin','wb').write(base64.b64decode(json.load(open(S+f'models/{i}.json'))['glb']))
P
node far.mjs shall ~/site/tex/cars out/crowd.bin | grep -E "rainbow-t|file|lucy"; cp out/crowd.json $P/site/models/; fi
cp $P/site/models/crowd.json ~/site/models/ 2>/dev/null || true
