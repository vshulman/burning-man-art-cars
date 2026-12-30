from PIL import Image,ImageDraw,ImageFont
L=[('big0','HYBYCOZO, 2014'),('ba0','Shrumen Lumen, 2016'),('bb4','Trojan Horse, 2011'),('ba2','The Black Rock Lighthouse Service, 2016'),('big1','Pulse & Bloom, 2014'),('bb0','I’m Fine, 2024'),('bb1','Ursa Mater, 2017'),('bb3','Steampunk Tree House, 2007'),('ba3','Rose Wonders, 2025'),('ba4','Looners Camp balloon, 2023'),('bb2','Red hooded figure'),('ba1','Trojan Horse by day')]
S=Image.new('RGB',(2400,2000));d=ImageDraw.Draw(S);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22)
for i,(n,t) in enumerate(L):
    m=Image.open(f'out/{n}.png').convert('RGB').resize((800,500),3);x,y=i%3*800,i//3*500;S.paste(m,(x,y));d.text((x+17,y+465),t,(0,0,0),f);d.text((x+16,y+464),t,(255,255,255),f)
S.save('out/eleven.jpg',quality=90)
