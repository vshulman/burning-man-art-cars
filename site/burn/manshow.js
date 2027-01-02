// what happens when, for the Man. Order and rhythm after three videos of real burns (2025 and 2026), about 2.5 times faster
const W_=[1.3,1.25,1.15],RE=[1.3,.07,.03],GR=[.12,1.15,.25],BL=[.16,.35,1.5],GO=[1.35,.68,.16],PU=[.8,.18,1.3],GL=[1.3,1.05,.75];
export function man(){const L=[],balls=[];let s=11;const r=()=>{s=(s*16807)%2147483647;return s/2147483647},rr=(a,b)=>a+(b-a)*r(),pick=a=>a[Math.floor(r()*a.length)];
 // a comet: a bright head with a tail of sparks, and smoke behind it
 const comet=(t,p,v,o={})=>L.push({t,p,v,sp:.25,n:o.n||12,var:.07,life:o.life||2.4,trail:(o.trail||.55)*1.5,col:o.col||W_,drag:o.drag||.55,g:o.g??5,w:o.w||.10,lum:o.lum??1,smoke:o.smoke??1,tw:o.tw||0,gl:o.gl,q:o.q});
 const burst=(t,p,o={})=>L.push({t,p,v:[0,1,0],sp:o.sp||15,ball:1,n:o.n||110,life:o.life||2,trail:o.trail||.32,col:o.col||W_,drag:o.drag||1.3,g:o.g||3.6,w:o.w||.07,tw:o.tw??1,lum:o.lum??1.2,var:o.var??.3,...(o.x||{})});
 // where a star is s seconds after it left
 const at=(p,v,k,g,s)=>{const e=(1-Math.exp(-k*s))/k;return[p[0]+v[0]*e,p[1]+v[1]*e-g*(s-e)/k,p[2]+v[2]*e]};
 // a ball with a heart of another colour
 const heart=(t,p,a,b,k=1)=>{burst(t,p,{col:a,n:90,sp:19*k,trail:.26,life:1.9,drag:1.7,var:.06,w:.085,lum:1.6});burst(t+.03,p,{col:b,n:34,sp:8*k,trail:.16,life:1.6,drag:1.7,var:.12,w:.10,lum:1})};
 // a flat ring round a small ball
 const ring=(t,p,a,b,k=1)=>{const u=rr(-.75,.75),w=rr(-.5,.5),l=Math.hypot(u,1,w);burst(t,p,{col:a,n:46,sp:19*k,trail:.24,life:1.8,drag:1.6,var:.02,w:.09,lum:2,x:{ring:[u/l,1/l,w/l]}});burst(t,p,{col:b,n:34,sp:8*k,trail:.2,life:1.5,drag:1.5,var:.15,w:.075})};
 // crossette: a few thick stars fly out, and each breaks into a cross
 const cross=(t,p,c,k=1)=>{for(let i=0;i<9;i++){const a=i*2.4,y=1-2*(i+.5)/9,q=Math.sqrt(1-y*y),v=[Math.cos(a)*q*21*k,y*21*k,Math.sin(a)*q*21*k];L.push({t,p,v,sp:.1,n:1,var:0,life:.78,trail:.4,col:GL,drag:1.1,g:3.5,w:.10,gl:1,lum:12});const e=at(p,v,1.1,3.5,.74),b=i*.9;L.push({t:t+.74+rr(-.03,.03),p:e,v:[0,0,0],sp:0,n:0,life:.1,trail:.1,col:c,glow:9,lum:0});for(let j=0;j<4;j++){const z=b+j*1.5708;L.push({t:t+.76,p:e,v:[Math.cos(z)*11*k,Math.sin(z)*11*k,rr(-3,3)],sp:.1,n:1,var:0,life:.95,trail:.30,col:c,drag:1.9,g:3,w:.085,lum:8})}}};
 // palm: few thick arms that bend down, all glitter
 const palm=(t,p,k=1,c=GO,n=15)=>{burst(t,p,{col:c,n,sp:19*k,trail:1.5,life:2.3,drag:1.0,g:5.5,var:.25,w:.12,lum:7,x:{gl:1}})};
 // a shell of small horsetails: brushes of white gold that point away from its middle and hang (after the 2026 burn)
 const tails=(t,p,k=1)=>{for(let i=0;i<8;i++){const a=i/8*6.283+rr(-.25,.25),y=rr(-.1,.6),d=[Math.cos(a)*.9,y,Math.sin(a)*.6],q=p.map((v,j)=>v+d[j]*10*k);L.push({t:t+.25+rr(0,.35),p:q,v:[0,1.5,0],cone:[.34,...d],sp:13*k,n:20,life:1.15,trail:.75,col:[1.5,1.15,.62],drag:1.9,g:7,w:.06,gl:1,lum:2,var:.5})}};
 // mine: everything leaves the ground at once in a tall brush of two colours, each star with its thin trail (after the 2026 burn). The whole sky and all smoke take its colour
 const mine=(t,x,z,a,b,o={})=>{L.push({t,p:[x,.6,z],v:[0,1,0],cone:[o.wide||.42,o.lean||0,1,0],sp:o.v||46,n:o.n||190,life:o.life||2.4,trail:o.trail||.55,col:a,col2:b,drag:1.15,g:4.2,w:.06,tw:o.tw??1,lum:o.lum??2.6,var:.75,q:1});L.push({t:t+.05,p:[x,.5,z],v:[rr(-4,4),5,rr(-3,3)],sp:0,n:0,life:2,trail:.1,col:W_,lum:0,drag:.6,g:0,smoke:2})};

 // a few single shells very high while the arms go up
 for(const[t,x,z]of[[1.6,-14,-12],[3.4,18,-20],[5.2,2,-26]]){comet(t,[x,1,z],[0,44,0],{life:1.5,smoke:0,lum:1});burst(t+1.5,[x,46,z],{col:pick([GO,W_,RE]),n:140,sp:17})}
 // while the Man still stands there, lit and with its arms up: shells many times its size, gold inside, turning red or green towards the tips (after a photograph)
 const great=(t,p,k,o={})=>{comet(t-1.35,[p[0]*.6,1,p[2]],[p[0]*.3,p[1]*1.02,0],{life:1.35,smoke:0,lum:.6,w:.07});burst(t,p,{col:[1.5,.95,.34],n:230,sp:44,drag:1.25,g:3.4,life:2.5,trail:1.15,w:.055,tw:k*2,lum:.5,var:.5,...o})};
 great(8.9,[-15,40,-20],2,{col:[1.45,1.1,.45]});great(9.9,[13,35,-22],1);great(12.3,[17,43,-24],1);
 // streaks cross from the ground, red flares low
 for(let i=0;i<30;i++){const x=rr(-34,34),z=rr(-22,10);comet(7+i*.19+rr(0,.15),[x,.6,z],[rr(-6,6)-x*.05,rr(20,31),rr(-3,3)],{col:i%6==0?RE:i%9==4?GR:W_,life:rr(1.9,2.7),smoke:1.1})}
 for(const x of[-27,-14,15,29])L.push({t:7.4+r(),jet:7,p:[x,.4,rr(-12,6)],v:[0,3,0],sp:1.3,n:260,life:.9,trail:.1,col:RE,drag:1,g:4,w:.05,lum:.10});
 // two tall brushes behind the Man, red with green, and a palm over it
 mine(11.7,-9,-14,RE,GR,{lean:-.18});mine(11.95,9,-14,RE,GR,{lean:.18});palm(10.4,[-24,38,-20],.9);tails(13.1,[14,40,-20],1.1);
 // white sparks down along the body
 for(let k=0;k<5;k++)L.push({t:11.2+k*.25,jet:4,p:[rr(-.6,.6),18.2-k*2.2,.3],v:[0,1.5,0],sp:3.4,n:330,life:1.2,trail:.14,col:[2.3,2.1,1.9],drag:.9,g:7,w:.045,tw:1,lum:.07});
 // the fan: slow white comets out of the foot of the Man, their smoke stays
 const fan=(t,n,v,z,o)=>{for(let i=0;i<n;i++){const a=-1.35+2.7*(i+.5)/n+rr(-.05,.05);comet(t+Math.abs(i-n/2)*.035+rr(0,.1),[Math.sin(a)*3.4,2.2,z],[Math.sin(a)*v*rr(.92,1.1),Math.cos(a)*v*rr(.95,1.1)+3,rr(-4,4)],{life:rr(2.9,3.7),n:10,w:.10,trail:1.1,drag:.42,g:2.6,smoke:.95,lum:.45,gl:1,...o})}};
 fan(15.2,22,23,2.5);
 // one huge ball of fire swallows the Man. Made by the gas itself (see stores), with two smaller flashes at its foot
 balls.push({t:20.75,p:[.4,4.5,.2],R:9.4,up:5.8,life:7.5},{t:20.9,p:[-4.6,1.2,3.2],R:3.2,up:4.5,life:3.6},{t:21.0,p:[4.4,1.2,-3],R:3.,up:4.5,life:3.4});
 // a curtain of coloured streaks all around, and rows of three balls in colours
 for(let i=0;i<64;i++){const a=rr(0,6.283),d=rr(25,33),c=[W_,W_,GL,RE,GR,PU][i%6];comet(29+i*.155+rr(0,.2),[Math.cos(a)*d,.6,Math.sin(a)*d],[rr(-3.5,3.5),rr(19,33),rr(-3.5,3.5)],{col:c,life:rr(1.8,2.8),n:12,trail:.85,w:.085,smoke:i%2?.8:0,lum:1.6,tw:i%3==0?1:0,gl:i%6<3?1:0})}
 // as in the video: pale blue, pale yellow, gold, pale pink. Each stands on the ground at first; no two alike
 [[30.5,[1.0,1.15,1.75],.62],[33.,[1.35,1.45,.75],.55],[35.4,[1.7,1.0,1.05],.5]].forEach(([t,c,ti],k)=>{for(const[x,z,R,d,u]of[[[-26,-20,4.9,.1,4.4],[11,-25,3.5,.5,5.2],[25,-21,4.1,.0,4.0]],[[-17,-24,3.3,.6,5.],[14,-20,4.7,.0,4.6],[30,-26,3.9,.35,5.8]],[[-29,-23,3.9,.3,5.2],[-12,-27,3.2,.75,6.],[22,-20,5.0,.0,4.3]]][k])balls.push({t:t+d,p:[x,.5,z],R,up:u,life:3.6+R*.3,col:c,tint:ti})});
 // fans from the ground on both sides, sweeping
 for(const t0 of[39.5,42.3])for(const sd of[-1,1])for(let i=0;i<15;i++){const k=i/14,a=sd*(1.15-2.0*k);comet(t0+k*1.7,[sd*26,.6,-6],[Math.sin(a)*25,Math.cos(a)*25+4,rr(-3,1)],{life:rr(1.9,2.5),n:10,trail:.9,w:.10,smoke:.9,lum:.5,gl:1})}
 tails(40.6,[-22,42,-22],1.1);tails(41.5,[20,47,-24],1.2);tails(43.2,[-2,54,-28],1.25);
 // one of each kind, so that no two look alike: hearts, rings, crosses, palms
 heart(43.3,[-27,46,-18],RE,GL);ring(44.1,[16,52,-24],BL,GL);cross(50.1,[-4,37,-22],GR);heart(50.6,[30,31,-20],PU,GO);palm(51.1,[-18,41,-26],1.0);ring(51.6,[4,31,-20],RE,GR);cross(52.1,[24,41,-26],RE);heart(52.6,[-30,37,-22],GR,RE,1.05);ring(53.1,[-10,43,-26],PU,GO,1.05);tails(53.8,[18,35,-22],1.15);cross(54.4,[-22,31,-18],GO);
 fan(50.5,20,21,2.5,{col:GL});
 // four balls of gold in a row
 for(const[t,x,z,R,u]of[[53.5,-27,-12,5.6,4.4],[54.05,-12,-19,4.2,5.6],[53.7,15,-9,6.2,4.1],[54.5,28,-17,4.8,5.2]]){balls.push({t,p:[x,.5,z],R,up:u,life:5.4});/* blue-white sparks trickle out of them */L.push({t:t+.7,jet:2.6,p:[x,R*1.2,z],v:[0,2.5,0],sp:.9,n:260,life:1.5,trail:.07,col:[1.1,1.25,1.9],drag:.8,g:6,w:.04,tw:1,lum:.03,smoke:0})}
 // the finale: streaks all along the ground, then a barrage of white flashes, and everything at once
 for(let i=0;i<110;i++){const x=rr(-40,40);comet(57+i*.105,[x,.6,rr(-26,-8)],[rr(-5,5),rr(22,38),rr(-3,3)],{col:[W_,GL,GO,W_,RE,W_,BL,GR][i%8],life:rr(1.5,2.3),n:8,trail:.8,w:.085,gl:i%8<4?1:0,smoke:i%4==0?.8:0,lum:1.2})}
 // a wall of red, then one of green: for a moment smoke, ground and crowd have that one colour
 for(let i=0;i<6;i++)mine(58.6+i*.16,-35+i*14,-18,RE,i%2?RE:GL,{n:150,lean:(i-2.5)*.09,lum:3.2,tw:i%2});for(let i=0;i<6;i++)mine(62.2+i*.16,35-i*14,-20,GR,i%2?GR:GO,{n:150,lean:(2.5-i)*.09,lum:3.2,tw:i%2});
 for(let i=0;i<26;i++){const t=59+i*.36,p=[rr(-36,36),rr(36,64),rr(-32,-6)],c=[W_,RE,GO,GR,BL,PU][i%6],d=[GL,GO,RE,PU,W_,GR][i%6];i%5==0?heart(t,p,c,d,1.05):i%5==1?ring(t,p,c,d,1.05):i%5==2?cross(t,p,c,1.05):i%5==3?palm(t,p,.9,GL):burst(t,p,{col:c,n:130,sp:rr(14,20),life:rr(1.8,2.5),trail:.4,tw:1,w:.075,lum:1.6})}
 for(const[t,x,y,k]of[[60.2,-20,44,1],[62.3,18,50,2],[64.2,-6,56,1],[66.,24,42,1],[67.4,-26,50,2]])great(t,[x,y,-24],k,{lum:.9});
 for(let i=0;i<46;i++){const t=60.5+Math.pow(i/46,.8)*8.4,p=[rr(-30,30),rr(26,52),rr(-26,-2)];L.push({t,p,v:[0,0,0],sp:1,n:1,life:.16,trail:.02,col:[9,9,9.6],drag:1,g:0,w:1.15,lum:330});burst(t+.02,p,{col:W_,n:46,sp:22,life:.6,trail:.16,tw:1,w:.06,lum:3,drag:3})}
 balls.push({t:66.6,p:[-15,1,4],R:7.6,up:5.5,life:6.5},{t:66.9,p:[15,1,4],R:7.6,up:5.5,life:6.5});
 // what the mortars leave on the ground: thick smoke that rolls outwards and hangs around the Man's feet
 {const puff=(t,x,z,k=1)=>{const a=Math.atan2(z,x)+rr(-.7,.7),d=Math.hypot(x,z),q=Math.max(1,(z>-4?17:12)/Math.max(d,1));/* never in front of the Man's own fire */L.push({t,p:[x*q,.5,z*q],v:[Math.cos(a)*rr(4,9),rr(.5,1.6),Math.sin(a)*rr(4,9)],sp:0,n:0,life:rr(1.6,2.6),trail:.1,col:W_,lum:0,drag:.5,g:-.1,smoke:rr(1.5,2.5)*k})};
  for(let i=0;i<22;i++)puff(7.2+i*.3,rr(-30,30),rr(-20,8));for(let i=0;i<12;i++)puff(15+i*.1,rr(-7,7),rr(-5,5),1.1);
  for(let i=0;i<26;i++)puff(29+i*.4,rr(-32,32),rr(-28,0));for(let i=0;i<14;i++)puff(39.6+i*.3,(i%2?1:-1)*rr(20,30),rr(-10,0));for(let i=0;i<12;i++)puff(50.4+i*.1,rr(-7,7),rr(-5,5),1.1);for(let i=0;i<34;i++)puff(57+i*.36,rr(-36,36),rr(-24,-6))}
 // the last golden willows
 for(let i=0;i<7;i++)burst(69.6+i*.16,[-36+i*12,56+(i%2)*7,-16],{col:GO,n:130,sp:18,life:3.9,trail:1.7,drag:.85,g:3.2,w:.075,tw:0,lum:2.2,x:{gl:1}});
 for(const b of balls){const c=b.tint?b.col.map(x=>x*.8):[1.2,.5,.10];L.push({t:b.t,p:[b.p[0],b.p[1]+b.R*.6,b.p[2]],v:[0,b.up*1.5,0],sp:0,n:0,glow:b.R*b.R*4,life:b.life*.7,trail:.1,col:c})}
 L.push({t:21.2,p:[0,11,0],v:[0,9,0],sp:0,n:0,glow:450,life:3,trail:.1,col:[1.2,.55,.12]});
 return{shells:L,balls}}
