import sys,json,struct
d=open(sys.argv[1],'rb').read(); n=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+n])
for m in j['materials']: print(json.dumps(m)[:300])
