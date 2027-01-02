from PIL import Image
import glob,sys
L=[]
for f in sys.argv[2:]:
    try:
        im=Image.open(f).convert('RGB');im=im.resize((int(im.width*700/im.height),700));L.append(im)
    except Exception as e:print(f,e)
W=Image.new('RGB',(sum(i.width for i in L),700));x=0
for i in L:W.paste(i,(x,0));x+=i.width
W.save(sys.argv[1])
