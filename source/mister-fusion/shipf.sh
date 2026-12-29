# ship.sh <script> <id>: build, bake, wrap for the page
cd ~/work; bash packf.sh $1; python3 - "$1" "$2" <<'P'
import base64,json,os,sys,re
n,i=sys.argv[1:]; h=os.path.expanduser('~/'); d=json.dumps({"glb":base64.b64encode(open(h+f'work/out/{n}_q.glb','rb').read()).decode()}); open(h+f'site/models/{i}.json','w').write(d)
p=h+'site/cars.js'; s=open(p).read(); s2=re.sub(r"(file:'models/%s\.json',size:)[\w.]+"%re.escape(i),lambda m:m[1]+f"{len(d)/1e6:.1f}e6",s); open(p,'w').write(s2); print(i,len(d)/1e6,s!=s2)
P
