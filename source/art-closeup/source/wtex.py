from PIL import Image
r,g,b=Image.open('wh/sdf.png').split();D='/root/site/tex/hq/'
r.save(D+'whale_d.webp',quality=90,method=6);Image.merge('RGB',(g,b,b)).resize((1024,1024),Image.BOX).save(D+'whale_s.webp',quality=82,method=6);Image.open('wh/col.png').save(D+'whale_c.webp',quality=86,method=6)
