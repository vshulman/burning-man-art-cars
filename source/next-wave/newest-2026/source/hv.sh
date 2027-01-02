cd /home/user/w/b; n=$1; l=$2; shift 2; rm -f o/h[0-9]*.png; i=0; ../v/bin/python hview.py $n $l h "$@" 2>&1 | grep -E "Error|line"; ../v/bin/python - <<'P'
import glob
from PIL import Image
F=sorted(glob.glob('o/h*.png'));k=min(3,len(F));S=Image.new('RGB',(k*660,((len(F)+k-1)//k)*580))
for i,f in enumerate(F):S.paste(Image.open(f).convert('RGB').resize((656,574)),(i%k*660,i//k*580))
S.save('o/h.jpg',quality=88)
P
