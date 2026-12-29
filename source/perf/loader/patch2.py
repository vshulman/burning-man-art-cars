# python3 patch2.py <site folder ending in />: extras the page turned down at the start come back by themselves when it runs smoothly. Run it on a copy first.
import sys
D=sys.argv[1]
def P(f,L):
  s=open(D+f).read()
  for a,b in L:
    assert s.count(a)==1,(f,s.count(a),a[:90]);s=s.replace(a,b)
  return s
a=P('app.js',[
("if(auto_.slow){auto_.slow=0;lighter()}","if(auto_.slow){auto_.slow=0;settled=1;lighter()}if(auto_.rich){auto_.rich=0;richer()}"),
# cars roll in one after another for the first half minute, and that used to keep the automatic resolution switched off all that time
("dprCap),inl.length>0)","dprCap),CARS.some((c,i)=>jobs[i]&&!rigs[i]))"),
("let lite=0;function lighter(","// the first measurement can come out too careful, so extras return one step at a time while there is room. Once a step had to be taken back, it stays\nlet settled=0;function richer(){if(!lite||settled)return;lite--;if(lite)setQ('refl',1);else{setQ('cars',1);setQ('fireq',low?0:1)}applyQ()}\nlet lite=0;function lighter("),
])
p=P('perf.js',[
("step(raw,now,dpr,max,busy){if(busy||raw>250)","step(raw,now,dpr,max,loading){if(raw>250)"),
("m=s.reduce((x,y)=>x+y)/s.length;","m=loading?s[16]:s.reduce((x,y)=>x+y)/s.length;"),
(" // raw: milliseconds since the last frame."," // raw: milliseconds since the last frame. loading: a car is being prepared, so a few long frames say nothing about the size."),
("this.low=0;this.slow=0}","this.low=0;this.slow=0;this.ok=0;this.rich=0}"),
("if(m>35.5){this.good=0;","if(m>35.5){this.good=this.ok=0;"),
("}}else this.good=0;return 0}","}}else this.good=0;if(m<23&&dpr>=top-.01){if(++this.ok>=5){this.ok=0;this.rich=1}}else this.ok=0;return 0}"),
])
open(D+'app.js','w').write(a);open(D+'perf.js','w').write(p)
