"""fix.py <site>: the game froze at the Man's burn. A rider who got off to dance keeps a.cw (the crowd's note about them) with no parking spot; put back on the bike by grab(), attend() took them for an arriving rider and read a spot that isn't there."""
import sys
f=sys.argv[1].rstrip('/')+'/night.js';t=open(f,encoding='utf8').read();a="if(!a.fx||a.k!='dance')return;";assert t.count(a)==1,t.count(a)
if a+'if(a.cw)this.tidy(a);' not in t:open(f,'w',encoding='utf8').write(t.replace(a,a+'if(a.cw)this.tidy(a);'))
print('burn freeze')
