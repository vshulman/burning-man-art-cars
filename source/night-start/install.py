"""python3 install.py <site> [time]: where and when a visit starts if the address names no scene.
Beside Pulse & Bloom, facing the Man, at late dusk (20.62 = 8:37 PM). [time]: another hour, e.g. 20.1 or 22.
Before or after playa-size/patch-size.py. Writes nothing unless every spot is found exactly once. Running it again only changes the time."""
import sys,os,re,shutil
S=sys.argv[1].rstrip('/')+'/';H=os.path.dirname(os.path.abspath(__file__))+'/';T=float(sys.argv[2]) if len(sys.argv)>2 else 20.62
if not 5.6<=T<=22:sys.exit('time must be 5.6 to 22')
rd=lambda f:open(S+f,encoding='utf8').read()
l,a,h=rd('link.js'),rd('app.js'),rd('index.html')
if 'link.home' in l:
    l,n=re.subn(r'link\.time=[\d.]+;',f'link.time={T:g};',l);assert n==1
    h,n=re.subn(r'(<input id="time"[^>]*? value=")[\d.]+',rf'\g<1>{T:g}',h);assert n==1
else:
    def sub(s,o,n,w):
        if s.count(o)!=1:sys.exit(f'{w}: spot not found once ({s.count(o)}), nothing written: {o[:60]}')
        return s.replace(o,n)
    m=re.findall(r'^export const link=\{.*\};$',l,re.M)
    if len(m)!=1:sys.exit('link.js: link not found, nothing written')
    # spots are written for the first size of the playa; where() moves them along with the art
    l=sub(l,m[0],m[0]+f"""
// the start when the address names no scene: beside Pulse & Bloom, the Man behind it, at late dusk. A phone looks straight ahead, a computer from the side, so they stand turned differently
if(!location.hash&&!['car','place','location','at','time','weather','air'].some(k=>Q.has(k))){{link.time={T:g};link.place=link.home=where(touch?'80,-62,217':'80,-62,239')}}""",'link.js')
    a=sub(a,"const showView=()=>new V3(...C.view).multiplyScalar(","// at the default start the snail is seen from its other side: that way BELIEVE stands behind it, and the flowers and the Man ahead\nconst showView=()=>new V3(...C.view).multiply(new V3(1,1,link.home&&C.id=='golden-mean'&&Math.hypot(S.pos.x-link.home.x,S.pos.z-link.home.z)<3?-1:1)).multiplyScalar(",'app.js')
    h,n=re.subn(r'(<input id="time"[^>]*? value=")19\.84"',rf'\g<1>{T:g}"',h)
    if n!=1:sys.exit('index.html: slider not found, nothing written')
for f,s in(('link.js',l),('app.js',a),('index.html',h)):open(S+f,'w',encoding='utf8').write(s)
if os.path.exists(H+'poster.webp'):shutil.copyfile(H+'poster.webp',S+'poster.webp')
print('installed, start at',T)
