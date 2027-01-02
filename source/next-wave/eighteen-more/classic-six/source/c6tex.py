# draws the new close-up surfaces of the six classics
import sys,os;sys.path.insert(0,'source/art-closeup/source')
import importlib.util
src=open('source/art-closeup/source/texlib.py').read();src=src[:src.index('\ndef acg(')]+src[src.index('\ndef nor('):src.index('\ndef tank(')]
src=src.replace("~/lib/hq/","~/work/hqtex/");exec(src)
def granite():  # one picture is 1.1 m of split grey granite: rock-face relief, salt and pepper grain
    big=noise(46,1)*.55+noise(20,2)*.55+noise(9,3)*.38;rid=-np.abs(noise(16,4))*.5-np.abs(noise(7,5))*.25
    h=big*6+rid*3.5+noise(3.2,6)*1.2+noise(1.3,7)*.45;n=nor(h,.19)
    g1=noise(1.5,8);g2=noise(1.1,9);g3=noise(2.4,10)
    dark=np.clip((g1-1.15)*2.2,0,1);white=np.clip((g2-.9)*1.6,0,1);tan=np.clip((g3-.9)*1.4,0,1)
    v=.50*(1+.055*noise(70,11)+.05*noise(14,12)+.02*big);hi=np.clip(h/h.std()*.06,-.16,.16);v=v*(1+hi)
    c=v[...,None]*np.array([1.,.965,.90]);c=c*(1-.62*dark[...,None]);c=c*(1-.35*white[...,None])+.80*.35*white[...,None]*np.array([1,.99,.96]);c=c*(1-tan[...,None]*.22*(1-np.array([1.05,.85,.62])))
    dust=np.clip(.35-h/h.std()*.35,0,.6)[...,None];c=c*(1-dust*.5)+np.array([.56,.50,.40])*dust*.5
    save('granite',np.clip(c,0,1),n,np.clip(.86+.05*noise(5,13)-.18*white,.5,.98),84)
def stucco():  # one picture is 1.6 m of foam coated with hand-trowelled plaster and painted: tinted by the corners
    b=noise(9,21)*.6+noise(22,22)*.7;tr=noise(5,23,(.5,2.6))*.5+noise(5,24,(2.6,.5))*.5;pit=np.clip(noise(2.2,25)-1.5,0,1);h=b*2.4+tr*1.2+noise(1.6,26)*.35-pit*2.2;n=nor(h,.22)
    v=.80*(1+.035*noise(60,27)+.02*b);st=np.clip(noise(5,28,(6,.5))*.6+noise(40,29)*.7-.9,0,1);scr=np.clip(noise(1.2,30,(.5,9))-2.0,0,1)*np.clip(noise(50,31),0,1)
    low=np.clip(-h/h.std()-.3,0,1.5)*.10;c=np.dstack([v,v,v]);c=c*(1-low[...,None]*np.array([.5,.8,.8]));fade=(.5*st+.6*scr)[...,None];c=c*(1-fade*.5)+np.array([.93,.90,.86])*fade*.5
    c=c*(1-.35*pit[...,None]);save('stucco',np.clip(c,0,1),n,np.clip(.76+.08*noise(12,32)+.10*fade[...,0]+.15*pit,.5,.98),82)
def turf():  # one picture is .8 m of artificial grass, trodden and dusty
    h=np.zeros((N,N),np.float32);r=np.random.default_rng(5);t=np.zeros((N,N),np.float32);im=Image.new('F',(N,N),0);d=ImageDraw.Draw(im);tn=Image.new('F',(N,N),0);e=ImageDraw.Draw(tn)
    for i in range(52000):
        x,y=r.random(2)*N;a=r.normal(1.2,.9);l=r.uniform(9,24);hh=i/52000;k=r.uniform(.55,1.25)
        for ox in(-N,0,N) if x<30 or x>N-30 else(0,):
            for oy in(-N,0,N) if y<30 or y>N-30 else(0,):
                q=[(x+ox,y+oy),(x+ox+l*np.cos(a),y+oy+l*np.sin(a))];d.line(q,fill=float(.3+hh*.7+.2*r.random()),width=2);e.line(q,fill=float(k),width=2)
    h=nd.gaussian_filter(np.asarray(im),.7,mode='wrap');t=nd.gaussian_filter(np.asarray(tn),.5,mode='wrap');n=nor(h,2.2);du=np.clip(.07+.015*noise(70,41)+.05*noise(9,42)+.05*noise(3,43),0,.40)[...,None]
    c=np.array([.030,.165,.060])*(t*(.45+.75*h))[...,None];c=c*(1-du)+np.array([.50,.43,.33])*du*(.5+.5*h)[...,None];save('turf',np.clip(c,0,1),n,np.clip(.72+.1*du[...,0],0,1),80)
