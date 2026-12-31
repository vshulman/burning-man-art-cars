# Your own car's song stays the main one; passing cars are faint underneath. Run: python3 own_patch.py <site folder>. Writes nothing if a line it needs has changed.
import sys,os
d=sys.argv[1];T={n:open(os.path.join(d,n)).read() for n in('app.js','music.js')}
def rep(n,o,x):
    assert T[n].count(o)==1,(n,T[n].count(o),o[:90]);T[n]=T[n].replace(o,x)
rep('app.js',"L.push({key:k,song:r.c.song,","L.push({key:k,own:r==rig&&state.mode!='row',song:r.c.song,")
M='music.js'
rep(M,"// who plays now. list: [{key,song,d,pan}], d is the distance.","// who plays now. list: [{key,song,d,pan,own}], d is the distance, own marks the visitor's car, which always leads.")
rep(M,"  // the main car only changes when another is clearly closer\n  const was=list.find(x=>x.key===this.lead),L=was&&","  // without a car of your own the main one only changes when another is clearly closer\n  const own=list.find(x=>x.own),was=list.find(x=>x.key===this.lead),L=own||(was&&")
rep(M,"was.d<list[0].d*1.15+1?was:list[0];this.lead=","was.d<list[0].d*1.15+1?was:list[0]);this.lead=")
rep(M,"x.place(p.d,p.pan,p===L)","x.place(p.d,p.pan,p===L,own?.24:.42)")
rep(M," place(d,pan,lead){"," place(d,pan,lead,under=.42){")
rep(M,"near*(lead?.82:.42)*this.amp","near*(lead?.82:under)*this.amp")
for n in T:open(os.path.join(d,n),'w').write(T[n])
print('ok')
