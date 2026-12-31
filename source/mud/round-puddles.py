# python3 fix.py <site folder>: rounds off the after-rain puddles. Two replacements in mud.js, no extra texture reads
import sys,os
p=os.path.join(sys.argv[1],'mud.js');t=open(p).read()
for a,b in [("float basin(vec2 p){return texture2D(uNz,p*.0067+.13).r*.24+texture2D(uNz,vec2(p.x*.8+p.y*.6,p.y*.8-p.x*.6)*.021+.51).r*.42+texture2D(uNz,p*.083+.77).r*.34;}",
"""// each layer is turned its own way and pushed about by the one before, or the noise's square grid shows from the air
float basin(vec2 p){float a=texture2D(uNz,vec2(p.x*.921+p.y*.391,p.y*.921-p.x*.391)*.0067+.13).r,b=texture2D(uNz,vec2(p.x*.8+p.y*.6,p.y*.8-p.x*.6)*.021+.51+a*vec2(1.,-.6)).r;return a*.24+b*.42+texture2D(uNz,vec2(p.x*.292-p.y*.956,p.y*.292+p.x*.956)*.083+.77+b*vec2(1.4,.98)).r*.34;}"""),
("const h=this.tex(x*.0067+.13,z*.0067+.13)*.24+this.tex((x*.8+z*.6)*.021+.51,(z*.8-x*.6)*.021+.51)*.42+this.tex(x*.083+.77,z*.083+.77)*.34;",
"const a=this.tex((x*.921+z*.391)*.0067+.13,(z*.921-x*.391)*.0067+.13),b=this.tex((x*.8+z*.6)*.021+.51+a,(z*.8-x*.6)*.021+.51-a*.6),h=a*.24+b*.42+this.tex((x*.292-z*.956)*.083+.77+b*1.4,(z*.292+x*.956)*.083+.77+b*.98)*.34;")]:
    assert t.count(a)==1,a[:60]; t=t.replace(a,b)
open(p,'w').write(t)
