# after buildcar.sh: takes the pictures out, installs the car, and redraws the light versions of all cars (site copy in ~/site)
set -e; cd ~/work/source; S=~/site; rm -rf sh; mkdir -p sh/in sh/all; cp out/abraxas.bin sh/in/; node share.mjs sh/in sh/out >/dev/null; cp sh/out/models/abraxas.json $S/models/; cp sh/out/tex/cars/abx_n.webp $S/tex/cars/
python3 - <<'P'
import json,re,os,base64,glob
S=os.path.expanduser('~/site/'); L=json.load(open('sh/out/list.json')); n=L['SIZE']['abraxas']
a=open(S+'app.js').read(); a=re.sub(r"('models/abraxas.json':)\d+",lambda m:m[1]+str(n),a); open(S+'app.js','w').write(a)
l=open(S+'load.js').read()
if "'abraxas':[" not in l: l=l.replace("export const PICS={","export const PICS={'abraxas':["+','.join(repr(x) for x in L['LIST']['abraxas'])+"],",1); open(S+'load.js','w').write(l)
ids=re.findall(r"\{id:'([\w-]+)'",open(S+'cars.js').read())
for i in ids: open(f'sh/all/{i}.bin','wb').write(base64.b64decode(json.load(open(S+f'models/{i}.json'))['glb']))
print(n,len(ids))
P
node far.mjs sh/all $S/tex/cars sh/crowd.bin | grep -E "abrax|file"; cp sh/crowd.json $S/models/crowd.json
