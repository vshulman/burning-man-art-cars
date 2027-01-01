# real bike, live now, then the three passes one after another, each at speed and then at half speed
import subprocess
from PIL import Image,ImageDraw,ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';f=ImageFont.truetype(F,36)
def lab(p,s,half):
    im=Image.new('RGBA',(1080,674),(0,0,0,0));d=ImageDraw.Draw(im)
    def t(x,s,r=0):
        w=d.textlength(s,font=f);x=x-w-32 if r else x;d.rounded_rectangle((x,18,x+w+32,76),10,fill=(0,0,0,160));d.text((x+16,26),s,font=f,fill='white')
    t(18,s);half and t(1062,'Half speed',1);im.save(p)
S=[('Real bike, rough dirt road','R',62,168),('Live now','q3/p10',120,275),('Single potholes','q3/p11',96,275),('Choppy ground','q3/p12',96,275),('Both together','q3/p13',96,275)]
L=[]
for i,(n,src,a,b) in enumerate(S):
    for half in(0,1):
        if i==1 and half:continue
        lab('/tmp/w/la.png',n,half);o=f'/tmp/w/seg{i}{half}.mp4';k=a if (not half or i==0) else 150
        inp=['-i','ref/38683324.mp4'] if src=='R' else ['-framerate','60','-start_number',str(k),'-i',src+'/%04d.jpg']
        vf=(f"trim=start_frame={a}:end_frame={b},setpts=N/60/TB,crop=2304:1440:0:0," if src=='R' else f"trim=end_frame={b-k},crop=864:540:160:44,")+f"scale=1080:674:flags=lanczos,setpts={2 if half else 1}*PTS"
        subprocess.run(['ffmpeg','-v','error','-y',*inp,'-loop','1','-i','/tmp/w/la.png','-filter_complex',f'[0]{vf}[v];[v][1]overlay=shortest=1,fps=60,format=yuv420p[o]','-map','[o]','-an','-c:v','libx264','-crf','20',o],check=True,cwd='/tmp/w');L.append(o)
open('/tmp/w/l.txt','w').write(''.join(f"file '{o}'\n" for o in L))
subprocess.run('ffmpeg -v error -y -f concat -safe 0 -i l.txt -c copy -movflags +faststart b4.mp4',shell=True,cwd='/tmp/w')
