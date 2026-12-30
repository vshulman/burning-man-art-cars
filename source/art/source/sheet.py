import sys
from PIL import Image
p,n=sys.argv[1],int(sys.argv[2]);s=Image.new('RGB',(2000,640*((n+1)//2)))
for k in range(n):s.paste(Image.open(f'/root/work/out/{p}{k}.png').convert('RGB'),(k%2*1000,k//2*640))
s.save('/root/work/out/sh.jpg',quality=90)