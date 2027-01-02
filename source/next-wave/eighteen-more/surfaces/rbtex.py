exec(open('texnw4.py').read().rsplit('\nfor f in',1)[0].replace('\nbarrel()',''))
def silv():  # silver spray paint on tube and sheet: fine grain, soft clouds, dust that ran down, rub marks
    g=noise(1.1,801);c1=noise(60,802);c2=noise(18,803);run=noise(4,804,(.35,9));d=np.clip(.5*noise(34,805)+.5*run*.8+.15,0,1);sc=np.exp(-(noise(3,806,(.3,11))/.035)**2)*np.clip(noise(40,807)-.4,0,1)
    c=np.array([.60,.61,.625])*(1+.030*g+.05*c1+.03*c2)[...,None];c=c*(1-.34*d)[...,None]+np.array([.50,.445,.375])*(.34*d)[...,None];c=c*(1-.35*sc)[...,None]
    h=g*.35+noise(7,808)*.5-sc;print('silv');save('silv',np.clip(c,0,1),np.clip(nor(h,.13),0,1),np.clip(.40+.30*d+.05*c2+.02*g,.25,.9),88)
silv()
