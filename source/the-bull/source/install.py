# python3 install.py <site folder> : adds The Bull. Try it on a copy first. Run once.
# Nothing is written unless every line it changes is found exactly once.
import sys,os,re,shutil
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); S=sys.argv[1].rstrip('/')+'/'; F={}; bad=[]
rd=lambda f:F.setdefault(f,open(S+f,encoding='utf8').read())
def R(f,a,b):
    s=rd(f)
    if s.count(a)!=1: bad.append((f,s.count(a),a[:80])); return
    F[f]=s.replace(a,b)
A='app.js'; assert 'bull.js' not in rd(A),'already installed'
R(A,"import {uLC,LUCY_DEFS","import {BUL,BUL_DEFS,BUL_GLOW,BUL_DUST,BUL_EMIT,bulMat} from './bull.js';\nimport {uLC,LUCY_DEFS")
R(A,"Object.assign(EMIT,","Object.assign(EMIT,BUL_EMIT,"); R(A,"Object.assign(GLOW,","Object.assign(GLOW,BUL_GLOW,"); R(A,"...LUCY_DUST,","...LUCY_DUST,...BUL_DUST,")
R(A,"  if(VAL.test(nm))valMat(m);","  if(BUL.test(nm)){bulMat(m,nm);if(m.userData.noCast)o.castShadow=false}\n  if(VAL.test(nm))valMat(m);")
R(A,"${VAL.test(nm)?VAL_DEFS:''}","${VAL.test(nm)?VAL_DEFS:''}\n${BUL.test(nm)?BUL_DEFS:''}")
R(A,"const PACK={","const PACK={'models/the-bull.json':425461,")
R('root.js',"const CELL=[8,6]","const CELL=[8,7]") # 48 ground shadow slots were all taken by car 20
R('load.js',"export const PICS={","export const PICS={'the-bull':['alu_n','alu_c','alu_orm','bulcol_c','bulhide_c','canvas_n','steel_n','steel_c','steel_orm','wood_n','wood_c','paint_n','paint_c','paint_orm'],")
R('music.js',"const SONGS={\n","const SONGS={\n"+open(H+'/song.txt',encoding='utf8').read())
def tab(f,name,add):
    m=re.findall(name+r"=\{",rd(f)); 
    if len(m)!=1: bad.append((f,len(m),name)); return
    F[f]=re.sub(name+r"=\{",lambda k:k.group(0)+add,rd(f))
tab('music.js',r"\bSIZE","stampede:.70,"); tab('music.js',r"\bSUBS","stampede:.45,")
ids=re.findall(r"\{id:'([\w-]+)'",rd('cars.js')); at=len(ids)
im=Image.open(S+'garage.webp').convert('RGBA')
if im.size!=(400*len(ids),300): bad.append(('garage.webp',im.size,'does not match cars.js'))
c=rd('cars.js'); e=[m.start() for m in re.finditer(r"\}\];",c)]; at_=c.find("}];",c.rfind("{id:'"))
if at_<0: bad.append(('cars.js',0,'end of list'))
F['cars.js']=c[:at_]+"},\n"+open(H+'/the-bull.entry.txt',encoding='utf8').read().rstrip().rstrip(',')+c[at_+1:]
if bad: print('NOTHING WRITTEN. Could not place:'); [print(' ',*b) for b in bad]; sys.exit(1)
for f,s in F.items(): open(S+f,'w',encoding='utf8').write(s)
o=Image.new('RGBA',(im.width+400,300)); o.paste(im.crop((0,0,at*400,300)),(0,0)); o.paste(Image.open(H+'/garage-the-bull.png').convert('RGBA'),(at*400,0)); o.paste(im.crop((at*400,0,im.width,300)),(at*400+400,0)); o.save(S+'garage.webp',quality=88,method=6)
shutil.copytree(H+'/../site',S,dirs_exist_ok=True); ids.insert(at,'the-bull'); print('installed,',len(ids),'cars:',*ids)
