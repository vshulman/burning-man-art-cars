import sys,glob
from PIL import Image
f=sorted(glob.glob(f'/root/w/out/{sys.argv[1]}/*.jpg'));n=int(sys.argv[2]);h=(len(f)+n-1)//n;w0,h0=Image.open(f[0]).size;W=int(sys.argv[3]);H=W*h0//w0
m=Image.new('RGB',(W*n,H*h))
for i,x in enumerate(f):m.paste(Image.open(x).resize((W,H)),(i%n*W,i//n*H))
m.save(f'/root/w/out/{sys.argv[1]}.jpg')