def picket():  # one picture is 1.2 m: rough sawn pine with thin white stain, grain along u
    g=noise(2.0,51,(.45,22))*.6+noise(1.1,52,(.5,30))*.5+noise(6,53,(.6,14))*.6;kn=0
    c=.80*(1+.03*g+.03*noise(50,54));wear=np.clip(noise(3,55,(.5,9))*.7+noise(40,56)*.7-.75,0,1);c=np.dstack([c*1.0,c*.965,c*.87]);c=c*(1-.55*wear[...,None])+np.array([.46,.36,.24])*.55*wear[...,None]
    dirt=np.clip(noise(45,57)*.5+noise(8,58)*.25,0,1)[...,None];c=c*(1-.16*dirt*np.array([.8,1,1.3]));n=nor(g*1.1+noise(1,59)*.2,.42);save('picket',np.clip(c,0,1),n,np.clip(.74+.06*g,.4,.95),80)
def leafm():  # one picture is .5 m of hammered sheet metal, silver with a breath of copper
    d=np.zeros((N,N),np.float32)
    r=np.random.default_rng(8);im=np.zeros((N,N),np.float32);p=r.random((900,2))*N;ys,xs=np.mgrid[0:N,0:N]
    from scipy.spatial import cKDTree
    q=np.concatenate([p+[a*N,b*N] for a in(-1,0,1) for b in(-1,0,1)]);dd=cKDTree(q).query(np.stack([ys,xs],-1).reshape(-1,2))[0].reshape(N,N);h=-(np.clip(1-dd/24,0,1)**2)*5;h=nd.gaussian_filter(h,1.6,mode='wrap')
    n=nor(h+noise(1.5,61)*.15,.6);m=np.clip(.35+.3*noise(40,62)+.12*noise(8,63),0,1)[...,None];c=np.array([.62,.60,.56])*(1-m)+np.array([.60,.43,.31])*m;c=c*(1+.05*noise(3,64))[...,None];save('leafm',np.clip(c,0,1),n,np.clip(.27+.07*noise(10,65),.1,.7),80)
HANDS=[(-.50,.300,1.05,.10,0),(-.28,.270,1.12,-.06,1),(-.055,.235,.80,.05,2),(.17,.225,1.0,.12,0),(.40,.195,.78,-.12,3)]
def hand_(x,y,s,rot,kind):  # capsules (ax,ay,bx,by,ra,rb) of one arm that reaches out of the water, metres
    F=[[(-.032,.10,-.058,.165),(-.011,.108,-.018,.185),(.011,.108,.020,.180),(.032,.098,.054,.155),(-.035,.05,-.078,.098)],
       [(-.030,.10,-.040,.150,.006,.168),(-.010,.108,-.006,.168,.034,.186),(.011,.106,.022,.165,.056,.170),(.031,.096,.050,.140,.074,.136),(-.035,.05,-.070,.088,-.066,.118)],
       [(-.030,.095,-.036,.128,-.018,.118),(-.010,.10,-.010,.138,.010,.126),(.011,.10,.014,.136,.030,.120),(.031,.092,.038,.120,.046,.104),(-.034,.05,-.060,.080,-.040,.098)],
       [(-.028,.09,-.030,.118,-.014,.110),(-.009,.096,-.008,.128,.008,.116),(.011,.096,.014,.125,.026,.110),(.029,.088,.034,.110,.038,.096),(-.030,.05,-.048,.078,-.030,.090)]][kind]
    C=[(.0,-.06,.0,.0,.026,.022),(0,.0,0,.03,.022,.034),(-.014,.05,-.018,.088,.030,.020),(.014,.05,.018,.086,.030,.020)]
    for q in F:
        p=[(q[i],q[i+1]) for i in range(0,len(q),2)];r=[.0125,.0112,.0085]
        for i,(a,b) in enumerate(zip(p,p[1:])):C.append((*a,*b,r[i],r[i+1]))
    c,d=np.cos(rot),np.sin(rot);R=lambda u,v:(x+s*(u*c-v*d),y+s*(u*d+v*c));return [(*R(a,b),*R(e,f),g*s,h*s) for a,b,e,f,g,h in C]
