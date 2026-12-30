# python3 game2.py <port>  - driveplaya.com on this Mac only, with the picture running behind Safari's bars. Needs game.py beside it.
import sys,re
s=open(__file__.replace('game2','game')).read()
HD=r'''<script>
{const X=window.__bars={t:0,b:0},E=document.documentElement,F=new URLSearchParams(location.search).get('bars'),ok=F?+F>0:/iPhone/.test(navigator.userAgent)&&/Version\/(2[6-9]|[3-9]\d)/.test(navigator.userAgent)&&!navigator.standalone&&window.top===window;
const back=()=>{if(X.t&&Math.abs(scrollY-X.t)>.5)scrollTo(0,X.t)},fit=()=>{const s=ok&&innerHeight>innerWidth?+F||screen.height-innerHeight:0,on=s>70&&s<330;X.t=on?62:0;X.b=on?s-62:0;E.classList.toggle('under',on);for(const[k,v]of[['--xt',X.t],['--xb',X.b],['--ih',innerHeight]])E.style.setProperty(k,v+'px');back()};
if(ok){history.scrollRestoration='manual';fit();addEventListener('resize',fit);for(const n of['scroll','load','pageshow','DOMContentLoaded'])addEventListener(n,back)}}
</script>
</head>'''
ST=r'''.under{height:auto!important;min-height:calc(var(--ih) + var(--xt) + var(--xb))}.under body{position:absolute;left:0;right:0;top:var(--xt);height:var(--ih);overflow:visible}.under :is(#hdr,#c,.ui,.shade,#load,#hear,#dip,#aud,#shn){position:absolute}.under :is(#hdr,#c){top:calc(0px - var(--xt));height:calc(100% + var(--xt) + var(--xb))}.under :is(.shade,#dip,#load){top:calc(0px - var(--xt));bottom:calc(0px - var(--xb))}.under #load{padding-bottom:calc(40px + var(--xb))}
</style>'''
J=[('px:m*innerHeight/pt.domElement.height','px:m/ni'),
('Di.ox||Di.oy?ze.setViewOffset(innerWidth,innerHeight,Di.ox*innerWidth,Di.oy*innerHeight,innerWidth,innerHeight)','Di.ox||Di.oy||XB.t?ze.setViewOffset(innerWidth,innerHeight,Di.ox*innerWidth,Di.oy*innerHeight-XB.t,innerWidth,fullH())'),
('Ua.size(innerWidth*s,innerHeight*s)','Ua.size(innerWidth*s,fullH()*s)'),
('Rt&&Rt.size(innerWidth*ni,innerHeight*ni);','Rt&&(Rt.size(innerWidth*ni,fullH()*ni),Rt.pxh=innerHeight*ni);'),
('pt.setSize(s,e,!1)','pt.setSize(s,fullH(),!1)'),('qs.setSize(s,e)','qs.setSize(s,fullH())'),
('Mn.pass.setSize(innerWidth*ni,innerHeight*ni)','Mn.pass.setSize(innerWidth*ni,fullH()*ni)'),
('innerWidth/innerHeight),s.uSunC','innerWidth/fullH()),s.uSunC'),
('document.body.append(h),pE[c]','XB.t||document.body.append(h),pE[c]')]
def fix(p,b):
    t=b.decode('latin-1')
    if p=='/':t=t.replace('</head>',HD,1).replace('</style>',ST,1).replace('.edge{position:fixed;','.edge{z-index:10;position:fixed;')
    elif re.match(r'/a/app\.\w+\.js$',p):
        for a,c in J:
            assert t.count(a)==1,a
            t=t.replace(a,c)
        t='const XB=window.__bars||{t:0,b:0},fullH=()=>innerHeight+XB.t+XB.b;'+t
    else:return b
    return t.encode('latin-1')
a=s.index("        if p=='/'");z=s.index('        self.send_response(s)')
exec(s[:a]+'        b=fix(p,b)\n'+s[z:])
