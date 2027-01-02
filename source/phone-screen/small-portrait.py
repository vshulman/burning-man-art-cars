"""python3 small-portrait.py <site>: an upright iPhone SE (375 x 553 inside Safari) counted as a phone held sideways, because it is under 560 high:
signs and the car's name lay on top of each other and the menu stayed empty. "Low" now also asks for a page wider than high. Computers and all other phones get what they had. LAST step of all, after install.py. Twice is fine."""
import sys,re,pathlib
S=pathlib.Path(sys.argv[1]);n=0
def media(m):
    parts=[]
    for p in m.group(2).split(','):
        if '(max-height:560px)' in p and 'orientation' not in p:p=p.replace('(max-height:560px)','(max-height:560px) and (orientation:landscape)')
        parts.append(p)
        if '(min-height:561px)' in p and p.replace('(min-height:561px)','(orientation:portrait) and (max-height:560px)') not in m.group(2):parts.append(p.replace('(min-height:561px)','(orientation:portrait) and (max-height:560px)'))
    return m.group(1)+','.join(parts)+'{'
J={'app.js':[('innerHeight<560?','innerHeight<560&&innerWidth>innerHeight?'),('innerHeight<561','(innerHeight<561&&innerWidth>innerHeight)')],'signs.js':[('low=S.h<=560,','low=S.h<=560&&S.w>S.h,')],'index.html':[('low=h<=560,','low=h<=560&&w>h,')]}
for f in sorted([*S.glob('*.js'),S/'index.html']):
    t=o=f.read_text(encoding='utf8')
    t=re.sub(r'(@media)([^{}@;]*?(?:max-height:560px|min-height:561px)[^{}@;]*)\{',media,t)
    t=re.sub(r"(matchMedia\(')([^']*max-height:560px[^']*)'",lambda m:m.group(1)+media(re.match(r'()(.*)$',m.group(2)))[:-1]+"'",t)
    for a,b in J.get(f.name,[]):
        if b in t:continue
        if t.count(a)!=1:sys.exit(f.name+' has changed: '+a)
        t=t.replace(a,b)
    if t!=o:f.write_text(t,encoding='utf8');n+=1
print('small upright phones: changed',n,'files')
