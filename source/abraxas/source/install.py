# python3 install.py <site folder> : adds Abraxas. Try it on a copy first. Run once.
# Nothing is written unless every line it changes is found exactly once.
import sys,os,re,shutil
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); S=sys.argv[1].rstrip('/')+'/'; F={}; bad=[]
rd=lambda f:F.setdefault(f,open(S+f,encoding='utf8').read())
def R(f,a,b):
    s=rd(f)
    if s.count(a)!=1: bad.append((f,s.count(a),a[:80])); return
    F[f]=s.replace(a,b)
A='app.js'; assert 'abraxas.js' not in rd(A),'already installed'
R(A,"import {uLC,LUCY_DEFS","import {ABX,ABX_GLOW,ABX_DUST,ABX_EMIT,abxMat} from './abraxas.js';\nimport {uLC,LUCY_DEFS")
R(A,"Object.assign(EMIT,","Object.assign(EMIT,ABX_EMIT,"); R(A,"Object.assign(GLOW,","Object.assign(GLOW,ABX_GLOW,"); R(A,"...LUCY_DUST,","...LUCY_DUST,...ABX_DUST,")
R(A,"  if(VAL.test(nm))valMat(m);","  if(ABX.test(nm)){abxMat(m,nm);if(m.userData.noCast)o.castShadow=false}\n  if(VAL.test(nm))valMat(m);")
# jet may now be a number: how far forward a mouth flame leans. jet:1 stays as it was
R(A,"tx=Math.cos(S.h)*.42*(C.jet?1:.9);tz=-Math.sin(S.h)*.42*(C.jet?1:.9)","const q=.42*(C.jet||.9);tx=Math.cos(S.h)*q;tz=-Math.sin(S.h)*q")
R(A,"const PACK={","const PACK={'models/abraxas.json':963866,")
R('load.js',"export const PICS={","export const PICS={'abraxas':['abx_n','alu_n','alu_c','alu_orm','canvas_n','paint_n','paint_c','paint_orm','steel_n','steel_c','steel_orm','wood_n','wood_c'],")
R('music.js',"const SONGS={\n","const SONGS={\n"+open(H+'/song.txt',encoding='utf8').read())
def tab(f,name,add):
    m=re.findall(name+r"=\{",rd(f)); 
    if len(m)!=1: bad.append((f,len(m),name)); return
    F[f]=re.sub(name+r"=\{",lambda k:k.group(0)+add,rd(f))
tab('music.js',r"\bSIZE","dragon:.90,"); tab('music.js',r"\bSUBS","dragon:.55,")
ids=re.findall(r"\{id:'([\w-]+)'",rd('cars.js')); at=ids.index('golden-mean') if 'golden-mean' in ids else 0
im=Image.open(S+'garage.webp').convert('RGBA')
if im.size!=(400*len(ids),300): bad.append(('garage.webp',im.size,'does not match cars.js'))
R('cars.js'," {id:'golden-mean'",open(H+'/abraxas.entry.txt',encoding='utf8').read()+" {id:'golden-mean'")
if bad: print('NOTHING WRITTEN. Could not place:'); [print(' ',*b) for b in bad]; sys.exit(1)
for f,s in F.items(): open(S+f,'w',encoding='utf8').write(s)
o=Image.new('RGBA',(im.width+400,300)); o.paste(im.crop((0,0,at*400,300)),(0,0)); o.paste(Image.open(H+'/garage-abraxas.png').convert('RGBA'),(at*400,0)); o.paste(im.crop((at*400,0,im.width,300)),(at*400+400,0)); o.save(S+'garage.webp',quality=88,method=6)
shutil.copytree(H+'/../site',S,dirs_exist_ok=True); ids.insert(at,'abraxas'); print('installed,',len(ids),'cars:',*ids)
