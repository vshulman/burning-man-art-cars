# python3 -I mdiff.py <old manifest json> <new manifest json>: what an upload changes, and the buckets line for send.sh
import json,sys
L=lambda f:(lambda d:d.get('manifest',d))(json.load(open(f)))
a,b=L(sys.argv[1]),L(sys.argv[2]);n=[k for k in b if k not in a];c=[k for k in b if k in a and a[k]!=b[k]]
print(len(a),len(b),'gone',[k for k in a if k not in b],'changed',len(c),[k for k in c if not k.startswith('/c/')],'same pages',[k for k in b if k.startswith('/c/') and k not in c])
for k in n:print(k,b[k])
for k in['/index.html']+[k for k in a if k.startswith('/a/files.')]:print('old',k,a[k])
print('new /index.html',b['/index.html'])
h=sorted(b[k]['hash'][:8] for k in n if not k.startswith('/a/files.'));print('buckets',' | '.join(' '.join(h[i::4]) for i in range(4) if h[i::4]))
