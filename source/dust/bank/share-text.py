# python3 share-text.py <site>/share.js: sharing during Rolling dust said "undefined" after the time. Run once. Not needed after combine.py, harmless with it.
import sys
p=sys.argv[1];s=open(p).read();a="', dust storm',', after rain']";assert s.count(a)==1;open(p,'w').write(s.replace(a,"', dust storm',', after rain',', rolling dust']"))
