from PIL import Image,ImageDraw
import math
S=1024
def new():
    im=Image.new('L',(S,S));return im,ImageDraw.Draw(im)
sv=lambda im,n:im.resize((512,512),Image.LANCZOS).save(f'icons/c_{n}.png')
Image.open('icons/flame.png').save('icons/c_fire.png')
def ln(d,a,b,w):
    d.line([a,b],fill=255,width=w)
    for p in(a,b):d.ellipse([p[0]-w/2,p[1]-w/2,p[0]+w/2,p[1]+w/2],fill=255)
im,d=new() # laser: beams from one point over the ground
for k in range(7):
    a=math.radians(180+15+k*25);ln(d,(512+190*math.cos(a),760+190*math.sin(a)),(512+(560 if k%2 else 440)*math.cos(a),760+(560 if k%2 else 440)*math.sin(a)),44)
d.pieslice([392,640,632,880],180,360,fill=255);d.rectangle([300,800,724,850],fill=255);sv(im,'laser')
im,d=new() # bulb
d.ellipse([290,180,734,624],fill=255);d.polygon([(372,560),(652,560),(606,700),(418,700)],fill=255)
for y in(735,800):ln(d,(432,y),(592,y),40)
d.ellipse([350,240,674,564],fill=0);ln(d,(440,400),(480,470),26);ln(d,(480,470),(512,390),26);ln(d,(512,390),(544,470),26);ln(d,(544,470),(584,400),26);sv(im,'lights')
im,d=new() # face
for x in(350,674):d.rounded_rectangle([x-58,290,x+58,450],40,fill=255)
d.arc([250,300,774,790],25,155,fill=255,width=70);sv(im,'face')
im,d=new() # pellet
d.pieslice([130,232,690,792],38,322,fill=255);
for x in(650,850):d.ellipse([x-50,462,x+50,562],fill=255)
d.ellipse([400,320,470,390],fill=0);sv(im,'pellet')
im,d=new() # horn
d.polygon([(560,230),(560,794),(300,600),(300,424)],fill=255);d.rounded_rectangle([170,424,270,600],30,fill=255)
for r in(150,270):d.arc([600-r,512-r,600+r,512+r],-48,48,fill=255,width=52)
sv(im,'horn')
im,d=new() # steam whistle
d.rounded_rectangle([330,420,560,800],30,fill=255);d.rectangle([330,560,560,590],fill=0);d.polygon([(330,600),(470,600),(330,690)],fill=0);d.rounded_rectangle([385,330,505,395],20,fill=255)
for x,y,r in((640,330,70),(730,270,90),(660,210,70)):d.ellipse([x-r,y-r,x+r,y+r],fill=255)
sv(im,'whistle')
im,d=new() # arms up
d.ellipse([430,180,594,344],fill=255);ln(d,(512,440),(512,640),150);ln(d,(470,440),(260,240),70);ln(d,(554,440),(764,240),70);ln(d,(480,660),(400,850),76);ln(d,(544,660),(624,850),76);sv(im,'lever')
