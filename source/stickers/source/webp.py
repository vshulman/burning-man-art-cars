from PIL import Image;import glob
from concurrent.futures import ThreadPoolExecutor as P
def f(p):
    i=Image.open(p)
    if p.endswith('_c.png'): i.save(p[:-3]+'webp',quality=90,method=4)
    else:
        b=Image.new('RGB',i.size,(0,90,0));b.paste(i,mask=i.split()[3]);b.save(p[:-3]+'webp',quality=93,method=4)
list(P(4).map(f,glob.glob('*.png')))
