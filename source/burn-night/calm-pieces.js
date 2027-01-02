// the burns' own music: slow and dark, low strings, an oud far away. Its parts come in one after the other (mood), so it grows out of the quiet of the loading screen
const EM={punch:.55,v:.72,dip:.72,kt:'warm',mid2:.8,bg:.8,pi:'drone',bi:'warm',
 solo:1,lap:1.9,ch:V('d3+a3+d4+f4 d3+a3+e4+f4 bb2+f3+d4+bb3 bb2+f3+c4+d4 g2+d3+bb3+g3 g2+d3+a3+bb3 a2+e3+c4+a3 a2+e3+c#4+a3'),
 bass:line('d2:10 .:6 .:10 a1:4 .:2 bb1:10 .:6 .:10 f2:4 .:2 g1:10 .:6 .:10 d2:4 .:2 a1:10 .:6 .:8 a1:4 c#2:4'),
 li:'oud',lead:line('.:4 d4:3! .:1 f4:4 e4:2 d4:2 a3:10 .:6 .:4 d4:3! .:1 f4:4 g4:2 f4:2 d4:10 .:6 .:4 bb3:3! .:1 d4:4 c4:2 bb3:2 g3:10 .:6 .:4 e4:3! .:1 f4:2 e4:2 c#4:4 a3:10 .:6'),
 l2i:'whistle',lead2:line('.:32 .:8 d5:8 c5:12~ .:4 .:32 .:8 a4:8 g4:12~ .:4')};
Object.assign(PIECES,{
 hush:{...EM,kv:.36,pg:6,bpm:72,sw:0,kick:'x.............o.................',shk:'........o.......',cga:'................'},
 slow:{...EM,kv:.5,pg:5.6,bpm:84,sw:.08,punch:.7,bg:1.1,kick:'x.........x.....x.....o...x.....',rim:'........x.......',shk:'o.x.o.x.o.x.o.xo',cga:'..........o..x..'},
 glow:{...EM,kv:.62,pg:5,bpm:96,sw:.1,punch:.8,dip:.62,bg:1.2,kick:'x...x...x...x...',rim:'....o.......o..o',shk:'..x...x...x..ox.',cga:'x..o..x.....o.x.',
  bass:line(bars('d2:3 .:3 d2:2 .:2 a1:2 .:2 c2:2',0,0,-4,-4,-7,-7,-5,-5))}});
for(const k in PIECES)PIECES[k].form??=Array(8).fill('S');
// what of a piece is heard from now on, a letter for each part. The player looks at it on every step
export const mood=(k,x)=>{PIECES[k]?.form?.fill(x)};
