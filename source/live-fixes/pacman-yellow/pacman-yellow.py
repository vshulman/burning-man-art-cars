"""pacman-yellow.py <site>: RetroMan, the Pac-Man car, is always yellow when nobody drives it (by itself, in the line-up, in the art tour). A visitor at the wheel, a friend who drives it, and the close look keep the changing colours. Changes one place in app.js. Before or after the other packages."""
import sys
p=sys.argv[1].rstrip('/')+'/app.js';s=open(p,encoding='utf8').read()
a="const k=Math.floor(t/9)%8,a=.5+.5*Math.sin(t*(me=='pac'"
assert s.count(a)==1
s=s.replace(a,"const k=me=='pac'&&!tour.on||window.__tg?.away?.(ip)?Math.floor(t/9)%8:0,a=.5+.5*Math.sin(t*(me=='pac'")
open(p,'w',encoding='utf8').write(s);print('yellow when nobody drives')
