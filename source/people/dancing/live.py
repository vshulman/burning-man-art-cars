# keeps one game page open: python3 live.py <site> <tag> <hash>; then ask.py <tag> "<js>" [png]
import sys,os,time,json
import shot
site,tag,hs=sys.argv[1:4];D='/tmp/lv_'+tag;os.makedirs(D,exist_ok=True)
for f in os.listdir(D):os.remove(D+'/'+f)
class Steps:
    def __iter__(s):
        yield('_h',open('h.js').read()+";0");open(D+'/ready','w').write('1');t=time.time()
        while time.time()-t<5400 and not os.path.exists(D+'/quit'):
            fs=sorted(f for f in os.listdir(D) if f.endswith('.js'))
            if not fs:time.sleep(.2);continue
            f=D+'/'+fs[0];js=open(f).read();os.rename(f,f[:-3]+'.run');t=time.time();yield(js.split('\n',1)[0],"(async()=>{try{return await (0,eval)(%s)}catch(e){return 'ERR '+e.stack}})()"%json.dumps(js.split('\n',1)[1]));open(f[:-3]+'.done','w').write('1')
shot.run(Steps(),960,540,'?still#'+hs,site=site)
