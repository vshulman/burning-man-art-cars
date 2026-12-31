import sys,json
import shot
H=open('h.js').read();out={}
P="""(()=>{const l=A.life,S=A.S,F=[],T=[];const u=l.update;l.update=function(a,b){const q=performance.now();u.call(l,a,b);T.push(performance.now()-q)};
for(let i=0;i<1500;i++){go(1,.05);if(i%4==0)F.push(l.a.map(a=>(a.k=='walk'||a.k=='dance')&&a.fade>.5&&!a.hid?[+(a.x-S.pos.x).toFixed(2),+(a.z-S.pos.z).toFixed(2),a.v>.18?1:0]:0))}l.update=u;T.sort((a,b)=>a-b);
return JSON.stringify({F,h:S.h,med:T[750],p95:T[1425],box:l.mv?A.rig?.c?.box:0,spots:l.o.spots.map(s=>[s[0]-S.pos.x,s[1]-S.pos.z,s[2]])})})()"""
import builtins
pr=builtins.print
def cap(*a,**k):
    if len(a)==2 and a[0]=='_p' and isinstance(a[1],str) and len(a[1])>1000: open(sys.argv[2],'w').write(json.loads(a[1]));return
    pr(*a,**k)
shot.print=cap
shot.run([('_h',H+";A.set(17.6);A.setMode('drive');A.blendDone();A.comp.render=()=>{};sim(500);0"),('_p',P)],400,300,'?still#robot-heart',site=sys.argv[1])
