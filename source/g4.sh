~/v/bin/python -c "
from PIL import Image
s=Image.new('RGB',(1800,1120))
for i in range(4): s.paste(Image.open(f'/root/work/out/g{i}.png').convert('RGB'),(i%2*900,i//2*560))
s.save('/root/work/out/q1.jpg',quality=88)"
