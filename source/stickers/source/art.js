// Each sticker is drawn once. S(tag,geometry,{f,s,w,m:[foil,height,angle]}) gives two layers: what is printed, and how the foil behaves.
// foil 0 = plain print, 1 = bare foil under the ink. height = embossing. angle 0..1 = which way that bit of foil is brushed (half a turn).
const R=(s=>()=>((s=Math.imul(s^s>>>15,s|1),s^=s+Math.imul(s^s>>>7,s|61),(s^s>>>14)>>>0)/4294967296))(77);
const pt=(a,r,x=0,y=0)=>[x+Math.cos(a)*r,y+Math.sin(a)*r],f1=n=>n.toFixed(1),poly=p=>'M'+p.map(q=>f1(q[0])+' '+f1(q[1])).join('L')+'Z';
const bez=(p,t)=>{let q=p;while(q.length>1)q=q.slice(1).map((b,i)=>[q[i][0]+(b[0]-q[i][0])*t,q[i][1]+(b[1]-q[i][1])*t]);return q[0]};
const TAU=Math.PI*2,mod=x=>((x%1)+1)%1;
function sheet(){const C=[],D=[];return{C,D,
 S(tag,g,{f,s,w=0,m=[0,.5,0],o},txt){const d=`rgb(${m.map(v=>Math.round(v*255)).join()})`,j=`stroke-linejoin="round" stroke-linecap="round"`;
  C.push(`<${tag} ${g} fill="${f||'none'}" ${s?`stroke="${s}" stroke-width="${w}"`:''} ${j} ${o?`opacity="${o}"`:''}${txt!=null?'>'+txt+`</${tag}>`:'/>'}`);
  if(o==null||o>.45)D.push(`<${tag} ${g} fill="${f?d:'none'}" ${s?`stroke="${d}" stroke-width="${w}"`:''} ${j}${txt!=null?'>'+txt+`</${tag}>`:'/>'}`)},
 raw(t){C.push(t);D.push(t)}}}
const star=(x,y,r,k=.28,n=4,a=-Math.PI/2)=>poly([...Array(n*2)].map((_,i)=>pt(a+i*Math.PI/n,i%2?r*k:r,x,y)));
let arcN=0;
function arcText(h,txt,r,top,font,size,paint,gap=0,cy=0){const id='arc'+arcN++,so=top&&gap<0?37:50;gap=Math.abs(gap);h.raw(top?`<path id="${id}" d="M${-r} ${cy}A${r} ${r} 0 0 1 ${r} ${cy}" fill="none"/>`:`<path id="${id}" d="M${-r} ${cy}A${r} ${r} 0 0 0 ${r} ${cy}" fill="none"/>`);
 h.S('text',`font-family="${font}" font-size="${size}" letter-spacing="${gap}" text-anchor="middle"`,paint,`<textPath href="#${id}" startOffset="${so}%">${txt}</textPath>`)}

