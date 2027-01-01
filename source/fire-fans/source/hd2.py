import sys,subprocess,re,json
def run(a):
    s=open('/tmp/w/b/hd.py').read().replace("pg.goto(","pg.add_init_script('window.FT=%s');pg.goto("%a) if a else open('/tmp/w/b/hd.py').read()
    return subprocess.Popen([sys.executable,'-c',s],cwd='/tmp/w/b',stdout=subprocess.PIPE,text=True)
A=sys.argv[1:] or [''];P=[run(a) for a in A]
for a,p in zip(A,P):
    for l in p.communicate()[0].splitlines():
        if l[0] not in '62': print(l);continue
        f,j=l.split(' ',1);h=json.loads(j)['head'];m={}
        for k,v in h.items():
            n=k.split('/')[0];m[n]=[min(x,y) for x,y in zip(m.get(n,[9]*3),v)]
        print(a,f,m,[min(v[i] for v in m.values()) for i in range(3)])
