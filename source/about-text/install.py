"""install.py <site>: the page owner's own words at the top of the Credits page, the credits stay below. Changes app.js and index.html, writes nothing if a line isn't found. Works before or after the size patch."""
import sys
S=sys.argv[1].rstrip('/')+'/';rd=lambda f:open(S+f,encoding='utf8').read()
a=rd('app.js');i=rd('index.html')
k="const cf=el('div');cf.id='crf';";c='#cred::backdrop{'
assert a.count(k)==1 and i.count(c)==1 and 'abt' not in a
N="""{const o=el('div'),p2=el('p','','The works belong to the people who made them. If one of them is yours and you’d like anything changed, credited differently or taken down, please write to me at '),e=el('a','','vlad@vlad.cc'),g=el('a','','GitHub');o.id='abt';o.tabIndex=-1;o.autofocus=true;e.href='mailto:vlad@vlad.cc';g.href='https://github.com/vshulman/burning-man-art-cars/issues/new';g.target='_blank';g.rel='noopener';p2.append(e,' or open an issue on ',g,'.');o.append(el('p','','I made this as a tribute to the artists, builders and crews whose cars and art make Burning Man what it is, and to share some of that wonder with people who haven’t been.'),p2,el('p','','Thank you for building them.'));w.prepend(o)}"""
T='#cred #abt{padding:10px 0 30px;margin:0 0 30px;border-bottom:1px solid #fbf1e226;outline:0}#cred #abt p{font-size:18px;line-height:1.6;color:var(--ink);max-width:56ch;margin:0 0 18px}#cred #abt p:last-child{margin:0}'
open(S+'app.js','w',encoding='utf8').write(a.replace(k,N+k));open(S+'index.html','w',encoding='utf8').write(i.replace(c,T+c));print('about text in')
