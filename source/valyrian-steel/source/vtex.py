# corrugated hose bump: 8 ribs a tile
import numpy as np
from PIL import Image
N=128; u=np.arange(N)/N*8*2*np.pi; nx=-np.cos(u)*.62; n=np.stack([nx,0*nx,np.ones(N)],-1); n/=np.linalg.norm(n,axis=1,keepdims=True)
Image.fromarray(np.repeat(((n*.5+.5)*255).astype('uint8')[None],16,0)).save('tex/hose_n.png')
