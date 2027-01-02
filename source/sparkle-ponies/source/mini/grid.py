import sys
from PIL import Image
n=int(sys.argv[1]);I=[Image.open(f'/root/w/o{i}.png').convert('RGB') for i in range(n)];w,h=I[0].size
c=[i.crop((w//2-h*5//8,0,w//2+h*5//8,h)) for i in I];a,b=c[0].size;o=Image.new('RGB',(2*a,(n+1)//2*b));[o.paste(x,(k%2*a,k//2*b)) for k,x in enumerate(c)];o.save('/root/w/o.jpg',quality=92)
