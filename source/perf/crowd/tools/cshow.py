import json,sys
r=json.load(open(sys.argv[1]));print(r['errs'][:3],r['gpu'])
for n,o in r['jobs'].items():
  
  for q,b in o.items():
   if q!='base2':c=b['cnt'];print(f"{n+' '+q:21} gpu {b['gpu']:.2f} wall {b["wall"]:.1f} cpu {b['cpu']:.1f} ",' '.join(f"{k}:{v:.2f}" for k,v in b['by'].items()),'| cpu',' '.join(f'{k}:{v:.1f}' for k,v in b['cp'].items() if v>.1),'|',' '.join(f"{k}:{v[0]}c/{v[1]/1e6:.1f}M" for k,v in c.items() if v[1]>1e5))
