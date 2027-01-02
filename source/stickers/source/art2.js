// The other eleven. Same rules as art.js.
const ring=(h,r,w,n,f,m)=>{for(let i=0;i<n;i++){const a=i/n*TAU,b=(i+1)/n*TAU+.004,q=[...Array(5)].map((_,k)=>a+(b-a)*k/4);h.S('path',`d="${poly([...q.map(x=>pt(x,r+w/2)),...q.slice().reverse().map(x=>pt(x,r-w/2))])}"`,{f:typeof f=='function'?f(i/n,i):f,m:m(i/n,i)})}};
const line=(h,d,s,w,m,x={})=>h.S('path',`d="${d}"`,{s,w,m,...x}),fill=(h,d,f,m,s,w)=>h.S('path',`d="${d}"`,{f,m,s,w});
const flameD=(x,y,s,k=1)=>{const X=v=>f1(x+v*s*k),Y=v=>f1(y+v*s);return`M${X(-26)} ${Y(0)}C${X(-54)} ${Y(-50)} ${X(-12)} ${Y(-76)} ${X(-8)} ${Y(-136)}C${X(14)} ${Y(-104)} ${X(16)} ${Y(-88)} ${X(20)} ${Y(-74)}C${X(56)} ${Y(-44)} ${X(44)} ${Y(-8)} ${X(26)} ${Y(0)}Z`};
const flames=(h,x,y,s,k=1)=>{fill(h,flameD(x,y+4,s*1.16,k),'#2a0408',[0,.4,0]);fill(h,flameD(x,y,s,k),'#f23a12',[1,.6,.1]);fill(h,flameD(x,y,s*.72,k),'#ff9417',[1,.8,.5]);fill(h,flameD(x,y,s*.42,k),'#fff1a0',[1,1,.9])};
Object.assign(DRAW,{
mayan(h){const{S}=h;S('circle','r="470"',{f:'#aab1bb',m:[1,.4,.1]});
 for(let j=0;j<9;j++)ring(h,452-j*26,26,72,(t,i)=>(i+j)%2?'#8f97a3':'#b3bac4',(t,i)=>[1,.5+.04*(j%2),mod(t*2+j*.06)]);S('circle','r="232"',{f:'#bfc5ce',m:[1,.5,.3]});
 const K='#111318';S('circle','r="462"',{s:K,w:6,m:[.3,.3,0]});
 // laser fan behind a stepped pyramid
 for(let i=-10;i<=10;i++){const a=-Math.PI/2+i*.135;line(h,`M0 -20L${pt(a,330-Math.abs(i)*7,0,-20).map(f1).join(' ')}`,i%2?'#39424e':K,i%2?3:6,[.9,.8,mod(a/Math.PI)])}
 const st=[[236,34],[196,34],[156,34],[116,34],[76,34]];st.forEach(([w,q],i)=>{const y=92-i*q;fill(h,`M${-w} ${y}V${y-q}H${w}V${y}Z`,i%2?'#f6f7f9':'#cfd5dc',[1,.55+i*.09,i*.17],K,6);for(let x=-w+26;x<w-10;x+=40)fill(h,`M${x} ${y-8}v-18h18v9h-9v9Z`,K,[.2,.9,0])});
 fill(h,'M0 -196L62 -118L0 -40L-62 -118Z','#f8f9fb',[1,1,.25],K,9);fill(h,'M0 -160L34 -118L0 -76L-34 -118Z',K,[.6,.7,.7]);S('circle','cy="-118" r="13"',{f:'#fff',m:[1,1,.5]});
 S('text','y="190" font-family="Poiret One" font-size="86" letter-spacing="26" text-anchor="middle"',{f:K,s:K,w:3,m:[.25,.9,0]},'MAYAN');S('text','y="284" font-family="Poiret One" font-size="86" letter-spacing="18" text-anchor="middle"',{f:K,s:K,w:3,m:[.25,.9,0]},'WARRIOR');
 for(const k of[1,-1])line(h,`M${k*60} 330H${k*150}M${k*80} 348H${k*126}`,K,5,[.3,.9,0]);fill(h,star(0,338,20),K,[.3,.9,0])},

ghost(h){const{S}=h;S('circle','r="470"',{f:'#c9ced6',m:[1,.4,.2]});S('circle','r="436"',{f:'#0b0830',m:[.25,.4,.3]});
 // the maze: rings with gates
 for(let j=0;j<5;j++){const r=410-j*46,n=[18,16,14,12,10][j];for(let i=0;i<n;i++){const a=i/n*TAU+j*.3,b=a+TAU/n*(.55+.35*R()),p=pt(a,r),q=pt(b,r);const in_=a=>{const d=mod((a+Math.PI/2)/TAU);return d<.17||d>.83};if(in_(a)||in_(b))continue;
   for(const[c,w,k]of[['#4a3cff',15,.95],['#0b0830',7,.3]]){line(h,`M${p.map(f1).join(' ')}A${r} ${r} 0 0 1 ${q.map(f1).join(' ')}`,c,w,[k,.8,mod((a+b)/TAU)]);if(i%2&&j<4)line(h,`M${q.map(f1).join(' ')}L${pt(b,r-32).map(f1).join(' ')}`,c,w,[k,.8,mod(b/Math.PI)])}}
  for(let i=0;i<46-j*6;i++){const a=i/(46-j*6)*TAU,d=mod((a+Math.PI/2)/TAU);if(d<.18||d>.82)continue;const p=pt(a,r-23);S('circle',`cx="${f1(p[0])}" cy="${f1(p[1])}" r="${i%9==0?8:4}"`,{f:'#ffe9a8',m:[1,1,R()]})}}
 S('circle','r="196"',{f:'#0b0830',m:[.3,.4,.3]});
 // the beat, left and right
 for(const k of[1,-1])for(let i=0;i<9;i++){const q=[26,60,110,70,150,96,128,54,30][i],x=k*(150+i*25);S('rect',`x="${x-7}" y="${-q/2+6}" width="14" height="${q}" rx="7"`,{f:`hsl(${186+i*13},95%,68%)`,s:'#0b0830',w:10,m:[.2,.5,0]});S('rect',`x="${x-7}" y="${-q/2+6}" width="14" height="${q}" rx="7"`,{f:`hsl(${186+i*13},95%,68%)`,m:[1,1,i/9]})}
 const g='M-118 130V-40C-118 -124 -66 -168 0 -168S118 -124 118 -40V130L88 98L58 130L29 98L0 130L-29 98L-58 130L-88 98Z';line(h,g,'#ffd9a0',26,[1,.5,.3]);fill(h,g,'#ff9d2e',[1,.9,.15],'#0b0830',10);
 for(let i=0;i<7;i++)line(h,`M${-90+i*30} ${-104-Math.sin(i/6*3.14)*40}V82`,'#ffc06a',4,[1,1,mod(.5+i*.03)]);
 for(const x of[-46,52]){S('ellipse',`cx="${x}" cy="-44" rx="36" ry="44"`,{f:'#fff',s:'#0b0830',w:8,m:[.9,1,.5]});S('circle',`cx="${x+13}" cy="-36" r="18"`,{f:'#2433d8',m:[.9,.6,.1]})}
 arcText(h,'GHOST',318,true,"'Press Start 2P'",84,{f:'#e9f6ff',s:'#3a6bff',w:5,m:[1,1,.2]},10);arcText(h,'FREQUENCIES',262,true,"'Press Start 2P'",30,{f:'#8fe6ff',m:[1,1,.7]},5)},

burnstream(h){const{S}=h,K='#0e0f12',E='#f7f4ec',W='#dfe6ee';
 const T='M-64 -196L-118 150H118L64 -196Z',G='M-112 -196H112L92 -236H-92Z',L='M-66 -236V-330H66V-236Z',D='M-82 -330H82L40 -378C36 -402 -36 -402 -40 -378Z',B='M-300 150H322V222H-300Z',C='M-330 232V150L-306 66H-196V232Z';
 for(const d of[T,G,L,D,B,C,'M0 -390V-440'])S('path',`d="${d}"`,{f:E,s:E,w:64,m:[0,.35,0]});for(const x of[-238,110,246])S('circle',`cx="${x}" cy="256" r="100"`,{f:E,m:[0,.35,0]});for(const k of[1,-1])fill(h,`M0 -284L${k*330} -350V-214Z`,E,[0,.35,0],E,46);
 // the lamp sweeps the dust
 for(const k of[1,-1])for(let i=0;i<8;i++){const y0=-350+i*17,y1=y0+17;fill(h,`M0 -284L${k*330} ${y0}V${y1+.6}Z`,`hsl(${44+i*2},100%,${74-Math.abs(i-3.5)*5}%)`,[1,.6,mod(.5+k*(i-3.5)*.05)])}
 for(const d of[T,G,L,D,B,C])fill(h,d,K,[.35,.5,.2],K,10);
 const l=(d,w=4,m=[1,.95,.3])=>line(h,d,W,w,m);
 // steel bracing, all in silver line
 for(let i=0;i<6;i++){const y=-186+i*56,w=i=>66+i*9,a=w(i),b=w(i+1);l(`M${-a} ${y}H${a}`,5,[1,1,.02]);if(i<6&&y+56<=152)l(`M${-a} ${y}L${b} ${y+56}M${a} ${y}L${-b} ${y+56}`,3.4,[1,.9,.2+i*.1])}l('M-64 -192L-116 148M64 -192L116 148',8,[1,1,.55]);l('M0 -190V148',3);
 l('M-112 -196H112L92 -236H-92Z',5);for(let i=-5;i<=5;i++)l(`M${i*20} -196V-236`,3);l('M-106 -236V-266H-70M106 -236V-266H70',4);
 for(let i=-2;i<=2;i++)l(`M${i*32} -236V-330`,5,[1,1,.5]);S('circle','cy="-284" r="34"',{f:'#ffd75a',s:K,w:6,m:[1,1,.1]});S('circle','cy="-284" r="17"',{f:'#fffbe6',m:[1,1,.6]});
 l('M-82 -330H82L40 -378C36 -402 -36 -402 -40 -378Z',5);for(const x of[-30,0,30])l(`M${x*.5} -392L${x*1.7} -332`,3);line(h,'M0 -396V-440',K,14,[.2,.5,0]);l('M0 -396V-438',5);S('circle','cy="-442" r="10"',{f:'#ff5a3c',s:K,w:5,m:[1,1,.3]});
 fill(h,'M-22 148V76C-22 52 22 52 22 76V148Z','#ffd75a',[1,.9,.4],K,6);for(const y of[-120,-20])S('circle',`cy="${y}" r="15"`,{f:'#ffd75a',s:K,w:5,m:[1,.9,.7]});
 l('M-300 150H322V222H-300Z',5);for(let i=0;i<9;i++)l(`M${-170+i*58} 154V218`,3);l('M-330 232V150L-306 66H-196V232Z',5);l('M-312 146L-296 82H-212V146Z',4);l('M-328 176H-200M-328 192H-200M-328 208H-200',3);S('circle','cx="-312" cy="164" r="11"',{f:'#ffd75a',m:[1,1,0]});
 for(const x of[-238,110,246]){S('circle',`cx="${x}" cy="256" r="70"`,{f:K,s:K,w:12,m:[.3,.6,.2]});for(let i=0;i<20;i++){const a=i/20*TAU;l(`M${pt(a,60,x,256).map(f1).join(' ')}L${pt(a+.12,72,x,256).map(f1).join(' ')}`,5,[1,1,mod(a/Math.PI)])}S('circle',`cx="${x}" cy="256" r="52"`,{s:W,w:5,m:[1,1,.3]});S('circle',`cx="${x}" cy="256" r="26"`,{f:W,s:K,w:5,m:[1,1,.6]});for(let i=0;i<6;i++){const p=pt(i/6*TAU,16,x,256);S('circle',`cx="${f1(p[0])}" cy="${f1(p[1])}" r="3.5"`,{f:K})}}},

mecanico(h){const{S}=h;S('circle','r="470"',{f:'#10182c',m:[.2,.4,.3]});ring(h,452,34,120,(t,i)=>i%2?'#1c2947':'#16213b',(t,i)=>[.5,i%2?.75:.4,mod(t*2+.5)]);
 h.raw('<clipPath id="mk"><circle r="428"/></clipPath><g clip-path="url(#mk)">');S('circle','r="430"',{f:'#0e1426',m:[.3,.4,.2]});for(let j=0;j<11;j++)for(let i=0;i<30;i++){const a=i/30*TAU,r=150+j*26;if(Math.sin(a)<-.25+j*.03)continue;fill(h,poly([pt(a,r),pt(a+TAU/60,r+15),pt(a+TAU/30,r),pt(a+TAU/60,r+26)]),`hsl(${356+j*2},82%,${46-j*2.4}%)`,[.9,.6,mod(a/Math.PI+j*.1)])}h.raw('</g>');
 const K='#14080a';
 // the drum it stands on
 fill(h,'M-150 158L-176 300Q0 352 176 300L150 158Z','#c02a1c',[.9,.6,.5],K,9);for(let i=0;i<8;i++){const x=-150+i*38;line(h,`M${x} 176L${x+14} 308L${x+36} 178`,'#ffc23a',8,[1,1,mod(.4+i*.05)])}for(const y of[170,304])line(h,`M${y<200?-154:-176} ${y-6}Q0 ${y+44} ${y<200?154:176} ${y-6}`,'#ffc23a',14,[1,1,.05]);
 const A=[[[70,90],[180,60],[250,160],[290,110],[262,30]],[[60,110],[190,130],[200,260],[300,270],[306,190]],[[62,70],[150,10],[190,90],[222,20],[196,-60]]];
 for(const a of A)for(const k of[1,-1]){const n=16;for(let i=0;i<=n;i++){const t=i/n,p=bez(a,t),q=bez(a,Math.min(1,t+.02)),o=bez(a,Math.max(0,t-.02)),g=Math.atan2(q[1]-o[1],(q[0]-o[0])*k),r=34-t*17;S('ellipse',`cx="${f1(p[0]*k)}" cy="${f1(p[1])}" rx="${f1(r*.62)}" ry="${f1(r)}" transform="rotate(${f1(g*57.3)} ${f1(p[0]*k)} ${f1(p[1])})"`,{f:i%2?'#e0a52a':'#f6c94e',s:K,w:5,m:[1,i%2?.7:1,mod(g/Math.PI+.5)]})}const e=bez(a,1);flames(h,e[0]*k,e[1]-8,.86,k)}
 // diving-bell head
 const H='M0 -226C92 -226 128 -150 112 -66C104 -10 84 40 74 96H-74C-84 40 -104 -10 -112 -66C-128 -150 -92 -226 0 -226Z';fill(h,H,'#e9b436',[1,.9,.5],K,11);for(let i=-3;i<=3;i++)line(h,`M${i*14} -216Q${i*40} -150 ${i*34} -94`,'#8a5410',5,[1,.3,mod(.5+i*.06)]);line(h,'M-108 -92Q0 -70 108 -92',K,7,[.2,.3,0]);
 for(const k of[1,-1]){S('ellipse',`cx="${k*128}" cy="-84" rx="22" ry="40"`,{f:'#c98a1c',s:K,w:8,m:[1,.9,.5+k*.2]});S('circle',`cx="${k*50}" cy="-74" r="42"`,{f:'#f6d676',s:K,w:8,m:[1,1,.3]});S('circle',`cx="${k*50}" cy="-74" r="27"`,{f:'#e8fbff',s:K,w:6,m:[1,.6,.8]});S('circle',`cx="${k*50+5}" cy="-70" r="12"`,{f:K})}
 fill(h,'M-20 -40L0 -58L20 -40L12 -8H-12Z','#c98a1c',[1,.9,.2],K,6);S('ellipse','cy="34" rx="34" ry="30"',{f:K,s:'#f6d676',w:9,m:[.9,.9,.3]});for(const x of[-16,0,16])fill(h,`M${x-7} 8h14l-7 18Z`,'#fff3cf',[.7,1,0]);
 for(let i=0;i<9;i++){const p=pt(Math.PI*(1+i/8),100,0,-118);S('circle',`cx="${f1(p[0])}" cy="${f1(p[1])}" r="5"`,{f:K,m:[.2,.3,0]})}flames(h,-44,-208,.62);flames(h,44,-208,.62,-1);flames(h,0,-220,.9);
 line(h,`M${pt(2.62,382).map(f1).join(' ')}A382 382 0 0 0 ${pt(.52,382).map(f1).join(' ')}`,'#0e1426',96,[.3,.4,.2]);for(const[t,r,u]of[['EL PULPO',352,true],['MECANICO',410,false]]){arcText(h,t,r,u,'Rye',80,{f:'#1677c9',s:'#1677c9',w:13,m:[1,.6,.3]},14);arcText(h,t,r,u,'Rye',80,{f:'#c9f8ff',m:[1,1,.6]},14)}},

robotheart(h){const{S}=h,K='#121216';S('rect','x="-450" y="-450" width="900" height="900" rx="54"',{f:'#b9c0cb',m:[.55,.4,.3]});
 h.raw('<clipPath id="rh"><rect x="-450" y="-450" width="900" height="900" rx="54"/></clipPath><g clip-path="url(#rh)">');for(let i=0;i<12;i++)for(let j=0;j<12;j++)fill(h,poly([[-450+i*75,-450+j*75],[-375+i*75,-450+j*75],[-450+i*75,-375+j*75]]),(i+j)%2?'#9aa2b0':'#c4cad4',[.95,.5,R()]);h.raw('</g>');
 h.raw('<g transform="translate(0 -36)">');
 // antenna hearts, speaker ears, a grille for a smile
 for(const k of[1,-1]){line(h,`M${k*70} -250L${k*104} -330`,K,16,[.3,.7,0]);h.raw(`<g transform="translate(${k*112} -356) rotate(${k*16}) scale(.34)">`);fill(h,'M0 84C-150 -14 -104 -116 -40 -106C-16 -102 0 -82 0 -66C0 -82 16 -102 40 -106C104 -116 150 -14 0 84Z','#ff2f6d',[1,1,.3+k*.2],K,34);h.raw('</g>');
  for(const[x,hh]of[[246,150],[292,104],[330,60]])S('rect',`x="${k*x-17}" y="${-70-hh/2}" width="34" height="${hh}" rx="12"`,{f:K,m:[.5,.8,.5]})}
 S('rect','x="-216" y="-250" width="432" height="356" rx="74"',{f:K,m:[.45,.6,.2]});S('rect','x="-184" y="-220" width="368" height="170" rx="52"',{f:'#26262e',s:'#8d93a3',w:5,m:[.9,.5,.4]});
 for(const k of[1,-1]){S('rect',`x="${k*92-34}" y="-182" width="68" height="92" rx="22"`,{f:'#dff7ff',m:[1,1,.3+k*.2]});S('rect',`x="${k*92-12}" y="-150" width="24" height="36" rx="10"`,{f:K})}
 line(h,'M-120 -12H120',"#dff7ff",20,[1,1,.1]);for(let i=-4;i<=4;i++)line(h,`M${i*26} -24V0`,K,5,[.3,.3,0]);
 fill(h,'M-250 130H250L222 330H-222Z',K,[.45,.6,.2],K,20);
 // the heart is a level meter
 const hr=[[1,1,0,1,1],[1,1,1,1,1,1,1],[1,1,1,1,1,1,1],[1,1,1,1,1],[1,1,1],[1]];hr.forEach((row,j)=>row.forEach((v,i)=>{if(v)S('circle',`cx="${(i-(row.length-1)/2)*34}" cy="${150+j*31}" r="13.5"`,{f:`hsl(${342-j*4+i*3},100%,${68-j*4}%)`,m:[1,1,mod(i*.13+j*.21)]})}));
 h.raw('</g>');S('text','y="402" font-family="Anton" font-size="76" text-anchor="middle" textLength="800" lengthAdjust="spacingAndGlyphs"',{f:K,m:[.5,.9,.2]},'TOO UGLY FOR ROBOT HEART')},

paraluna(h){const{S}=h;S('circle','r="470"',{f:'#f6f3ea',m:[0,.35,0]});S('circle','r="442"',{f:'#08070d',m:[.3,.35,.2]});const n=128;for(let i=0;i<n;i++){const a=i/n*TAU,q=Math.abs(Math.sin(a*4)),z=Math.abs(Math.sin(a*8+.6));for(let j=0;j<22;j++){const r0=92+j*15.6,u=(r0-92)/345,on=Math.sin(j*.9-q*6+z*2.2);if(on<-.25)continue;const r1=r0+13,w=TAU/n*.38,hu=mod(.86-u*.9+q*.22)*360;
  fill(h,poly([pt(a-w,r0),pt(a-w,r1),pt(a+w,r1),pt(a+w,r0)]),`hsl(${f1(hu)},${92-18*(1-u)}%,${f1((62+22*(1-u)*q)*(.55+.45*Math.min(1,on+.5)))}%)`,[1,.8,mod(a/Math.PI+.5)])}}
 for(let i=0;i<64;i++){const a=i/64*TAU;line(h,`M${pt(a,40).map(f1).join(' ')}L${pt(a,86+12*Math.sin(a*8)).map(f1).join(' ')}`,i%2?'#ffe3f2':'#ffb7dc',5,[1,1,mod(a/Math.PI)])}
 S('rect','x="-262" y="-62" width="524" height="124" rx="40"',{f:'#08070d',s:'#08070d',w:12,m:[.2,.5,0]});S('rect','x="-252" y="-52" width="504" height="104" rx="32"',{s:'#ffd9ec',w:4,m:[1,1,.2]});S('text','y="27" font-family="Limelight" font-size="76" letter-spacing="8" text-anchor="middle"',{f:'#fff',m:[1,1,.3]},'PARALUNA')},

serpent(h){const{S}=h,r='x="-286" y="-466" width="572" height="932"';S('rect',r+' rx="62"',{f:'#f7f4ec',m:[0,.35,0]});h.raw('<clipPath id="fl"><rect x="-262" y="-442" width="524" height="884" rx="44"/></clipPath><g clip-path="url(#fl)">');
 for(let i=-14;i<16;i++)fill(h,`M-400 ${i*88}L400 ${i*88-500}V${i*88-456}L-400 ${i*88+44}Z`,i%2?'#d5161e':'#d5161e',[.9,.5,.3]);for(let i=-14;i<16;i++)fill(h,`M-400 ${i*88+44}L400 ${i*88-456}V${i*88-412}L-400 ${i*88+88}Z`,'#fffaf0',[1,.55,.8]);h.raw('</g>');
 S('rect','x="-206" y="-386" width="412" height="772" rx="34"',{f:'#c40f1a',s:'#fffaf0',w:11,m:[.95,.5,.4]});h.raw('<clipPath id="fm"><rect x="-198" y="-378" width="396" height="756" rx="28"/></clipPath><g clip-path="url(#fm)">');for(let j=0;j<12;j++)for(let i=0;i<7;i++)fill(h,star(-180+i*60+(j%2)*30-15,-356+j*66,24,.5,3,j%2?1.57:-1.57),'#d61b24',[1,.55,R()]);h.raw('</g>');
 // a lotus of steel petals with fire at its heart
 flames(h,0,-20,2.05);fill(h,flameD(-84,-14,1.02,-1),'#ff7a1f',[1,.7,.3],'#6d060c',7);fill(h,flameD(84,-14,1.02),'#ff7a1f',[1,.7,.7],'#6d060c',7);
 const pe=(a,L,w,c,m)=>{h.raw(`<g transform="translate(0 74) rotate(${a})">`);fill(h,`M0 0C${-w} ${-L*.3} ${-w*.8} ${-L*.75} 0 ${-L}C${w*.8} ${-L*.75} ${w} ${-L*.3} 0 0Z`,c,m,'#6d060c',7);line(h,`M0 -12V${-L*.8}`,'#c99b9b',4,[1,.3,mod(.5+a/180)]);h.raw('</g>')};
 for(const[a,L,w]of[[-84,178,44],[84,178,44],[-58,178,52],[58,178,52],[-31,168,54],[31,168,54],[0,150,56]])pe(a,L,w,'#fffaf0',[1,.9,mod(a/180+.5)]);
 const t={f:'#fffaf0',m:[1,1,.25]};S('text','y="172" font-family="Metal Mania" font-size="66" letter-spacing="5" text-anchor="middle"',t,'FLAMING');S('text','y="262" font-family="Metal Mania" font-size="104" letter-spacing="6" text-anchor="middle"',t,'LOTUS');S('text','y="342" font-family="Metal Mania" font-size="82" letter-spacing="8" text-anchor="middle"',t,'GIRLS')},

believe(h){const{S}=h;S('ellipse','rx="474" ry="312"',{f:'#f7f4ec',m:[0,.35,0]});h.raw('<clipPath id="bl"><ellipse rx="448" ry="286"/></clipPath><g clip-path="url(#bl)">');
 for(let i=0;i<30;i++){const a=Math.PI+i/30*Math.PI,t=i/29;fill(h,poly([[0,70],pt(a,640,0,70),pt(a+Math.PI/30+.003,640,0,70)]),`hsl(${318-t*96},${62}%,${64+8*Math.sin(i*1.7)}%)`,[1,.45,mod(a/Math.PI*1.5)])}S('circle','cy="66" r="120"',{f:'#ffe08a',m:[1,.6,.2]});S('circle','cy="66" r="86"',{f:'#fff3c4',m:[1,.7,.7]});
 fill(h,'M-460 74L-380 20L-300 52L-200 0L-120 44L-20 12L70 50L170 -6L270 46L360 14L460 74Z','#6a4a86',[.6,.55,.3]);fill(h,'M-460 70H460V300H-460Z','#dcb98a',[.35,.45,0]);for(let i=0;i<12;i++)fill(h,`M-460 ${78+i*i*1.6}H460V${82+i*i*1.75}H-460Z`,i%2?'#c99d6b':'#efd3a6',[.6,.6,.02]);
 const F='font-family="Limelight" font-size="228" text-anchor="middle" textLength="800" lengthAdjust="spacingAndGlyphs"';S('text',`x="6" y="168" ${F}`,{f:'#8a5b36',s:'#8a5b36',w:10,m:[.1,.4,0],o:.35},'BELIEVE');for(let i=7;i>=1;i--)S('text',`x="${i*2.6}" y="${142-i*1.1}" ${F}`,{f:i==7?'#2a100a':'#5a2212',s:i==7?'#2a100a':'#5a2212',w:i==7?14:6,m:[.3,.5,.1]},'BELIEVE');S('text',`y="142" ${F}`,{f:'#f0a63a',s:'#3a140a',w:5,m:[1,1,.2]},'BELIEVE');
 // birds cut out of the steel, and a few that got away
 const bird=(x,y,s,a,f,m)=>{h.raw(`<g transform="translate(${x} ${y}) rotate(${a}) scale(${s})">`);fill(h,'M0 4C-8 -6 -22 -16 -40 -14C-26 -8 -20 0 -14 8C-8 12 -2 14 4 12L22 16L14 8C20 2 30 -8 44 -14C28 -18 12 -8 0 4Z',f,m);h.raw('</g>')};
 for(const[x,y,s,a]of[[-366,60,.5,-10],[-352,116,.42,20],[-236,40,.34,0],[-238,112,.34,14],[-120,100,.42,-14],[-22,40,.4,8],[66,-4,.34,-20],[72,108,.4,12],[196,24,.44,24],[316,42,.34,-8],[318,112,.38,10]])bird(x,y,s,a,'#4a1a0c',[.2,.2,0]);
 for(const[x,y,s,a]of[[-250,-120,.8,-12],[-170,-176,.6,8],[-60,-150,1,-20],[60,-206,.7,10],[150,-140,.9,-8],[262,-130,.6,14],[10,-236,.5,0]])bird(x,y,s,a,'#2c1430',[.9,.9,mod(a/40+.5)]);h.raw('</g>')},

lighthouse(h){const{S}=h,K='#160d14';S('rect','x="-462" y="-462" width="924" height="924" rx="40"',{f:'#f7f4ec',m:[0,.35,0]});h.raw('<clipPath id="lh"><rect x="-430" y="-430" width="860" height="860" rx="18"/></clipPath><g clip-path="url(#lh)">');
 for(let i=0;i<34;i++){const a=Math.PI+i/34*Math.PI,d=Math.abs(i-17)/17;for(let j=0;j<4;j++)fill(h,poly([pt(a,j*240,110,190),pt(a,j*240+243,110,190),pt(a+Math.PI/34+.003,j*240+243,110,190),pt(a+Math.PI/34+.003,j*240,110,190)]),`hsl(${[44,26,352,262][j]+d*8},${86-j*8}%,${[70,62,54,36][j]+(i%2)*4}%)`,[1,.45+.05*(i%2),mod(a/Math.PI*2+j*.2)])}
 S('circle','cx="110" cy="176" r="78"',{f:'#fff2b8',m:[1,.8,.3]});for(const[x,y,w]of[[-330,-330,150],[-90,-368,190],[210,-310,170],[-250,-210,120],[310,-200,110]])fill(h,`M${x-w/2} ${y}C${x-w/3} ${y-26} ${x-w/6} ${y-10} ${x} ${y-30}C${x+w/6} ${y-44} ${x+w/4} ${y-8} ${x+w/2} ${y}C${x+w/4} ${y+10} ${x-w/4} ${y+12} ${x-w/2} ${y}Z`,'#ffc9a8',[1,.6,mod(x*.003)]);
 fill(h,'M-440 196L-340 160L-210 186L-60 150L110 184L260 152L440 190V460H-440Z','#5b2c56',[.5,.5,.2]);fill(h,'M-440 214Q0 176 440 214V460H-440Z','#c98a4c',[.4,.45,0]);for(let i=0;i<9;i++)line(h,`M-440 ${236+i*i*2.6}Q0 ${206+i*i*2.9} 440 ${240+i*i*2.6}`,i%2?'#e8b673':'#9c6234',6,[.8,.7,.02]);
 // three towers that lean on one another, plank by plank
 const tower=(x,y,w,H,a,n)=>{h.raw(`<g transform="translate(${x} ${y}) rotate(${a})">`);const W=t=>w*(1-t*.42);fill(h,`M${-w} 0L${-W(1)} ${-H}H${W(1)}L${w} 0Z`,K,[.3,.4,0],K,14);
  for(let i=0;i<n;i++){const t0=i/n,t1=(i+.84)/n,c=4;for(let k=0;k<c;k++){const A=(t,u)=>[-W(t)+2*W(t)*u,-H*t+Math.sin(i*2.3+k)*3];fill(h,poly([A(t0,k/c+.01),A(t1,k/c+.01),A(t1,(k+.93)/c),A(t0,(k+.93)/c)]),`hsl(${24+R()*14},${52+R()*16}%,${(k<2?46:27)+R()*12}%)`,[.9,.7,mod(.5+R()*.2)])}}
  for(const t of[.28,.62]){S('rect',`x="-13" y="${-H*t-20}" width="26" height="40" rx="12"`,{f:'#ffe07a',s:K,w:6,m:[1,.9,t]})}
  const q=W(1);fill(h,`M${-q-24} ${-H}H${q+24}L${q+14} ${-H-16}H${-q-14}Z`,'#a8622c',[1,.9,.1],K,6);for(let i=-3;i<=3;i++)line(h,`M${i*(q+12)/3.2} ${-H-16}V${-H-36}`,K,5,[.2,.6,0]);line(h,`M${-q-16} ${-H-36}H${q+16}`,K,6,[.2,.7,0]);
  S('rect',`x="${-q*.62}" y="${-H-78}" width="${q*1.24}" height="62"`,{f:'#ffe88f',s:K,w:7,m:[1,1,.3]});line(h,`M${-q*.2} ${-H-78}V${-H-16}M${q*.2} ${-H-78}V${-H-16}`,K,5,[.2,.5,0]);fill(h,`M${-q*.95} ${-H-76}L0 ${-H-128}L${q*.95} ${-H-76}Z`,'#8a3b2a',[1,.9,.6],K,7);h.raw('</g>')};
 tower(-258,300,66,250,-7,10);tower(252,304,70,268,8,10);tower(0,322,104,450,1.5,15);
 for(const[d,y]of[['M-236 62Q-150 120 -72 62',1],['M72 40Q150 112 228 40',1]])for(const o of[0,-34])line(h,d.replace(/(-?\d+)(?= ?Q| \d+$|$)/g,m=>m),K,o?4:9,[.3,.8,0]);
 for(const[x0,y0,x1,y1]of[[-238,64,-74,64],[74,40,232,40]]){const c=[[x0,y0],[(x0+x1)/2,y0+70],[x1,y1]];for(const o of[0,-38])line(h,`M${x0} ${y0+o}Q${c[1][0]} ${c[1][1]+o} ${x1} ${y1+o}`,K,o?4:10,[.3,.8,0]);for(let i=1;i<12;i++){const p=bez(c,i/12);line(h,`M${p.map(f1).join(' ')}v-38`,K,3,[.3,.7,0])}const p=bez(c,.42);fill(h,`M${p[0]-7} ${p[1]}v-30h14v30ZM${p[0]} ${p[1]-48}a10 10 0 1 0 .1 0Z`,K,[.2,.8,0])}
 // people and bikes for scale
 for(const[x,y,s]of[[-380,352,1],[-120,372,1.2],[120,366,1.1],[350,356,1],[-180,384,1.2]]){fill(h,`M${x-8*s} ${y}l${3*s} ${-42*s}h${10*s}l${3*s} ${42*s}ZM${x} ${y-62*s}a${9*s} ${9*s} 0 1 0 .1 0Z`,K,[.2,.8,0])}for(const[x,y]of[[-316,366],[214,378]]){for(const o of[-26,26])S('circle',`cx="${x+o}" cy="${y}" r="19"`,{s:K,w:5,m:[.4,.8,0]});line(h,`M${x-26} ${y}L${x-8} ${y-28}H${x+18}L${x+26} ${y}M${x-8} ${y-28}L${x+2} ${y}L${x+18} ${y-28}L${x+14} ${y-40}H${x+26}`,K,5,[.4,.8,0])}h.raw('</g>')},

shrumen(h){const{S}=h;S('circle','r="470"',{f:'#f6efe6',m:[0,.35,0]});S('circle','r="442"',{f:'#10131f',m:[.35,.35,.2]});for(let i=0;i<110;i++){const p=pt(R()*TAU,Math.sqrt(R())*430);S('circle',`cx="${f1(p[0])}" cy="${f1(p[1])}" r="${f1(1+R()*2)}"`,{f:'#cdb7a4',m:[1,.6,R()]})}
 h.raw('<clipPath id="sh"><circle r="442"/></clipPath><g clip-path="url(#sh)">');fill(h,'M-460 262Q0 214 460 262V470H-460Z','#3a2a33',[.5,.4,.1]);
 const C='#e8a070',mush=(x,y,s,hue)=>{h.raw(`<g transform="translate(${x} ${y}) scale(${s})">`);
  // stem: bands of folded triangles
  const w=v=>58+34*Math.sin(Math.min(1,v)*2.6),nb=6,n=5;for(let j=0;j<nb;j++)for(let i=0;i<n*2;i++){const a=j/nb,b=(j+1)/nb,X=(v,u)=>-w(v)+2*w(v)*u,Y=v=>-250+v*250,zig=i%2,u0=i/(n*2),u1=(i+1)/(n*2);fill(h,poly(zig?[[X(a,u0),Y(a)+14],[X(a,u1),Y(a)],[X(b,u1),Y(b)],[X(b,u0),Y(b)+14]]:[[X(a,u0),Y(a)],[X(a,u1),Y(a)+14],[X(b,u1),Y(b)+14],[X(b,u0),Y(b)]]),`hsl(${hue+20+j*8},46%,${zig?34:48}%)`,[1,zig?.5:.8,mod(.2+zig*.35+R()*.1)],C,3.4)}
  // cap: three rings of pleats
  const rg=[[0,-440,.02,.02],[0,-416,120,34],[0,-356,222,58],[0,-300,262,64],[0,-262,210,48],[0,-244,76,20]],m=26;for(let j=0;j<rg.length-1;j++){const A=rg[j],B=rg[j+1];for(let i=0;i<m;i++){const P=(g,i,z)=>{const t=Math.PI*(1-i/m),k=(i+z)%2?1:.93;return[g[0]+Math.cos(t)*g[2]*k,g[1]+(j<3?Math.sin(t)*g[3]*.55*k:Math.sin(t)*g[3]*.5*k)]};fill(h,poly([P(A,i,j),P(A,i+1,j),P(B,i+1,j+1),P(B,i,j+1)]),`hsl(${hue+i*2.6+j*16},${78-j*4}%,${(i%2?62:44)-j*3.4}%)`,[1,i%2?.85:.5,mod(i*.137+j*.3)],C,3.4)}}
  h.raw('</g>')};mush(-236,300,.66,300);mush(250,304,.58,190);mush(8,344,1.14,8);h.raw('</g>');S('circle','r="430"',{s:C,w:8,m:[1,1,.3]})},

plane(h){const{S}=h,E='#f7f4ec',K='#101a3c',F=[];for(let i=0;i<8;i++){const t=i/7,y=-74+t*128,L=456-t*236,w=19;F.push(k=>`M${k*96} ${f1(y-w)}C${k*(96+L*.35)} ${f1(y-w-26+t*12)} ${k*(96+L*.72)} ${f1(y-w-52+t*30)} ${f1(k*(Math.min(464,96+L*.84)))} ${f1(y-66+t*44)}C${k*(96+L*.74)} ${f1(y-8+t*6)} ${k*(96+L*.4)} ${f1(y+w-4)} ${k*96} ${f1(y+w)}Z`)}
 for(const k of[1,-1])for(const d of F)fill(h,d(k),E,[0,.35,0],E,58);S('circle','r="186"',{f:E,m:[0,.35,0]});for(const k of[1,-1])for(const d of F)fill(h,d(k),K,[.3,.5,0],K,18);
 for(const k of[1,-1])for(let i=7;i>=0;i--){fill(h,F[i](k),`hsl(${43-i*1.5},92%,${64-i*2.2}%)`,[1,.9,mod(.5+k*(.42-i*.03))],'#6b430c',5);for(let j=1;j<8;j++){const L=456-i/7*236,x=96+L*.84*j/8.4,y=-74+i/7*128-j*j*(.95-i*.07);line(h,`M${f1(k*x)} ${f1(y-9)}l${k*16} 12`,'#9a6413',4,[1,.3,mod(.3+j*.05)])}}
 S('circle','r="158"',{f:'#ffcf5a',s:K,w:8,m:[1,1,.2]});ring(h,146,16,48,'#f2b93c',t=>[1,1,mod(t*2)]);S('circle','r="134"',{f:'#14245e',s:K,w:6,m:[.85,.5,.3]});h.raw('<clipPath id="pl"><circle r="130"/></clipPath><g clip-path="url(#pl)">');for(let i=0;i<7;i++)line(h,`M-140 ${-112+i*15}H140`,'#ffcf5a',6.5-i*.7,[1,1,.03]);
 // the jet climbing out of the stripes
 h.raw('<g transform="translate(0 -58) rotate(-12) scale(.8)">');const J='#fff6dc';fill(h,'M-104 2C-98 -12 -60 -15 30 -16C44 -34 66 -32 78 -16C98 -12 112 -2 114 6C104 16 60 16 -70 14C-92 12 -102 8 -104 2Z',J,[1,1,.1],K,6);fill(h,'M-12 6L-58 58H-34L36 8Z',J,[1,.9,.4],K,6);fill(h,'M-96 2L-122 -42H-98L-62 -10Z',J,[1,.9,.7],K,6);line(h,'M-52 -3H62',K,4,[.3,.3,0]);h.raw('</g>');h.raw('</g>');
 S('text','y="88" font-family="Anton" font-size="96" letter-spacing="4" text-anchor="middle"',{f:'#ffcf5a',s:K,w:5,m:[1,1,.25]},'747')}
});
