// Doloresaurus, the walking dinosaur puppet by Trevor Mead: a character on foot, not a car. Out at night, strolls around the playa, stops to look at you,
// dances beside the sound cars. Shape traced from photos and video, drawn here in code: no downloads. One mesh, one draw call.
// Everything is written in the pose of one side-on video frame (x forward, y up, z to its right, metres) and moved by 30 stiff parts, as the real one is.
import * as THREE from 'three';
const V=THREE.Vector3,M4=THREE.Matrix4,{sin,cos,abs,min,max,hypot,atan2,PI,sqrt,floor,random}=Math,TAU=PI*2,cl=(v,a,b)=>min(b,max(a,v)),mix=(a,b,k)=>a+(b-a)*k,wrap=a=>atan2(sin(a),cos(a)),ss=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x)},R=(a,b)=>a+random()*(b-a);
const X=p=>(930-p)/305,Y=p=>(715-p)/305,P=(a,b,z=0)=>new V(X(a),Y(b),z);
// ---- the stiff parts. Limbs of both sides: right, then left
const B={body:0,nA:1,nB:2,nC:3,head:4,jaw:5,armR:6,armL:7,handR:8,handL:9,t1:10,t2:11,t3:12,t4:13,t5:14,thR:15,thL:16,shR:17,shL:18,meR:19,meL:20,ftR:21,ftL:22,man:23,mhead:24,mtR:25,mtL:26,mcR:27,mcL:28,shoR:29,shoL:30},NB=31;
const NECK=P(700,180),HEAD=P(495,150),JAW=P(462,166),ELB=P(705,303),WRI=P(610,366),T1=P(1125,85),T2=P(1215,108),T3=P(1310,132),T4=P(1395,155),T5=P(1540,245),HIP=P(1040,250),KNE=P(872,412),HOC=P(988,558),ANK=P(1055,645),PIV=new V(-.12,1.36,0);
const LZ=.37,MHIP=.93,MKN=.49,MAN=.085; // how far out the legs stand; the joints of the person inside
const smooth=(p,n,closed)=>{const o=[],N=p.length,m=closed?N:N-1;for(let i=0;i<m;i++){const g=k=>closed?p[(k+N)%N]:p[cl(k,0,N-1)],a=g(i-1),b=g(i),c=g(i+1),d=g(i+2);for(let j=0;j<n;j++){const t=j/n,u=t*t,w=u*t;o.push(b.map((_,q)=>.5*(2*b[q]+(c[q]-a[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*u+(3*b[q]-a[q]-3*c[q]+d[q])*w)))}}if(!closed)o.push(p[N-1]);return o};
function build(low){const A={p:[],n:[],c:[],b:[],e:[],i:[]};let nv=0;const seg=low?2:3,sid=low?4:5;
 const GREY=[.13,.127,.134],TUBE=[.10,.115,.13],DARK=[.018,.019,.022],JEAN=[.040,.042,.050],SHOE=[.045,.043,.042],TOOTH=[.72,.68,.58];
 // e: 0 plain, 1 light strip, 2 lit teeth; r: thickness of a strip, so that it can be kept visible from far away
 const vert=(p,n,c,b,e=0,r=0)=>{A.p.push(p.x,p.y,p.z);A.n.push(n.x,n.y,n.z);A.c.push(...c);A.b.push(b);A.e.push(e,r);return nv++};
 const mesh=(pts,idx,c,b,e=0)=>{const N=pts.map(()=>new V()),u=new V(),w=new V();for(let i=0;i<idx.length;i+=3){const[a,q,r]=[pts[idx[i]],pts[idx[i+1]],pts[idx[i+2]]];u.subVectors(q,a);w.subVectors(r,a);u.cross(w);for(let j=0;j<3;j++)N[idx[i+j]].add(u)}const o=nv;pts.forEach((p,i)=>vert(p,N[i].normalize(),c,b,e));for(const i of idx)A.i.push(o+i)};
 // a round bar through points. r: one radius or one for each point
 const bar=(pts,r,c,b,e=0,ns=sid,closed=false,cap=true)=>{const n=pts.length,o=nv,T=new V(),U=new V(),W=new V(),q=new V(),up=new V();let lu=null;for(let i=0;i<n;i++){const a=pts[closed?(i+n-1)%n:max(0,i-1)],d=pts[closed?(i+1)%n:min(n-1,i+1)],rr=Array.isArray(r)?r[i]:r;T.subVectors(d,a).normalize();if(!lu)up.set(0,0,1),abs(T.z)>.9&&up.set(0,1,0);else up.copy(lu);U.copy(up).addScaledVector(T,-up.dot(T)).normalize();lu=(lu||new V()).copy(U);W.crossVectors(T,U);for(let j=0;j<ns;j++){const w=j/ns*TAU;q.copy(U).multiplyScalar(cos(w)).addScaledVector(W,sin(w));vert(new V().copy(pts[i]).addScaledVector(q,rr),q,c,b,e,e==1?rr:0)}}
  const m=closed?n:n-1;for(let i=0;i<m;i++)for(let j=0;j<ns;j++){const a=o+i*ns+j,d=o+i*ns+(j+1)%ns,f=o+((i+1)%n)*ns+j,g=o+((i+1)%n)*ns+(j+1)%ns;A.i.push(a,d,f,d,g,f)}
  if(cap&&!closed&&e!=1)for(const[i,s]of[[0,1],[n-1,-1]])for(let j=1;j<ns-1;j++){const a=o+i*ns;s>0?A.i.push(a,a+j+1,a+j):A.i.push(a,a+j,a+j+1)}};
 const strip=(pts,b,closed,r=.0095)=>bar(pts,r,[1,1,1],b,1,low?3:4,closed);
 // a flat plate cut from sheet, with its light strip along the rim, on the inner side. f: from the drawing to the model. z grows to the outside with s
 const plate=(out,f,b,s,o={})=>{const O=o.raw?out:smooth(out,o.k||seg,true),H=(o.holes||[]).map(h=>smooth(h,seg,true)),sh=new THREE.Shape(O.map(p=>new THREE.Vector2(...p)));for(const h of H)sh.holes.push(new THREE.Path(h.map(p=>new THREE.Vector2(...p))));
  const g=new THREE.ShapeGeometry(sh),q=g.attributes.position,ix=[...g.index.array],t=o.t||.012,fr=[],bk=[];for(let i=0;i<q.count;i++){fr.push(f(q.getX(i),q.getY(i),t/2*s));bk.push(f(q.getX(i),q.getY(i),-t/2*s))}
  const a=new V().subVectors(fr[ix[1]],fr[ix[0]]).cross(new V().subVectors(fr[ix[2]],fr[ix[0]])),d=new V().subVectors(fr[ix[0]],bk[ix[0]]),fl=a.dot(d)<0,rev=[];for(let i=0;i<ix.length;i+=3)rev.push(ix[i],ix[i+2],ix[i+1]);
  mesh(fr,fl?rev:ix,o.c||GREY,b);mesh(bk,fl?ix:rev,o.c||GREY,b);
  for(const L of[O,...H]){const n=L.length,w=[],wi=[];for(let i=0;i<n;i++){w.push(f(L[i][0],L[i][1],t/2*s),f(L[i][0],L[i][1],-t/2*s))}for(let i=0;i<n;i++){const j=(i+1)%n;wi.push(i*2,j*2,i*2+1,i*2+1,j*2,j*2+1)}mesh(w,wi,o.c||GREY,b)}
  if(!o.dark)for(const L of[O,...H]){const c=L.map(p=>f(p[0],p[1],-(o.li??.001)*s));if(o.from!=null&&L==O)strip(c.slice(floor(c.length*o.from),floor(c.length*o.to)),b,false);else strip(c,b,true)}};
 const S=[1,-1],side=(z,tilt)=>(x,y,w)=>new V(X(x),Y(y),z+w+(tilt?tilt(X(x),Y(y)):0));
 for(const s of S){const r=s>0,b=k=>B[k+(r?'R':'L')];
  // ---- the skull: two flat halves that meet at the snout
  const hz=(x,y,w)=>new V(X(x),Y(y),s*(mix(.25,.075,ss(1.42,2.32,X(x)))+.10*(Y(y)-1.86))+w);
  plate([[229,140],[231,122],[250,101],[282,82],[318,61],[352,57],[380,54],[402,44],[430,48],[452,74],[471,98],[467,122],[489,150],[479,163],[452,157],[420,161],[385,160],[345,151],[310,157],[270,158],[236,161]],hz,B.head,s,{holes:[[[315,110],[329,86],[352,80],[371,98],[379,119],[352,123],[328,118]],[[385,82],[405,74],[421,80],[419,104],[410,122],[398,117],[389,100]],[[238,133],[242,119],[252,113],[256,122],[250,134],[243,139]]]});
  plate([[250,203],[254,196],[290,203],[335,192],[372,176],[405,167],[440,160],[462,158],[471,170],[466,190],[461,207],[440,212],[405,206],[360,215],[318,226],[285,228],[262,219]],(x,y,w)=>{const q=hz(x,y,w);q.z=s*(mix(.225,.055,ss(1.42,2.25,X(x))))+w;return q},B.jaw,s);
  // teeth, and the white strip behind them
  const tooth=(p,d,h,w,bn)=>{const o=[new V().copy(p).addScaledVector(d,w/2),new V().copy(p).addScaledVector(d,-w/2),new V(p.x,p.y,p.z-.014*s),new V(p.x,p.y+h,p.z)];mesh(o,[0,1,3,1,2,3,2,0,3],TOOTH,bn,2)};
  const row=(pts,h,bn,fz,n)=>{const c=smooth(pts,6,false).map(p=>fz(p[0],p[1],-.012*s));bar(c,.017,TOOTH,bn,2,5);for(let i=0;i<n;i++){const k=i/(n-1)*(c.length-1),a=c[floor(k)],d=c[min(c.length-1,floor(k)+1)],q=new V().lerpVectors(a,d,k%1),t=new V().subVectors(c[min(c.length-1,floor(k)+2)],c[max(0,floor(k)-1)]).normalize();tooth(q,t,h*(.75+.35*abs(sin(i*2.4))),.040,bn)}};
  row([[234,158],[270,158],[310,157],[345,152],[385,160],[428,161]],-.052,B.head,hz,low?14:22);
  row([[254,199],[290,206],[335,195],[372,179],[415,167]],.048,B.jaw,(x,y,w)=>new V(X(x),Y(y),s*mix(.225,.055,ss(1.42,2.25,X(x)))+w),low?12:18);
  // ---- front limb: a fixed blade from the spine to the elbow, forearm, a hand of two cut plates
  plate([[690,170],[699,146],[722,137],[745,147],[757,172],[750,212],[738,255],[728,298],[712,316],[694,302],[690,255],[686,205]],side(.335*s,(x,y)=>-s*.13*ss(1.62,1.95,y)),B.body,s);
  plate([[690,291],[708,285],[722,297],[722,317],[704,336],[676,350],[648,361],[628,374],[611,380],[602,368],[612,352],[634,336],[662,312]],side(.352*s),b('arm'),s);
  for(const q of[-.03,.03])plate([[597,366],[607,353],[621,360],[624,378],[615,396],[626,408],[650,414],[672,413],[684,417],[667,425],[650,430],[664,440],[636,444],[606,436],[590,428],[594,404]],side((.350+q)*s),b('hand'),s);
  // ---- hind limb: thigh with a larger plate behind it, shin, the long foot bone, three clawed toes
  plate([[925,250],[935,222],[968,202],[1010,193],[1055,194],[1092,208],[1115,240],[1113,275],[1092,314],[1052,348],[1008,370],[975,381],[948,378],[930,330]],side((LZ-.012)*s),b('th'),s);
  plate([[1062,236],[1068,256],[1058,288],[1035,326],[1000,360],[960,398],[925,421],[892,431],[868,428],[857,410],[862,380],[882,330],[905,280],[938,243],[985,226],[1030,225]],side((LZ+.03)*s),b('th'),s);
  plate([[846,396],[862,380],[890,378],[925,384],[950,396],[971,430],[979,475],[991,520],[1002,552],[992,568],[974,565],[935,532],[893,492],[862,445]],side((LZ+.004)*s),b('sh'),s);
  plate([[973,556],[985,543],[1003,547],[1022,576],[1046,620],[1068,636],[1068,655],[1050,662],[1036,648],[1015,614],[985,583]],side((LZ+.022)*s),b('me'),s);
  const toe=[[-.05,-.13],[-.02,-.09],[.07,-.08],[.17,-.10],[.28,-.08],[.38,-.13],[.43,-.19],[.405,-.228],[.375,-.18],[.29,-.205],[.20,-.185],[.10,-.215],[0,-.20],[-.045,-.17]];
  for(const q of[-1,0,1])plate(toe,(x,y,w)=>new V(ANK.x+x*(q?.95:1.05),ANK.y+y,(LZ+q*.075)*s+x*q*.17*s+w),b('ft'),s);
  for(const q of[-.045,.05])plate([[-.052,-.03],[-.035,.055],[.0,.082],[.038,.055],[.05,-.01],[.03,-.075],[-.01,-.10],[-.045,-.12],[-.10,-.10],[-.062,-.07]],(x,y,w)=>new V(ANK.x+x,ANK.y+y,(LZ+q)*s+w),b('ft'),s);
  const lz=(LZ-.03)*s;bar([P(1040,250,lz),P(872,412,lz)],.017,TUBE,b('th'));bar([P(872,412,lz),P(988,558,lz)],.015,TUBE,b('sh'));bar([P(988,558,lz),P(1055,645,lz)],.014,TUBE,b('me'));bar([new V(ANK.x,ANK.y,(LZ+.09)*s),new V(ANK.x,ANK.y,(LZ-.17)*s),new V(ANK.x-.02,ANK.y-.10,(LZ-.21)*s)],.011,TUBE,b('ft'));
  bar([new V(HIP.x+.15,HIP.y+.08,.29*s),new V(HIP.x+.15,HIP.y+.08,(LZ+.045)*s)],.02,TUBE,B.body);bar([P(705,303,.27*s),P(705,303,.36*s)],.014,TUBE,B.body);
  // ---- the frame of plastic pipe the person stands in
  const F=(...p)=>bar(p.map(q=>new V(q[0],q[1],q[2]*s)),.019,TUBE,B.body);
  F([.86,1.33,.20],[.70,1.19,.29],[-.25,1.21,.29]);F([.80,1.50,.24],[.49,1.54,.29],[-.2,1.57,.29],[-.9,1.46,.24],[-1.42,1.34,.07]);F([.49,1.19,.29],[.49,1.68,.29],[.30,1.90,.10]);F([-.23,1.21,.29],[-.20,1.68,.29],[-.42,2.03,.02]);F([-.47,2.03,.02],[-.68,1.72,.24],[-.72,1.5,.26]);F([.80,1.50,.24],[.84,1.76,.16],[.80,1.90,.04]);F([-.95,1.46,.22],[-1.02,1.85,.05]);F([.62,1.36,.16],[.31,1.18,.16],[.02,1.06,.20]);
  bar([new V(-.27,1.52,.15*s),new V(-.62,1.51,.15*s)],.072,DARK,B.body,0,10);bar([new V(-.66,1.50,.14*s),new V(-.98,1.49,.13*s)],.062,DARK,B.body,0,10);
  // ---- the tail: hanging leaves, then flat panels like a tent, open below
  const lf=[[0,0],[-.42,-.02],[-.60,.10],[-.56,.42],[-.36,.72],[.20,1.0],[.02,.70],[-.06,.36]],lx=[1112,1140,1172,1208,1246,1286,1326,1364],ly=[88,96,106,118,130,140,148,156],ll=[.12,.16,.20,.25,.31,.37,.42,.46];
  lx.forEach((x,i)=>{const h=ll[i],bn=[B.t1,B.t1,B.t1,B.t2,B.t2,B.t3,B.t3,B.t4][i];plate(lf,(u,v,w)=>new V(X(x)+u*h*.52,Y(ly[i])-v*h,s*(.035+.30*v*h+.10*v*(1-v)*h*2)+w),bn,s)});
  const tz=(x,y,w)=>new V(X(x),Y(y),s*(.02+.30*max(0,Y(155+(x-1400)*.62)-Y(y)))+w);
  plate([[1410,167],[1470,204],[1533,243],[1531,282],[1526,318],[1450,315],[1378,308],[1393,240]],tz,B.t4,s,{k:2});
  plate([[1546,250],[1600,290],[1668,338],[1610,331],[1541,322],[1544,285]],tz,B.t5,s,{k:2});
 }
 // ---- breastplate: one wide sheet with two lobes, bent around the front, the neck pole comes out through the notch
 {const h=[[0,.17],[.05,.19],[.078,.27],[.105,.37],[.165,.425],[.235,.40],[.275,.31],[.25,.21],[.215,.12],[.225,.045],[.20,-.01],[.11,-.06],[0,-.075]],o=[...h,...h.slice(1,-1).reverse().map(p=>[-p[0],p[1]])];
  // a grid instead of a cut sheet: it has to bend. Rows run from the lower edge to the upper edge at each place across
  const c=smooth(o,seg,true),f=(u,v)=>new V(.98-1.55*u*u-.30*max(0,.12-v)+.06*v,1.30+v,u),n=30,pts=[],idx=[],K=8;for(let i=0;i<=n;i++){const u=mix(-.274,.274,i/n),hit=[];for(let j=0;j<c.length;j++){const a=c[j],d=c[(j+1)%c.length];if((a[0]<=u)!=(d[0]<=u))hit.push(mix(a[1],d[1],(u-a[0])/(d[0]-a[0])))}hit.sort((a,d)=>a-d);const lo=hit[0]??.3,hi=hit[hit.length-1]??.3;for(let j=0;j<=K;j++)pts.push(f(u,mix(lo,hi,j/K)))}
  for(let i=0;i<n;i++)for(let j=0;j<K;j++){const a=i*(K+1)+j,d=a+K+1;idx.push(a,a+1,d,a+1,d+1,d)}mesh(pts,idx,GREY,B.body);mesh(pts.map(p=>new V(p.x-.012,p.y,p.z)),idx.flatMap((_,i)=>i%3?[]:[idx[i],idx[i+2],idx[i+1]]),GREY,B.body);strip(c.map(p=>{const q=f(p[0],p[1]);q.x-=.004;return q}),B.body,true)}
 // ---- the spine: saddle plates, each lit along its rim
 const sp=smooth([[508,110],[560,119],[610,127],[660,133],[705,131],[750,124],[800,117],[850,108],[900,95],[950,82],[1000,74],[1045,71],[1090,76],[1130,84],[1170,93]],8,false),wd=[[508,.05],[600,.11],[660,.17],[705,.29],[735,.335],[780,.30],[850,.25],[930,.20],[1040,.16],[1170,.10]];
 const wAt=x=>{for(let i=1;i<wd.length;i++)if(x<=wd[i][0])return mix(wd[i-1][1],wd[i][1],(x-wd[i-1][0])/(wd[i][0]-wd[i-1][0]));return .1};let x=512,ns=low?10:16;
 while(x<1150){const w=wAt(x),stp=x<690?31:36,len=stp/305*1.22,j=max(1,sp.findIndex(p=>p[0]>x)),a=sp[j-1],d=sp[j],T=P(a[0],a[1]).sub(P(d[0],d[1])).normalize(),N=new V(-T.y,T.x,0),C=P(x,mix(a[1],d[1],(x-a[0])/(d[0]-a[0])));if(N.y<0)N.negate();
  const bn=x<560?B.nC:x<620?B.nB:x<690?B.nA:x<1110?B.body:B.t1,at=(u,v,h)=>new V().copy(C).addScaledVector(T,(v-.5)*len*1.35*sqrt(max(.02,1-abs(u)**3.2))+len*.35*abs(u)**1.6).addScaledVector(N,-.55*w*abs(u)**1.7+.025*Math.exp(-u*u*22)+(1-v)*.022+h).add(new V(0,0,u*w));
  const pt=[],ix=[],K=3;for(let i=0;i<=ns;i++)for(let k=0;k<=K;k++)pt.push(at(i/ns*2-1,k/K,0));for(let i=0;i<ns;i++)for(let k=0;k<K;k++){const a=i*(K+1)+k,b=a+K+1;ix.push(a,a+1,b,a+1,b+1,b)}mesh(pt,ix,GREY,bn);mesh(pt.map(p=>new V().copy(p).addScaledVector(N,-.01)),ix.flatMap((_,i)=>i%3?[]:[ix[i],ix[i+2],ix[i+1]]),GREY,bn);
  const rim=[];for(let v=.55;v>.05;v-=.25)rim.push(at(-1,v,-.006));for(let i=0;i<=ns;i++)rim.push(at(i/ns*2-1,0,-.006));for(let v=.05;v<.6;v+=.25)rim.push(at(1,v,-.006));strip(rim,bn,false);x+=stp}
 bar(sp.filter((_,i)=>i%4==0&&sp[i][0]>=690).map(p=>P(p[0],p[1]+9)),.016,TUBE,B.body);
 // ---- neck pole, the yoke behind the head, bars across the skull, the hollow snout
 bar([new V(.42,1.60,0),P(660,196),P(500,154)],.027,TUBE,B.nC,0,8);bar([P(502,158),P(505,112)],.014,TUBE,B.nC);bar([P(505,150),P(470,140),P(440,140)],.020,TUBE,B.head);
 for(const[a,b,z]of[[437,140,.22],[430,66,.225],[320,120,.13]])bar([P(a,b,-z),P(a,b,z)],.012,TUBE,B.head);bar([P(455,180,-.20),P(455,180,.20)],.013,TUBE,B.jaw);bar([P(455,180),P(330,205)],.012,TUBE,B.jaw);
 {const pt=[],ix=[],n=8;for(let i=0;i<=n;i++){const u=i/n*2-1;for(const[y,k]of[[116,.6],[134,1],[156,.8]])pt.push(new V(X(236)-.075*(1-u*u)*k,Y(y),u*.074))}for(let i=0;i<n;i++)for(let k=0;k<2;k++){const a=i*3+k,b=a+3;ix.push(a,a+1,b,a+1,b+1,b,a,b,a+1,a+1,b,b+1)}mesh(pt,ix,[.05,.055,.06],B.head)
  const t=(y,h,bn,x0,z0)=>{for(let i=0;i<5;i++){const z=mix(-z0,z0,(i+.5)/5),p=new V(X(x0)+.02*(1-(z/z0)**2),Y(y),z);mesh([new V(p.x,p.y,z+.012),new V(p.x,p.y,z-.012),new V(p.x-.014,p.y,z),new V(p.x,p.y+h,z)],[0,1,3,1,2,3,2,0,3],TOOTH,bn,2)}bar([new V(X(x0),Y(y),-z0),new V(X(x0)+.02,Y(y),0),new V(X(x0),Y(y),z0)],.011,TOOTH,bn,2,4)};t(158,-.05,B.head,234,.062);t(199,.045,B.jaw,254,.05)}
 for(const[a,b,z]of[[.49,1.19,.29],[-.23,1.21,.29],[.80,1.50,.24],[-.2,1.68,.29],[-.72,1.5,.26],[-.95,1.46,.22]])bar([new V(a,b,-z),new V(a,b,z)],.017,TUBE,B.body);
 bar([new V(.49,1.42,0),new V(.30,1.34,0)],.02,TUBE,B.body);bar([new V(.30,1.34,-.17),new V(.30,1.34,.17)],.013,DARK,B.body);
 // a black board behind the person's back, a battery box in front
 const box=(x0,x1,y0,y1,z,c,b)=>{const q=[];for(const x of[x0,x1])for(const y of[y0,y1])for(const s of[-z,z])q.push(new V(x,y,s));for(const f of[[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]])mesh(f.map(i=>q[i]),[0,1,2,0,2,3],c,b)};box(-.21,-.17,1.02,1.40,.19,DARK,B.body);box(.52,.68,1.20,1.30,.11,DARK,B.body);
 // ---- the person inside: plain dark clothes, a hood, no face
 const loft=(L,c,b,n=14)=>{const pt=[],ix=[];for(const[x,y,z,a,d]of L)for(let j=0;j<n;j++){const w=j/n*TAU;pt.push(new V(x+cos(w)*a,y,z+sin(w)*d))}for(let i=0;i<L.length-1;i++)for(let j=0;j<n;j++){const a=i*n+j,q=i*n+(j+1)%n;ix.push(a,a+n,q,q,a+n,q+n)}mesh(pt,ix,c,b)};
 loft([[-.01,.86,0,.02,.03],[-.01,.88,0,.115,.165],[-.01,.98,0,.125,.175],[-.02,1.10,0,.12,.165],[-.02,1.25,0,.125,.185],[-.03,1.40,0,.12,.20],[-.035,1.48,0,.095,.165],[-.02,1.53,0,.07,.085],[-.01,1.58,0,.06,.06]],DARK,B.man,18);
 loft([[-.01,1.53,0,.09,.10],[0,1.60,0,.105,.10],[.0,1.68,0,.125,.103],[-.005,1.76,0,.128,.10],[-.01,1.82,0,.11,.085],[-.015,1.86,0,.07,.055],[-.02,1.875,0,.01,.01]],DARK,B.mhead,16);
 for(const s of S){const r=s>0,b=k=>B[k+(r?'R':'L')],z=.095*s;bar(smooth([[-.03,1.43,.18*s],[.02,1.26,.25*s],[.14,1.19,.23*s],[.29,1.33,.13*s]],4,false).map(p=>new V(...p)),.047,DARK,B.man,0,8);bar([new V(.27,1.32,.135*s),new V(.33,1.355,.12*s)],.04,SHOE,B.man,0,7);
  loft([[-.01,.95,z,.095,.085],[0,.84,z,.10,.09],[.005,.70,z,.085,.08],[.01,.56,z,.072,.07],[.012,.49,z,.07,.066],[.008,.45,z,.055,.05]],JEAN,b('mt'),12);loft([[.012,.53,z,.055,.05],[.012,.49,z,.072,.067],[0,.38,z,.076,.07],[-.005,.24,z,.070,.066],[-.005,.10,z,.076,.070],[-.005,.075,z,.074,.068]],JEAN,b('mc'),12);
  loft([[.055,0,z,.155,.052],[.055,.025,z,.158,.054],[.05,.05,z,.148,.05],[.02,.085,z,.10,.043],[-.02,.12,z,.055,.04]],SHOE,b('sho'),14)}
 const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(A.p,3));g.setAttribute('normal',new THREE.Float32BufferAttribute(A.n,3));g.setAttribute('color',new THREE.Float32BufferAttribute(A.c,3));g.setAttribute('aB',new THREE.Float32BufferAttribute(A.b,1));g.setAttribute('aE',new THREE.Float32BufferAttribute(A.e,2));g.setIndex(A.i);g.boundingSphere=new THREE.Sphere(new V(),1e6);return g}
// its own light on itself: where the strips are, by part. The plates face it with their inner side, so the outside stays dark, as in the photos
const LAMPS=[[B.head,1.86,1.80,0,.30,0],[B.head,1.95,1.72,0,.34,1],[B.nB,1.15,1.80,0,.35,0],[B.body,.62,1.62,0,.75,0],[B.body,.10,1.86,0,.55,0],[B.body,-.45,1.78,0,.75,0],[B.t2,-1.0,1.70,0,.5,0],[B.t4,-1.68,1.50,0,.42,0],[B.ftR,-.28,.16,LZ-.12,.42,0],[B.ftL,-.28,.16,-LZ+.12,.42,0],[B.shR,.02,.80,LZ-.13,.40,0],[B.shL,.02,.80,-LZ+.13,.40,0]],NL=LAMPS.length;
const TEAL=new THREE.Color(.04,.80,.95),WARM=new THREE.Color(1,.80,.52);
const SPINE=[-2.2,-1.1,0,1,1.9];
// how far a place is from the outside of a car
const off=(p,q)=>{const c=cos(q.h),s=-sin(q.h),b=q.box||[0,q.hit,q.hit*.6],x=p.x-q.x,z=p.z-q.z;return hypot(max(0,abs(x*c+z*s-b[0])-b[1]),max(0,abs(-x*s+z*c)-b[2]))};
export class Doloresaurus{
 // o: {low, haze, dusty}
 constructor(o){this.o=o;this.U={uB:{value:Array.from({length:NB*3},()=>new THREE.Vector4(1,0,0,0))},uLP:{value:Array.from({length:NL},()=>new V())},uLK:{value:LAMPS.map(l=>(l[5]?WARM:TEAL).clone().multiplyScalar(l[4]))},uPx:{value:.001},uOn:{value:1},uStr:{value:1.35},uIn:{value:1.2},uBeat:{value:0}};
  const vs=`attribute float aB;attribute vec2 aE;uniform vec4 uB[${NB*3}];uniform float uPx;varying vec2 vE;varying vec3 vDw,vDn;vec3 gP,gN;void pose(){int i=int(aB+.5)*3;vec4 p=vec4(position,1.);gP=vec3(dot(uB[i],p),dot(uB[i+1],p),dot(uB[i+2],p));gN=normalize(vec3(dot(uB[i].xyz,normal),dot(uB[i+1].xyz,normal),dot(uB[i+2].xyz,normal)));vE=vec2(aE.x,1.);if(aE.y>0.){float w=max(aE.y,uPx*distance(gP,cameraPosition)*.6);vE.y=sqrt(aE.y/w);gP+=gN*(w-aE.y);}}\n`;
  const m=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.78,metalness:0,side:THREE.DoubleSide}),ex=s=>{Object.assign(s.uniforms,this.U);s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\n'+vs).replace('#include <beginnormal_vertex>','pose();vec3 objectNormal=gN;').replace('#include <begin_vertex>','vec3 transformed=gP;vDw=gP;vDn=gN;');
   s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>\nvarying vec2 vE;varying vec3 vDw,vDn;uniform vec3 uLP[${NL}],uLK[${NL}];uniform float uOn,uBeat,uStr,uIn;`)
   .replace('#include <emissivemap_fragment>',`if(vE.x>.5&&vE.x<1.5){totalEmissiveRadiance=mix(vec3(.03,.82,1.),vec3(.36,.96,1.),smoothstep(.4,1.,abs(dot(normal,normalize(vViewPosition)))))*uStr*vE.y*uOn;diffuseColor.rgb=vec3(.3,.5,.48);}
    else{vec3 n=normalize(vDn)*(gl_FrontFacing?1.:-1.),c=vec3(0.);for(int i=0;i<${NL};i++){vec3 L=uLP[i]-vDw;float d2=dot(L,L);c+=uLK[i]*max(0.,dot(n,L)*inversesqrt(d2+1e-4)*.8+.2)/(d2*4.+.10);}totalEmissiveRadiance+=(diffuseColor.rgb+.006)*c*uOn*uIn;if(vE.x>1.5)totalEmissiveRadiance+=vec3(1.,.84,.58)*.5*uOn;}`);o.dusty?.(s)};ex.key='dolo';o.haze?o.haze(m,ex):(m.onBeforeCompile=ex);
  const d=new THREE.MeshDepthMaterial({depthPacking:THREE.RGBADepthPacking});d.onBeforeCompile=s=>{Object.assign(s.uniforms,this.U,{uPx:{value:0}});s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\n'+vs).replace('#include <begin_vertex>','pose();vec3 transformed=gP;')};d.customProgramCacheKey=()=>'doloD';
  this.mesh=new THREE.Mesh(build(o.low),m);this.mesh.customDepthMaterial=d;this.mesh.frustumCulled=false;this.mesh.castShadow=this.mesh.receiveShadow=true;this.mesh.layers.enable(1);this.mesh.visible=false;
  this.M=Array.from({length:NB},()=>new M4());this.pos=new V();this.h=0;this.v=0;this.tr=0;this.ph=0;this.st='walk';this.t=0;this.q=null;this.cool=0;this.sp={};this.foot=[1,-1].map(s=>({s,x:0,z:0,h:0,y:0,p:0,sw:0,t:0,f:[0,0,0],to:[0,0,0]}));this.last=0;this.place={k:'dino',x:0,z:0,n:'Doloresaurus',y:2023,by:'Trevor Mead',d:'A walking puppet fifteen feet long, worked by rods, cables and bicycle brake levers. No motors, just the person inside.',r:1}}
 // a value on a spring. The puppet is light and loose, so most of it overshoots a little. f: how fast, z: how damped
 s(k,to,dt,f=1.4,z=.55){const q=this.sp[k]||(this.sp[k]={x:to,v:0}),w=f*TAU;for(let i=0,n=max(1,Math.ceil(dt/.02)),e=dt/n;i<n;i++){q.v+=(w*w*(to-q.x)-2*z*w*q.v)*e;q.x+=q.v*e}return q.x}
 put(x,z,h){this.pos.set(x,0,z);this.h=h;this.v=0;for(const f of this.foot){f.x=x+sin(h)*.12*f.s;f.z=z+cos(h)*.12*f.s;f.h=h;f.sw=f.y=f.p=0}this.st='walk';this.t=0;this.goal=null}
 // ---- where to and what to do. e: {x,z (you), v, hit, drive, night, wet, ph (the beat, counted), song {x,z,box}|null, cars [{x,z,h,v,hit}], solid, limit(x,z), seen(x,z), places}
 mind(dt,e){const p=this.pos,dy=hypot(e.x-p.x,e.z-p.z);this.t+=dt;this.cool-=dt;let want=0,wx=0,wz=0,face=null;
  const calmYou=e.drive&&abs(e.v)<5&&dy<e.hit+13&&this.cool<0;
  const near=e.song&&hypot(e.song.x-p.x,e.song.z-p.z),dance=e.song&&near<24&&(this.st=='dance'||this.cool2==null||(this.cool2-=dt)<0);
  if(this.st!='dance'&&dance&&near<17){this.st='dance';this.t=0;this.dur=R(35,70);this.away=R(8,11)}
  else if(this.st=='walk'&&calmYou){this.st='look';this.t=0;this.dur=R(24,34)}
  if(this.st=='look'){if(dy>e.hit+19||abs(e.v)>8||this.t>this.dur){this.st='walk';this.cool=dy>e.hit+19?6:35;this.goal=null}else{face=atan2(-(e.z-p.z),e.x-p.x);const d=(e.me?off(p,e.me):dy-e.hit)-3.2;if(d>.6&&this.t>1.2&&abs(e.v)<2.5){want=cl(d*.5,.35,1);wx=e.x;wz=e.z}}}
  if(this.st=='dance'){if(!e.song||near>30||this.t>this.dur){this.st='walk';this.cool2=60;this.goal=null}else{const d=min(near-this.away,off(p,e.song)-3.4),a=atan2(-(e.song.z-p.z),e.song.x-p.x);face=a+.95*sin(this.t*.23)+.35*sin(this.t*.61);if(d>1.5){want=cl(d*.4,.4,1.1);wx=e.song.x;wz=e.song.z}}}
  if(this.st=='walk'){if(!this.goal||hypot(this.goal[0]-p.x,this.goal[1]-p.z)<2.5||this.t>90){if(this.goal&&this.wait==null&&this.t<90)this.wait=R(2,6);if((this.wait??0)>0){this.wait-=dt;face=this.h}else{this.wait=null;this.plan(e)}}
   if(this.goal&&!(this.wait>0)){want=1.12;wx=this.goal[0];wz=this.goal[1]}}
  let to=this.h;if(want)to=atan2(-(wz-p.z),wx-p.x);
  // around whatever stands in the way
  if(want){const c=cos(this.h),s=-sin(this.h);let bd=6;const dodge=(x,z,r)=>{const ox=x-p.x,oz=z-p.z,l=hypot(ox,oz)-r;if(l>bd||l<-3)return;const f=ox*c+oz*s,q=-ox*s+oz*c;if(f>-.5&&abs(q)<r+1.3){bd=l;to=this.h-(q>0?-1:1)*1.0*cl(1.6-l*.15,.6,1.5)}};for(const q of e.solid)if(abs(q[0]-p.x)<40&&abs(q[1]-p.z)<40)dodge(q[0],q[1],q[2]);if(this.st=='walk')for(const q of e.cars){const b=q.box||[0,0,q.hit],n=Math.ceil(max(0,b[1]-b[2])/b[2]);for(let i=-n;i<=n;i++){const o=b[0]+(n?i/n*(b[1]-b[2]):0);dodge(q.x+cos(q.h)*o,q.z-sin(q.h)*o,b[2]+.4)}}}
  if(face!=null&&(!want||this.st!='walk'&&abs(wrap(to-this.h))<.9))to=want?to:face;
  // a car coming at it: step aside, quickly
  let run=0;for(const q of e.cars){if(abs(q.v)<1.2)continue;const sg=Math.sign(q.v),c=cos(q.h)*sg,s=-sin(q.h)*sg,ox=p.x-q.x,oz=p.z-q.z,f=ox*c+oz*s,l=-ox*s+oz*c;if(f>-1&&f<4+abs(q.v)*2.2&&abs(l)<q.hit*.75+1.4){run=1;const g=l>=0?1:-1;to=atan2(-(c*g),-s*g);if(abs(wrap(to-this.h))<1.7){want=2.4}else{want=-1.7;to=wrap(to+PI)}}}
  this.run=run;const er=wrap(to-this.h),tv=want*(want>0?cl(1.25-abs(er)*.8,.12,1):1);this.v+=cl(tv-this.v,-1.9*dt,(run?3:1.0)*dt);const rate=cl(er*1.5,-.95,.95)*(run?1.8:1);this.tr+=(rate-this.tr)*min(1,dt*3.2);if(!want&&abs(er)<.10)this.tr*=max(0,1-dt*6);this.h=wrap(this.h+this.tr*dt);p.x+=cos(this.h)*this.v*dt;p.z-=sin(this.h)*this.v*dt;
  // its whole length keeps out of things: out(x,z) gives how deep a point is in something and which way is out
  const keep=out=>{for(const o of SPINE){const c=cos(this.h),s=-sin(this.h),q=out(p.x+c*o,p.z+s*o);if(!q)continue;const k=q[0]*min(1,dt*9);p.x+=q[1]*k;p.z+=q[2]*k;if(o)this.h=wrap(this.h-cl((c*q[2]-s*q[1])*Math.sign(o)*k*.3,-.9*dt,.9*dt))}};
  for(const[x,z,r]of e.solid)if(abs(p.x-x)<r+4&&abs(p.z-z)<r+4)keep((X,Z)=>{const l=hypot(X-x,Z-z),m=r+.5;return l<m&&l>.01?[m-l,(X-x)/l,(Z-z)/l]:null});
  for(const q of e.cars){const c=cos(q.h),s=-sin(q.h),b=q.box||[0,q.hit,q.hit*.6];if(hypot(p.x-q.x,p.z-q.z)>b[1]+abs(b[0])+b[2]+4)continue;keep((X,Z)=>{const ox=X-q.x,oz=Z-q.z,u=ox*c+oz*s-b[0],w=-ox*s+oz*c,a=b[1]+.5-abs(u),d=b[2]+.5-abs(w);if(a<=0||d<=0)return null;const g=(d<a?w:u)>=0?1:-1;return d<a?[d,-s*g,c*g]:[a,c*g,s*g]})}
  const l=hypot(p.x,p.z),lim=e.limit(p.x,p.z)-4;if(l>lim){p.x*=lim/l;p.z*=lim/l}return dy}
 // the next place to stroll to: a sound car that stands still, something near you, or an art piece
 plan(e){this.t=0;const p=this.pos,ok=(x,z)=>hypot(x,z)<e.limit(x,z)-9&&!e.solid.some(s=>hypot(s[0]-x,s[1]-z)<s[2]+3);for(let n=0;n<14;n++){const k=random();let x,z;if(k<.35){const c=e.cars.filter(q=>q.music&&abs(q.v)<.5&&hypot(q.x-p.x,q.z-p.z)<130);if(!c.length)continue;const q=c[floor(random()*c.length)],a=random()*TAU;x=q.x+cos(a)*(q.hit+6);z=q.z+sin(a)*(q.hit+6)}else if(k<.72){const a=random()*TAU,d=R(14,34);x=e.x+cos(a)*d;z=e.z+sin(a)*d}else{const a=this.h+R(-1.3,1.3),d=R(20,50);x=p.x+cos(a)*d;z=p.z-sin(a)*d}if(ok(x,z)){this.goal=[x,z];return}}this.goal=null;this.wait=2}
 // where it first shows: out of view, roughly where you are heading
 enter(e){for(let n=0;n<30;n++){const a=e.h+R(-1.5,1.5)*(1+n/12),d=R(62,115)+n,x=e.x+cos(a)*d,z=e.z-sin(a)*d;if(hypot(x,z)>e.limit(x,z)-9||e.solid.some(s=>hypot(s[0]-x,s[1]-z)<s[2]+3)||e.seen(x,z)&&n<24)continue;this.put(x,z,atan2(-(e.z-z),e.x-x)+R(-.6,.6));return true}return false}
 // ---- the feet: one stands where it was put down, the other swings
 step(dt,beat){const p=this.pos,v=this.v,vx=cos(this.h)*v,vz=-sin(this.h)*v,fast=cl((abs(v)-1.2)/1.2,0,1),T=beat?min(.42,beat*.8):mix(.52,.34,fast);let hit=null;
  for(const f of this.foot)if(f.sw){f.t+=dt/f.T;const k=min(1,f.t),e=k*k*(3-2*k),rx=p.x+sin(this.h)*.115*f.s+vx*(f.T*(1-k)+T*.55),rz=p.z+cos(this.h)*.115*f.s+vz*(f.T*(1-k)+T*.55);f.to=[rx,rz,this.h];f.x=mix(f.f[0],rx,e);f.z=mix(f.f[1],rz,e);f.h=f.f[2]+wrap(this.h-f.f[2])*e;f.y=f.up*sin(PI*k**.85)**1.0;f.p=-.75*sin(PI*min(1,k*1.25))*(f.up/.14)*(v<-.2?.2:1)+.16*ss(.72,.9,k)*(1-ss(.93,1,k));if(k>=1){f.sw=f.y=f.p=0;hit=f}}
  if(!this.foot.some(f=>f.sw&&f.t<.9)){let b=null,bd=beat?-1:abs(v)>.15?.05+abs(v)*T*.34:.10;for(const f of this.foot){if(f.sw||f==this.lf&&abs(v)>.15)continue;const d=hypot(p.x+sin(this.h)*.115*f.s-f.x,p.z+cos(this.h)*.115*f.s-f.z)+abs(wrap(this.h-f.h))*.30;if(f!=this.lf||!beat)if(d>bd)bd=d,b=f}
   if(b&&(!beat||this.go)){this.go=0;b.sw=1;b.t=0;b.T=T;b.f=[b.x,b.z,b.h];b.up=beat?.15:.12+.05*fast;this.lf=b}}
  return hit}
 // ---- one frame. Returns a foot that has just come down, or null
 update(dt,e){const S_=(k,to,f,z)=>this.s(k,to,dt,f,z),p=this.pos,dy=this.mind(dt,e);this.dist=dy;const T=(this.clk=(this.clk||0)+dt),ph=e.ph,bt=ph-floor(ph),dance=this.st=='dance'&&abs(this.v)<.35,look=this.st=='look';if(dance&&floor(ph)!=this.lb){this.lb=floor(ph);this.go=1}
  const hit=this.step(dt,dance?.5:0),sw=this.foot.find(f=>f.sw),A=this.foot[0],C=this.foot[1];if(hit)this.jolt=1;this.jolt=max(0,(this.jolt||0)-dt*5);
  // what the person inside does with the bars: pitch tips the whole body like a seesaw, the rest are the neck, head, jaw and arms
  let pit=.02,ny=0,np=0,hp=0,hr=0,hy=0,jaw=.05,arm=0,bob=0;const rel=wrap(atan2(-(e.z-p.z),e.x-p.x)-this.h);
  if(this.st=='walk'){const k=sin(T*.37)+sin(T*.23+1);ny=.24*k+.5*this.tr;hy=.18*sin(T*.51)+.3*this.tr;pit=.03+.045*sin(T*.41);np=.05*sin(T*.63);hp=-.05+.10*sin(T*.77+2);hr=.10*sin(T*.45);jaw=.05+.22*max(0,sin(T*.29))**8;if(this.wait>0){pit=.16;np=.10;ny=.55*sin(T*1.1);hy=.35*sin(T*1.1-.4)}if(this.run){pit=.22;jaw=.45;arm=.5}else if(dy<e.hit+26&&abs(rel)<1.9){const k=ss(26,14,dy-e.hit);ny=mix(ny,cl(rel*.55,-.5,.5),k);hy=mix(hy,cl(rel*.45,-.6,.6),k)}}
  if(look){const c=this.t%17,a=cl(rel,-1.1,1.1);ny=a*.5;hy=a*.45;if(c<2.6){pit=.10;hr=.42*sin(c*1.9);jaw=.05}else if(c<7.6){const k=c-2.6;pit=-.24;np=-.10;hp=.20+.07*sin(k*6.5);ny+=.32*sin(k*1.25);hy+=.10*sin(k*1.25-.5);hr=.22*sin(k*1.9);jaw=.06+.14*max(0,sin(k*3.2))**4}else if(c<11.6){const k=c-7.6,u=ss(0,.7,k)*ss(4,3.2,k);pit=.44*u;np=.16*u;hp=mix(0,.12,u);jaw=.06+.60*u*(.86+.14*sin(k*23));hy+=.16*u*sin(k*7);arm=.8*u;hr=.12*u*sin(k*9)}else{const k=c-11.6;bob=.5;pit=.06+.10*sin(k*5.2);np=.10*sin(k*5.2-.9);hp=-.12*sin(k*5.2-1.5);hr=.28*sin(k*2.6);jaw=.10+.18*max(0,sin(k*5.2));arm=.45+.35*sin(k*5.2)}}
  if(dance){const b=cos(ph*PI*2),h2=sin(ph*PI),bar_=floor(ph/16)%3,q=ph%16;bob=1;pit=.02+.13*b;np=.13*cos(ph*PI*2-.7);hp=-.20*cos(ph*PI*2-1.2);ny=.36*sin(ph*PI/2);hy=.24*sin(ph*PI/2-.5);hr=.26*h2;jaw=.10+.22*max(0,b);arm=.4+.4*b;
   if(bar_==1&&q>8){const u=ss(8,9,q)*ss(16,15.2,q);pit=mix(pit,.52+.07*b,u);np=mix(np,.20,u);hp=mix(hp,.06,u);jaw=mix(jaw,.50+.12*b,u);hy=mix(hy,.40*sin(ph*PI),u);arm=mix(arm,.9,u)}else if(bar_==2&&q<8){const u=ss(0,1,q)*ss(8,7,q);pit=mix(pit,-.26+.07*b,u);ny=mix(ny,.55*sin(ph*PI/2),u);hp=mix(hp,-.10*b,u)}}
  const sup=sw?-sw.s:0,go=cl(abs(this.v),0,1.2);
  pit=S_('pit',pit+.030*this.jolt*go,1.05,.62);ny=S_('ny',ny,.95,.55);np=S_('np',np,1.3,.5);hp=S_('hp',hp-.75*(pit-.02),1.6,.45);hy=S_('hy',hy,1.35,.5);hr=S_('hr',hr,1.2,.5);jaw=max(0,S_('jaw',jaw,3.2,.5));arm=S_('arm',arm+.10*this.jolt*go,1.9,.35);const roll=S_('roll',sup*(dance?.075:.045),1.5,.6),sway=S_('sway',sup*(dance?.055:.035),1.5,.75),dip=S_('dip',bob*(-.035-.03*cos(ph*TAU))-.03*this.jolt*max(go,bob*.4)-(sw?0:.012),2.6,.6),yaw=S_('yaw',(C.sw?-1:A.sw?1:0)*.05*go,1.3,.6);
  const tw=S_('tw',-this.tr*.45-ny*.25+sup*.07,.75,.28),tw2=S_('tw2',tw*1.2,.7,.25),tp=S_('tp',-pit*.30+.05*this.jolt*go,1.0,.3);
  // ---- put the parts there
  const M=this.M,c=cos(this.h),s=sin(this.h),mx=(A.x+C.x)*.5*.35+p.x*.65,mz=(A.z+C.z)*.5*.35+p.z*.65,q1=this._q||(this._q=new THREE.Quaternion()),eu=this._e||(this._e=new THREE.Euler(0,0,0,'YZX')),W=this._w||(this._w=new M4()),L=this._l||(this._l=new M4());
  const cx=mx+s*sway,cz=mz+c*sway,body=M[0];
  body.makeTranslation(cx+c*PIV.x,PIV.y+dip+.0,cz-s*PIV.x);eu.set(roll,this.h+yaw,pit,'YZX');body.multiply(L.makeRotationFromEuler(eu)).multiply(L.makeTranslation(-PIV.x,-PIV.y,-PIV.z));
  const jn=(b,par,at,rx,ry,rz)=>{eu.set(rx,ry,rz,'YZX');M[b].copy(M[par]).multiply(L.makeTranslation(at.x,at.y,at.z)).multiply(W.makeRotationFromEuler(eu)).multiply(L.makeTranslation(-at.x,-at.y,-at.z))};
  jn(B.nA,0,NECK,0,ny*.35,np*.35);jn(B.nB,0,NECK,0,ny*.70,np*.70);jn(B.nC,0,NECK,0,ny,np);jn(B.head,B.nC,HEAD,hr,hy,hp);jn(B.jaw,B.head,JAW,0,0,.10-jaw);
  for(const[a,h,g,o]of[[B.armR,B.handR,1,0],[B.armL,B.handL,-1,.12]]){const w=arm+.05*sin(T*2.1+o*20);jn(a,0,ELB,0,0,w*.55-.05);jn(h,a,WRI,0,0,w*.5-.1+o)}
  jn(B.t1,0,T1,0,tw*.35,tp*.4);jn(B.t2,B.t1,T2,0,tw*.35,tp*.3);jn(B.t3,B.t2,T3,0,tw2*.35,tp*.3);jn(B.t4,B.t3,T4,0,tw2*.45,tp*.3);jn(B.t5,B.t4,T5,0,tw2*.7,tp*.5);
  // the person: hips between the feet, a little lean, looks where the head looks
  const F=new V(c,0,-s),Zr=new V(s,0,c),hipY=MHIP-.012+min(0,dip)*.9;W.makeTranslation(cx-c*.0,hipY,cz);eu.set(roll*.5,this.h+yaw,-.02+pit*.22,'YZX');M[B.man].copy(W).multiply(L.makeRotationFromEuler(eu)).multiply(L.makeTranslation(0,-MHIP,0));jn(B.mhead,B.man,new V(-.01,1.55,0),0,ny*.7+hy*.3,pit*.3);
  this.foot.forEach((f,i)=>{const fh=f.h,fc=cos(fh),fs=sin(fh),r=i==0,sg=f.s;
   // the shoe, heel up as it leaves the ground
   const an=new V(f.x-fc*.0,MAN+f.y,f.z);eu.set(0,fh,f.p*.55,'YZX');M[r?B.shoR:B.shoL].makeTranslation(an.x,an.y,an.z).multiply(L.makeRotationFromEuler(eu)).multiply(L.makeTranslation(0,-MAN,-.095*sg));
   const hp_=new V(0,MHIP,.095*sg).applyMatrix4(M[B.man]),kn=bend(hp_,an,MHIP-MKN,MKN-MAN,F);
   seg(M[r?B.mtR:B.mtL],new V(0,MHIP,.095*sg),new V(.012,MKN,.095*sg),hp_,kn,Zr);seg(M[r?B.mcR:B.mcL],new V(.012,MKN,.095*sg),new V(-.005,MAN,.095*sg),kn,an,Zr);
   // the dinosaur's foot is tied to the shoe, outside it and a little ahead. Its toes hang when it is lifted
   const fw=-.03,ou=(LZ-.115)*sg,a2=new V(f.x+fc*fw+fs*ou,ANK.y+f.y*1.15+.004,f.z-fs*fw+fc*ou);eu.set(0,fh,f.p*1.0,'YZX');M[r?B.ftR:B.ftL].makeTranslation(a2.x,a2.y,a2.z).multiply(L.makeRotationFromEuler(eu)).multiply(L.makeTranslation(-ANK.x,-ANK.y,-LZ*sg));
   const h2=new V(HIP.x+.15,HIP.y+.08,LZ*sg).applyMatrix4(body),l1=HIP.distanceTo(KNE),sh=KNE.distanceTo(HOC),me=HOC.distanceTo(ANK),fold=(sh+me)*(.92-.10*min(1,f.y/.14)),k2=bend(h2,a2,l1,fold,F),ho=bend(k2,a2,sh,me,F.clone().negate());
   seg(M[r?B.thR:B.thL],z0(HIP,sg),z0(KNE,sg),h2,k2,Zr);seg(M[r?B.shR:B.shL],z0(KNE,sg),z0(HOC,sg),k2,ho,Zr);seg(M[r?B.meR:B.meL],z0(HOC,sg),z0(ANK,sg),ho,a2,Zr)});
  const u=this.U.uB.value;for(let i=0;i<NB;i++){const m=M[i].elements;for(let r=0;r<3;r++)u[i*3+r].set(m[r],m[4+r],m[8+r],m[12+r])}
  LAMPS.forEach((l,i)=>this.U.uLP.value[i].set(l[1],l[2],l[3]).applyMatrix4(M[l[0]]));return hit}
}
const z0=(p,s)=>new V(p.x,p.y,LZ*s);
// the joint between two bars of length a and b, on the side of `pole`
function bend(p,q,a,b,pole){const d=new V().subVectors(q,p);let D=d.length();d.normalize();D=cl(D,abs(a-b)+.001,(a+b)*.9995);const x=(a*a-b*b+D*D)/(2*D),h=sqrt(max(0,a*a-x*x)),n=pole.clone().addScaledVector(d,-pole.dot(d)).normalize();return p.clone().addScaledVector(d,x).addScaledVector(n,h)}
// moves a part from between a and b (as drawn) to between p and q, keeping its side towards z
const _a=new M4(),_b=new M4();function seg(m,a,b,p,q,z){const f=(o,s,e,zz)=>{const y=new V().subVectors(e,s).normalize(),x=new V().crossVectors(y,zz).normalize(),w=new V().crossVectors(x,y);return o.makeBasis(x,y,w).setPosition(s)};f(_a,a,b,new V(0,0,1)).invert();f(_b,p,q,z);m.multiplyMatrices(_b,_a)}
export const DINO_GLOW=[.10,1.15,1.0];
