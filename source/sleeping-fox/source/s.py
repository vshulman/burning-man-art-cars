import sys
from PIL import Image
I=[Image.open(f'out/{x}.png').convert('RGB') for x in sys.argv[1:]];w,h=I[0].size;s=Image.new('RGB',(w*2,h*((len(I)+1)//2)))
for k,i in enumerate(I):s.paste(i,(w*(k%2),h*(k//2)))
s.save('out/s.jpg',quality=90)
