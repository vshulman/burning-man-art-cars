"""python3 install.py <site> [undo]: the calmer phone screen (four buttons at the right, cars at the top right, slide-out sky, clear start screen).
Goes in AFTER multiplayer/next-invite and photo-button, as the very last step. Adds lean.js, two lines in app.js, one style block and minimum-scale in index.html.
Only phones (touch, short side up to 560 points) see it; computers and tablets leave at the first line of leanScreen()."""
import sys,shutil,pathlib,re
D=pathlib.Path(__file__).parent;S=pathlib.Path(sys.argv[1]);A=S/'app.js';I=S/'index.html';a=A.read_text();h=I.read_text()
IMP="\nimport {leanScreen} from './lean.js';";RUN="\n// the calmer phone screen (lean.js)\nleanScreen();\n";AN="import {makeTour} from './tour.js';"
VP='content="width=device-width,initial-scale=1,viewport-fit=cover"';VN=VP.replace('initial-scale=1','initial-scale=1,minimum-scale=1')
def out(a,h):
    a=a.replace(IMP,'').replace(RUN,'');h=re.sub(r'<style id="lean">.*?</style>\n','',h,flags=re.S).replace(VN,VP);return a,h
a,h=out(a,h)
if len(sys.argv)>2:
    (S/'lean.js').unlink(missing_ok=True);print('calmer phone screen out')
else:
    for t,k,n in((a,AN,1),(h,VP,1),(h,'</head>',1)):
        if t.count(k)!=n:sys.exit('has changed: '+k)
    for i in('id="ql"','id="air"','id="sun"','id="time"','id="swn"','id="exit"','id="tm"'):
        if i not in h and i.split('"')[1] not in a:sys.exit('button gone: '+i)
    a=a.replace(AN,AN+IMP)+RUN;h=h.replace(VP,VN).replace('</head>','<style id="lean">'+(D/'lean.css').read_text()+'</style>\n</head>');shutil.copy(D/'lean.js',S/'lean.js');print('calmer phone screen in')
A.write_text(a);I.write_text(h)
