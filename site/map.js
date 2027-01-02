// The map while driving: 12:00 is at the top, as on the city's own maps. Small shows the city and where you are; a click makes it large, with names.
// To put something new on it, push {k:'camp' or 'art', x, z, n:'Name'} onto world.places. Anything without a name gets a dot only.
import {CITY_R,at} from './world.js';
const TAU=Math.PI*2,INK='#fbf1e2',HOT='#ff6a2b',EDGE=CITY_R+170,F="'Barlow Condensed',sans-serif";
const COL={man:'#ffd9a0',temple:'#ffd9a0',camp:'#ff8fc0',art:'#7fd6ff',dino:'#35f5d8'};
export function makeMap(root,places,tap){let hit=[];
 const cv=document.createElement('canvas'),g=cv.getContext('2d'),base=document.createElement('canvas');root.append(cv);
 let big=false,W=0,dp=1,due=0,key='',view=0,mid=0;
 const size=()=>{const w=root.clientWidth,d=Math.min(devicePixelRatio||1,2);if(w==W&&d==dp)return;W=w;dp=d;cv.width=cv.height=base.width=base.height=Math.round(w*d);key=''};
 const ang=c=>c/12*TAU-Math.PI/2;
 // the parts that never move
 function city(k){const b=base.getContext('2d'),m=W/2,R=r=>r*k;b.setTransform(dp,0,0,dp,0,0);b.clearRect(0,0,W,W);b.translate(m,m-mid*k);
  b.lineCap='butt';b.strokeStyle='#c9a07a5c';b.lineWidth=R(EDGE-CITY_R);b.beginPath();b.arc(0,0,R((EDGE+CITY_R)/2),ang(2),ang(10));b.stroke();
  // streets are cut out of the city: the clock streets at the half hours, and rings
  b.globalCompositeOperation='destination-out';b.strokeStyle='#000';b.lineWidth=big?2:1;for(let c=2.5;c<10;c+=big?.5:1){const p=at(c>9.9?10:c,1);b.beginPath();b.moveTo(p.x*R(CITY_R-2),p.z*R(CITY_R-2));b.lineTo(p.x*R(EDGE+4),p.z*R(EDGE+4));b.stroke()}
  if(big)for(let r=CITY_R+42;r<EDGE-10;r+=43){b.beginPath();b.arc(0,0,R(r),ang(2),ang(10));b.stroke()}b.globalCompositeOperation='source-over';
  b.strokeStyle='#ffc98f';b.lineWidth=big?2:1.5;b.beginPath();b.arc(0,0,R(CITY_R),ang(2),ang(10));b.stroke();
  // the lamplit promenades
  b.strokeStyle='#fbf1e233';b.lineWidth=1;b.setLineDash([2,3]);for(const[c,a]of[[12,CITY_R],[3,CITY_R],[6,CITY_R],[9,CITY_R]]){const p=at(c,1);b.beginPath();b.moveTo(0,0);b.lineTo(p.x*R(a),p.z*R(a));b.stroke()}b.setLineDash([]);
  if(big){b.fillStyle='#fbf1e2c0';b.font='600 14px '+F;b.textAlign='center';b.textBaseline='middle';for(let c=2;c<=10;c++){const p=at(c,R(EDGE)+13);b.fillText(c+':00',p.x,p.z)}}}
 const dot=(x,y,r,c)=>{g.fillStyle=c;g.beginPath();g.arc(x,y,r,0,TAU);g.fill()};
 function draw(me,cars,to){size();if(!W)return;const m=W/2,top=big?Math.max(EDGE,...places.map(p=>25-p.z)):0;mid=big?(EDGE-top)/2:0;const far=Math.hypot(me.x,me.z-mid)+70,want=Math.max(big?(EDGE+top)/2*(m-2)/Math.max(40,m-34):EDGE+20,far);view+=(want-view)*(view&&Math.abs(want-view)>1?.2:1);
  const k=(m-2)/view,id=W+'|'+big+'|'+mid+'|'+k.toFixed(4);if(id!=key){key=id;city(k)}
  g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,cv.width,cv.height);g.drawImage(base,0,0);g.setTransform(dp,0,0,dp,m*dp,(m-mid*k)*dp);
  const s=big?1.7:1;
  for(const p of places){if(p.k=='lone')continue;const x=p.x*k,y=p.z*k,c=p.temple?COL.temple:COL[p.k]||INK;if(p.k=='man'||p.temple){const q=3.6*s;g.fillStyle=c;g.beginPath();if(p.k=='man'){g.moveTo(x,y-q);g.lineTo(x+q,y);g.lineTo(x,y+q);g.lineTo(x-q,y)}else{g.moveTo(x,y-q);g.lineTo(x+q,y+q*.8);g.lineTo(x-q,y+q*.8)}g.fill()}else dot(x,y,1.9*s,c)}
  if(to){const x=to.x*k,y=to.z*k;g.strokeStyle=HOT;g.lineWidth=big?2:1.5;g.setLineDash([3,4]);g.beginPath();g.moveTo(me.x*k,me.z*k);g.lineTo(x,y);g.stroke();g.setLineDash([]);dot(x,y,2.6*s,HOT);g.lineWidth=big?2.5:2;g.beginPath();g.arc(x,y,(W<90?4.5:6)*s,0,TAU);g.stroke()}
  // the other cars, on top of the places. The big sound cars stand out
  for(const c of cars)if(!c.col)dot(c.x*k,c.z*k,(c.music?2.4:1.7)*s*(W<90?.8:1),c.music?'#ffd24a':'#fbf1e2');
  for(const c of cars)if(c.col){const r=(W<90?3:3.8)*s;dot(c.x*k,c.z*k,r+1.3,'#140b07');dot(c.x*k,c.z*k,r,c.col)}
  const X=me.x*k,Y=me.z*k;
  // names: the nearest places first, and only where there is room
  if(big){hit=[];g.font='600 15px '+F;g.textBaseline='middle';g.lineJoin='round';const used=[[X-9,Y-9,X+9,Y+9]];for(let c=2;c<=10;c++){const p=at(c,EDGE*k+13);used.push([p.x-14,p.z-7,p.x+14,p.z+7])}for(const p of places.filter(p=>p.n&&p.k!='lone').sort((a,b)=>!!to&&(b.n==to.n)-(a.n==to.n)||(b.k=='man'||!!b.temple)-(a.k=='man'||!!a.temple)||Math.hypot(a.x-me.x,a.z-me.z)-Math.hypot(b.x-me.x,b.z-me.z))){const w=g.measureText(p.n).width,x=p.x*k,y=p.z*k;
    for(const[a,b]of[[x+10,y],[x-10-w,y],[x-w/2,y-15],[x-w/2,y+16]]){const q=[a-2,b-8,a+w+2,b+8];if(q[0]<-m+2||q[2]>m-2||q[1]<mid*k-m||q[3]>mid*k+m||used.some(u=>q[0]<u[2]&&q[2]>u[0]&&q[1]<u[3]&&q[3]>u[1]))continue;used.push(q);hit.push({p,q});g.textAlign='left';g.strokeStyle='#1a100be0';g.lineWidth=4;g.strokeText(p.n,a,b);g.fillStyle=INK;g.fillText(p.n,a,b);break}}}
  g.save();g.translate(X,Y);g.rotate(-me.h);const q=big?9:6.5;g.beginPath();g.moveTo(q,0);g.lineTo(-q*.75,q*.68);g.lineTo(-q*.35,0);g.lineTo(-q*.75,-q*.68);g.closePath();g.strokeStyle='#1a100b';g.lineWidth=3;g.lineJoin='round';g.stroke();g.fillStyle=me.col||HOT;g.fill();g.restore()}
 document.fonts?.load('600 15px '+F).then(()=>key='').catch(()=>{});
 const set=v=>{big=v;view=0;due=0;root.classList.toggle('big',v);root.setAttribute('aria-expanded',v);root.setAttribute('aria-label',v?'Make the map smaller':'Map. Make it larger')};
 root.onclick=e=>{if(big&&tap&&e.detail){const r=cv.getBoundingClientRect(),m=W/2,x=(e.clientX-r.left)*W/r.width-m,y=(e.clientY-r.top)*W/r.height-m+mid*(m-2)/view,k=(m-2)/view;let b=hit.find(h=>x>h.q[0]-3&&x<h.q[2]+3&&y>h.q[1]-3&&y<h.q[3]+3)?.p,d=18;if(!b)for(const p of places){if(!p.n)continue;const q=Math.hypot(p.x*k-x,p.z*k-y);if(q<d){d=q;b=p}}if(b&&tap(b)){set(false);return}}set(!big);if(big)tap?.(null)};set(false);
 // ten times a second is plenty
 return{set,tick(dt,me,cars,to){if((due-=dt)>0)return;due=.1;draw(me,cars(),to)}}}