def styx():  # upper half: a ship's-plank panel with the painted hands, lower half: one with the white dove. 1.4 x .68 m each
    H=N//2;X,Y=np.meshgrid((np.arange(N)+.5)/N*1.4-.7,(1-(np.arange(H)+.5)/H)*.68-.03);outC=[];outH=[];outR=[]
    for row in(0,1):
        gr=noise(1.3,71+row,(.55,26))[:H]*.5+noise(3.2,73+row,(.5,40))[:H]*.55+noise(12,75+row,(.6,8))[:H]*.5;bd=np.floor((Y+.02)/.16);f=np.abs((Y+.02)/.16-np.round((Y+.02)/.16))*.16
        tone=np.array([1.,.90,1.06,.95,1.02,.9])[np.clip(bd.astype(int),0,5)];c=np.array([.365,.160,.068])*(tone*(1+.13*gr))[...,None];k=np.clip(noise(1.,77+row,(.5,18))[:H]-1.5,0,1);c=c*(1-.4*k[...,None])
        seam=np.clip(1-f/.0032,0,1);h=gr*.35-seam*7;c=c*(1-.82*seam[...,None]);c*=(1+.10*noise(90,79+row)[:H])[...,None];r=.50+.06*gr+.3*seam
        if row==0:
            z=np.zeros((H,N),np.float32);wat=np.zeros((H,N),np.float32);rg=np.random.default_rng(4)
            for (x,y,s,ro,kd) in HANDS:
                for a,b,e,g,ra,rb in hand_(x,y,s,ro,kd):
                    dx,dy=e-a,g-b;t=np.clip(((X-a)*dx+(Y-b)*dy)/(dx*dx+dy*dy),0,1);q=(ra+(rb-ra)*t)**2-(X-a-dx*t)**2-(Y-b-dy*t)**2;zz=np.sqrt(np.clip(q,0,None));z=np.maximum(z,np.where(Y>y-.045*s,zz,0))
                for i in range(7):
                    ex=x+rg.normal(0,.055)*s;ey=y-.05*s+rg.normal(-.005,.016)*s;L=rg.uniform(.03,.075)*s;q=1-((X-ex)/L)**2-((Y-ey-.006*np.sin((X-ex)*55+i))/(.0075*s))**2;wat=np.maximum(wat,np.clip(q*3,0,1))
            m=np.clip(z/.0035,0,1);gy,gx=np.gradient(nd.gaussian_filter(z,1.1)*N/1.4);sh=np.clip(.80+.33*(gx*.5+(-gy)*-.75),.42,1.08);ed=np.clip(1-z/.0075,0,1)*m;wh=np.array([.70,.72,.70])*(sh*(1-.28*ed))[...,None];worn=1-.35*np.clip(noise(2.5,81)[:H]-.6,0,1)
            c=c*(1-(m*worn)[...,None])+wh*(m*worn)[...,None];w=wat*(1-m)*.9;c=c*(1-w[...,None])+np.array([.56,.60,.60])*w[...,None];h=h*(1-.5*m)+nd.gaussian_filter(z,1)*500*.5;r=r*(1-m)+.55*m
        else:
            S=4;im=Image.new('L',(N*S//2,H*S//2),0);d=ImageDraw.Draw(im);q=lambda u,v:((u+.7)/1.4*N*S/2,(1-(v+.03)/.68)*H*S/2)
            P=[(-.155,.335),(-.118,.352),(-.088,.345),(-.05,.365),(-.03,.42),(-.005,.50),(.045,.545),(.10,.56),(.115,.535),(.10,.50),(.108,.47),(.085,.445),(.085,.41),(.06,.375),(.10,.345),(.16,.325),(.20,.305),(.185,.285),(.20,.26),(.155,.262),(.10,.275),(.05,.27),(.0,.235),(-.03,.17),(-.07,.125),(-.10,.11),(-.085,.17),(-.10,.19),(-.075,.225),(-.085,.25),(-.055,.275),(-.085,.30),(-.12,.318)]
            d.polygon([q(u*.95,v) for u,v in P],fill=255);m=np.asarray(im.resize((N,H),3),np.float32)/255;m=np.clip(nd.gaussian_filter(m,1.2)*2-.5,0,1);c=c*(1-m[...,None]*.95)+np.array([.74,.74,.70])*m[...,None]*.95;h=h*(1-.5*m)+m*1.5
        outC.append(c);outH.append(h);outR.append(r)
    c=np.concatenate(outC);n=nor(np.concatenate(outH),.30);save('styx',np.clip(c,0,1),n,np.clip(np.concatenate(outR),.2,.95),88)
def bone():  # one picture is .5 m of old ivory plastic bone: pores, hairlines, grime in the hollows
    b=noise(14,91)*.7+noise(5,92)*.5;p=np.clip(noise(1.6,93)-1.35,0,1);l=np.clip(noise(1.1,94,(7,.5))-1.9,0,1);h=b*1.6-p*3-l*2+noise(1.2,95)*.3;v=.74*(1+.05*noise(50,96)+.035*b);c=v[...,None]*np.array([1.,.935,.79]);g=np.clip(.35-h/h.std()*.3,0,1)[...,None];c=c*(1-g*.22*np.array([.6,.9,1.3]));c=c*(1-(p*.25+l*.35)[...,None]*np.array([.6,.8,1.]))
    save('bone',np.clip(c,0,1),nor(h,.25),np.clip(.60+.06*noise(6,97)+.2*p,.3,.95),82)
def chip():  # one picture is .5 m of white painted steel tube after years outside: runs in the paint, chips down to rust, dust
    o=noise(2.2,111)*.5+noise(7,112)*.6;run=noise(4,113,(6,.5))*.6;ch=np.clip((noise(3.0,114)+.55*noise(28,115)-2.45)*2.2,0,1);sp=np.clip((noise(1.3,116)+.5*noise(40,117)-2.8)*3,0,1);hit=np.clip(ch+sp,0,1);halo=np.clip(nd.gaussian_filter(hit,7,mode='wrap')*2.6,0,1)*(1-hit);scr=np.clip(noise(.9,118,(9,.4))-2.1,0,1)*np.clip(noise(40,119),0,1)
    v=.80*(1+.022*noise(60,120)+.018*o);c=v[...,None]*np.array([1.,.975,.935]);du=np.clip(.10+.16*noise(50,121)+.10*noise(8,122),0,.5)[...,None];c=c*(1-du*.55)+np.array([.60,.52,.41])*du*.55
    st=np.clip(nd.gaussian_filter1d(halo,16,axis=0,mode='wrap')*.9,0,.5)[...,None];c=c*(1-st*.55)+np.array([.52,.30,.15])*st*.55;c=c*(1-halo[...,None]*.5)+np.array([.50,.26,.11])*halo[...,None]*.5;c=c*(1-hit[...,None])+(np.array([.19,.085,.042])*(1+.25*noise(2,123))[...,None])*hit[...,None];c=c*(1-.5*scr[...,None])
    save('chip',np.clip(c,0,1),nor(o*.8+run*.9-hit*3.2,.30),np.clip(.46+.06*noise(9,124)+.40*hit+.25*du[...,0],.3,.97),84)
if __name__=='__main__':
    for f in sys.argv[1:]:globals()[f]()