// the stretch in which the figure burns by itself, after the fireworks and until it falls
const calm=t=>Math.min(1,Math.max(0,(t-70)/8))*(1-Math.min(1,Math.max(0,(t-104)/6)));
export const MAN={file:['burn/man.json','burn/man.bin'],size:[26,46,25],min:[-13,0,-12.5],rear:-99,body:[7.5,.55,76,84,/* legs, arms, trunk */[.9,.4,.06]],up:5.5,make:man,fall:107.5,
 anc:(x,y,z)=>y>15.5?5:y>11.5?4:y>7.2?3:y>3.6?2:x>0?1:0,
 // later the flames get shorter, and the figure stands free above them until it falls
 cool:t=>{const k=Math.min(1,Math.max(0,(t-70)/10));return 5.5-17*k*k*(3-2*k)},
 look:t=>{const s=(a,b)=>{const k=Math.min(1,Math.max(0,(t-a)/(b-a)));return k*k*(3-2*k)};return .55-.40*s(30,48)-.125*s(66,80)},
 // stacks of wood under the Man, fuel on its body, then the big ball of fire
 stores:[[0,2,0,2.3,11.6,77,2.1],[0,4.2,0,2.2,14,78,1.5],[0,6.4,0,2.0,23,76,1.0],[1.2,2,1.8,2.0,54,150,1.3],[-1.5,2,-1.5,2.0,56,150,1.3],[0,1.7,3.6,1.6,62,138,1.0],[0,1.7,-3.8,1.6,64,138,1.0],
  [0,18,0,.5,10.6,30,.30],[-.9,8.6,0,.35,20.5,88,.22],[.9,8.6,0,.35,20.5,88,.22],[0,13,0,.7,24,80,.45],[0,16,0,.9,27,78,.35],
  [0,4.5,0,3.2,20.6,21.7,16,.55,.15,.5],[0,8.5,0,2.6,20.8,21.9,13,.55,.15,.5]],
 cheer:[[3.5,3,.9],[9,3,.7],[15.5,2,1.1],[21.3,2.5,1.5],[31,5,.8],[41,3,.9],[55,2,1.1],[64,6,1.4],[71,3,1.3],[96,2,1],[107.5,4,1.6]],
 haze:t=>.6-.58*calm(t),
 // the camera is set for the white flames now: no veil of light around them, a black sky
 glow:t=>1-.9*calm(t),
 // once the big fire under it has sunk, smoke rolls off the burning figure to one side and glows in its light (after a photograph)
 lit:t=>1*Math.min(1,Math.max(0,(t-72)/7))*(1-Math.min(1,Math.max(0,(t-104)/3.5))),
 limbs:[[[-1.15,6.9,0],[-.62,12,0],1,.13,1.25,1],[[1.15,6.9,0],[.62,12,0],1,.13,1.25,1],[[-1.35,16.1,0],[-2.15,11.5,0],3,.15,1.4,1,103.3],[[1.35,16.1,0],[2.15,11.5,0],4,.15,1.4,1,95],[[0,11.9,0],[0,13.6,0],2,.26,1.1,.8]],
 smoke:t=>{const k=calm(t);return[1+k*1.6,1+k*-.1,1+k*1.]},
 blow:t=>[calm(t),-4,-2.5],
 /* from high up at night the eye opens: more of the moonlight */expo:t=>t<-21.9?2.3:1,ring:{r0:40,dr:30,solid:37,hide:74,gap:2.9,pw:1.9},folk:1700,mass:6000,folkLite:650,led:.24};
