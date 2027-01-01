"""python3 patch-tab-cog.py <site> [undo]: the menu's button as a plain white line cog, always whole, on a dark tab at the right edge. No word.
One style block of its own ("mcog") at the end of <head>, index.html only. It lies over the bronze cog's styles, so undo brings the bronze cog back. Goes in after quality-switch. Running it twice is fine."""
import sys,math,re
f=sys.argv[1].rstrip('/')+'/index.html';s=open(f,encoding='utf8').read();u=len(sys.argv)>2
def cog(n=8,ro=10.2,ri=7.5):
    p=[]
    for i in range(n):
        a=2*math.pi*i/n-math.pi/2
        for r,d in((ri,-.27),(ro,-.17),(ro,.17),(ri,.27)): p.append('%.2f %.2f'%(12+r*math.cos(a+d),12+r*math.sin(a+d)))
    return 'M'+'L'.join(p)+'zM12 8.8a3.2 3.2 0 1 1 0 6.4 3.2 3.2 0 0 1 0-6.4z'
I="url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23000' stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='"+cog()+"'/%3E%3C/svg%3E\")"
C='''<style id="mcog">/* the menu's button: a white cog on a dark tab at the right edge, orange while the list is open */
#tools #tm,.tm #tools #tm{--i:ICON;position:absolute;right:0;top:20px;width:calc(54px + var(--sr));height:56px;border-radius:14px 0 0 14px;background:#1a100ba6;color:var(--ink);opacity:1;transition:background .2s}#tools #tm:hover{background:#1a100bd9}.tm #tools #tm{color:#ffb27a}
#tools #tm::before,.tm #tools #tm::before{width:32px;height:32px;left:12px;top:12px;margin:0;background:currentColor;-webkit-mask:var(--i) center/contain no-repeat;mask:var(--i) center/contain no-repeat;filter:none;rotate:0deg;transition:rotate .35s}#tools #tm:hover::before{rotate:22.5deg}.tm #tools #tm::before{rotate:45deg}
#tools #tm::after,.tm #tools #tm::after,#tools #tm:hover::after{content:none}
@media(min-height:561px){#pm{right:calc(66px + var(--sr))}}
/* phones: an art piece's caption steps aside while the list is open */
@media(max-width:820px),(max-height:560px){.tm #art.on{opacity:0}}
/* small phones held sideways: the list's second column was cut off */
@media(max-height:560px) and (max-width:740px){#pm{width:min(390px,calc(100vw - 337px))}}
@media(prefers-reduced-motion:reduce){#tools #tm,#tools #tm::before{transition:none}}
</style>'''.replace('ICON',I)
had=re.search(r'<style id="mcog">.*?</style>',s,re.S)
if had: s=s.replace(had.group(0),'')
elif u: sys.exit('not in, nothing changed')
if not u:
    assert s.count('</head>')==1 and 'id="tm"' in s and 'id="qcss"' in s,'page not as expected, nothing changed'
    s=s.replace('</head>',C+'</head>')
open(f,'w',encoding='utf8').write(s);print('undone' if u else 'done')
