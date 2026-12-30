# python3 install.py <site folder>  - iPhone Safari: the picture runs behind the clock and the address bar.
# Where that isn't possible (landscape, older iPhones, apps' own browsers, Home Screen) the strips take the colour of the scene.
import sys,re
D=sys.argv[1].rstrip('/')+'/'
def sub(f,L):
    s=open(D+f).read()
    for a,b,n in L:
        assert s.count(a)==n,(f,s.count(a),a[:90]);s=s.replace(a,b)
    open(D+f,'w').write(s)
HEAD='''<script>
// iPhone Safari 26 and later draws the page behind its bars only if the page is taller than the window, is scrolled a little, and nothing is fixed near the edges.
// So the page gets a margin of t above and b below the window, the picture fills it, and everything else stays where it was. ?bars=0 turns it off, ?bars=160 tries it elsewhere
{const X=window.__bars={t:0,b:0},E=document.documentElement,F=new URLSearchParams(location.search).get('bars'),ok=F?+F>0:/iPhone/.test(navigator.userAgent)&&/Version\\/(2[6-9]|[3-9]\\d)/.test(navigator.userAgent)&&!navigator.standalone&&window.top===window;
const back=()=>{if(X.t&&Math.abs(scrollY-X.t)>.5)scrollTo(0,X.t)},fit=()=>{const s=ok&&innerHeight>innerWidth?+F||screen.height-innerHeight:0,on=s>70&&s<330;X.t=on?62:0;X.b=on?s-62:0;E.classList.toggle('under',on);for(const[k,v]of[['--xt',X.t],['--xb',X.b],['--ih',innerHeight]])E.style.setProperty(k,v+'px');back()};
if(ok){history.scrollRestoration='manual';fit();addEventListener('resize',fit);for(const n of['scroll','load','pageshow','DOMContentLoaded'])addEventListener(n,back)}}
</script>
</head>'''
CSS='''.under{height:auto!important;min-height:calc(var(--ih) + var(--xt) + var(--xb))}.under body{position:absolute;left:0;right:0;top:var(--xt);height:var(--ih);overflow:visible}.under :is(#hdr,#c,.ui,.shade,#load,#hear,#dip,#aud,#shn){position:absolute}.under :is(#hdr,#c){top:calc(0px - var(--xt));height:calc(100% + var(--xt) + var(--xb))}.under :is(.shade,#dip,#load){top:calc(0px - var(--xt));bottom:calc(0px - var(--xb))}.under #load{padding-bottom:calc(40px + var(--xb))}
</style>'''
sub('index.html',[('</head>',HEAD,1),('</style>',CSS,1),('.edge{position:fixed;','.edge{position:fixed;z-index:10;',1)])
s=open(D+'app.js').read()
R=[('px:px*innerHeight/R.domElement.height','px:px/dpr',1),
('if(now_.ox||now_.oy)cam.setViewOffset(innerWidth,innerHeight,now_.ox*innerWidth,now_.oy*innerHeight,innerWidth,innerHeight)','if(now_.ox||now_.oy||XB.t)cam.setViewOffset(innerWidth,innerHeight,now_.ox*innerWidth,now_.oy*innerHeight-XB.t,innerWidth,fullH())',1),
('mir.size(innerWidth*q,innerHeight*q)','mir.size(innerWidth*q,fullH()*q)',1),
('if(kd)kd.size(innerWidth*dpr,innerHeight*dpr);const w=innerWidth,h=innerHeight;','if(kd){kd.size(innerWidth*dpr,fullH()*dpr);kd.pxh=innerHeight*dpr}const w=innerWidth,h=innerHeight,H=fullH();',1),
('R.setSize(w,h,false);comp.setPixelRatio(dpr);comp.setSize(w,h)','R.setSize(w,H,false);comp.setPixelRatio(dpr);comp.setSize(w,H)',1),
('fl.pass.setSize(innerWidth*dpr,innerHeight*dpr)','fl.pass.setSize(innerWidth*dpr,fullH()*dpr)',1),
('} x ${Math.round(innerHeight*dpr)}','} x ${Math.round(fullH()*dpr)}',1),
("let edT=0,edC=[];","let edT=0,edC=[],edX;",1),
('R.setRenderTarget(null);const c=[row(','R.setRenderTarget(null);if(edX!=XB.t){edX=XB.t;for(const o of edC)o.e.remove();edC=[]}const c=[row(',1),
("if(o)o.e.remove();document.body.append(e);edC[i]","if(o)o.e.remove();if(!XB.t)document.body.append(e);edC[i]",1),
('window.__app={};const small=','window.__app={};const XB=window.__bars||{t:0,b:0},fullH=()=>innerHeight+XB.t+XB.b;const small=',1)]
sub('app.js',R)
s=open(D+'app.js').read();n=len(re.findall(r'(uSun\.value\.set\([^;]*?)innerWidth/innerHeight\)',s));assert n==1,n
s=re.sub(r'(uSun\.value\.set\([^;]*?)innerWidth/innerHeight\)',r'\1innerWidth/fullH())',s);open(D+'app.js','w').write(s)
