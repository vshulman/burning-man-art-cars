import json,sys
for f in sys.argv[1:]:
  t=open(f).read()
  try:r=json.loads(t)
  except: print(f,t[:500]);continue
  print('==',f,r['ver'],r['errs'][:3])
  for n,j in r['jobs'].items():
    for k,x in j.items(): print(f"{n:13}{k:16} gpu {x['gpu']:.2f} p95 {x['p95']:.1f} cpu {x['cpu']:.1f} wall {x['wall']:.1f} w95 {x['w95']:.1f} | "+' '.join(f"{a}:{b:.2f}" for a,b in x['by'].items() if b>.03),x['cnt'] if k=='base' else '')
