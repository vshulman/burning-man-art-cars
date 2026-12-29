from PIL import Image
import os
o='/root/work/out/'
im=Image.new('RGB',(1500,189))
for i in range(5):
  if os.path.exists(o+f'sw{i}.png'): im.paste(Image.open(o+f'sw{i}.png').convert('RGB').resize((300,189)),(i*300,0))
im.save(o+'sw.jpg')
im=Image.new('RGB',(390*4,844))
for i,k in enumerate(['ro_set','ma_night','ro_fire','ma_drive']): im.paste(Image.open(o+k+'.png').convert('RGB'),(i*390,0))
im.save(o+'ph.jpg')
