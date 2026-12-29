# wrap.py <script> <id> <sitedir>: put a built model into a site folder
import base64,json,os,sys,re
n,i,d=sys.argv[1:];h=os.path.expanduser('~/work/out/');t=json.dumps({"glb":base64.b64encode(open(h+n+'_q.glb','rb').read()).decode()});open(f'{d}/models/{i}.json','w').write(t)
p=d+'/cars.js';s=open(p).read();open(p,'w').write(re.sub(r"(file:'models/%s\.json',size:)[\w.]+"%re.escape(i),lambda m:m[1]+f"{len(t)/1e6:.1f}e6",s));print(i,len(t)/1e6)
