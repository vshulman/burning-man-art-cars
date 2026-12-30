# python3 update.py <site folder> : swaps an Abraxas that is already on the page for the newest one. Safe to run again.
import sys,os,re,shutil
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__)); S=sys.argv[1].rstrip('/')+'/'; rd=lambda f:open(f,encoding='utf8').read()
a,c=rd(S+'app.js'),rd(S+'cars.js'); n=re.search(r"'models/abraxas.json':(\d+)",rd(H+'/install.py'))[1]
a2,k=re.subn(r"('models/abraxas.json':)\d+",r"\g<1>"+n,a); i=c.find(" {id:'abraxas'"); j=c.find("\n {id:",i+5)+1; ids=re.findall(r"\{id:'([\w-]+)'",c); im=Image.open(S+'garage.webp').convert('RGBA')
if k!=1 or i<0 or j<1 or im.size!=(400*len(ids),300): sys.exit('NOTHING WRITTEN: Abraxas is not on this page as expected; use install.py')
g=Image.open(H+'/garage-abraxas.png').convert('RGBA'); im.paste(g,(400*ids.index('abraxas'),0)); im.save(S+'garage.webp',quality=88,method=6)
open(S+'app.js','w',encoding='utf8').write(a2); open(S+'cars.js','w',encoding='utf8').write(c[:i]+rd(H+'/abraxas.entry.txt')+c[j:]); shutil.copytree(H+'/../site',S,dirs_exist_ok=True); print('updated Abraxas,',len(ids),'cars')
