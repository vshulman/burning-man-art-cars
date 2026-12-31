# strip.py <site>: takes every trace of Titanic's End out of nextcars.js, for a page without that car
import sys,re
p=sys.argv[1].rstrip('/')+'/nextcars.js'; s=open(p,encoding='utf8').read()
def cut(a,b):
    global s; assert s.count(a)==1 and s.count(b)>=1,(s.count(a),a[:60],s.count(b),b[:60]); i=s.index(a); j=s.index(b,i); s=s[:i]+s[j:]
def rm(x):
    global s; assert s.count(x)==1,(s.count(x),x[:60]); s=s.replace(x,'')
if 'titFx' not in s: sys.exit('strip: nothing to take out')
cut("// Titanic's End: four fans","export const N2=/^"); cut("// ---------------------------------------------------------------- Titanic's End","export const N2_DEFS"); rm("/^tit/.test(nm)?TIT_DEFS:")
cut("const TL=(k,a='')=>`{${a}float ga","export const N2_EMIT={"); cut("// the row of lamps and projectors seen from the crowd","const TICK={")
i=s.index('"titanics-end"(t,r,me,L){'); j=s.index("'gon-kirin'(t,r,me,L)",i); s=s[:i]+s[j:]
rm("if(/^tit/.test(nm)){if(N2_EMIT[nm])m.emissive.set(1,1,1);if(nm=='titled')m.userData.noCast=true;return}")
s=re.sub(r"\|tit\([a-z|]*\)","",s); s=re.sub(r"\btit[a-z]+:[.\d]+,","",s)
left=re.findall(r".{20}\btit.{20}|.{20}[Tt]itan.{10}|.{20}\bTIT.{10}",s); assert not left,left[:5]
open(p,'w',encoding='utf8').write(s); print('strip: Titanic\'s End is out of nextcars.js')
