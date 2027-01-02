import sys,os,shutil
S=sys.argv[1];H=os.path.dirname(os.path.abspath(sys.argv[0]))+'/files/'
def ed(f,P):
    p=S+'/'+f;s=open(p,encoding='utf8').read()
    for a,b in P:
        assert s.count(a)==1,(f,s.count(a),a[:70]);s=s.replace(a,b)
    open(p,'w',encoding='utf8').write(s)
def put(*F):
    for f in F:shutil.copy(H+f,S+'/'+f)
