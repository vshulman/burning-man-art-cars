from v import *
from PIL import Image,ImageDraw
import io
def shot(pg): return Image.open(io.BytesIO(pg.locator('canvas').screenshot())).convert('RGB')
def f(pg,i,bb):
    st=pg.evaluate("i=>CARS.find(c=>c.id==i).seat",i);lo,hi=bb;c=[(a+b)/2 for a,b in zip(lo,hi)];h=max((hi[1]-lo[1])/2,(hi[0]-lo[0])/2/1.45)*1.05
    im=Image.new('RGB',(1500,700))
    pg.evaluate("([s])=>drv(s,750,420)",[st]);im.paste(shot(pg),(0,0))
    pg.evaluate("([c,h,s])=>ort('s',c,h,750,520,s)",[c,h,st]);im.paste(shot(pg).resize((750,520)),(750,0))
    r=pg.evaluate("s=>ray(s,[[0,1,0],[0,-1,0],[1,0,0],[0,0,1],[0,0,-1]])",st)
    d=ImageDraw.Draw(im);d.text((10,440),f"{i}\nseat {st}\nbox {[round(x,1) for x in lo]} {[round(x,1) for x in hi]}\nup/down/fwd/right/left {r}",fill='white',font_size=17);im.save(f'/tmp/w/out/{i}.png');print(i,st,[round(x,1) for x in lo+hi],r)
if __name__=='__main__': os.makedirs('/tmp/w/out',exist_ok=True);go(IDS,f)
