import json,sys
r=json.load(open(sys.argv[1]));print(r['errs'][:2],r['gpu'],r['notes'])
for n,o in r['jobs'].items():
  for q,b in o.items():
    if 'dg' in b: print(f"{n+' '+q:22} graphics {b['bg']:.2f} {b['dg']:+.2f} {100*b['dg']/b['bg']:+.0f}%  [{min(b['G']):+.2f},{max(b['G']):+.2f}] | processor {b['bc']:.1f} {b['dc']:+.1f} {100*b['dc']/b['bc']:+.0f}% [{min(b['C']):+.1f},{max(b['C']):+.1f}]")
