"""python3 patch-bronze.py <site>: the menu's cog becomes a worn bronze gear half behind the right edge, no wooden tab. After cog/patch-cog-tab.py. Only adds style rules to index.html and tex/bronze.webp; writes nothing if a spot is missing. tex/cog.webp and tex/cog-plank.webp are no longer loaded and may be deleted."""
import sys,os,shutil
S=sys.argv[1].rstrip('/')+'/';H=os.path.dirname(os.path.abspath(__file__))+'/'
h=open(S+'index.html').read()
if 'bronze.webp' in h:sys.exit('already installed')
a='url(tex/cog-plank.webp) 0 0/44px 64px no-repeat';b='url(tex/cog.webp) 0 0/34px 34px no-repeat'
if h.count(a)!=1 or h.count(b)!=1:sys.exit('a spot has changed, nothing written')
h=h.replace(a,'none').replace(b,'none');i=h.rfind('</style>')
if i<0:sys.exit('no style, nothing written')
h=h[:i]+"""/* the menu's cog: a worn bronze gear half behind the right edge */
#tools #tm::after,.tm #tools #tm::after,#tools #tm:hover::after{filter:none}
#tools #tm::before,.tm #tools #tm::before{width:54px;height:54px;left:12px;top:21px;background:url(tex/bronze.webp) 0 0/54px 54px no-repeat;filter:drop-shadow(0 2px 4px #0009)}
"""+h[i:]
shutil.copyfile(H+'tex/bronze.webp',S+'tex/bronze.webp');open(S+'index.html','w').write(h);print('installed')
