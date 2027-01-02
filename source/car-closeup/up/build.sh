# build.sh <id> : builds one car into up/site and notes its sizes
cd ~/work/source; n=$1; [ $n = mayan-warrior-galaxyer ] && export PY=galaxy; [ $n = el-pulpo-mecanico ] && export PY=pulpo; [ $n = retroman ] && export PY=retro; [ $n = dont-panic ] && export PY=dontpanic; mkdir -p cars up/site/models up/site/tex/cars; [ -e cars/$n.json ] || echo "{\"id\":\"$n\"}" > cars/$n.json; ln -sfn ~/w/site ~/site0; bash car.sh $n ${2:-1.5} skip; cp ~/work/site/models/$n.json up/site/models/; . ~/v/bin/activate; python - $n <<'P'
import json,sys,os,shutil
n=sys.argv[1]; c=json.load(open(f'cars/{n}.json')); p='up/cars.json'; J=json.load(open(p)) if os.path.exists(p) else {}; J.setdefault(n,{}).update(bytes=c['bytes'],pics=c['pics'])
for f in c['pics']:
    s=os.path.expanduser(f'~/work/site/tex/cars/{f}.webp')
    if os.path.exists(s): shutil.copy(s,'up/site/tex/cars/')
json.dump(J,open(p,'w'),indent=1,ensure_ascii=False)
P
