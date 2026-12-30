import glob,os,json
from PIL import Image,ImageDraw,ImageFont
P='hosting/previews/'
for f in glob.glob('big/*.png'):
    n=os.path.basename(f)[:-4]
    if n!='baaahs': Image.open(f).convert('RGB').resize((1200,630),Image.LANCZOS).save(P+n+'.jpg',quality=90,optimize=True)
json.dump(json.load(open('shots.json')),open(P+'shots.json','w'),indent=1)
o=[s['car'] for s in json.load(open('shots.json'))]
w,h=600,315
def sheet(L,out,c):
    im=Image.new('RGB',(c*w+(c-1)*8,-(-len(L)//c)*(h+8)-8),'#111')
    for i,n in enumerate(L):
        a=Image.open(P+n+'.jpg' if n!='baaahs' else 'hosting/preview.jpg').convert('RGB').resize((w,h),Image.LANCZOS);im.paste(a,(i%c*(w+8),i//c*(h+8)))
    im.save(out,quality=90)
sheet(o,'all.jpg',4)
for k in range(3): sheet(o[k*8:k*8+8],f'f{k}.jpg',2)
