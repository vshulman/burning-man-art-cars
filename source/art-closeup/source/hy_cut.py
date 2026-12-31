# the same plates for the versions seen from further away, packed like before (tex2.py): art_cut.webp
import re,sys,math,numpy as np
from math import pi
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter as gf
from polys import SH,R9
from hy_pat import mask,pol
K=2048;F={}
for n in('hex','sq','tri','pent'):
    i=mask(n,K)[0];m=Image.new('L',(K,K),0);N=dict(hex=6,sq=4,tri=3,pent=5)[n];ImageDraw.Draw(m).polygon([((x+1)*K/2,(1-y)*K/2) for x,y in pol(N,1)],fill=255);b=Image.new('L',(K,K),255);b.paste(i,(0,0),m);F[n]=b
src=open('tex2.py').read();a=src.index('sm=lambda i');z=src.index('# ---- signs');exec(src[a:z].replace("'out/tex/art_cut.webp'","sys.argv[1]").replace("CC=np.concatenate([L0,L1,L2])","CC=np.concatenate([L0[::-1],L1[::-1],L2])"))  # upside down: the page reads them from the bottom. Before, pentagons and triangles stood on their heads
