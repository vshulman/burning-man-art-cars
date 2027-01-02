"""python3 install.py <site> [undo]: the tabs at the right edge (friends, settings cog, turntable, camera, stickers) slide out a little under the mouse.
One style block of its own ("tabhover") at the end of <head>, index.html only. Order does not matter, running it twice is fine. See README.md."""
import sys,re
f=sys.argv[1].rstrip('/')+'/index.html';s=open(f,encoding='utf8').read();u=len(sys.argv)>2
T='#tools#tools#tools#tools#tools>:is(#tm,#tgf,#tgd,#pho,#stt)'
P='#tools#tools#tools#tools#tools>'
C='''<style id="tabhover">/* the tabs at the right edge slide out a little under the mouse. Only with a real mouse: on touch screens a tap would leave them out. ::after is the piece behind the screen's edge, it also keeps the mouse on the tab at the very edge */
@media(hover:hover) and (pointer:fine){T{transition:background .2s,translate .2s cubic-bezier(.2,.8,.3,1)}T:is(:hover,:focus-visible){translate:-8px 0}
T::after,T:hover::after{content:'';display:block;position:absolute;left:100%;right:auto;top:0;width:10px;height:100%;margin:0;border:0;border-radius:0;background:inherit;box-shadow:none;filter:none;transform:none;opacity:1;z-index:auto}}
/* low windows: these two stand free beside the others, nothing to show behind them */
@media(hover:hover) and (pointer:fine) and (max-height:560px){P:is(#pho,#stt):is(:hover,:focus-visible){translate:-4px 0}P:is(#pho,#stt)::after{width:5px;background:none}}
@media(hover:hover) and (pointer:fine) and (max-width:820px) and (max-height:640px){P#stt:is(:hover,:focus-visible){translate:-4px 0}P#stt::after{width:5px;background:none}}
@media(prefers-reduced-motion:reduce){T{transition:none}}
</style>'''.replace('T{',T+'{').replace('T:',T+':').replace('P:',P+':').replace('P#',P+'#')
had=re.search(r'<style id="tabhover">.*?</style>',s,re.S)
if had: s=s.replace(had.group(0),'')
elif u: sys.exit('not in, nothing changed')
if not u:
    assert s.count('</head>')==1 and 'id="mcog"' in s,'page not as expected, nothing changed'
    s=s.replace('</head>',C+'</head>')
open(f,'w',encoding='utf8').write(s);print('undone' if u else 'done')