const DRAW={
mariposa(h){const{S}=h;S('circle','r="470"',{f:'#f6f3ea',m:[0,.35,0]});S('circle','r="440"',{f:'#0b0a12',m:[.16,.3,.1]});
 for(let i=0;i<90;i++){const a=R()*TAU,r=Math.sqrt(R())*425,p=pt(a,r);S('circle',`cx="${f1(p[0])}" cy="${f1(p[1])}" r="${f1(1+R()*2.4)}"`,{f:'#b9b4d8',m:[1,.5,R()]})}
 const wing=(lead,trail,n,h0,h1)=>{for(const k of[1,-1]){const A=[],B=[];for(let i=0;i<=n;i++){const t=i/n;A.push(bez(lead,t));B.push(bez(trail,t))}const X=p=>[p[0]*k,p[1]];
   for(let i=0;i<n;i++){const t=i/n,q=[A[i],A[i+1],B[i+1],B[i]].map(X),hu=h0+(h1-h0)*t,an=Math.atan2(B[i][1]-A[i][1],(B[i][0]-A[i][0])*k)/Math.PI;
    S('path',`d="${poly(q)}"`,{f:`hsl(${hu},88%,${24+14*Math.sin(t*3.14)}%)`,m:[.85,.42,mod(an+.5)],o:.62});}
   for(let i=0;i<=n;i++){const t=i/n,a=X(A[i]),b=X(B[i]),hu=h0+(h1-h0)*t,an=Math.atan2(b[1]-a[1],b[0]-a[0])/Math.PI;
    S('path',`d="M${f1(a[0])} ${f1(a[1])}L${f1(b[0])} ${f1(b[1])}"`,{s:`hsl(${hu},95%,66%)`,w:3.2,m:[1,.75,mod(an+.5)]})}
   const o=[...A,...B.slice().reverse()].map(X);S('path',`d="M${A.map(X).map(p=>p.map(f1).join(' ')).join('L')}"`,{s:'#fff3cf',w:7,m:[1,.95,.2]});S('path',`d="M${B.map(X).map(p=>p.map(f1).join(' ')).join('L')}"`,{s:'#fff3cf',w:7,m:[1,.95,.7]});
   for(let i=0;i<=n;i+=1)for(const q of[A[i],B[i]]){const p=X(q);S('circle',`cx="${f1(p[0])}" cy="${f1(p[1])}" r="5.5"`,{f:'#fff',m:[1,1,R()]})}}};
 wing([[20,-60],[70,-190],[250,-290],[385,-235]],[[20,40],[170,70],[380,60],[385,-235]],30,48,-60);
 wing([[18,60],[150,70],[290,60],[330,110]],[[14,150],[80,410],[330,390],[330,110]],26,300,160);
 S('path','d="M0 -120C26 -90 22 60 12 200C8 240 -8 240 -12 200C-22 60 -26 -90 0 -120Z"',{f:'#f8e3a0',s:'#0b0a12',w:5,m:[1,1,.5]});
 for(const k of[1,-1]){S('path',`d="M${k*6} -115C${k*20} -190 ${k*50} -220 ${k*84} -226"`,{s:'#f8e3a0',w:6,m:[1,.9,.3]});S('circle',`cx="${k*86}" cy="-226" r="9"`,{f:'#fff',m:[1,1,.3]})}
 S('text','y="-318" font-family="Limelight" font-size="76" letter-spacing="10" text-anchor="middle"',{f:'#fff6dc',m:[.9,.85,.25]},'MARIPOSA')},

naga(h){const{S}=h;const cl=[[40,350],[470,300],[330,-250],[70,-140]],N=46,ax=t=>{const p=bez(cl,t),q=bez(cl,Math.min(1,t+.01)),o=bez(cl,Math.max(0,t-.01)),a=Math.atan2(q[1]-o[1],q[0]-o[0]);return{p,a,r:74-26*t}};
 const spikes=[];for(let i=2;i<19;i++){const t=i/20,{p,a,r}=ax(t),n=[Math.sin(a),-Math.cos(a)].map(v=>-v),L=r+34+12*Math.sin(i*2.1);const b1=ax(t-.03),b2=ax(t+.025);spikes.push([[b1.p[0]+n[0]*b1.r*.8,b1.p[1]+n[1]*b1.r*.8],[p[0]+n[0]*L-Math.cos(a)*26,p[1]+n[1]*L-Math.sin(a)*26],[b2.p[0]+n[0]*b2.r*.8,b2.p[1]+n[1]*b2.r*.8]])}
 // die-cut edge
 S('circle','cy="10" r="462"',{f:'#f7f4ec',m:[0,.35,0]});for(const s of spikes)S('path',`d="${poly(s)}"`,{f:'#f7f4ec',s:'#f7f4ec',w:56,m:[0,.35,0]});
 S('circle','cy="10" r="432"',{f:'#2b1f5c',m:[.35,.45,.4]});
 // the sea of night: rings of pearl around the moon
 h.raw('<clipPath id="sea"><circle cy="22" r="338"/></clipPath><g clip-path="url(#sea)">');
 for(let i=14;i>=0;i--){const t=i/14;S('circle',`cx="-60" cy="-90" r="${f1(70+t*520)}"`,{f:`hsl(${178+t*52},${70-t*8}%,${66-t*42}%)`,m:[.7,.4+.12*(i%2),mod(t*1.3)]})}
 S('circle','cx="-60" cy="-90" r="74"',{f:'#fff4cd',m:[1,.8,.1]});
 // the sunken ship
 const P='#1f174a',ship=(d,o={})=>S('path',`d="${d}"`,{f:P,m:[.1,.6,.1],...o});
 h.raw('<g transform="translate(-150 190) rotate(-14)">');
 ship('M-230 -10C-210 -40 -222 -96 -232 -140L-120 -128L-112 -74L90 -58L190 -96C170 -20 120 60 60 110L-190 110Z');
 for(let i=0;i<7;i++)S('rect',`x="${-170+i*38}" y="-40" width="17" height="20" rx="3"`,{f:'#ffb52e',m:[1,.3,.2+i*.09]});
 S('path','d="M-210 0C-100 24 60 20 140 -30M-204 36C-90 60 50 50 108 14"',{s:'#4a3a92',w:5,m:[.8,.75,.05]});
 ship('M-8 -62L-4 -330L8 -330L10 -62Z');ship('M-136 -130L-130 -300L-122 -300L-116 -130Z');
 S('path','d="M6 -322C90 -300 118 -230 96 -150C70 -170 40 -160 12 -168C34 -210 34 -270 6 -322Z"',{f:'#efe3c2',s:P,w:5,m:[.35,.7,.55]});S('path','d="M6 -158C80 -150 112 -120 100 -78C70 -92 40 -86 12 -90Z"',{f:'#d8c79c',s:P,w:5,m:[.35,.7,.6]});
 S('path','d="M-122 -292C-60 -270 -46 -220 -62 -166C-84 -180 -104 -174 -118 -178Z"',{f:'#d8c79c',s:P,w:5,m:[.35,.7,.5]});
 ship('M-26 -330H30L22 -362H-18Z');S('path','d="M2 -362V-400L-70 -388L-40 -376L-76 -362L2 -370"',{f:'#ff5a3c',s:P,w:4,m:[.6,.7,.3]});
 S('path','d="M190 -96L300 -150M190 -96L6 -320M-126 -296L-232 -140"',{s:P,w:6,m:[0,.6,0]});h.raw('</g>');
 // dust and treasure
 for(const[y,c,k]of[[226,'#c9721d',.1],[258,'#ef9a26',.5],[296,'#ffbf3f',.9]])S('path',`d="M-400 ${y}C-250 ${y-26} -140 ${y+24} 10 ${y}S260 ${y-22} 400 ${y+4}V460H-400Z"`,{f:c,m:[.55,.55,k]});
 for(let i=0;i<34;i++){const x=-250+R()*430,y=262+R()*76;S('ellipse',`cx="${f1(x)}" cy="${f1(y)}" rx="9" ry="6"`,{f:'#ffe48a',s:'#8a4a0c',w:2,m:[1,.9,R()]})}
 for(const[x,y,r]of[[-190,-190,20],[60,-250,26],[-10,-210,13],[-236,-90,12],[120,-210,13],[170,-236,16]])S('path',`d="${star(x,y,r)}"`,{f:'#ffd257',m:[1,.9,R()]});
 h.raw('</g>');S('circle','cy="22" r="340"',{s:'#ffc64a',w:9,m:[1,1,.3]});S('circle','cy="10" r="430"',{s:'#ffc64a',w:7,m:[1,1,.8]});
 arcText(h,'NAGA &amp; THE CAPTAINESS',362,true,'Cinzel Decorative',50,{f:'#ffd05a',m:[1,1,.15]},-2,20);
 for(const a of[])S('path',`d="${star(...pt(a*Math.PI,388,0,14),a==.5?20:12)}"`,{f:'#ffd257',m:[1,1,a]});
 // the serpent, scale by scale
 for(const s of spikes)S('path',`d="${poly(s)}"`,{f:'#ff7a45',s:'#2b1038',w:5,m:[.9,.7,R()]});
 {const L=[],Q=[];for(let i=0;i<=40;i++){const{p,a,r}=ax(i/40);L.push([p[0]+Math.sin(a)*r,p[1]-Math.cos(a)*r]);Q.unshift([p[0]-Math.sin(a)*r,p[1]+Math.cos(a)*r])}S('path',`d="${poly([...L,...Q])}"`,{f:'#1b1040',s:'#1b1040',w:10,m:[.3,.5,.5]})}
 for(let i=N;i>=0;i--){const t=i/N,{p,a,r}=ax(t);for(let k=-3;k<=3;k++){const u=(k+(i%2)*.5)/3.3;if(Math.abs(u)>1)continue;const c=Math.cos(u*1.2),x=p[0]-Math.sin(a)*u*r*.93,y=p[1]+Math.cos(a)*u*r*.93,b=u<-.35,q=r*.235;
   S('ellipse',`cx="${f1(x)}" cy="${f1(y)}" rx="${f1(q*1.15)}" ry="${f1(q)}" transform="rotate(${f1(a*57.3)} ${f1(x)} ${f1(y)})"`,{f:b?`hsl(${42-t*8},92%,${54+c*12}%)`:`hsl(${286-t*110+u*18},72%,${30+c*22}%)`,s:'#170c36',w:3,m:[1,.55+.35*c,mod(a/Math.PI+u*.3+R()*.16)]})}}
 h.raw('<clipPath id="tail"><circle cy="10" r="430"/></clipPath><g clip-path="url(#tail)">');for(const[d,c,k]of[['M-250 352C-130 300 -40 322 30 318C110 314 150 342 210 330L230 460H-260Z','#c9721d',.1],['M-280 384C-130 336 -20 362 70 350C140 342 170 368 230 360V470H-280Z','#ffbf3f',.9]])S('path',`d="${d}"`,{f:c,m:[.55,.6,k]});
 for(let i=0;i<20;i++)S('ellipse',`cx="${f1(-150+R()*330)}" cy="${f1(374+R()*40)}" rx="9" ry="6"`,{f:'#ffe48a',s:'#8a4a0c',w:2,m:[1,.9,R()]});h.raw('</g>');
 h.raw('<g transform="translate(84 -140) rotate(6)">');
 for(const[x,y,a,l]of[[60,-30,-.5,120],[44,-44,-.95,126],[70,-4,-.1,104],[66,24,.35,78]])S('path',`d="${poly([pt(a-1.5,20,x,y),pt(a,l,x,y),pt(a+1.5,20,x,y)])}"`,{f:'#ff7a45',s:'#2b1038',w:5,m:[.9,.8,mod(a)]});
 S('path','d="M76 -44C40 -84 -20 -76 -56 -40C-90 -28 -136 -18 -158 6C-166 22 -160 36 -146 40C-110 36 -84 44 -60 48C-20 66 50 64 84 44C96 10 92 -22 76 -44Z"',{f:'#2a9d9a',s:'#170c36',w:7,m:[1,.8,.35]});
 S('path','d="M-146 40C-104 24 -70 20 -34 26"',{s:'#170c36',w:6,m:[0,.3,0]});S('path','d="M-112 26L-104 44L-94 24ZM-84 21L-77 40L-67 22Z"',{f:'#fff',m:[.2,.8,0]});S('circle','cx="-140" cy="8" r="6"',{f:'#170c36'});
 S('path','d="M-48 -20C-30 -40 -4 -38 8 -18C-8 -6 -30 -4 -48 -20Z"',{f:'#ffd23d',s:'#170c36',w:5,m:[1,1,.9]});S('ellipse','cx="-20" cy="-20" rx="5" ry="12"',{f:'#170c36'});
 S('path','d="M-62 -34C-40 -60 0 -62 22 -40"',{s:'#9ff0dc',w:8,m:[1,1,.6]});for(const[x,y]of[[40,-14],[58,8],[34,14],[60,-26],[12,10],[36,38]])S('circle',`cx="${x}" cy="${y}" r="8"`,{f:'#5fd6bd',s:'#170c36',w:3,m:[1,.9,R()]});h.raw('</g>')},

raygun(h){const{S}=h;S('circle','r="470"',{f:'#fbf3df',m:[0,.35,0]});S('circle','r="446"',{f:'#b3260f',m:[.5,.4,.2]});
 h.raw('<clipPath id="sun"><circle r="322"/></clipPath><g clip-path="url(#sun)">');const n=28;for(let i=0;i<n;i++){const a=i/n*TAU;S('path',`d="${poly([[0,60],pt(a,620,0,60),pt(a+TAU/n,620,0,60)])}"`,{f:i%2?'#ff7a1f':'#f4541a',m:[1,.45,mod((a+.1)/Math.PI)]})}
 S('circle','cy="60" r="210"',{f:'#ffb03a',m:[1,.55,.3],o:.55});
 for(const[x,y,r,c]of[[-205,-120,46,'#fff0c8'],[215,-30,62,'#ffd98a'],[-215,70,22,'#fff0c8'],[150,-215,18,'#fff0c8']]){S('circle',`cx="${x}" cy="${y}" r="${r}"`,{f:c,s:'#7a1408',w:5,m:[.9,.85,R()]});if(r>40)S('path',`d="M${x-r*.9} ${y-r*.2}Q${x} ${y+r*.15} ${x+r*.9} ${y-r*.25}M${x-r*.8} ${y+r*.35}Q${x} ${y+r*.7} ${x+r*.8} ${y+r*.3}"`,{s:'#e0701c',w:6,m:[.6,.6,.1]})}
 S('ellipse','cx="215" cy="-30" rx="98" ry="18" transform="rotate(-18 215 -30)"',{s:'#fff6da',w:9,m:[1,1,.4]});
 for(const[x,y,r]of[[-110,-230,20],[-150,-20,12],[120,-120,14],[235,90,18],[-250,-20,14],[60,-262,12]])S('path',`d="${star(x,y,r)}"`,{f:'#fff6da',m:[1,1,R()]});
 S('path','d="M-400 290C-200 236 200 236 400 290V400H-400Z"',{f:'#7a1408',m:[.4,.5,0]});h.raw('</g>');
 S('circle','r="326"',{s:'#fbe3a4',w:10,m:[1,1,.3]});S('circle','r="440"',{s:'#fbe3a4',w:8,m:[1,1,.7]});
 const K='#3a0d08',st=(d,f,m,w=7)=>S('path',`d="${d}"`,{f,s:K,w,m});
 h.raw('<g transform="translate(-4 24) rotate(7) scale(.93)">');
 st('M-52 96C-120 130 -150 210 -152 300C-128 268 -96 238 -54 214Z','#d8401d',[.9,.8,.15]);st('M52 96C120 130 150 210 152 300C128 268 96 238 54 214Z','#a82a12',[.9,.8,.85]);
 st('M0 -290C74 -196 92 -20 52 224H-52C-92 -20 -74 -196 0 -290Z','#dfe6ea',[1,.85,.5]);
 st('M0 -290C74 -196 92 -20 52 224H18C40 -20 34 -196 0 -290Z','#9fb0bd',[1,.7,.42],0.1);
 st('M0 -290C32 -250 52 -204 62 -150C22 -138 -22 -138 -62 -150C-52 -204 -32 -250 0 -290Z','#d8401d',[1,.9,.3]);
 for(const y of[-96,70,132,184]){const w=y<0?72:y<100?74:y<150?68:60;S('path',`d="M${-w} ${y}Q0 ${y+16} ${w} ${y}"`,{s:K,w:5,m:[.2,.3,0]});for(let i=-3;i<=3;i++)S('circle',`cx="${i*w/3.7}" cy="${y+22-i*i*.9}" r="3.6"`,{f:K,m:[.3,1,0]})}
 S('circle','cy="-20" r="36"',{f:'#ffcf4a',s:K,w:7,m:[1,1,.1]});S('circle','cy="-20" r="23"',{f:'#35c4c9',s:K,w:5,m:[1,.4,.7]});S('path','d="M-14 -28Q-4 -38 8 -36"',{s:'#fff',w:5,m:[.5,1,0]});
 st('M-16 90C-16 60 16 60 16 90L10 306H-10Z','#f26a2a',[.95,1,.55]);st('M-60 224H60L48 250H-48Z','#ffcf4a',[1,.9,.2]);
 S('path','d="M0 -290V-340"',{s:K,w:8,m:[.5,.9,0]});S('circle','cy="-346" r="13"',{f:'#ffcf4a',s:K,w:6,m:[1,1,.4]});h.raw('</g>');
 arcText(h,'RAYGUN GOTHIC',350,true,'Limelight',74,{f:'#fff0c4',m:[1,1,.2]},8);arcText(h,'ROCKETSHIP',406,false,'Limelight',74,{f:'#fff0c4',m:[1,1,.8]},10);
 for(const k of[1,-1])S('path',`d="${star(k*384,26,24)}"`,{f:'#ffcf4a',m:[1,1,.5]})},

babayaga(h){const{S}=h;const arch=(w,t,b)=>`M${-w} ${b}V${t+w}A${w} ${w} 0 0 1 ${w} ${t+w}V${b}Z`,K='#0d0b10';
 S('path',`d="${arch(352,-476,476)}"`,{f:'#f7f4ec',s:'#f7f4ec',w:10,m:[0,.35,0]});S('path',`d="${arch(334,-458,460)}"`,{f:K,m:[0,.5,0]});
 // border panes
 const bc=['#1f8f4e','#e6b422','#2466c9','#c9302c'];for(let i=0;i<11;i++)for(const k of[1,-1])S('rect',`x="${k>0?282:-324}" y="${-96+i*50}" width="42" height="42"`,{f:bc[i%4],m:[1,.5,R()]});
 for(let i=0;i<14;i++)S('rect',`x="${-274+i*39.3}" y="412" width="34" height="40"`,{f:bc[(i+1)%4],m:[1,.5,R()]});
 for(let i=0;i<20;i++){const a=Math.PI+i/20*Math.PI,b=a+Math.PI/20-.018;S('path',`d="${poly([pt(a,282,0,-124),pt(a,324,0,-124),pt(b,324,0,-124),pt(b,282,0,-124)])}"`,{f:bc[i%4],m:[1,.5,R()]})}
 h.raw(`<clipPath id="arch"><path d="${arch(274,-398,404)}"/></clipPath><g clip-path="url(#arch)">`);
 // sky: a fan of panes around the star
 const n=22,rs=[70,150,240,345,470,640,860];for(let j=0;j<rs.length-1;j++)for(let i=0;i<n;i++){const o=j%2*.5,a=(i+o)/n*TAU,b=(i+1+o)/n*TAU,d=Math.sin((a+b)/2),hu=j<2?46-j*18:j==2?330:j==3?282:j==4?232:205;S('path',`d="${poly([pt(a,rs[j],-112,-262),pt(a,rs[j+1],-112,-262),pt(b,rs[j+1],-112,-262),pt(b,rs[j],-112,-262)])}"`,{f:`hsl(${hu+R()*26-13},${78+R()*14}%,${(j<2?58:44)+R()*12-6}%)`,s:K,w:6,m:[1,.5+R()*.1,R()]})}
 for(let i=0;i<8;i++){const a=i/8*TAU-Math.PI/2;S('path',`d="${poly([[-112,-262],pt(a-.3,46,-112,-262),pt(a,i%2?78:112,-112,-262),pt(a+.3,46,-112,-262)])}"`,{f:i%2?'#ff8a2a':'#ffe15a',s:K,w:5,m:[1,.9,i/8]})}
 // dunes
 for(const[y,c,k]of[[210,'#e59a2c',.2],[268,'#c76a22',.5],[326,'#f1c04a',.8]])for(let i=0;i<5;i++){const x=-280+i*116,s=i%2?18:-14;S('path',`d="M${x} ${y+s}Q${x+58} ${y-26} ${x+118} ${y-s}V460H${x}Z"`,{f:c,s:K,w:6,m:[1,.5,mod(k+i*.17)]})}
 // chicken legs
 h.raw('<g transform="translate(22 20) scale(.95)">');const leg=(d,w)=>{S('path',`d="${d}"`,{s:K,w:w+14,m:[0,.5,0]});S('path',`d="${d}"`,{s:'#f2b632',w,m:[1,.9,.35]})};
 leg('M-66 92L-112 186L-60 282',24);leg('M74 92L120 180L84 292',24);for(const[x,y]of[[-60,284],[84,294]])for(const t of[[-62,34],[-6,50],[54,32]])leg(`M${x} ${y}L${x+t[0]} ${y+t[1]}`,15);h.raw('</g>');
 // the hut, every board its own piece of glass
 h.raw('<g transform="translate(22 22) rotate(-5) skewX(-3) scale(.9)">');
 S('path','d="M-150 -100L-160 96H152L138 -112Z"',{f:K,m:[0,.6,0]});
 const wd=['#7b4a2a','#94603a','#6a3d2c','#a8764a','#835433'];for(let i=0;i<8;i++){const x=-148+i*37,s=R()*10;S('path',`d="M${x} ${-98+s}L${x-4} 88L${x+29} ${88-s*.6}L${x+31} -100Z"`,{f:wd[i%5],m:[.85,.7,mod(.45+R()*.3)]})}
 for(let r=0;r<4;r++)for(let i=0;i<7-r;i++){const w=(200-r*46),x=-w+i*(2*w/(7-r)),y=-96-r*42;S('path',`d="M${f1(x)} ${y}L${f1(x+10)} ${y-46}L${f1(x+2*w/(7-r)-4)} ${y-44}L${f1(x+2*w/(7-r)+4)} ${y+5}Z"`,{f:['#2f7d6a','#3a9a7e','#25665c','#4fb38f'][(i+r*2)%4],s:K,w:6,m:[1,.8,R()]})}
 S('path','d="M70 -226L66 -306L112 -310L110 -210Z"',{f:'#b5432c',s:K,w:7,m:[.9,.8,.3]});for(const[x,y,r]of[[96,-334,16],[120,-366,23],[104,-404,17]])S('circle',`cx="${x}" cy="${y}" r="${r}"`,{f:'#d9d4f2',s:K,w:5,m:[1,.7,R()]});
 S('path','d="M-112 -12C-76 -62 -12 -62 22 -12C-12 34 -76 34 -112 -12Z"',{f:'#fff0a8',s:K,w:9,m:[1,1,.1]});S('circle','cx="-44" cy="-14" r="31"',{f:'#ff5d2e',s:K,w:7,m:[1,.9,.5]});S('ellipse','cx="-44" cy="-14" rx="8" ry="25"',{f:K});
 S('path','d="M58 88V-8Q84 -40 112 -8V88Z"',{f:'#d33a4a',s:K,w:8,m:[1,.7,.7]});S('circle','cx="100" cy="42" r="6"',{f:'#ffe15a',m:[1,1,0]});S('path','d="M-176 104H170L164 126H-170Z"',{f:'#a8764a',s:K,w:7,m:[.9,.9,.05]});h.raw('</g>');
 // the name
 S('path','d="M-280 342H280V410H-280Z"',{f:'#3a1260',s:K,w:7,m:[.6,.6,.4]});S('text','y="392" font-family="Rye" font-size="44" letter-spacing="0" textLength="520" lengthAdjust="spacingAndGlyphs" text-anchor="middle"',{f:'#ffe15a',m:[1,1,.2]},"BABA YAGA’S HOUSE");h.raw('</g>')},

airpusher(h){const{S}=h;const fe=[];for(let i=0;i<9;i++){const t=i/8,a=-.62+t*1.18,L=340-t*190,b=[78+t*26,-40+t*74];const tip=[b[0]+Math.cos(a)*L*1.12,b[1]+Math.sin(a)*L*.82-20],w=25-t*5,n=[-Math.sin(a),Math.cos(a)];fe.push({b,tip,w,n,a,d:k=>`M${k*b[0]} ${f1(b[1]-w)}Q${f1(k*((b[0]+tip[0])/2+n[0]*-w*1.7))} ${f1((b[1]+tip[1])/2-n[1]*w*1.7)} ${f1(k*tip[0])} ${f1(tip[1])}Q${f1(k*((b[0]+tip[0])/2+n[0]*w*1.3))} ${f1((b[1]+tip[1])/2+n[1]*w*1.5)} ${k*b[0]} ${f1(b[1]+w)}Z`})}
 const all=[];for(const k of[1,-1])for(const q of fe)all.push(q.d(k));
 const E='#f7f4ec',rib='M-330 196Q0 292 330 196L344 300Q0 400 -344 300Z',tail=k=>`M${k*300} 214L${k*438} 168L${k*408} 232L${k*446} 276L${k*310} 300Z`;
 for(const d of[...all,rib,tail(1),tail(-1)])S('path',`d="${d}"`,{f:E,s:E,w:62,m:[0,.35,0]});S('circle','cy="40" r="226"',{f:E,m:[0,.35,0]});for(let i=0;i<3;i++){h.raw(`<g transform="translate(0 40) rotate(${i*120})">`);S('path','d="M-16 0C-54 -110 -40 -250 6 -318C46 -250 40 -110 16 0Z"',{f:E,s:E,w:66,m:[0,.35,0]});h.raw('</g>')}
 const K='#14213d';for(const d of[...all])S('path',`d="${d}"`,{f:K,s:K,w:18,m:[0,.5,0]});
 for(const k of[1,-1])for(let i=fe.length-1;i>=0;i--){const q=fe[i];S('path',`d="${q.d(k)}"`,{f:`hsl(${40-i*1.4},${88}%,${62-i*2.6}%)`,s:K,w:6,m:[1,.9-i*.04,mod(k*q.a/Math.PI)]});S('path',`d="M${k*q.b[0]} ${f1(q.b[1])}L${f1(k*(q.b[0]+(q.tip[0]-q.b[0])*.86))} ${f1(q.b[1]+(q.tip[1]-q.b[1])*.86)}"`,{s:'#8a5410',w:4,m:[1,.3,mod(k*q.a/Math.PI+.5)]})}
 // propeller behind the wheel
 for(let i=0;i<3;i++){const a=i/3*360;h.raw(`<g transform="translate(0 40) rotate(${a})">`);S('path','d="M-16 0C-54 -110 -40 -250 6 -318C46 -250 40 -110 16 0Z"',{f:i?'#2f6db5':'#3d86d6',s:K,w:9,m:[1,.8,mod(a/180+.2)]});S('path','d="M4 -296C14 -220 12 -120 4 -30"',{s:'#bfe0ff',w:6,m:[1,1,mod(a/180+.6)]});h.raw('</g>')}
 // the ship's wheel
 for(let i=0;i<8;i++){h.raw(`<g transform="translate(0 40) rotate(${i*45+22.5})">`);S('path','d="M-7 0L-9 -160L-15 -182C-15 -206 15 -206 15 -182L9 -160L7 0Z"',{f:'#f0b93a',s:K,w:6,m:[1,1,mod(i/4+.1)]});h.raw('</g>')}
 S('circle','cy="40" r="118"',{s:K,w:46,m:[0,.6,0]});for(let i=0;i<48;i++){const a=i/48*TAU,b=a+TAU/48+.01;S('path',`d="${poly([pt(a,100,0,40),pt(a,136,0,40),pt(b,136,0,40),pt(b,100,0,40)])}"`,{f:'#f6c64e',m:[1,.95,mod(a/Math.PI)]})}
 for(let i=0;i<16;i++){const p=pt(i/16*TAU,118,0,40);S('circle',`cx="${f1(p[0])}" cy="${f1(p[1])}" r="6"`,{f:K,m:[0,.3,0]})}S('circle','cy="40" r="42"',{f:'#f0b93a',s:K,w:9,m:[1,1,.3]});S('path',`d="${star(0,40,34,.4,8)}"`,{f:'#8a5410',m:[1,.5,.8]});
 for(const k of[1,-1])S('path',`d="${tail(k)}"`,{f:'#1d3f78',s:K,w:10,m:[.7,.6,.5+k*.2]});S('path',`d="${rib}"`,{f:'#2456a0',s:K,w:10,m:[.75,.75,.1]});S('path','d="M-318 214Q0 308 318 214M-328 286Q0 382 328 286"',{s:'#f6c64e',w:6,m:[1,1,.1]});
 h.raw('<path id="rb" d="M-330 272Q0 368 330 272" fill="none"/>');S('text','font-family="Rye" font-size="76" letter-spacing="6" text-anchor="middle"',{f:'#ffe09a',s:K,w:3,m:[1,1,.25]},'<textPath href="#rb" startOffset="50%">AIRPUSHER</textPath>')},

pulpo(h){const{S}=h;S('rect','x="-462" y="-462" width="924" height="924" rx="92"',{f:'#f7f4ec',m:[0,.35,0]});S('rect','x="-434" y="-434" width="868" height="868" rx="70"',{f:'#0c0a10',m:[.1,.4,.2]});
 h.raw('<clipPath id="pb"><rect x="-376" y="-344" width="752" height="640" rx="40"/></clipPath><g clip-path="url(#pb)">');
 for(let i=9;i>=0;i--)S('circle',`cy="40" r="${120+i*56}"`,{f:`hsl(${178+i*6},${86}%,${46-i*4.1}%)`,m:[.95,.42+.1*(i%2),mod(.1+i*.11)]});
 const A=[[[60,120],[150,210],[330,220],[300,90],[250,40]],[[50,110],[170,150],[280,60],[250,-90],[190,-120]],[[56,130],[120,260],[250,300],[345,210],[350,110]],[[40,100],[120,100],[150,-20],[120,-130],[104,-190]]];
 const fl=(x,y,s)=>{const F=(k,f,m)=>S('path',`d="M${f1(x-26*k*s)} ${y}C${f1(x-54*k*s)} ${f1(y-50*k*s)} ${f1(x-12*k*s)} ${f1(y-76*k*s)} ${f1(x-8*k*s)} ${f1(y-136*k*s)}C${f1(x+14*k*s)} ${f1(y-104*k*s)} ${f1(x+16*k*s)} ${f1(y-88*k*s)} ${f1(x+20*k*s)} ${f1(y-74*k*s)}C${f1(x+56*k*s)} ${f1(y-44*k*s)} ${f1(x+44*k*s)} ${f1(y-8*k*s)} ${f1(x+26*k*s)} ${y}Z"`,{f,m});F(1.16,'#2a0408',[0,.4,0]);F(1,'#f23a12',[1,.6,.1]);F(.72,'#ff9417',[1,.8,.5]);F(.42,'#fff1a0',[1,1,.9])};
 const arms=[];for(const a of A)for(const k of[1,-1])arms.push(a.map(p=>[p[0]*k,p[1]]));const dd=arms.map(a=>{const q=[...Array(25)].map((_,i)=>bez(a,i/24));return'M'+q.map(p=>p.map(f1).join(' ')).join('L')});
 const head='M0 -236C104 -236 140 -140 118 -40C108 20 96 60 84 120H-84C-96 60 -108 20 -118 -40C-140 -140 -104 -236 0 -236Z';
 // contour upon contour, like a neon sign
 for(const[w,c,m]of[[96,'#1a0507',[0,.3,0]],[80,'#ff4a12',[1,.6,.05]],[66,'#1a0507',[0,.35,0]],[54,'#ffb21a',[1,.8,.4]],[40,'#1a0507',[0,.4,0]],[29,'#ff5a1e',[1,.9,.75]],[15,'#5a0c0c',[.6,.8,.3]]]){for(const d of dd)S('path',`d="${d}"`,{s:c,w,m});S('path',`d="${head}"`,{f:c,s:c,w:w-15+1,m})}
 for(const a of arms){const e=bez(a,1),o=bez(a,.96);fl(f1(e[0])*1,f1(e[1])*1+8,1);for(let i=2;i<11;i++){const p=bez(a,i/12);S('circle',`cx="${f1(p[0])}" cy="${f1(p[1])}" r="6.5"`,{f:'#ffd66a',m:[1,1,R()]})}}
 // the tin head
 S('path',`d="${head}"`,{f:'#c63a14',s:'#1a0507',w:8,m:[1,.9,.5]});for(let i=-2;i<=2;i++)S('path',`d="M${i*24} -232C${i*56} -150 ${i*52} -20 ${i*38} 116"`,{s:'#ffb21a',w:5,m:[1,1,mod(.5+i*.07)]});
 for(const y of[-150,-96,52])S('path',`d="M${y<-120?-112:-124} ${y}Q0 ${y+20} ${y<-120?112:124} ${y}"`.replace(/124/g,y>0?98:124),{s:'#1a0507',w:5,m:[.2,.4,0]});
 for(const k of[1,-1]){S('circle',`cx="${k*56}" cy="-40" r="48"`,{f:'#ffcf4a',s:'#1a0507',w:9,m:[1,1,.3]});S('circle',`cx="${k*56}" cy="-40" r="32"`,{f:'#fffbe0',s:'#1a0507',w:6,m:[1,.7,.8]});S('circle',`cx="${k*50}" cy="-36" r="14"`,{f:'#1a0507'});for(let i=0;i<8;i++){const p=pt(i/8*TAU,40,k*56,-40);S('circle',`cx="${f1(p[0])}" cy="${f1(p[1])}" r="3.5"`,{f:'#1a0507',m:[0,.3,0]})}}
 S('path','d="M-46 44C-24 24 24 24 46 44C40 88 -40 88 -46 44Z"',{f:'#1a0507',m:[0,.3,0]});for(let i=-2;i<=2;i++)S('path',`d="M${i*16-7} 36H${i*16+7}L${i*16} 58Z"`,{f:'#fff1c0',m:[.6,1,0]});
 S('path','d="M-34 -236C-40 -262 40 -262 34 -236Z"',{f:'#ffcf4a',s:'#1a0507',w:7,m:[1,1,.2]});fl(0,-250,.78);h.raw('</g>');
 S('rect','x="-376" y="-344" width="752" height="640" rx="40"',{s:'#ffb21a',w:10,m:[1,1,.3]});S('rect','x="-420" y="-420" width="840" height="840" rx="60"',{s:'#ff4a12',w:7,m:[1,1,.8]});
 S('text','y="384" font-family="Rye" font-size="66" letter-spacing="2" text-anchor="middle" textLength="740"',{f:'#ffc23a',m:[1,1,.2]},'EL PULPO MAGNIFICO');
 S('text','y="-362" font-family="Rye" font-size="34" letter-spacing="10" text-anchor="middle"',{f:'#39d0c8',m:[1,1,.7]},'EUREKA, CALIFORNIA')}};
function svg(id){const h=sheet();DRAW[id](h);const w=c=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="-500 -500 1000 1000" width="1024" height="1024">${c.join('')}</svg>`;return[w(h.C),w(h.D)]}
