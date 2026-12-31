# cards.py <folder of 800x600 png> <art-cards folder>: the pictures for the page, 400x300 webp
import sys,glob,os
from PIL import Image
for f in glob.glob(sys.argv[1]+'/*.png'):
    n=os.path.basename(f)[:-4];Image.open(f).convert('RGB').resize((400,300),Image.LANCZOS).save(f'{sys.argv[2]}/{n}.webp',quality=80,method=6)
