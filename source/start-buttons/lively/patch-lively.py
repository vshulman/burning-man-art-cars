"""python3 patch-lively.py <site>: Art tour, Garage and Find art with stronger paint, crisper letters and the light of their bulbs. Exchanges signs.js and adds one rule to index.html. After start-buttons/install; works with and without patch-no-flash.py. Writes nothing if signs.js is not the version it knows."""
import sys,os,shutil,hashlib
S=sys.argv[1].rstrip('/')+'/';H=os.path.dirname(os.path.abspath(__file__))+'/'
h=open(S+'index.html').read()
if 'behind the words only' in h:sys.exit('already installed')
if hashlib.md5(open(S+'signs.js','rb').read()).hexdigest()!='a37032cf7107e9519570f07dbd062b40':sys.exit('signs.js has changed, nothing written')
i=h.rfind('</style>')
if i<0:sys.exit('no style, nothing written')
R="""/* the darkening sits behind the words only, not over the hanging signs */
@media(min-width:821px) and (min-height:561px) and (min-aspect-ratio:21/20){body.signs:not(.lineup):not(.driving) .shade{background:radial-gradient(ellipse 470px 138px at calc(50% + var(--sh,0px)) calc(100% - 266px),#140b0780 25%,#140b0700),linear-gradient(180deg,#140b0799,#140b0700 28%)}}
@media(max-aspect-ratio:21/20){body.signs:not(.lineup):not(.driving) .shade{background:linear-gradient(0deg,#140b0700 calc(var(--sb,0px) + 196px),#140b0774 calc(var(--sb,0px) + 250px),#140b0700 calc(var(--sb,0px) + 470px)),linear-gradient(180deg,#140b0799,#140b0700 28%)}}
@media(min-aspect-ratio:21/20) and (max-width:820px),(min-aspect-ratio:21/20) and (max-height:560px){body.signs:not(.lineup):not(.driving) .shade{background:radial-gradient(ellipse 260px 80px at 50% calc(100% - 105px),#140b0774 20%,#140b0700),linear-gradient(180deg,#140b0799,#140b0700 28%)}}
"""
open(S+'index.html','w').write(h[:i]+R+h[i:]);shutil.copyfile(H+'signs.js',S+'signs.js');print('installed')
