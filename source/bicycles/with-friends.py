# python3 with-friends.py <site folder> : run it AFTER multiplayer/next-invite/install.py. Friends on a bike are drawn riding it (not seated in it), and a friend who rides along sits on the rack.
import sys
p=sys.argv[1].rstrip('/')+'/app.js';s=open(p,encoding='utf8').read();bad=0
def r(a,b):
    global s,bad
    if s.count(a)!=1: print('not found once:',s.count(a),a[:80]);bad=1
    else: s=s.replace(a,b)
# a friend's bike that isn't loaded here still needs its real place, or it seems far away and is never fetched
r("else if(!c.bike&&i!=state.sel&&i!=pend)o[i]=gh[i]","else if((!c.bike||tg.away(i))&&i!=state.sel&&i!=pend)o[i]=gh[i]")
r("if(q.me&&state.mode=='drive'&&state.view==3)continue;","if(r.c.bike&&!q.slot||q.me&&state.mode=='drive'&&state.view==3)continue;")
r("if(K[n]&&!(now>K[n].re))return K[n];","if(K[n]&&!(now>K[n].re))return K[n];if(r.c.bike)return K[n]={at:n>1?r.c.ride2:r.c.ride,up:false,fl:null};")
if bad: sys.exit(1)
open(p,'w',encoding='utf8').write(s);print('bikes and friends fit')
