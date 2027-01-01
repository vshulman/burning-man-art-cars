// Whole pieces of music, each with its own tune, chords and sounds. They play on your own car only.
// Tunes are written as note:length, in sixteenths, a dot is a rest, + joins notes, ! is loud, ~ slides in from the note before.
// form: eight parts of eight bars, a letter for each thing that plays (K kick, D drums, H hats, P percussion, B bass, C chords, A figure, S long chords, L tune, M second tune, R rise, F fill)
const SEMI={c:0,d:2,e:4,f:5,g:7,a:9,b:11},midi=x=>/^-?\d+$/.test(x)?+x:SEMI[x[0]]+(x[1]=='#'?1:x[1]=='b'&&x.length>2?-1:0)+12*(+x.at(-1)+1);
const line=str=>{const at=[];let n=0,was=null;for(const w of str.trim().split(/\s+/)){const[p,l]=w.split(':'),d=parseFloat(l);if(p!='.'){const c=p.split('+').map(midi);at[n]={c,n:d,hard:w.includes('!'),from:w.includes('~')?was:null};was=c[0]}else was=null;n+=d}return{at,n}};
const shift=(str,k)=>str.replace(/([a-g][#b]?\d)(?=[:+])/g,x=>midi(x)+k);
const bars=(p,...k)=>k.map(x=>shift(p,x)).join(' '),V=s=>s.split(' ').map(x=>x.split('+').map(midi));
const PIECES={
 shade:{bpm:104,sw:.12,punch:1,v:.92,dip:.5,kt:'warm',mid2:.92,bg:1.2,form:['KHPB','KHPBC','KHDPBCAS','KHDPBCASL','KHDPBCASM','HBCSL','KHPBCR','KHDPBCASLQ'],
  ch:V('a3+c4+e4+b4 a3+c4+e4+b4 a3+c4+e4+f4 a3+c4+e4+f4 a3+c4+d4+f4 a3+c4+d4+f4 g3+b3+d4+e4 g3+b3+d4+a4'),
  kick:'x...x...x...x...',clap:'....o.......o...',rim:'..........o..o..',hat:'..o...o...o...oo',shk:'oxooxoxooxooxoxo',open:'..o...o...o...o.',cga:'o..x..xo..x.x.xo',
  comp:'...x......x.....',ci:'keys',cl:2.4,fig:'0..2.1..3..2.1..',fi:'gtr',bi:'warm',pi:'wide',
  bass:line('.:2 a1:2 .:1 a1:1 .:2 c2:2 .:1 a1:3 g1:2 .:2 a1:2 .:1 a1:1 .:2 e2:2 .:1 d2:3 c2:2 .:2 f1:2 .:1 f1:1 .:2 a1:2 .:1 f1:3 e1:2 .:2 f1:2 .:1 f1:1 .:2 c2:2 .:1 a1:3 g1:2 .:2 d2:2 .:1 d2:1 .:2 f2:2 .:1 d2:3 c2:2 .:2 d2:2 .:1 d2:1 .:2 a2:2 .:1 g2:3 f2:2 .:2 e2:2 .:1 e2:1 .:2 g2:2 .:1 e2:3 d2:2 .:2 g1:2 .:1 g1:1 .:2 b1:2 .:1 d2:3 b1:2'),
  li:'whistle',lead:line('.:4 e5:6 d5:2~ c5:4~ a4:10 .:6 .:4 c5:4 e5:4~ g5:4~ e5:10 .:6 .:4 f5:6 e5:2~ d5:4~ a4:6 c5:2~ d5:8~ .:4 b4:4 d5:4~ e5:4~ d5:6 b4:2~ g4:6 .:2'),
  l2i:'marimba',lead2:line('.:16 .:8 e4:2 g4:2 a4:3 .:1 .:16 .:8 e4:2 a4:2 c5:3 .:1 .:16 .:8 a4:2 c5:2 d5:3 .:1 .:16 .:8 d5:2 b4:2 g4:3 .:1')},
 dusk:{bpm:97,sw:.12,punch:1.15,v:.92,dip:.48,kt:'warm',mid2:.9,bg:2,form:['KDHP','KDHPB','KDHPBSC','KDHPBSL','KDHPBSCLM','PBSL','KDHBCM','KDHPBSCLMQ'],
  ch:V('d3+a3+d4+f#4 d3+a3+d4+f#4 eb3+bb3+eb4+g4 d3+a3+d4+f#4 d3+g3+bb3+g4 d3+a3+d4+f#4 c3+g3+c4+eb4 d3+a3+d4+f#4'),
  kick:'x..x..x...x.....x..x..x...x..x..',snr:'....x..o.o..x..o....x..o.o..x.oo',hat:'x.xxx.x.x.xxx.x.',tam:'..x...xo..x...xo',cga:'x..o..x.x..o.x..',
  comp:'x.....x...x.....',ci:'twang',cl:2,bi:'warm',pi:'drone',
  bass:line(bars('d2:3 .:1 d2:2 .:4 a1:2 c2:2 d2:2',0,0)+' '+shift('d2:3 .:1 d2:2 .:4 g1:2 c2:2 d2:2',1)+' '+bars('d2:3 .:1 d2:2 .:4 a1:2 c2:2 d2:2',0,-7,0,-2,0)),
  li:'oud',lead:line('d4:2! eb4:2 f#4:3! g4:1 f#4:4 eb4:2 d4:2 d4:4! .:4 a3:2 c4:2 d4:4 g4:2! bb4:2 a4:3! g4:1 f#4:2 g4:2 eb4:4 f#4:2 eb4:2 d4:6! .:6 bb4:3! a4:1 g4:4 d5:6! .:2 c5:2! bb4:2 a4:2 g4:2 f#4:4 a4:4! g4:2 eb4:2 c4:2 eb4:2 g4:3! f#4:1 eb4:4 d4:10! .:6'),
  l2i:'reedy',lead2:line('.:16 a4:6 bb4:2~ a4:4~ f#4:2~ .:2 .:16 d5:6 eb5:2~ d5:4~ c5:2~ .:2 .:16 a4:4 c5:4~ d5:6~ .:2 eb5:6 d5:2~ c5:4~ bb4:4~ a4:12~ .:4')},
 fence:{bpm:134,sw:0,punch:1.35,v:1.12,mid:1.35,dip:.26,kt:'hard',form:['KHB','KHBDA','KHBDA','KHBDAC','KHBDACP','AS','KARFD','KHBDACPQ'],
  ch:V('f3+ab3+c4+f4 f3+ab3+c4+f4 f3+ab3+c4+f4 f3+ab3+c4+f4 f3+ab3+c4+f4 f3+ab3+c4+f4 f3+ab3+db4+f4 g3+bb3+eb4+g4'),
  kick:'x...x...x...x...',clap:'....x.......x...',open:'..x...x...x...x.',hat:'oooooooooooooooo',tom:'...o..x....o.xo.',
  comp:'x..x..x.........................x..x..x...x.....................',ci:'rave',cl:1.3,bi:'rumble',pi:'dark',
  bass:line('.:1 f1:1 f1:1 f1:1 .:1 f1:1 f1:1 f1:1 .:1 f1:1 f1:1 f1:1 .:1 f1:1 f1:1 f1:1'),
  fi:'acid',acid:line('f2:1! .:1 f2:1 ab2:1~ f2:1 .:1 eb3:1! f2:1 .:1 f2:1 c3:1 b2:1~ f2:1! .:1 f3:1 eb3:1~ f2:1! .:1 f2:1 gb2:1~ f2:1 .:1 f3:1! c3:1~ .:1 f2:1 ab2:1 eb2:1~ f2:1! ab2:1 .:1 f2:1')}
};
for(const k in PIECES)PIECES[k].piece=k;
const at=(p,st)=>p?p[st%p.length]=='x'?1:p[st%p.length]=='o'?.42:0:0;
