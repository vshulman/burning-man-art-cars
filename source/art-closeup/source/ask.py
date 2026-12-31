import sys,json,urllib.request,time
# ask.py '{"fresh":"big-rig","views":["a=big-rig:12:-15:7"]}' [port]
t=time.time();o=urllib.request.build_opener(urllib.request.ProxyHandler({}));print(o.open(f'http://127.0.0.1:{sys.argv[2] if len(sys.argv)>2 else 7001}',sys.argv[1].encode(),timeout=170).read().decode()[:4000],'%.0fs'%(time.time()-t))
