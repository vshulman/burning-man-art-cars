import sys
from PIL import Image
o='/root/work/out/';n=[o+k+'.png' for k in sys.argv[2:]];im=[Image.open(x).convert('RGB') for x in n];w,h=im[0].size;s=min(1,1000/w)
W,Hh=int(w*s),int(h*s);r=(len(im)+1)//2;S=Image.new('RGB',(W*2,Hh*r))
for i,x in enumerate(im): S.paste(x.resize((W,Hh),1),(i%2*W,i//2*Hh))
S.save(o+sys.argv[1]+'.jpg',quality=90)
