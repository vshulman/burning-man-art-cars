"""low-window-cog.py <site>, after burn-switch.py: on the start screen of a computer with a low window (under about 680 points) the cog and the riding button lay over the "After rain" icon, which then couldn't be clicked. They now never go higher than just below the weather icons. One line in index.html."""
import sys
p=sys.argv[1].rstrip('/')+'/index.html';s=open(p,encoding='utf8').read()
a='#tools{top:min(50%,100% - 486px)}';assert s.count(a)==1
open(p,'w',encoding='utf8').write(s.replace(a,'#tools{top:max(246px,min(50%,100% - 486px))}'));print('cog below the weather icons')
