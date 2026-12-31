"""python3 patch-cog-tab.py <site>: a brass cog on a small wooden tab opens the menu. Takes out the camera at the right edge (undoes menu-cog/patch-camera-tab.py if it is there), takes the music icon out of the top row on computers (Track is in the menu there now), and dims the car's name on phones while the menu is open. After menu-cog/patch-cog.py. Replaces the earlier cleanup/patch-icons.py: never both. Writes nothing if a spot has changed."""
import sys,os,shutil,subprocess
S=sys.argv[1].rstrip('/')+'/';H=os.path.dirname(os.path.abspath(__file__))+'/'
h=open(S+'index.html').read();p=open(S+'phone.js').read()
if 'cog-plank' in h:sys.exit('already installed')
if 'cmt g' in h:sys.exit('the earlier patch-icons.py is in this site: start from a site without it. Nothing written')
T="['Track',after('#trk'),'#trk',0,0,1]"
if p.count(T)!=1 or h.count('#tools #tm::before{')<1:sys.exit('a spot has changed, nothing written')
if 'id="cmt"' in h:
    subprocess.run([sys.executable,H+'../../menu-cog/patch-camera-tab.py',S,'undo'],check=True);h=open(S+'index.html').read()
k='</style>';i=h.rfind(k)
h=h[:i]+"""/* the menu's tab: a brass cog bolted to a bit of wood that sticks out of the right edge */
#tools #tm::after,.tm #tools #tm::after,#tools #tm:hover::after{top:16px;width:44px;height:64px;border-radius:0;background:url(tex/cog-plank.webp) 0 0/44px 64px no-repeat;opacity:1;filter:drop-shadow(0 2px 5px #0007)}
#tools #tm::before,.tm #tools #tm::before{width:34px;height:34px;margin:0;position:absolute;left:7px;top:31px;opacity:1;background:url(tex/cog.webp) 0 0/34px 34px no-repeat;-webkit-mask:none;mask:none;filter:none;rotate:0deg;transition:rotate .5s cubic-bezier(.3,1.4,.5,1)}
#tools #tm:hover::before{rotate:22deg}.tm #tools #tm::before{rotate:157deg}#tools #tm{opacity:1}
@media(min-height:561px){#pm{right:calc(50px + var(--sr))}}
/* the music icon is gone from the top row, only the name of a new track still shows there */
#sun #ic #trk{width:0;margin:0;visibility:hidden}#trk svg{display:none!important}#ic #trk span{visibility:visible;right:0}
@media(max-width:820px){#info,#pk{transition:opacity .22s}.tm :is(#info,#pk){opacity:.14;pointer-events:none}}
@media(prefers-reduced-motion:reduce){#tools #tm::before{transition:none}}
"""+h[i:]
p=p.replace(T,"['Track',after('#trk'),'#trk',0]")
open(S+'index.html','w').write(h);open(S+'phone.js','w').write(p)
for f in('cog.webp','cog-plank.webp'):shutil.copyfile(H+f,S+'tex/'+f)
print('installed')
