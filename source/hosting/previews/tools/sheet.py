import sys
from PIL import Image,ImageDraw
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);f=sys.argv[4:];h=round(w*.525);im=Image.new('RGB',(cols*w,h*-(-len(f)//cols)))
for i,x in enumerate(f):
    a=Image.open(x).convert('RGB').resize((w,h),Image.LANCZOS);ImageDraw.Draw(a).text((6,4),x.split('/')[-1][:-4],fill='white');im.paste(a,(i%cols*w,i//cols*h))
im.save(out,quality=90)
