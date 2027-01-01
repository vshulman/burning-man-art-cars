import sys
from PIL import Image
I=[Image.open(f'out/{x}.jpg') for x in sys.argv[2:]];w,h=I[0].size;s=Image.new('RGB',(2*w,h*((len(I)+1)//2)));[s.paste(i,(w*(k%2),h*(k//2))) for k,i in enumerate(I)];s.save(f'out/{sys.argv[1]}.jpg',quality=90)
