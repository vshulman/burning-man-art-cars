# stone: basalt boulders of the high desert, brown to pink-grey with pale dust in the hollows. Only light and dark plus a hint of hue; each stone has its own colour
import sys;A=sys.argv[1:];exec(open('texnw4.py').read().split("\nif __name__")[0].rsplit('\nfor f in',1)[0])
def stone():
    c,n,r=acg('Rock030');from PIL import Image as I;d=np.asarray(I.open(os.path.expanduser('~/lib/src/Rock030/Rock030_1K-JPG_Displacement.jpg')).convert('L').resize((N_,N_)),float)/255;d=d-nd.gaussian_filter(d,60,mode='wrap')
    g=c.mean(2);hue=c/np.maximum(g,.02)[...,None];hue=hue/hue.reshape(-1,3).mean(0);v=g/g.mean();v=v/(.4+.6*nd.gaussian_filter(v,90,mode='wrap'))
    pit=np.clip((noise(1.5,301)-1.75)*1.3,0,1)*np.clip(.5+.6*noise(40,302),0,1);speck=noise(.8,303)*.05
    v=v**.85*(1-.45*pit)*(1+speck);dust=np.clip(-d*5+.22*noise(30,304)+.10*noise(5,305),0,1)[...,None]
    o=.40*(v[...,None]**.75)*(1+.6*(hue-1));o=o*(1-.55*dust)+np.array([.56,.52,.47])*.55*dust;o=np.clip(o,0,1);nn=n.copy();h=nor(nd.gaussian_filter(-pit*2.0,.6)+noise(2.0,306)*.12,1.0);nn[...,:2]=.5+(n[...,:2]-.5)*.8+(h[...,:2]-.5)
    print('mean',o.reshape(-1,3).mean(0).round(3));save('stone',o,np.clip(nn,0,1),np.clip(.90+(r-r.mean())*.4-.04*pit,.65,1),82)
stone()
