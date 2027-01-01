# python3 rough.py <site folder>, once: on live-next/36-before-size or 36-trodden-ground (the order with patch-size does not matter). Changes world.js, app.js and tex/ground.webp.
# Dry ground is matte (no mirrored streaks of the cars), the cracks and the rough grain are back, light from a car rakes over the ground. After rain it still shines.
import sys,os,json,shutil
h=os.path.dirname(os.path.abspath(__file__));d=sys.argv[1];P=json.load(open(h+'/rough.json'));R={}
for f in P:
    s=open(d+'/'+f,encoding='utf8').read()
    for a,b in P[f]:
        assert s.count(a)==1,(f,s.count(a),a[:90]);s=s.replace(a,b)
    R[f]=s
for f in R:open(d+'/'+f,'w',encoding='utf8').write(R[f])
t=d+'/tex/ground.webp';os.path.lexists(t) and os.remove(t);shutil.copy(h+'/cracks.webp',t);print('ok',{f:len(P[f]) for f in P})
