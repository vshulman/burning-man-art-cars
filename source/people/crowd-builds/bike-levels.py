# python3 bike-levels.py <site folder>   once, after crowd.py's other changes (crowd.py runs it)
# Parked bikes are many now. Fine shape up to 10 m, a middle shape (16 instead of 26 corners per wheel, same parts) from 10 to 26 m, the simple one beyond, as before.
# Shadows are drawn from the middle shape without its light strips.
import sys
p=sys.argv[1].rstrip('/')+'/night.js';n=open(p,encoding='utf-8').read()
if 'this.bs=' not in n:
    def one(a,b):
        global n
        assert n.count(a)==1,(n.count(a),a[:80]);n=n.replace(a,b)
    one("function bicycle(q){const s=new Shape(),n=q?26:10,k=q?5:3,","function bicycle(q){const s=new Shape(),mid=q==.5||q<0,n=mid?16:q?26:10,k=mid?3:q?5:3;if(q<0){const t=s.tube,x=s.box;s.tube=(a,c,...o)=>{if(c!=5&&c!=6)t.call(s,a,c,...o)};s.box=(a,c,...o)=>{if(c!=8&&c!=10)x.call(s,a,c,...o)}}if(mid)q=0;const ")
    one("const m=q?9:2;for(let i=0;i<m;i++){const a=i/m*Math.PI","const m=q||mid?9:2;for(let i=0;i<m;i++){const a=i/m*Math.PI")
    one("length:q?t*6+1:t*2+1},(_,i,N=q?t*6:t*2)","length:q?t*6+1:mid?t*4+1:t*2+1},(_,i,N=q?t*6:mid?t*4:t*2)")
    one("this.bn=mk(bicycle(1),NB,N,BIKE,this.B.t,true);","this.bn=mk(bicycle(1),NB,N,BIKE,this.B.t,false);this.bm=mk(bicycle(.5),NB,N,BIKE,this.B.t,false);"
        # in the picture itself it draws nothing, only while shadows are drawn
        "{const m=this.bs=mk(bicycle(-1),NB,N,BIKE,this.B.t,true),g=m.geometry;let c=0;m.receiveShadow=false;m.cnt=k=>{c=k;g.instanceCount=0};m.onBeforeShadow=()=>{g.instanceCount=c};m.onAfterShadow=()=>{g.instanceCount=0}}")
    one("const L={pn:0,pf:0,bn:0,bf:0};","const L={pn:0,pf:0,bn:0,bm:0,bf:0,bs:0},bike=(r,d)=>{if(d<nr){put('bs',r);put(d<(this.o.low?7:10)?'bn':'bm',r)}else put('bf',r)};")
    one("put(a.R<nr?'bn':'bf',a.b)","bike(a.b,a.R)");one("put(d<nr?'bn':'bf',p.r)","bike(p.r,d)")
    one("this[k].visible=L[k]>0}","this[k].visible=L[k]>0}this.bs.cnt(L.bs);")
    open(p,'w',encoding='utf-8').write(n)
    a=open(sys.argv[1].rstrip('/')+'/app.js',encoding='utf-8').read();o="[l.pn,l.pf,l.bn,l.bf]";assert a.count(o)==1
    open(sys.argv[1].rstrip('/')+'/app.js','w',encoding='utf-8').write(a.replace(o,"[l.pn,l.pf,l.bs]"))
    # the soft contact shade (root.js) draws the same shape with its own mesh
    q=sys.argv[1].rstrip('/')+'/root.js';r=open(q,encoding='utf-8').read();o="const o=new THREE.Mesh(m.geometry,m.customDepthMaterial);";assert r.count(o)==1
    open(q,'w',encoding='utf-8').write(r.replace(o,o+"if(m.cnt){o.onBeforeRender=m.onBeforeShadow;o.onAfterRender=m.onAfterShadow}"));print('bike levels are in')
