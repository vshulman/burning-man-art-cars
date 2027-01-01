#!/usr/bin/env python3
"""python3 update.py <site folder>: brings a site that already has an earlier version of the quality switch to this one, also when its styles got lost. Same result as a fresh install.py."""
import sys,os,re,shutil
S=sys.argv[1].rstrip('/')+'/';H=os.path.dirname(os.path.abspath(__file__))+'/'
R=lambda f:open(f,encoding='utf8').read()
h=R(S+'index.html');p=R(S+'phone.js');J=R(S+'app.js');c=R(H+'quality.css')
o='aria-label="Camera, music and screen">';k=h.find(o);e=h.find('<button id="view"',k)
new=re.search(r"'aria-label=\"Camera, music and screen\">(<div id=\"qy\">.*?</div>)'\)",R(H+'install.py'))
if k<0 or e<0 or not new or 'id="qb"' not in h[k:e]:sys.exit('not found, nothing written')
h=h[:k+len(o)]+new.group(1)+h[e:]
# other packages (the bronze cog) added their styles at the end of this block: keep whatever follows our own last line
m=re.search(r'<style id="qcss">(.*?)</style>',h,re.S);last='@media(prefers-reduced-motion:reduce){#ql,#ql>i{transition:none}}'
if m and m.group(1).count(last)!=1:sys.exit('own styles: end not found, nothing written')
if m:c=c.rstrip('\n')+'\n'+m.group(1).split(last)[1].lstrip('\n')
h=re.sub(r'<style id="qcss">.*?</style>','',h,flags=re.S)
h=re.sub(r'/\* picture quality: an icon.*?@media\(prefers-reduced-motion:reduce\)\{#ql,#ql>i\{transition:none\}[^\n]*\}\n','',h,flags=re.S)
if '#ql' in h or '#qn' in h:sys.exit('an old style is left over, nothing written')
q=re.search(r'// which level Auto comes closest to.*?\nfunction nearLevel.*?\n',R(H+'install.py'),re.S).group(0);z='const quality=window.__app.quality=makeQuality({pick:setPick,'
J=re.sub(r'// which level Auto comes closest to.*?\nfunction nearLevel.*?\n','',J,flags=re.S).replace(z+'near:nearLevel,',z)
if J.count(z)!=1:sys.exit('app.js: not found, nothing written')
J=J.replace(z,q+z+'near:nearLevel,')
i=h.index('</head>');h=h[:i]+'<style id="qcss">'+c+'</style>'+h[i:]
p=p.replace("['Picture quality',after('#qb'),'#qb',0,0,1],",'').replace("b.dataset.q=q;",'')
open(S+'index.html','w',encoding='utf8').write(h);open(S+'app.js','w',encoding='utf8').write(J);open(S+'phone.js','w',encoding='utf8').write(p);shutil.copyfile(H+'quality.js',S+'quality.js');print('updated')
