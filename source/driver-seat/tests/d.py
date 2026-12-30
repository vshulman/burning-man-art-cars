from a import *
S={'la-contessa':[-4.75,5.55,0],'abraxas':[2.85,2.12,-.55],'robot-heart':[3.2,2.15,.62],'mayan-warrior':[5.0,2.75,-.55],'baaahs':[2.5,2.05,-.62],'axolotl':[3.95,2.28,-.6],'mayan-warrior-galaxyer':[6.65,5.75,.7],'dont-panic':[.85,1.72,-.45],'el-pulpo-mecanico':[.5,1.84,-.38],'walking-pod':[.5,2.4,0],'neverwas-haul':[1.65,3.35,0],'burnstream-lighthouse':[1.4,2.55,.62]}
def f(pg,i,bb):
    S[i]=pg.evaluate('i=>CARS.find(c=>c.id==i).seat',i)
    im=Image.new('RGB',(1500,840))
    for n,(w,h,yaw) in enumerate([(750,420,0),(750,420,-.9),(750,420,.9)]):
        pg.evaluate("([s,y])=>drv(s,750,420,y)",[S[i],yaw]);im.paste(shot(pg),(n%2*750,n//2*420))
    pg.evaluate("([s,c])=>ort('s',c,1.6,750,420,s,s[2]+.02)",[S[i],[S[i][0]+.8,S[i][1],0]]);im.paste(shot(pg),(750,420))
    ImageDraw.Draw(im).text((8,5),i+str(S[i]),fill='red',font_size=22)
    im.save(f'/tmp/w/out/d_{i}.png')
if __name__=='__main__':
    ids=sys.argv[1].split(',') if len(sys.argv)>1 else list(S)+['sepia-lux']; go(ids,f)
    for n in range(0,len(ids),4):
        s=Image.new('RGB',(1500,3360))
        for j,i in enumerate(ids[n:n+4]): s.paste(Image.open(f'/tmp/w/out/d_{i}.png'),(0,j*840))
        s.save(f'/tmp/w/d{n//4}.jpg')
