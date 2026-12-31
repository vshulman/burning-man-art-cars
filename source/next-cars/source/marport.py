# The portrait in Maria del Camino's hood, drawn by hand: soft shapes for the bands over the brow, eyes, nose, mouth, jaw and side pieces. No photo is read.
# Brighter = bigger holes. Upright, 800 x 600; returned turned to the hood picture's direction (width 768, height 1024), values 0..1
import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import gaussian_filter,zoom
W,H=800,600
def portrait():
    T=np.full((H,W),.04)
    def sh(pts,v,b=5,k=1.,mode=None): # one soft shape: polygon points, tone, blur in pixels, strength
        nonlocal T; m=Image.new('L',(W*2,H*2)); D=ImageDraw.Draw(m)
        if mode=='e': x,y,a,c=pts; D.ellipse([2*(x-a),2*(y-c),2*(x+a),2*(y+c)],fill=255)
        elif mode: D.line([(2*x,2*y) for x,y in pts],fill=255,width=2*mode,joint='curve')
        else: D.polygon([(2*x,2*y) for x,y in pts],fill=255)
        q=gaussian_filter(np.asarray(m.resize((W,H),3),float)/255,b)*k; T=T*(1-q)+v*q
    X=lambda P,s:[(400+s*x,y) for x,y in P]  # shapes given from the middle line, s: side
    E=lambda x,y,a,c,s:(400+s*x,y,a,c)
    for s in(-1,1): # side pieces of the head, stepped
        sh(X([(262,72),(286,86),(290,182),(262,182)],s),.80,4); sh(X([(262,182),(366,172),(344,300),(318,392),(268,398)],s),.74,5); sh(X([(286,362),(370,398),(366,420),(284,418)],s),.86,4)
        sh(X([(318,205),(372,190),(384,560),(230,566),(262,430),(300,400)],s),.33,7,.55)
        sh(X([(366,70),(396,70),(396,180),(362,178)],s),.55,5,.6)
        sh(X([(302,196),(292,392)],s),.52,3,.7,3)
    sh([(140,84),(660,84),(654,340),(628,430),(560,572),(240,572),(172,430),(146,340)],.60,7)   # the face
    for s in(-1,1):
        sh(X([(258,86),(150,86),(176,176),(258,192)],s),.22,16,.95); sh(X([(140,96),(30,92),(34,150),(96,158)],s),.68,9,.9)       # temple, brow
        sh(X([(40,164),(90,150),(160,140),(236,162)],s),.20,6,.9,11); sh(E(134,206,104,34,s),.14,11,.9,'e')                        # lid line and hollow
        sh(X([(62,204),(104,178),(150,172),(196,186),(214,202),(168,220),(110,222)],s),.74,8); sh(E(128,196,26,20,s),.86,8,.6,'e'); sh(E(196,204,34,30,s),.20,12,.75,'e')  # eye, blank as a statue's
        sh(X([(56,206),(104,226),(168,226),(226,204)],s),.16,6,.8,7)
        sh(X([(238,226),(110,250),(76,330),(120,372),(214,350),(250,300)],s),.76,20,.9)                                              # cheek
        sh(X([(262,330),(256,440),(196,560),(120,560),(176,440),(212,370)],s),.24,20,.9); sh(X([(58,352),(110,430),(70,446),(28,440),(26,372)],s),.30,14,.75)
        sh(X([(250,396),(196,392),(140,404),(128,440),(196,452),(238,436)],s),.44,14,.7)
        sh(X([(34,150),(40,210),(48,280),(66,346)],s),.17,7,.9,13)                                                                     # side of the nose
        sh(X([(34,474),(98,480),(150,470),(130,506),(70,512)],s),.18,12,.8)
    sh([(376,80),(424,80),(428,210),(446,300),(462,340),(446,356),(354,356),(338,340),(354,300),(372,210)],.92,5)                     # nose
    sh([(400,96),(400,330)],.99,5,.7,10); sh([(352,356),(372,364),(400,360),(428,364),(448,356)],.10,5,.95,11)
    sh([(382,374),(418,374),(416,436),(384,436)],.80,6,.9)                                                                            # groove over the lip
    sh([(300,446),(350,438),(384,434),(400,440),(416,434),(450,438),(500,446),(440,460),(360,460)],.70,5,.9)
    sh([(288,458),(340,456),(400,466),(460,456),(512,458)],.05,4,1,11); sh([(340,474),(400,480),(460,474),(440,494),(400,500),(360,494)],.84,6)
    sh([(322,520),(400,512),(478,520),(500,566),(300,566)],.86,11,.85); sh([(352,512),(448,512)],.30,6,.6,7)
    for i,(y,h) in enumerate(((12,20),(48,16))): # the two bands of the headpiece, broken by gaps
        for x in range(150,640,54): sh([(x+i*20,y),(x+34+i*20,y),(x+34+i*20,y+h),(x+i*20,y+h)],.40,5,.8)
    sh([(368,0),(432,0),(432,80),(368,80)],.06,5,.9)
    for y in(0,592): sh([(0,y-2),(W,y-2),(W,y+10),(0,y+10)],.04,3)
    g=np.random.default_rng(5); n=gaussian_filter(g.standard_normal((H,W)),22); m=gaussian_filter(g.standard_normal((H,W)),7); T=gaussian_filter(T,4)*(1+.16*n/n.std()+.10*m/m.std()) # worn and uneven, like the metal
    T=np.minimum(T,.80+(T-.80)*.12); return np.clip(zoom(np.rot90(T,-1),(1024/W,768/H),order=1),0,1)
if __name__=='__main__':
    A=np.array(Image.open('tex/marface_c.png')); T=portrait(); FY=np.abs((np.arange(1024)+.5)/1024*2-1); T=np.where(FY[:,None]>.93,.12,T); T=gaussian_filter(T,2)
    A[...,3]=((.1+.9*T)*255).astype('uint8'); Image.fromarray(A,'RGBA').save('tex/marface_c.png')
