// Every art car plays its own tune. All of it is written here and played live by the browser; there are no recordings.
// Each car is a "speaker stack" standing in the world: near it is loud and full, far away only the bass carries.
// A Deck plays one car. Music looks after the decks: the nearest car is the main one, and the next one bleeds in underneath.
const N=m=>440*Math.pow(2,(m-69)/12);
// How to read a song. A bar has 16 steps.
//  bpm, sw (swing), ch (four chords, two bars each), root (their bass notes), v (volume), punch (how hard it shakes the car)
//  kick, snr, clap, hat, open, shk, rim, cga, tom, scr, clk: drum steps, x loud, o soft
//  bass [step, semitones above the root], bt (its sound)
//  stab: steps where the chord is struck, st (its sound), cut (how bright)
//  lead: notes (0 is a rest), or arp: chord tones counted upwards, both any length; lt (its sound), lo (octaves up)
const F4='x...x...x...x...',BC='....x.......x...',OFF='..x...x...x...x.',R=null;
const SONGS={
 // the rainbow truck: bright, bouncy house in E major, bells skipping up and down an arc
 prism:{bpm:118,sw:.10,ch:[[64,68,71,75],[61,64,68,71],[57,61,64,68],[59,63,66,71]],root:[28,25,33,35],clap:'....x.......x...',cga:'x..x...x..x...x.',hat:'..x...x...x...x.',open:'......o.......o.',shk:'oxxxoxxxoxxxoxxx',
  bass:[[0,0],[3,12],[6,0],[8,0],[11,7],[14,12]],bt:'pluck',stab:[3,6,11,14],st:'ep',cut:1900,arp:[0,R,1,R,2,R,3,R,4,R,5,R,4,R,3,R,2,R,1,R,0,R,R,R,3,R,2,R,1,R,R,R],lt:'kalimba',lo:1,v:.9,punch:.8},
 // Heavy Meta: a galloping heavy metal riff in E minor, power chords on a saw, double kick
 dragonfire:{bpm:138,ch:[[52,59,64,67],[52,59,64,66],[48,55,60,64],[50,57,62,66]],root:[28,28,24,26],kt:'hard',kick:'x.xxx.xxx.xxx.xx',snr:'....x.......x...',clap:'',hat:'x...x...x...x...',open:'..............o.',tom:'...........o.oo.',shk:'',
  bass:[[0,0],[2,0],[3,0],[4,0],[6,0],[7,0],[8,0],[10,3],[11,3],[12,5],[14,7],[15,5]],bt:'pluck',stab:[0,6,12],st:'saw',cut:1500,arp:[0,R,2,3,R,2,1,R,0,R,2,3,4,R,3,2,0,R,2,3,R,4,3,R,2,1,0,R,1,R,2,R],lt:'reed',lo:1,v:.82,punch:1},
 // Airpusher: warm rolling deck house in A minor, a flute drifting over electric piano
 airship:{bpm:120,sw:.07,ch:[[57,60,64,67],[53,57,60,64],[55,59,62,65],[52,55,59,62]],root:[33,29,31,28],clap:'....x.......x...',hat:'x.o.x.o.x.o.x.oo',open:'..x...x...x...x.',shk:'xoxxxoxxxoxxxoxx',cga:'..x..o.x..x.o...',
  bass:[[0,0],[3,0],[6,12],[7,0],[10,7],[11,0],[14,10]],bt:'sub',stab:[2,5,11],st:'ep',cut:1300,arp:[2,R,R,R,3,R,R,2,R,R,4,R,R,R,R,R,3,R,R,2,R,R,1,R,2,R,R,R,R,R,R,R],lt:'flute',lo:1,v:.9},
 // Nautilus: a captain's organ in D minor over a slow deep-sea bass, bells like sonar
 organ:{bpm:112,sw:.05,ch:[[50,57,62,65],[53,57,60,65],[48,55,60,64],[45,52,57,61]],root:[26,29,24,21],clap:'....x.......x...',hat:'..x...x...x...x.',open:'..............x.',shk:'x.xxx.xxx.xxx.xx',cga:'...x..x....x..o.',
  bass:[[0,0],[4,0],[7,12],[10,0],[14,7]],bt:'sub',stab:[0,6,10],st:'organ',cut:1100,arp:[4,R,R,R,R,R,3,R,R,R,2,R,R,R,R,R,3,R,R,R,R,R,4,R,R,R,1,R,2,R,R,R],lt:'bell',lo:1,v:.88},
 // Gon KiRin: big slow drums under a plucked five-note melody in D, half dragon dance, half dubstep
 qilin:{bpm:140,ch:[[50,57,62,64],[48,55,60,62],[45,52,57,62],[43,50,55,62]],root:[26,24,21,19],kt:'hard',kick:'x......x..x.....',snr:'........x.......',clap:'........x......o',hat:'x.xxx.x.x.xxx.xx',open:'......o.........',tom:'x..x..x..x..x.x.',shk:'',
  bass:[[0,0],[3,0],[6,12],[8,0],[11,7],[14,0]],bt:'sub',stab:[0,10],st:'saw',cut:900,arp:[0,R,2,R,3,R,R,2,4,R,3,R,2,R,0,R,1,R,2,R,3,R,4,R,3,R,2,R,1,R,0,R],lt:'kalimba',lo:1,v:.84,punch:1},
 // Titanic's End: deep slow house in F minor, wide pads like cold water, a sonar ping
 berg:{bpm:118,ch:[[53,56,60,63],[49,53,56,60],[51,55,58,65],[48,53,56,63]],root:[29,25,27,24],kt:'hard',kick:'x...x...x...x...',snr:'',clap:'....x.......x...',hat:'..x...x...x...x.',open:'..x...x...x..xx.',tom:'',shk:'x.xxx.xxx.xxx.xx',
  bass:[[2,0],[3,12],[6,0],[10,0],[11,7],[14,12]],bt:'sub',stab:[3,6,11],st:'saw',cut:760,arp:[0,R,R,2,R,R,3,R,R,1,R,R,2,R,4,R,3,R,R,2,R,R,1,R,R,0,R,R,2,R,3,R],lt:'kalimba',lo:1,v:.84,punch:1},
 // Maria del Camino: slow machine music in D minor, metal hits on the off beats and a grinding bass
 metropolis:{bpm:104,ch:[[50,53,57,62],[50,53,58,62],[48,52,55,60],[49,52,57,61]],root:[26,22,24,21],kick:'x...x...x...x.x.',clap:'....x.......x..x',hat:'..x...x...x...x.',open:'......o.......o.',tom:'o.....o...o.....',shk:'x.xxx.xxx.xxx.xx',
  bass:[[0,0],[1,0],[3,0],[6,12],[8,0],[9,0],[11,3],[14,-2]],bt:'pluck',stab:[6,14],st:'saw',cut:850,arp:[0,R,2,R,R,1,R,3,R,R,2,R,1,R,R,R,0,R,3,R,R,2,R,1,R,R,4,R,3,R,2,R],lt:'reed',lo:0,v:.9,punch:1},
 // Serpent Twins: a coiling half-time groove in F sharp minor with a snaking reed line
 serpents:{bpm:98,ch:[[54,57,61,66],[54,57,60,66],[50,54,57,62],[52,56,59,64]],root:[30,30,26,28],kick:'x.....x...x.....',clap:'........x.......',hat:'..x.x.x...x.x.x.',open:'......o.......o.',tom:'...o..o....o..o.',shk:'x.xxx.xxx.xxx.xx',
  bass:[[0,0],[3,1],[4,0],[6,12],[8,0],[11,1],[12,3],[14,1]],bt:'pluck',stab:[4,12],st:'ep',cut:950,arp:[0,1,R,2,1,R,3,2,R,1,2,R,0,R,1,R,0,1,R,3,2,R,4,3,R,2,1,R,2,R,0,R],lt:'reed',lo:0,v:.85},
 // Cupcake cars: a skipping toy box tune in C major
 sugar:{bpm:118,ch:[[60,64,67,72],[57,60,64,69],[53,57,60,65],[55,59,62,67]],root:[36,33,29,31],kick:'x...x...x...x...',clap:'....x.......x...',hat:'..x...x...x...x.',open:'..............o.',tom:'................',shk:'x.x.x.x.x.x.x.x.',
  bass:[[0,0],[3,12],[4,0],[7,7],[8,0],[11,12],[12,0],[14,7]],bt:'pluck',stab:[2,6,10],st:'ep',cut:1500,arp:[0,R,1,2,R,3,R,2,1,R,2,3,R,4,R,3,0,R,2,R,3,R,4,R,3,2,1,R,2,R,0,R],lt:'bell',lo:1,v:.75},
 // Rhino Redemption: heavy, stomping breaks in E minor, tom rolls and a growling bass
 charge:{bpm:108,ch:[[52,55,59,64],[52,55,59,62],[50,54,57,62],[48,52,55,60]],root:[28,28,26,24],kick:'x.....x.x.......',clap:'....x.......x...',hat:'x.x.x.x.x.x.x.x.',open:'..............o.',tom:'..........o.o.oo',shk:'xoxxxoxxxoxxxoxx',
  bass:[[0,0],[2,0],[3,12],[6,0],[8,0],[10,3],[11,0],[14,-2]],bt:'pluck',stab:[4,12],st:'saw',cut:700,arp:[0,R,R,R,3,R,R,2,R,R,R,R,0,R,1,R,0,R,R,R,4,R,R,3,R,R,R,R,2,R,1,R],lt:'reed',lo:0,v:.95,punch:1},
 // Walter: sunny road trip soul in D mixolydian, tambourine and a rolling electric piano
 cruise:{bpm:112,sw:.14,ch:[[57,62,66,69],[55,60,64,67],[59,62,67,71],[57,62,66,69]],root:[26,24,31,26],clap:'....x.......x..o',cga:'..x..x.o..x.o.x.',hat:'..x...x...x...x.',open:'..............o.',shk:'xoxxxoxxxoxxxoxx',
  bass:[[0,0],[3,0],[4,12],[7,10],[8,0],[11,7],[14,10]],bt:'pluck',stab:[2,6,11],st:'ep',cut:1500,arp:[2,R,R,3,R,R,4,R,R,R,3,R,2,R,R,R,1,R,R,2,R,R,3,R,5,R,4,R,3,R,R,R],lt:'kalimba',lo:1,v:.95,punch:.75},
 // The Bull: dusty desert house in E minor, a galloping bass, cowbell and a twangy pluck
 stampede:{bpm:121,sw:.08,ch:[[52,55,59,62],[52,55,59,62],[48,52,55,59],[50,54,57,62]],root:[28,28,24,26],clap:'....x.......x...',rim:'..x...x...x..x..',cga:'x.xx..x.x.xx..x.',hat:'..x...x...x...x.',open:'',shk:'x.xxx.xxx.xxx.xx',
  bass:[[0,0],[2,0],[3,0],[6,7],[8,0],[10,0],[11,12],[14,10]],bt:'sub',stab:[6,14],st:'ep',cut:1100,arp:[0,R,R,2,R,R,3,R,R,R,2,R,0,R,R,R,4,R,R,3,R,R,2,R,R,R,0,R,R,R,R,R],lt:'kalimba',lo:1,v:.9,punch:.95},
 // Abraxas: warm sunrise house in G dorian, long strings and a hand drum
 dragon:{bpm:117,sw:.10,ch:[[58,62,65,69],[60,64,67,70],[58,62,65,67],[57,60,65,69]],root:[31,36,27,29],clap:'............x...',rim:'...o..x....o..x.',cga:'..xo..x.o..o..xx',hat:'..x...x...x...x.',open:'',shk:'xoxoxoxoxoxoxoxo',
  bass:[[0,0],[3,0],[6,7],[8,12],[11,0],[14,10]],bt:'sub',stab:[3,7,10],st:'ep',cut:1250,arp:[4,R,R,R,3,R,2,R,R,R,3,R,R,R,1,R,2,R,R,R,3,R,5,R,R,R,4,R,R,R,R,R],lt:'strings',lo:1,v:.95,punch:.85},
 // Burnstream Point Lighthouse: slow, wide harbor dub in F, a bell buoy far off
 beacon:{bpm:100,sw:.18,ch:[[57,60,65,67],[58,62,65,69],[55,58,62,65],[57,60,64,67]],root:[29,34,31,33],kick:'x.......x..o....',snr:'',clap:'',rim:'....x.......x..o',hat:'..x...x...x...x.',open:'',shk:'xoxoxoxoxoxoxoxo',
  bass:[[0,0],[3,0],[6,12],[10,7],[14,0]],bt:'sub',stab:[4,11],st:'reed',cut:1100,arp:[4,R,R,R,R,R,3,R,R,R,R,R,2,R,R,R,R,R,3,R,R,R,R,R,1,R,R,R,R,R,R,R],lt:'bell',lo:1,v:.95,punch:.45},
 // Walking Pod: ticking clockwork in B minor, one tick for each foot
 stride:{bpm:114,ch:[[59,62,66,69],[59,62,66,67],[55,59,62,66],[57,61,64,66]],root:[35,31,31,33],kick:'x.....x...x.....',snr:'',clap:'............x...',clk:'x..o..x..o..x.o.',rim:'...o..x....o..x.',hat:'x.x.x.x.x.x.x.x.',open:'',tom:'..............o.',
  bass:[[0,0],[3,12],[6,0],[8,7],[11,0],[14,12]],bt:'pluck',stab:[],st:'ep',cut:1000,arp:[0,2,R,3,R,2,4,R,3,R,2,R,1,2,R,R,0,2,R,3,R,2,5,R,4,R,3,R,2,1,R,R],lt:'kalimba',lo:1,v:.95,punch:.5},
 // Don't Panic: spacey progressive house in E minor, the style the car's own DJ plays
 guide:{bpm:123,ch:[[59,64,67,71],[60,64,67,71],[55,59,62,67],[57,62,66,69]],root:[28,36,31,26],clap:'....x.......x...',hat:'..x...x...x...x.',open:'',shk:'xoxoxoxoxoxoxoxo',
  bass:[[2,0],[3,0],[6,0],[7,12],[10,0],[11,0],[14,7]],bt:'pluck',stab:[3,6,11],st:'saw',cut:950,arp:[0,null,2,null,3,null,4,null,3,null,2,null,4,null,3,null,0,null,2,null,3,null,5,null,4,null,3,null,2,null,1,null],lt:'bell',lo:1,punch:.9},
 // Robot Heart: warm, rolling deep house in A minor
 heart:{bpm:122,ch:[[57,60,64,67,71],[53,57,60,64,67],[50,57,60,65,64],[52,59,62,67,71]],root:[33,29,26,28],bass:[[0,0],[3,0],[6,12],[8,0],[11,0],[14,7]],stab:[2,7,10],lead:[76,0,79,0,0,74,0,72,0,0,71,0,72,0,0,0],cut:900,punch:1},
 // Mayan Warrior: darker, slower desert groove
 maya:{bpm:118,ch:[[50,57,62,65],[51,58,63,67],[50,57,62,65],[48,55,60,63]],root:[26,27,26,24],bass:[[0,0],[2,0],[3,12],[6,0],[8,0],[10,0],[11,1],[14,0]],stab:[4,12],lead:[62,0,0,63,0,0,65,0,63,0,62,0,58,0,57,0],cut:700,punch:1},
 // Mayan Warrior Galaxyer: deep and hypnotic, in D minor
 galaxy:{bpm:119,ch:[[62,65,69,72],[62,65,69,74],[58,62,65,69],[60,64,67,70]],root:[38,38,34,36],bass:[[2,0],[3,0],[6,12],[8,0],[10,0],[11,7],[14,12]],stab:[2,7,10],lead:[74,0,0,77,0,72,0,0,69,0,0,72,0,70,0,0],cut:820,punch:1.1},
 // Sepia Lux: bright and bubbly, in C major
 sepia:{bpm:112,ch:[[60,64,67,71],[57,60,64,67],[53,57,60,64],[55,59,62,65]],root:[36,33,29,31],bass:[[0,0],[3,0],[4,12],[7,0],[10,0],[11,12],[14,7]],stab:[3,6,11],lead:[79,0,76,0,72,0,76,0,71,0,74,0,79,0,0,0],cut:1250,v:.85,punch:.6},
 // La Contessa: a slow dub shanty in D minor, with a squeezebox
 contessa:{bpm:92,sw:.3,ch:[[62,65,69],[60,64,67],[58,62,65],[57,61,64]],root:[38,36,34,33],kick:'x.....x...x.....',snr:'....x.......x...',clap:'',hat:'x.o.x.o.x.o.x.o.',open:'',rim:'...o......o....o',shk:'',
  bass:[[0,0],[3,0],[6,7],[8,12],[11,7],[14,0]],bt:'sub',stab:[2,6,10,14],st:'reed',cut:1500,arp:[2,R,R,1,2,R,3,R,2,R,1,R,0,R,R,R,1,R,R,0,1,R,2,R,1,R,0,R,R,R,R,R],lt:'reed',lo:1,punch:.55},
 // Neverwas Haul: parlor swing in C minor, upright bass and muted brass
 haul:{bpm:108,sw:.55,ch:[[60,63,67,69],[60,63,67,70],[60,62,65,68],[59,62,65,67]],root:[36,36,29,31],kick:'x...x...x...x...',snr:'....x.......x..o',clap:'',hat:'..xo..xo..xo..xo',open:'',shk:'',
  bass:[[0,0],[4,7],[8,12],[12,7],[15,0]],bt:'upright',stab:[3,6,11],st:'brass',cut:1900,arp:[R,R,2,3,4,R,3,R,2,R,R,1,R,2,R,R,R,R,3,2,R,1,R,0,R,R,1,R,0,R,R,R],lt:'piano',lo:1,v:.95,punch:.35},
 // The Golden Mean: slow, sunny and wooden, in G major, with a thumb piano
 snail:{bpm:104,sw:.24,ch:[[59,62,67,69],[59,62,64,67],[60,64,67,71],[57,62,64,66]],root:[31,28,36,26],clap:'',rim:'....x..o....x...',cga:'..o..xo...o..x.x',shk:'xoxoxoxoxoxoxoxo',hat:'',open:'......o.......o.',
  bass:[[0,0],[6,0],[8,7],[14,12]],bt:'sub',stab:[3,10],st:'ep',cut:1400,lead:[79,0,0,74,0,76,0,0,74,0,71,0,67,0,0,0,69,0,0,71,0,74,0,0,76,0,74,0,71,0,0,0],lt:'kalimba',punch:.4},
 // El Pulpo Mecanico: scrapyard techno in E, all clang and piston
 pulpo:{bpm:128,ch:[[52,59,64],[52,59,64],[53,60,65],[52,59,62]],root:[28,28,29,28],kt:'hard',snr:'',clap:'....x.......x...',clk:'..x..o.x..x..o..',hat:'x.xxx.xxx.xxx.xx',open:OFF,tom:'...............o',
  bass:[[2,0],[3,0],[6,0],[7,0],[10,0],[11,0],[14,0],[15,1]],bt:'growl',stab:[0,3,6,10],st:'saw',cut:560,lead:[64,0,0,64,0,0,65,0,0,64,0,0,62,0,59,0],lt:'clang',punch:.9},
 // Mister Fusion: electro breaks in C minor with a squelchy bass line
 fusion:{bpm:126,ch:[[60,63,67,70],[60,63,67,72],[56,60,63,67],[58,62,65,68]],root:[36,36,32,34],kick:'x.....x..ox.....',snr:'....x..o.o..x...',clap:'',hat:'xoxoxoxoxoxoxoxo',open:'..............x.',
  bass:[[0,0],[2,12],[3,0],[5,0],[6,10],[8,0],[10,12],[11,3],[13,0],[14,10]],bt:'acid',stab:[0,7],st:'saw',cut:1000,arp:[0,R,2,R,4,R,3,R,R,2,R,1,R,R,R,R],lt:'square',lo:1,punch:.6},
 // Spare, meant for Valyrian Steel: heavy half-time forge beat in F sharp minor, hammer on anvil
 forge:{bpm:102,ch:[[54,61,66,69],[54,61,66,69],[50,57,62,66],[52,59,64,68]],root:[30,30,26,28],kt:'hard',kick:'x.....x...x.....',snr:'........x.......',clap:'........x.......',clk:'x...o..x....x.o.',hat:'x.x.xxx.x.x.x.xx',open:'..............x.',shk:'',
  bass:[[0,0],[3,0],[6,0],[10,0],[11,0],[14,7]],bt:'growl',stab:[0,6],st:'saw',cut:620,arp:[2,null,null,3,null,null,4,null,null,null,3,null,2,null,null,null],lt:'clang',lo:0,punch:.8},
 // BAAAHS: big glittery disco house in F minor
 disco:{bpm:121,sw:.1,ch:[[56,60,63,67],[56,61,65,68],[55,58,61,65],[55,60,63,68]],root:[29,34,27,32],clap:BC,snr:BC,hat:'x.x.x.x.x.x.x.x.',open:OFF,shk:'xoxoxoxoxoxoxoxo',cga:'...o..x....o..xo',
  bass:[[0,0],[2,12],[4,0],[6,12],[8,0],[10,12],[11,0],[12,7],[14,12]],bt:'pluck',stab:[0,3,6,11],st:'piano',cut:2600,arp:[4,R,R,3,R,R,2,R,3,R,R,R,R,R,2,3,4,R,R,5,R,R,4,R,3,R,R,R,R,R,R,R],lt:'strings',lo:0,v:.9,punch:1},
 // The Ghost: spooky arcade electro in B flat minor
 ghost:{bpm:114,ch:[[58,61,65],[58,61,66],[56,61,65],[57,60,65]],root:[34,30,37,29],kick:'x..x....x.x.....',snr:'....x.......x...',clap:'',hat:'x.x.x.x.x.x.x.xo',open:'',shk:'',
  bass:[[0,0],[3,0],[6,12],[8,0],[10,0],[13,12]],bt:'chip',stab:[4,12],st:'chip',cut:1800,arp:[4,R,R,R,3,R,R,R,2,R,R,R,3,R,R,R,1,R,R,R,R,R,R,R,2,R,R,R,R,R,R,R],lt:'ghost',lo:1,seq:[0,1,2,1],punch:.45},
 // Axolotl: digital cumbia in A minor, scraper and flute
 cumbia:{bpm:98,ch:[[60,64,69],[62,65,69],[59,62,64,68],[60,64,69]],root:[33,38,28,33],clap:'',snr:'',rim:'....x..o....x.oo',scr:'x.oox.oox.oox.oo',cga:'..x..o..x..o..xx',hat:'',open:'',tom:'..............o.',
  bass:[[0,0],[6,0],[8,12],[12,7]],bt:'sub',stab:[2,6,10,14],st:'organ',cut:1800,arp:[3,R,R,2,3,R,4,R,3,R,2,R,1,R,R,R,2,R,R,1,2,R,3,R,2,R,0,R,R,R,R,R],lt:'flute',lo:1,punch:.9},
 // El Pulpo Magnifico: a carnival of pots and pans in A dorian
 pans:{bpm:124,sw:.12,ch:[[60,64,67,69],[60,64,66,69],[60,64,67,69],[59,62,67,71]],root:[33,38,33,31],clap:'............x...',tom:'x..x..x...x..x..',cga:'..xo..x.o.xo..xx',clk:'....o..o....o.o.',hat:'..x...x...x...x.',open:'',shk:'xoxoxoxoxoxoxoxo',
  bass:[[0,0],[3,0],[6,0],[8,0],[11,7],[14,10]],bt:'pluck',stab:[3,7,10],st:'pan',cut:3000,arp:[0,R,1,2,R,3,R,2,4,R,3,R,2,R,1,R,2,R,3,4,R,5,R,4,3,R,2,R,0,R,R,R],lt:'pan',lo:1,punch:.8},
 // Lucy EsCarGo: dreamy nu-disco in E major, bells for the rainbow
 rainbow:{bpm:116,sw:.12,ch:[[56,59,63,66],[56,59,61,64],[57,61,64,68],[57,59,63,66]],root:[28,37,33,35],clap:BC,hat:'x.oxx.oxx.oxx.ox',open:OFF,shk:'',
  bass:[[0,0],[3,0],[6,12],[7,12],[10,0],[13,7],[14,12]],bt:'pluck',stab:[2,5,10],st:'ep',cut:2200,arp:[0,2,4,R,5,R,4,R,3,R,2,R,R,R,R,R,1,3,5,R,6,R,5,R,4,R,3,R,R,R,R,R],lt:'bell',lo:1,punch:.8},
 // RetroMan: happy arcade house in C major
 arcade:{bpm:130,ch:[[60,64,67],[60,64,69],[60,65,69],[59,62,67]],root:[36,33,29,31],clap:BC,hat:'..x...x...x...x.',open:'',shk:'',
  bass:[[0,0],[2,0],[3,12],[6,0],[8,0],[10,12],[11,0],[14,7]],bt:'chip',stab:[],st:'chip',cut:2400,arp:[0,1,2,3,R,2,R,1,0,R,2,R,4,R,3,R,2,3,4,5,R,4,R,3,2,R,1,R,0,R,R,R],lt:'square',lo:1,seq:[0,1,2,3,2,1],punch:.45}};
// Mornings are gentler: a slower beat, a soft drum, no claps, no build-ups, long warm chords and a lead that takes its time.
const SLOW=.92;
// ---- Tracks. Every car can play each of them in its own key, at its own speed and with its own sounds, so no two cars match.
//  own: the car's song   chill: the morning version   deep: dark, driving night music   bass: half-time with a wobbling bass
export const TRACKS=[['own','Car’s song'],['chill','Slow sunrise'],['deep','Deep night'],['bass','Heavy bass'],
 ['shade','Shade structure'],['dusk','Last light'],['fence','Trash fence'],
 ['caravan','Dust Caravan'],['noon','Alkali Noon'],['shadows','Long Shadows'],['mirage','Mirage Engine']];
// what the icon offers, by the hour: morning, day, evening, night
export const offer=h=>h<11?['chill','own','caravan','shade','noon']:h<17?['own','noon','caravan','shade','bass']:h<20.6?['own','shadows','dusk','mirage','bass']:['deep','own','mirage','fence','bass'];
// what every other car plays: a whole piece is only for your own
export const rest=(track,h)=>PIECES[track]?byHour(h):track;
// what plays if the visitor has not chosen, by the hour on the time slider
export const byHour=h=>h<11?'chill':h>=20.6?'deep':'own';
// how loud each car is. The big sound systems are at 1, a small cart is about half
const SIZE={prism:0.72,dragonfire:0.95,airship:1.0,organ:1.0,qilin:1.0,berg:1.0,metropolis:0.7,serpents:0.74,sugar:0.42,charge:0.74,cruise:0.82,stampede:.70,dragon:.90,heart:1,maya:1,galaxy:1,cumbia:.94,disco:.94,rainbow:.83,contessa:.78,pans:.78,guide:.78,pulpo:.75,sepia:.70,haul:.64,beacon:.64,forge:.61,fusion:.59,snail:.56,arcade:.52,ghost:.50,stride:.48};
export const size=name=>SIZE[name]??.68;
// how hard each car's subwoofers hit the ground: this sets the dust each kick lifts. A car that is not listed lifts none
const SUBS={prism:0.45,dragonfire:0.8,airship:0.9,organ:0.9,qilin:1.0,berg:1.0,metropolis:0.65,serpents:0.8,sugar:0.4,charge:0.7,cruise:0.45,stampede:.45,dragon:.55,galaxy:1.3,heart:1.3,maya:1.3,cumbia:.65,disco:.65,sepia:.55,guide:.4,rainbow:.35,pulpo:.12,pans:.12};
export const subs=name=>SUBS[name]??0;
const soft=p=>p&&p.replace(/o/g,'.').replace(/x/g,'o'),made={};
function song(name,track){if(PIECES[track])return PIECES[track];const s=SONGS[name];if(!s||track=='own'||track=='chill')return s;const id=name+track;if(made[id])return made[id];
 const i=Object.keys(SONGS).indexOf(name);let r=s.root[0]%12;while(r<30)r+=12;const c=r+(r>35?12:24),up=i%2?1:-2,last=i%2?[c+1,c+5,c+8,c+13]:[c-2,c+2,c+5,c+10],m=[c,c+7,c+10,c+15];
 // the drums a car is known for stay, further back
 const own={clk:soft(s.clk),cga:soft(s.cga),scr:soft(s.scr),tom:soft(s.tom),seq:null,arp:null,lead:null,lt:s.lt||'square',lo:s.lo??1,ch:[m,m,m,last],root:[r,r,r,r+up]};
 const thin=[[4,R,R,R,R,R,3,R,R,R,R,R,2,R,R,R,R,R,R,R,R,R,R,R,1,R,R,2,R,R,R,R],[0,R,R,2,R,R,3,R,R,R,2,R,R,R,R,R],[3,R,R,3,R,R,R,R,4,R,R,R,R,R,2,R]][i%3];
 if(track=='bass')return made[id]={...own,bpm:138+i%5,sw:.06,kt:'hard',kick:['x.....x.........','x.........x.....','x..x......x.....'][i%3],snr:'........x.......',clap:'........x.......',hat:['x.x.x.x.x.x.x.xx','x.xxx.x.x.xxx.x.'][i%2],open:'..............x.',shk:'',
  bass:[[[0,0],[6,0],[10,3],[12,0]],[[0,0],[3,0],[8,0],[14,1]],[[0,0],[4,0],[7,12],[8,0],[12,-2]]][i%3],bt:'wobble',stab:[[4],[6,14],[11]][i%3],st:'saw',cut:700,arp:thin,v:.92,punch:Math.max(.5,(s.punch??0)*1.1)};
 return made[id]={...own,bpm:122+i*5%8,sw:.08,kt:'hard',kick:F4,snr:'',clap:BC,hat:['xoxoxoxoxoxoxoxo','x.xox.xox.xox.xo','oxoxoxoxoxoxoxox'][i%3],open:OFF,shk:i%2?'xoxoxoxoxoxoxoxo':'',rumble:i%2,
  bass:[[[2,0],[3,0],[6,0],[7,0],[10,0],[11,0],[14,0],[15,1]],[[2,0],[6,0],[10,0],[13,3],[14,0]],[[2,0],[3,0],[6,0],[8,0],[10,0],[11,10],[14,-2]],[[3,0],[6,0],[9,0],[11,0],[14,12]]][i%4],bt:['growl','reese','acid','reese','saw'][i%5],
  stab:[[3],[3,6],[10],[0,3,6,11]][i%4],st:'saw',cut:480,arp:thin,v:.98,punch:Math.max(.5,(s.punch??0)*1.15)}}
export const tempo=(name,track='own')=>PIECES[track]?PIECES[track].bpm:SONGS[name]?song(name,track).bpm*(track=='chill'?SLOW:1):120;
export const punch=(name,track='own')=>PIECES[track]?PIECES[track].punch:(song(name,track)?.punch??0)*(track=='chill'?.6:1);
export const songs=Object.keys(SONGS);
const hit=(p,q)=>p?p[q]=='x'?1:p[q]=='o'?.45:0:0;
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
// recorded tracks: one file each, which goes round without a seam. kicks: hundredths of a second from one kick to the next, for the lights and speakers
Object.assign(PIECES,{
 caravan:{bpm:107.135,punch:1.0,v:1.22,len:107.528,file:'music/dust-caravan.mp3',kicks:'57 56 56 56 56 56 56 56 56 56 55 57 56 56 56 56 55 57 55 57 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 58 54 58 54 58 54 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 57 56 56 56 56 56 56 56 55 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 56 57 55 57 55 57 55 57 54'},
 noon:{bpm:117.988,punch:1.05,v:1.22,len:113.91,file:'music/alkali-noon.mp3',kicks:'1 51 50 51 50 51 51 51 51 50 51 51 50 51 51 50 51 51 51 50 51 51 50 51 51 51 50 51 50 52 50 51 51 51 50 51 51 51 50 51 51 51 50 51 51 51 51 50 51 51 50 52 50 51 50 52 51 51 51 50 51 51 50 51 51 50 51 51 51 50 51 51 51 51 50 52 50 51 51 51 50 51 51 51 50 51 51 51 51 51 50 52 50 51 51 51 50 51 51 51 51 51 51 50 51 51 51 51 51 50 51 51 51 51 51 51 50 51 51 51 51 51 51 50 52 51 51 51 50 51 50 51 51 51 51 51 50 51 51 51 51 51 50 51 51 51 51 51 50 52 50 51 52 102 51 51 50 51 51 51 51 51 51 50 52 51 50 51 51 51 51 51 51 51 51 51 51 51 51 50 51 51 51 51 51 51 51 50 52 51 51 51 51 50 51 51 51 51 51 51 51 51 51 50 52 51 51 51 51 51 51 50 51 52 51 102 51 102 51 51 46'},
 shadows:{bpm:119.991,punch:0.9,v:1.22,len:80.0058,file:'music/long-shadows.mp3',kicks:'1 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 250 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 152 99 99 1002 298 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50 50'},
 mirage:{bpm:100.058,punch:1.1,v:1.22,len:95.944,file:'music/mirage-engine.mp3',kicks:'1 60 59 60 60 60 60 60 60 60 60 60 60 60 61 59 60 60 60 60 60 60 60 60 60 60 60 60 60 60 60 118 60 33 26 22 39 22 38 59 34 27 29 31 60 34 25 34 26 22 38 33 27 35 25 30 30 33 27 23 38 59 30 30 60 29 31 33 27 60 61 22 40 31 47 41 60 29 32 31 88 59 60 30 29 37 23 30 30 33 27 31 29 37 23 30 30 37 23 31 29 29 31 30 30 29 31 60 31 29 30 30 29 31 37 23 37 23 30 30 37 23 60 30 30 30 30 37 23 60 30 31 28 31 31 30 60 120 58 26 34 35 25 31 29 33 27 26 34 35 25 31 29 32 28 26 34 39 21 31 29 33 27 26 34 36 24 31 29 31 29 26 34 24 36 24 36 32 28 27 33 24 36 24 36 32 29 26 33 30 30 35 25 24 19 19 24 27 37 23 43 19 21 44 27 33 35 25 30 30 30 30 26 34 30 30 30 30 30 30 32 28 30 30 30 30 31 29 32 28 30 30 30 30 31 29 27 33 24 36 30 30 34 26 27 33 24 36 30 30 30 32 60 60 60 60 60 36 24 66 30'},
});
for(const k in PIECES){const p=PIECES[k];p.piece=k;if(p.file){let n=0;p.at=p.kicks.split(' ').map(x=>(n+=+x)/100)}}
const at=(p,st)=>p?p[st%p.length]=='x'?1:p[st%p.length]=='o'?.42:0:0;
class Deck{
 constructor(M){const c=this.c=M.c;this.M=M;const G=this.G=M.G,F=this.F=M.F;
  this.vol=G(0,M.out);this.pan=c.createStereoPanner?c.createStereoPanner():G(1,this.vol);if(c.createStereoPanner)this.pan.connect(this.vol);this.far=F('lowpass',18000,.3,this.pan);
  const comp=c.createDynamicsCompressor();comp.threshold.value=-14;comp.ratio.value=4;comp.attack.value=.004;comp.release.value=.12;this.trim=G(1,this.far);comp.connect(this.trim);this.bus=G(.62,comp);
  this.low=F('lowshelf',90,0,this.bus);this.low.gain.value=3.5;this.duck=G(1,this.bus);this.pads=G(1,this.duck);
  // tempo echo and a short room
  this.dl=c.createDelay(2);const fb=G(.42,this.dl);const dh=F('highpass',500,.5,F('lowpass',3600,.5,fb));this.dl.connect(dh);this.dl.connect(G(.5,this.duck));this.send=G(1,this.dl);
  this.rv=c.createConvolver();this.rv.buffer=M.ir;this.rv.connect(G(.32,this.duck));
  // where the whole pieces sound: dry, with a little echo and room
  this.fx=G(1,this.duck);this.fx.connect(G(.55,this.send));this.fx.connect(G(.8,this.rv));this.drive=c.createWaveShaper();{const a=new Float32Array(257);for(let i=0;i<257;i++)a[i]=Math.tanh((i/128-1)*3.2)*.42;this.drive.curve=a}this.drive.connect(this.fx);this.warm=c.createWaveShaper();{const a=new Float32Array(257);for(let i=0;i<257;i++)a[i]=Math.tanh((i/128-1)*2.6)*.5;this.warm.curve=a}this.warm.connect(F('lowpass',900,.5,G(1,this.duck)));
  this.kicks=[];this.key=null;this.s=null;this.off=0;this.cut=18000}
 // The song is always running, so you join it wherever it has got to
 play(key,name,track){this.key=key;this.name=name;this.amp=size(name);this.set(track);const C=this.M.clock(name,track),now=this.c.currentTime+.06,r=C.bpm*4/60;this.C=C;this.step=Math.max(0,Math.ceil(C.p+(now-C.t)*r));this.next=C.t+(this.step-C.p)/r;this.kicks.length=0;this.tune();this.unroll(now);if(this.s.file)this.roll(now,(C.p+(now-C.t)*r)/r)}
 set(track){this.hs=null;this.track=track;this.dawn=track=='chill';this.s=song(this.name,track)}
 tune(){const t=this.c.currentTime,s=this.s;this.dl.delayTime.setTargetAtTime(60/this.C.bpm*.75,t,.02);this.trim.gain.setTargetAtTime((s.v??1)*(this.dawn?.92:1),t,.3)}
 noise(t,len,type,f,q,v,to){const s=this.c.createBufferSource();s.buffer=this.M.nb;const g=this.G(0,to);s.connect(this.F(type,f,q,g));g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0008,t+len);s.start(t,Math.random()*.8);s.stop(t+len+.02)}
 osc(t,len,type,f,v,to,a=.004){const o=this.c.createOscillator(),g=this.G(0,to);o.type=type;o.frequency.value=f;o.connect(g);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+a);g.gain.setValueAtTime(v,t+Math.max(a,len*.6));g.gain.linearRampToValueAtTime(.0001,t+len);o.start(t);o.stop(t+len+.02);return o}
 // struck sounds: loud at once, then ringing out. k and d add the metallic part: a second wave k times as fast bends the first by d
 ring(t,len,type,f,v,to,k=0,d=0,dl=.5){const c=this.c,o=c.createOscillator(),g=this.G(0,to);o.type=type;o.frequency.value=f;o.connect(g);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.003);g.gain.exponentialRampToValueAtTime(.0006,t+len);if(k){const m=c.createOscillator(),h=c.createGain();m.frequency.value=f*k;h.gain.setValueAtTime(f*d,t);h.gain.exponentialRampToValueAtTime(f*.01,t+len*dl);m.connect(h);h.connect(o.frequency);m.start(t);m.stop(t+len+.02)}o.start(t);o.stop(t+len+.02);return o}
 drum(t,len,f0,f1,v,to){const o=this.c.createOscillator(),g=this.G(0,to);o.frequency.setValueAtTime(f0,t);o.frequency.exponentialRampToValueAtTime(f1,t+len*.35);g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.001,t+len);o.connect(g);o.start(t);o.stop(t+len+.02)}
 vib(o,t,len,rate,cents){const l=this.c.createOscillator(),g=this.G(0,o.detune);l.frequency.value=rate;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(cents,t+len*.5);l.connect(g);l.start(t);l.stop(t+len+.02)}
 bassNote(t,six,m,type,e){const f=N(m+(m<30?12:0)),d=this.duck;
  if(type=='sub'){this.osc(t,six*2.4,'sine',f,.55,this.low,.01);this.osc(t,six*2.0,'triangle',f*2,.12,d,.01);return}
  if(type=='upright'){this.ring(t,six*5,'triangle',f,.56,this.low,2,.5,.12);this.osc(t,six*2.6,'sine',f,.26,this.low,.01);this.noise(t,.02,'bandpass',900,1,.12,d);return}
  if(type=='chip'){const b=this.F('lowpass',900,.7,d);this.osc(t,six*1.2,'square',f,.20,b);this.osc(t,six*1.4,'sine',f,.36,this.low);return}
  if(type=='reese'){const b=this.F('lowpass',e*.8,2,d);for(const x of[-14,13]){const o=this.osc(t,six*1.7,'sawtooth',f,.20,b,.008);o.detune.value=x}this.osc(t,six*1.7,'sine',f,.42,this.low,.006);return}
  const L={saw:[5,e,130,.36,.44,1.7],pluck:[3,e*1.5,190,.34,.46,1.5],growl:[7,e*1.25,170,.32,.42,1.15],acid:[13,e*2.6,220,.26,.36,1.0]}[type],b=this.F('lowpass',240,L[0],d);
  b.frequency.setValueAtTime(L[1],t);b.frequency.exponentialRampToValueAtTime(L[2],t+.2);this.osc(t,six*L[5],type=='acid'||type=='growl'?'square':'sawtooth',f,L[3],b);this.osc(t,six*L[5]*1.06,'sine',f,L[4],this.low)}
 // a held note whose brightness swings n times
 wobble(t,len,m,n,e){const f=N(m),b=this.F('lowpass',e*.55,7,this.duck),l=this.c.createOscillator(),g=this.c.createGain();l.type='triangle';l.frequency.value=n/len;g.gain.value=e*.48;l.connect(g);g.connect(b.frequency);l.start(t);l.stop(t+len+.02);for(const[w,x]of[['sawtooth',-9],['square',8]]){const o=this.osc(t,len*.96,w,f*2,.15,b,.01);o.detune.value=x}this.osc(t,len*.96,'sine',f,.52,this.low,.012)}
 stab(t,six,ch,type,e){const wet=f=>{f.connect(this.send);f.connect(this.rv);return f},s=this.s;
  if(type=='saw'){const f=wet(this.F('lowpass',s.cut,1.6,this.duck));f.frequency.setValueAtTime(e*1.8,t);f.frequency.exponentialRampToValueAtTime(e*.5,t+.26);for(const m of ch)for(const d of[-.07,.07])this.osc(t,.21,'sawtooth',N(m+d),.055,f,.006);return}
  const f=wet(this.F('lowpass',Math.min(9000,e*1.6),.6,this.duck)),n=3.4/ch.length;
  if(type=='reed'){for(const m of ch){this.osc(t,six*1.5,'sawtooth',N(m-.05),.050*n,f,.02);this.osc(t,six*1.5,'square',N(m+.06),.034*n,f,.02)}}
  else if(type=='brass'){f.frequency.setValueAtTime(500,t);f.frequency.linearRampToValueAtTime(e*1.5,t+.05);f.frequency.exponentialRampToValueAtTime(600,t+.24);for(const m of ch)this.osc(t,.20,'sawtooth',N(m),.085*n,f,.012)}
  else if(type=='organ'){for(const m of ch){this.osc(t,six*1.2,'sine',N(m),.058*n,f);this.osc(t,six*1.2,'sine',N(m+12),.038*n,f);this.osc(t,six*1.0,'sine',N(m+19),.024*n,f)}}
  else if(type=='ep'){for(const m of ch)this.ring(t,.9,'sine',N(m),.095*n,f,1,1.4,.5)}
  else if(type=='piano'){for(const m of ch){this.ring(t,.55,'triangle',N(m),.14*n,f,2,.5,.2);this.ring(t,.35,'sawtooth',N(m+12),.022*n,f)}}
  else if(type=='pan'){for(const m of ch)this.ring(t,.35,'sine',N(m+12),.075*n,f,2.01,1.1,.4)}
  else if(type=='chip')for(const m of ch)this.osc(t,six*1.4,'square',N(m),.038*n,f)}
 leadNote(t,six,m,type,v=1){const wet=f=>{f.connect(this.send);f.connect(this.rv);return f},f=N(m),d=this.duck;
  if(type=='square')this.osc(t,six*1.5,'square',f,.055*v,wet(this.F('lowpass',2300,2,d)),.008);
  else if(type=='reed'){const b=wet(this.F('lowpass',2600,.8,d));for(const x of[-5,6]){const o=this.osc(t,six*2.6,'sawtooth',f,.045*v,b,.03);o.detune.value=x}}
  else if(type=='piano'){const b=wet(this.F('lowpass',4200,.5,d));this.ring(t,.6,'triangle',f,.15*v,b,2,.6,.2);this.ring(t,.3,'sawtooth',f,.022*v,b)}
  else if(type=='kalimba'){const b=wet(this.F('lowpass',5200,.4,d));this.ring(t,.85,'sine',f,.15*v,b,3.98,.5,.10);this.ring(t,.12,'sine',f*5.4,.035*v,b)}
  else if(type=='bell'){const b=wet(this.F('lowpass',6500,.4,d));this.ring(t,1.3,'sine',f,.10*v,b,3.5,.8,.4)}
  else if(type=='pan'){const b=wet(this.F('lowpass',5200,.4,d));this.ring(t,.55,'sine',f,.17*v,b,2.01,1.0,.35);this.ring(t,.3,'sine',f*3,.03*v,b)}
  else if(type=='clang'){const b=wet(this.F('bandpass',1700,.7,d));this.ring(t,.5,'sine',f*2,.22*v,b,1.414,2.6,.8)}
  else if(type=='flute'){const b=wet(this.F('lowpass',3400,.5,d)),o=this.osc(t,six*2.5,'triangle',f,.115*v,b,.035);this.vib(o,t,six*2.5,5.6,22);this.noise(t,six*1.4,'bandpass',f*2,3,.05*v,b)}
  else if(type=='ghost'){const b=wet(this.F('lowpass',2600,.5,d)),o=this.osc(t,six*4.4,'sine',f,.075*v,b,.09);o.frequency.setValueAtTime(f*.89,t);o.frequency.exponentialRampToValueAtTime(f,t+.11);this.vib(o,t,six*4,6.2,38)}
  else if(type=='strings'){const b=wet(this.F('lowpass',3600,.5,d));for(const x of[-9,0,8]){const o=this.osc(t,six*3.1,'sawtooth',f,.034*v,b,.06);o.detune.value=x}}}
 // a recorded track: from place p (seconds) at audio time t. It carries .25 s from before its start, so the loop has no gap
 roll(t,p){const s=this.s,o=this.c.createBufferSource(),g=this.G(0,this.far);o.buffer=this.M.tape[s.piece].buf;o.loop=true;o.loopStart=.25;o.loopEnd=.25+s.len;o.connect(g);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(s.v,t+.02);p=(p%s.len+s.len)%s.len;o.start(t,.25+p);this.reel={o,g,s,t0:t-p,n:0,i:s.at.findIndex(x=>x>=p)};if(this.reel.i<0){this.reel.i=0;this.reel.n=1}}
 unroll(t,f=.05){const r=this.reel;if(!r)return;this.reel=null;r.g.gain.setTargetAtTime(0,t,f);r.o.stop(t+f*6)}
 // one sixteenth of a whole piece
 part(t,st){const s=this.s,b=st>>4,q=st&15,sec=(b>>3)%8,w=b&7,on=x=>s.form[sec].includes(x),six=60/this.C.bpm/4,B=this.bus,D=this.duck,far=this.cut<650,u=t+(q%2?six*s.sw:0),ch=s.ch[w],big=on('Q'),fill=on('F')&&w==7&&q>=8,rise=on('R')?(w*16+q)/128:0,pos=((b>>0)%64+q/16)/64,go=(L,k)=>{const x=L&&L.at[st%L.n];return x&&k&&!fill?x:null},r=()=>.88+.24*Math.random();
  const k=on('K')&&!fill&&w<(on('F')?6:8)?at(big&&s.kick2||s.kick,st):0;
  if(k){const hard=s.kt=='hard',warm=s.kt=='warm';if(warm)this.thud(t,k*(s.kv??1),far);else this.drum(t,hard?.36:.42,hard?240:165,hard?47:44,(hard?1.12:1)*k,this.low);if(!far&&!warm)this.noise(t,hard?.03:.018,'highpass',hard?1500:2500,.6,(hard?.45:.26)*k,B);
   if(k==1){this.kicks.push(t);const g=D.gain;g.cancelScheduledValues(t);g.setValueAtTime(s.dip,t);g.linearRampToValueAtTime(1,t+six*3.1)}}
  {const x=go(s.bass,on('B'));if(x)this.low1(u,x.n*six,x.c[0],s.bi,x.hard)}
  if(far)return;
  // the quiet part in the middle has no drums, so its tunes come forward
  if(q==0){this.fx.gain.setTargetAtTime((sec==5?s.mid??2.7:1.6)*(s.mid2??1)*(sec==5&&s.mid2?.7:1),t,.05);this.pads.gain.setTargetAtTime((sec==5?2.3:1.2)*(s.pg??1),t,.05)}
  if(on('D')&&!fill||fill&&s.snr!=null){let v=at(s.clap,st);if(v){for(const d of[0,.011,.021])this.noise(t+d,d>.02?.17:.03,'bandpass',1500,.9,.40*v,B);this.noise(t,.22,'highpass',3500,.6,.10*v,this.rv)}
   v=at(s.snr,st);if(v){v*=r();this.noise(u,.05+.10*v,'highpass',1500,.6,.30*v,B);this.drum(u,.12,235,172,.34*v,B);this.noise(u,.16,'highpass',3000,.6,.07*v,this.rv)}
   v=at(s.rim,st);if(v){this.ring(u,.055,'triangle',s.piece=='bikes'?2350:1650,.20*v,B,1.5,.6)}
   v=at(s.tom,st);if(v)this.drum(u,.24,[150,128,190,112][q%4],[92,80,118,70][q%4],.32*v,this.low)}
  if(on('H')){let v=at(s.open,st);if(v)this.noise(t,.16+.05*(b&1),'highpass',7600,.8,.20*v,B);v=at(s.hat,st);if(v)this.noise(u,v==1?.040:.028,'highpass',9000,.7,.10*v*r(),B);v=at(s.shk,st);if(v)this.noise(u,.05,'bandpass',6200,1.2,.11*v*r(),B);if(big&&s.kt=='hard'&&q%4==2)this.noise(t,.3,'bandpass',8800,2,.10,B)}
  if(on('P')){let v=at(s.cga,st);if(v){const p=[1,1.33,.84][(q*7)%3];this.ring(u,.18,'sine',230*p,.30*v*r(),B,1.5,.25,.2);this.noise(u,.012,'bandpass',1700,1,.14*v,B)}
   v=at(s.bell,st);if(v&&sec>2)for(const f of[562,845])this.ring(u,.11,'square',f,.022*v,B);v=at(s.tam,st);if(v){this.noise(u,.09,'highpass',8200,2,.14*v*r(),B);this.noise(u,.03,'bandpass',5200,4,.16*v,B)}}
  if(on('C')&&at(s.comp,st)&&!fill)this.comp(u,six*s.cl,ch,s.ci,rise);
  if(on('A')){for(const[p,d]of[[s.fig,0],[s.fig2,-12]]){const c=p&&p[q];if(c!=null&&c!='.'){const i=+c;this.fig(u,six,ch[i%ch.length]+12*Math.floor(i/ch.length)+d,s.fi,d?-.3:.3,pos,sec==5?w/8:rise,q)}}
   const x=go(s.acid,1);if(x)this.acid(t,x.n*six,x,sec,w,q,rise)}
  if(on('S')&&(s.lap&&this.hs!=s||q==0&&(w==0||ch.join()!=s.ch[w-1].join()))){this.hs=s;let n=1;while(w+n<8&&s.ch[w+n].join()==ch.join())n++;this.held(t,(n*16-(s.lap?q:0))*six*(s.lap??1),ch,s.pi,sec==5)}
  let x=go(s.lead,on('L'));if(x)for(const m of x.c)this.tune1(u,x.n*six,m,s.li,x,st);x=go(s.lead2,on('M'));if(x)for(const m of x.c)this.tune1(u,x.n*six,m,s.l2i,x,st);
  if(rise&&q%2==0)this.noise(t,.055,'bandpass',700+rise*4200,1.2,.04+.16*rise,B);if(on('F')&&w>5&&(w==6?q%4==0:q%(q<8?2:1)==0)){const v=.10+.22*((w-6)*16+q)/32;this.noise(t,.08,'highpass',1500,.6,v,B);this.drum(t,.08,240,180,v,B)}
  if((sec==7||sec==3)&&w==0&&q==0)this.noise(t,1.8,'highpass',4200,.4,.17,this.rv);
  if(sec==5&&w==7&&q==0)this.noise(t,six*16,'bandpass',2600,.7,.03,this.rv)}
 // a plucked string, worked out once every four notes and then tuned by playing it faster or slower
 string(t,len,m,kind,v,to,pan=0){const M=this.M,c=this.c,z=Math.round(m/4)*4,id=kind+z;let b=M.str[id];if(!b){const sr=c.sampleRate,n=Math.round(sr/N(z)-.5),T=kind=='oud'?1.1:1.9,L=sr*1.7|0,bf=c.createBuffer(1,L,sr),d=bf.getChannelData(0),dark=kind=='oud'?.55:.25,g=Math.pow(10,-3/(N(z)*T)),e=new Float32Array(n);let p=0;for(let i=0;i<n;i++)e[i]=p=p*dark+(Math.random()*2-1)*(1-dark);const pk=Math.max(1,n*(kind=='oud'?.21:.13)|0);let mx=0;for(let i=0;i<L;i++){d[i]=i<n?e[i]-e[(i-pk+n)%n]:g*.5*(d[i-n]+(i>n?d[i-n-1]:0));mx=Math.max(mx,Math.abs(d[i]))}for(let i=0;i<L;i++)d[i]*=.9/mx*Math.min(1,(L-i)/2000);b=M.str[id]={bf,f:sr/(n+.5)}}
  const o=c.createBufferSource(),g=this.G(v,to);o.buffer=b.bf;o.playbackRate.value=N(m)/b.f;if(pan&&c.createStereoPanner){g.disconnect();const p=c.createStereoPanner();p.pan.value=pan;g.connect(p);p.connect(to)}o.connect(g);g.gain.setValueAtTime(v,t+Math.max(.02,len*.85));g.gain.exponentialRampToValueAtTime(.001,t+len+.12);o.start(t);o.stop(t+len+.14);return o}
 low1(t,len,m,type,hard){if(m<28)m+=12;const f=N(m),d=this.duck,n=len*.92;
  if(type=='warm'){this.deep(t,n,m);return}
  if(type=='dub'){this.osc(t,n,'sine',f,.40,this.low,.012);this.osc(t,n,'triangle',f*2,.24,this.F('lowpass',700,.7,d),.012);this.noise(t,.02,'lowpass',500,1,.14,d)}
  else if(type=='round'){this.ring(t,n*1.5,'triangle',f,.50,this.low,2,.35,.12);this.osc(t,n,'sine',f,.26,this.low,.006);this.ring(t,n,'sawtooth',f*2,.07,this.F('lowpass',1100,1,d))}
  else if(type=='roll'){const b=this.F('lowpass',300,5,d);b.frequency.setValueAtTime(900,t);b.frequency.exponentialRampToValueAtTime(190,t+.17);this.osc(t,n,'sawtooth',f,.30,b,.004);this.osc(t,n,'sine',f,.46,this.low,.006)}
  else if(type=='fuzz'){const b=this.F('lowpass',700,1.4,d);b.frequency.setValueAtTime(1300,t);b.frequency.exponentialRampToValueAtTime(420,t+.2);this.osc(t,n,'square',f,.15,b,.006);this.string(t,n,m+12,'gtr',.16,b);this.osc(t,n,'sine',f,.50,this.low,.008)}
  else if(type=='rumble'){this.osc(t,n,'sine',f<48?f*2:f,.30,this.low,.015);this.osc(t,n,'sawtooth',f*2,.07,this.F('lowpass',210,2,d),.015)}
  else{const b=this.F('lowpass',420,1.5,d);b.frequency.setValueAtTime(330,t);b.frequency.linearRampToValueAtTime(820,t+n*.6);b.frequency.linearRampToValueAtTime(300,t+n);for(const x of[-17,15]){const o=this.osc(t,n,'sawtooth',f*(f<70?2:1),.17,b,.01);o.detune.value=x}this.osc(t,n,'sine',f,.48,this.low,.01)}}
 // a soft, heavy kick with a knock that small speakers can play
 thud(t,k,far){this.drum(t,.44,150,47,1.10*k,this.low);if(!far){this.drum(t,.13,330,120,.50*k,this.warm);this.noise(t,.014,'highpass',1800,.6,.15*k,this.bus)}}
 // a round bass: the deep note, and the same note driven warm so that it can be heard without a big speaker
 deep(t,n,m){const f=N(m),b=this.F('lowpass',520,1.2,this.warm);b.frequency.setValueAtTime(1000,t);b.frequency.exponentialRampToValueAtTime(380,t+Math.min(n,.22));const v=this.s.bg??1;this.osc(t,n,'sine',f,.42,this.low,.01);this.osc(t,n,'sawtooth',f,.42*v,b,.008);this.osc(t,n,'triangle',f*2,.30*v,b,.008)}
 comp(t,len,ch,type,rise){const X=this.fx;
  if(type=='skank'){const f=this.F('highpass',380,.6,this.F('lowpass',2900,.7,X));for(const m of ch){this.string(t,len,m+12,'gtr',.16,f);this.ring(t,len*1.1,'triangle',N(m+12),.075,f,2,.5,.3)}}
  else if(type=='chop'){const f=this.F('highpass',500,.6,X);for(const m of ch.slice(1))this.string(t,len,m,'gtr',.10,f)}
  else if(type=='twang'){const f=this.F('lowpass',2400,1.2,X);ch.slice(0,3).forEach((m,i)=>this.string(t+i*.018,len*1.6,m,'gtr',.17,f,-.35))}
  else if(type=='rave'){const f=this.F('lowpass',2600,2.5,X);f.frequency.setValueAtTime(3800,t);f.frequency.exponentialRampToValueAtTime(700,t+.22);for(const m of ch)for(const d of[-.11,.1])this.osc(t,len,'sawtooth',N(m+d),.050,f,.003)}
  else{ch=ch.slice(-4);const f=this.F('lowpass',1500+rise*2500,.6,X),n=3.6/ch.length;for(const m of ch)this.ring(t,len*1.9,'sine',N(m),.085*n,f,1,1.6,.35)}}
 fig(t,six,m,type,pan,pos,up,q){
  if(type=='bubble'){const f=this.F('lowpass',1500,.6,this.duck);for(const[k,v]of[[0,.055],[12,.035],[19,.018]])this.osc(t,six*.75,'sine',N(m+k),v,f,.004)}
  else if(type=='gtr')this.string(t,six*3,m+(pan>0?0:0),'gtr',pan>0?.20:.24,this.fx,pan*1.6);
  else{const c=600+2600*Math.pow(.5-.5*Math.cos(pos*Math.PI*2),1.2)+up*2600,f=this.F('lowpass',c,3.5,this.fx);f.frequency.setValueAtTime(c*(q%4?1.2:1.9),t);f.frequency.exponentialRampToValueAtTime(260,t+.20);for(const x of[-8,8]){const o=this.osc(t,.20,'sawtooth',N(m+12),.050*(q%4?.8:1),f,.003);o.detune.value=x}}}
 acid(t,len,x,sec,w,q,rise){const g=(sec*8+w+q/16)/64,c=260+1500*Math.pow(.5-.5*Math.cos(g*Math.PI*4+.6),1.4)+rise*2200,f=N(x.c[0]),a=this.F('lowpass',c,13,this.F('lowpass',c*1.7,2,this.drive)),n=len*(x.from!=null?1.15:.8),o=this.osc(t,n,sec%4==1?'square':'sawtooth',f,x.hard?.30:.20,a,.003);
  if(x.from!=null){o.frequency.setValueAtTime(N(x.from),t);o.frequency.exponentialRampToValueAtTime(f,t+.055)}const top=Math.min(9000,c*(x.hard?4.2:2.4));a.frequency.setValueAtTime(top,t);a.frequency.exponentialRampToValueAtTime(c*.7,t+(x.hard?.16:.11))}
 held(t,len,ch,type,brk){const p=this.pads,v=4/ch.length;
  if(type=='drone'){const f=this.F('lowpass',brk?1100:620,2.5,p);f.connect(this.rv);f.frequency.linearRampToValueAtTime(brk?1900:900,t+len*.5);f.frequency.linearRampToValueAtTime(500,t+len);for(const m of ch.slice(0,3)){const o=this.osc(t,len,'sawtooth',N(m),.034*v,f,.5);this.vib(o,t,len,.3,14)}return}
  const hi=type=='wide'?brk?2600:1300:type=='dark'?brk?1300:650:brk?1700:1000,f=this.F('lowpass',hi*.6,.6,p);f.connect(this.rv);f.frequency.setValueAtTime(hi*.6,t);f.frequency.linearRampToValueAtTime(hi,t+len*.7);for(const m of ch)for(const d of type=='wide'?[-9,10]:[-6]){const o=this.osc(t,len,'sawtooth',N(m),(brk?.040:.026)*v*(type=='wide'?.8:1.2),f,.45);o.detune.value=d}}
 tune1(t,len,m,type,x,st){const X=this.fx,f=N(m),n=len*.95,glide=o=>{if(x.from!=null){o.frequency.setValueAtTime(N(x.from),t);o.frequency.exponentialRampToValueAtTime(f,t+.07)}};
  if(type=='melodica'){const b=this.F('lowpass',2300,1.5,X),h=this.F('highpass',330,.5,b);for(const[w,d,v]of[['square',-4,.050],['sawtooth',5,.040]]){const o=this.osc(t,n,w,f,v,h,.035);o.detune.value=d;if(len>.3)this.vib(o,t,n,5.1,16)}}
  else if(type=='brass'){const b=this.F('lowpass',600,1,X);b.frequency.setValueAtTime(500,t);b.frequency.linearRampToValueAtTime(2300,t+.06);b.frequency.linearRampToValueAtTime(1300,t+n);for(const d of[-7,7]){const o=this.osc(t,n,'sawtooth',f,.045,b,.025);o.detune.value=d}}
  else if(type=='marimba'){const b=this.F('lowpass',5200,.4,X);this.ring(t,.55,'sine',f,.21,b,3.93,.45,.12);this.ring(t,.28,'sine',f*2,.05,b);this.noise(t,.012,'bandpass',1300,1,.12,b)}
  else if(type=='whistle'){const o=this.osc(t,n,'sine',f,.085,X,.05);glide(o);this.vib(o,t,n,5.4,20);this.noise(t,n*.9,'bandpass',f*1.02,9,.030,X)}
  else if(type=='soar'){const b=this.F('lowpass',2300,1.1,X);b.frequency.setValueAtTime(1500,t);b.frequency.linearRampToValueAtTime(3400,t+Math.min(n,.5));for(const d of[-13,0,12]){const o=this.osc(t,n,'sawtooth',f,.046,b,x.from!=null?.008:.03);o.detune.value=d;glide(o);if(!d&&len>.4)this.vib(o,t,n,5.3,15)}}
  else if(type=='glass')this.ring(t,1.2,'sine',f,.060,X,3.5,.6,.4);
  else if(type=='oud'){const b=this.F('lowpass',3600,.8,this.F('peaking',420,1,X)),v=x.hard?.50:.38,six=15/this.C.bpm;if(x.hard&&st%8==0)this.string(t-.045,.045,m-1,'oud',v*.5,b);if(len>six*5.5){for(let i=0;i*six*.5<n-.05;i++)this.string(t+i*six*.5,six*(i?.55:1),m,'oud',v*(i?.42+.25*Math.sin(Math.PI*i*six*.5/n):1),b)}else{this.string(t,n*1.2,m,'oud',v,b);this.string(t+.012,n*1.2,m,'oud',v*.5,b)}}
  else if(type=='reedy'){const b=this.F('bandpass',1150,.9,X);for(const d of[-3,4]){const o=this.osc(t,n,'sawtooth',f,.10,b,.07);o.detune.value=d;glide(o);this.vib(o,t,n,5.7,26)}this.noise(t,n*.8,'bandpass',f*2,4,.02,X)}
  else if(type=='vox'){const V=[[800,1180,2800],[460,860,2700],[560,1750,2500]][(st>>2)*5%3],g=this.G(1,X);const src=this.G(1,g);src.disconnect();V.forEach((h,i)=>{const b=this.F('bandpass',h,[7,9,10][i],this.G([1,.62,.3][i],g));src.connect(b)});for(const d of[-6,7]){const o=this.osc(t,n,'sawtooth',f,.15,src,.022);o.detune.value=d;if(x.from!=null)glide(o);else{o.frequency.setValueAtTime(f*.945,t);o.frequency.exponentialRampToValueAtTime(f,t+.05)}if(len>.3)this.vib(o,t,n,5.6,24)}this.noise(t,.03,'bandpass',3200,1,.05,g)}}
 one(t,st){if(this.s.piece&&!this.s.file)return this.part(t,st);const s=this.s,dawn=this.dawn,b=st>>4,q=st&15,sec=(b>>3)%8,ch=s.ch[(b>>1)%4],rt=s.root[(b>>1)%4],six=60/this.C.bpm/4,B=this.bus,far=this.cut<650;
  // eight-bar sections: groove, bass in, chords, full, full, break, build, drop. In the morning it only breathes in and out
  const brk=sec==5,fill=!dawn&&sec==6&&(b&7)==7&&q>=8,drums=!brk&&!fill,full=dawn?sec==3||sec==4||sec==6||sec==7:sec==3||sec==4||sec==7,hats=!brk||(b&7)>3,first=sec==0&&b<4,soft=dawn?.5:1;
  const sw=q%2?six*(s.sw??.17):0,u=t+sw,k=drums?hit(s.kick??F4,q):0;
  if(k){const hard=s.kt=='hard'&&!dawn;
   if(dawn)this.thud(t,.9*k,far);else{this.drum(t,.42,hard?230:165,hard?46:43,1.05*k,this.low);if(!far)this.noise(t,hard?.03:.018,'highpass',hard?1500:2500,.6,(hard?.42:.28)*k,B)}
   if(k==1){this.kicks.push(t);const g=this.duck.gain;g.cancelScheduledValues(t);g.setValueAtTime(dawn?.45:.34,t);g.linearRampToValueAtTime(1,t+six*3.1)}}
  if(s.rumble&&drums&&q%4)this.osc(t,six*.95,'sine',N(rt),[0,.16,.22,.12][q%4],this.low,.02);
  if(s.tom&&drums){const v=hit(s.tom,q);if(v)this.drum(u,.26,[150,128,190,112][q%4]*(q>8?1.25:1),[92,80,118,70][q%4],.40*v*soft,this.low)}
  // from far off only the bass is heard, so nothing else is made
  if(!far){
   if(drums&&!first){let v=hit(s.clap??BC,q);if(v){if(dawn)this.noise(t,.05,'bandpass',1900,3,.20*v,B);else{for(const d of[0,.011,.021])this.noise(t+d,d>.02?.17:.03,'bandpass',1500,.9,.42*v,B);this.noise(t,.2,'highpass',3500,.6,.10*v,this.rv)}}
    v=hit(s.snr,q);if(v){v*=dawn?.35:1;this.noise(u,.15,'highpass',1700,.6,.27*v,B);this.drum(u,.11,240,170,.30*v,B);this.noise(u,.18,'highpass',3000,.6,.05*v,this.rv)}}
   if(drums){let v=hit(s.rim,q);if(v)this.ring(u,.05,'triangle',1720,.16*v,B,1.5,.6);
    v=hit(s.clk,q);if(v&&!dawn){this.ring(u,.22+.1*(q%3),'sine',[830,1130,640][q%3],.12*v,B,1.73,3.2,.9);this.noise(u,.04,'highpass',5000,.7,.16*v,B)}}
   {const v=hit(s.cga,q);if(v&&(!first||dawn)){const p=[1,1.33,.84][(q*7)%3];this.ring(u,.17,'sine',230*p,.30*v*(dawn?.7:1),B,1.5,.25,.2);this.noise(u,.012,'bandpass',1700,1,.14*v,B)}}
   if(hats){let v=hit(s.open??OFF,q);if(v)this.noise(t,.15+.05*(b&1),'highpass',7600,.8,.21*v*(dawn?.4:1),B);
    v=s.hat==null?(q%4==0?.05:.095):hit(s.hat,q)*.095;if(v)this.noise(u,.032,'highpass',9200,.7,v*(.8+.4*Math.random())*(dawn?.6:1),B);
    v=hit(s.shk,q);if(v)this.noise(u,.05,'bandpass',6200,1.2,.13*v*(dawn?.8:1),B);
    v=hit(s.scr,q);if(v){const n=v==1?7:3;for(let i=0;i<n;i++)this.noise(u+i*.0125,.011,'bandpass',3300+i*150,2.2,.36*Math.sqrt(v)*soft,B)}}
   if(!dawn&&s.shk==null&&(full||sec==1)&&[3,6,10,13].includes(q))this.noise(u,.06,'bandpass',q==6?620:880,9,.55,B)}
  if(!brk&&!first||dawn&&brk)if(s.bt=='wobble'){const j=s.bass.findIndex(x=>x[0]==q);if(j>=0){const n=(s.bass[j+1]?.[0]??16)-q,w=[1,2,3,4,1.5][(j*3+b*2+(b>>2))%5]*n/4;this.wobble(t,six*n,rt+s.bass[j][1],Math.max(1,Math.round(w*2)/2),full?1500:900)}}else for(const[p,o]of s.bass)if(p==q&&(!dawn||p%2==0||s.bass.length<4))dawn?this.deep(u,six*2.3,rt+o+(rt+o<28?12:0)):this.bassNote(u,six,rt+o,s.bt||'saw',full?760:460);
  if(far)return;
  const chords=dawn||sec>=2||b>=64,rise=sec==6&&!dawn?1+.25*(b&7):1;
  if(chords&&!(dawn&&sec%2)&&s.stab.includes(q))this.stab(u,six,ch,s.st||'saw',s.cut*(dawn?.75:1.4+1.4*Math.min(1,(b%16)/14))*rise);
  // bubbling arcade notes
  if(s.seq&&chords&&(!dawn||q%2==0)){const i=s.seq[st%s.seq.length],f=this.F('lowpass',s.cut*(dawn?.6:1)*rise,1.2,this.duck);f.connect(this.send);this.osc(t,six*.8,'square',N(ch[i%ch.length]+12*Math.floor(i/ch.length)+12),.030,f)}
  if(q==0&&(b&1)==0&&(dawn||sec!=0)){const f=this.F('lowpass',brk||dawn?1500:520,.5,this.pads);f.connect(this.rv);const v=(brk?.085:dawn?.066:.05)*4/ch.length;for(const m of ch){this.osc(t,six*31.5,'triangle',N(m),v,f,dawn?1.1:.5);if(dawn){const o=this.osc(t,six*31.5,'sawtooth',N(m),v*.16,f,1.6);o.detune.value=7}}}
  // the tune
  const L=s.arp||s.lead,x=L[st%L.length],on=dawn?(sec==2||full||brk)&&(b&3)<2:(sec==4||brk||sec==7)&&(b&3)<(brk?4:2);
  if(on&&(s.arp?x!=null:x)&&!(dawn&&q%2)){const m=s.arp?ch[x%ch.length]+12*Math.floor(x/ch.length)+12*(s.lo||0):x;this.leadNote(u,six*(dawn?1.5:1),m,dawn&&(s.lt||'square')=='square'?'bell':s.lt||'square',dawn?.7:1)}
  if(!dawn&&sec==6&&q%2==0)this.noise(t,.05,'bandpass',900+((b&7)*16+q)*22,1.2,.05+.16*((b&7)*16+q)/128,B);if(!dawn&&sec==7&&(b&7)==0&&q==0)this.noise(t,1.6,'highpass',4200,.4,.2,this.rv)}
 turn(track,t){this.set(track);const g=this.pads.gain;g.setTargetAtTime(0,t,.06);this.pads=this.G(1,this.duck);let at=0;if(this.M.same(this.name,track)){const C=this.C=this.M.clock(this.name,track),r=C.bpm*4/60,q=C.p+(t-C.t)*r;at=q/r;this.step=Math.max(0,Math.ceil(q));this.next=this.s.file?t:C.t+(this.step-C.p)/r}else{this.step=this.s.file?0:384;this.next=t;this.C=this.M.clock(this.name,track,this.step,t)}this.tune();this.kicks=this.kicks.filter(k=>k<t);if(this.s.file)this.roll(t,at)}
 tick(now,track){if(!this.s||this.off)return;const lag=this.c.outputLatency||0;
  if(this.reel){const r=this.reel,s=r.s;if(this.track==track){if(!(now<this.fix)&&this.M.same(this.name,track)){this.fix=now+1;const C=this.M.clock(this.name,track),e=(C.p/(C.bpm*4/60)+now-C.t-(now-r.t0))%s.len,m=Math.abs(e);if(Math.min(m,s.len-m)>.05){this.play(this.key,this.name,track);return}}for(;;){const k=r.t0+r.n*s.len+s.at[r.i];if(k>now+.26)break;if(k>now-.2)this.kicks.push(k);if(++r.i>=s.at.length){r.i=0;r.n++}}while(this.kicks.length>1&&this.kicks[1]<=now-lag)this.kicks.shift();return}
   // on to another track, on the next beat
   const b=60/s.bpm,t=r.t0+Math.ceil((now+.06-r.t0)/b)*b;this.unroll(t,.03);this.turn(track,t);if(this.reel)return}
  // the tab was asleep: pick the song up again where it would be by now
  if(this.next<now-.2)this.play(this.key,this.name,this.track);
  // in a group: once a second, back in step with the others. Small differences are eased away, large ones jump
  if(!(now<this.fix)&&this.M.same(this.name,this.track)){this.fix=now+1;const C=this.M.clock(this.name,this.track),e=C.t+(this.step-C.p)/(C.bpm*4/60)-this.next;if(Math.abs(e)>.09)this.play(this.key,this.name,this.track);else{this.C=C;this.next+=Math.max(-.02,Math.min(.02,e))}}
  while(this.next<now+.26){if(this.track!=track&&this.step%4==0){// a new track comes in on the next beat, at a full part; the old long chords fade
   this.turn(track,this.next);if(this.reel)return}this.one(this.next,this.step++);this.next+=60/this.C.bpm/4}
  while(this.kicks.length>1&&this.kicks[1]<=now-lag)this.kicks.shift()}
 since(){const k=this.kicks[0],t=this.c.currentTime-(this.c.outputLatency||0);return k!=null&&k<=t?t-k:9}
 place(d,pan,lead,under=.42){const t=this.c.currentTime,near=Math.pow(16/Math.max(16,d),1.15),cut=Math.max(130,17000*Math.pow(Math.min(1,22/Math.max(d,1)),1.75));this.cut=lead?cut:Math.min(cut,420);
  this.vol.gain.setTargetAtTime(near*(lead?.82:under)*this.amp,t,lead?.22:.35);this.far.frequency.setTargetAtTime(this.cut,t,lead?.18:.3);if(this.pan.pan)this.pan.pan.setTargetAtTime(pan*Math.min(.65,d/60),t,.1)}
 // fade out, then the deck is free again
 stop(){if(!this.key||this.off)return;this.off=this.c.currentTime+.7;this.vol.gain.setTargetAtTime(0,this.c.currentTime,.13)}
 free(now){if(this.off&&now>this.off){this.off=0;this.unroll(now);this.key=this.s=null;this.kicks.length=0}return!this.key}
}
// Sound cars far across the playa. All that carries this far is the drum and the bass line, so that is all it makes: a few plain notes a second,
// with no echo and no room. Which cars you catch changes by itself, and the wind makes them come and go. FAR is how loud they are altogether.
const FAR=.26;
class Distance{
 constructor(M,n){const c=this.c=M.c;this.M=M;this.v=[];for(let i=0;i<n;i++){const g=M.G(0,M.out),p=c.createStereoPanner?c.createStereoPanner():M.G(1,g);if(c.createStereoPanner)p.connect(g);this.v.push({g,p,f:M.F('lowpass',200,.6,p),key:null,until:0,w:i*2.1})}}
 // list: [{key,song,d,pan}]. Called a few times a second
 hear(list,track){if(PIECES[this.M.track]?.solo)list=[];const now=this.c.currentTime;this.track=track;const ok=x=>SONGS[x.song]&&!this.M.deck(x.key)&&x.d<900;
  this.v.forEach((v,i)=>{let x=v.key!=null&&list.find(x=>x.key===v.key);
   if(v.key!=null&&(!x||!ok(x)||now>v.until)){v.g.gain.setTargetAtTime(0,now,.8);v.key=null;v.until=now+3+Math.random()*(i?14:5);return}
   if(v.key==null){if(now<v.until)return;// the big systems carry furthest, and a near one usually wins
    const P=list.filter(x=>ok(x)&&!this.v.some(o=>o.key===x.key)).map(x=>[x,size(x.song)**3/Math.pow(Math.max(40,x.d),1.4)]);let r=Math.random()*P.reduce((a,p)=>a+p[1],0);x=P.find(p=>(r-=p[1])<=0)?.[0];if(!x)return;
    v.key=x.key;v.name=x.song;v.until=now+16+Math.random()*22;v.step=16*Math.floor(Math.random()*8);v.next=now+.15}
   const near=Math.min(1,Math.max(.34,90/(x.d+30))),wind=.72+.28*Math.sin(now*.31+v.w)*Math.sin(now*.13+v.w*2);
   v.g.gain.setTargetAtTime(FAR*near*wind*Math.sqrt(size(x.song)),now,1.1);v.f.frequency.setTargetAtTime(170+190*near,now,.6);if(v.p.pan)v.p.pan.setTargetAtTime(x.pan*.7,now,.5)})}
 quiet(){const now=this.c.currentTime;for(const v of this.v)if(v.key!=null){v.key=null;v.until=now+2;v.g.gain.setTargetAtTime(0,now,.4)}}
 note(t,len,type,f,a,to,f1){const c=this.c,o=c.createOscillator(),g=c.createGain();o.type=type;o.frequency.setValueAtTime(f,t);if(f1)o.frequency.exponentialRampToValueAtTime(f1,t+.08);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(a,t+.008);g.gain.exponentialRampToValueAtTime(.002,t+len);o.connect(g);g.connect(to);o.start(t);o.stop(t+len+.02)}
 tick(now){for(const v of this.v){if(v.key==null)continue;if(v.next<now-.2)v.next=now+.05;const s=song(v.name,this.track),six=15/tempo(v.name,this.track);
   while(v.next<now+.26){const q=v.step&15,rt=s.root[(v.step>>5)%4],t=v.next;if(hit(s.kick??F4,q)==1)this.note(t,.30,'sine',135,1,v.f,46);
    for(const[p,o]of s.bass)if(p==q){const m=rt+o,f=N(m+(m<30?12:0));this.note(t,six*2.1,'triangle',f,.62,v.f);this.note(t,six*1.8,'sawtooth',f*2,.26,v.f)}v.step++;v.next+=six}}}
}
export class Music{
 // max: how many cars can be heard at once. One fewer than the decks, so a car can fade out while another fades in
 constructor(c,out,max=2){this.c=c;this.out=out;this.max=max;this.G=(v,to)=>{const g=c.createGain();g.gain.value=v;g.connect(to);return g};this.F=(t,f,q,to)=>{const b=c.createBiquadFilter();b.type=t;b.frequency.value=f;b.Q.value=q;b.connect(to);return b};
  const n=c.sampleRate*1.7|0,ir=this.ir=c.createBuffer(2,n,c.sampleRate);for(let k=0;k<2;k++){const d=ir.getChannelData(k);for(let i=0;i<n;i++)d[i]=(Math.random()*2-1)*Math.pow(1-i/n,3.2)}
  const nb=this.nb=c.createBuffer(1,c.sampleRate,c.sampleRate),d=nb.getChannelData(0);for(let i=0;i<d.length;i++)d[i]=Math.random()*2-1;
  this.str={};this.tape={};this.clocks={};this.track='own';this.lead=null;this.decks=[];for(let i=0;i<=max;i++)this.decks.push(new Deck(this));this.far=new Distance(this,max>1?2:1)}
 // sync: {name,track,p(t,bpm)}, what the whole group hears. Songs that are not it keep their own time
 same(name,track){const s=this.sync;return!!s&&s.track==track&&(!!PIECES[track]||s.name==name)}
 // where a song is: at audio time t it was at step p. Songs start as the chords come in
 clock(name,track,p,t){if(PIECES[track])name=track;if(this.same(name,track)){const t=this.c.currentTime,bpm=tempo(name,track);return this.clocks[name]={p:this.sync.p(t,bpm)-(PIECES[track]?.file?384:0),t,bpm,track}}let C=this.clocks[name];if(C&&p==null&&C.track==track)return C;const now=this.c.currentTime;if(p==null){t=now;p=C?C.p+(now-C.t)*C.bpm*4/60:PIECES[track]?.file?0:256}return this.clocks[name]={p,t,bpm:tempo(name,track),track}}
 // fetch a recorded track. Phones keep it at half the sample rate, which halves the memory; only the newest one is kept
 load(k){const T=this.tape[k];if(T)return T.buf;const now=Date.now();if(now<(this.wait||0))return null;const t=this.tape[k]={};const rate=this.max>1?this.c.sampleRate:24000;
  fetch(PIECES[k].file).then(r=>{if(!r.ok)throw r.status;return r.arrayBuffer()}).then(b=>new (self.OfflineAudioContext||self.webkitOfflineAudioContext)(2,1,rate).decodeAudioData(b)).then(b=>{t.buf=b;for(const o in this.tape)if(o!=k&&this.tape[o].buf&&!this.decks.some(d=>d.track==o))delete this.tape[o]}).catch(()=>{delete this.tape[k];this.wait=Date.now()+4000});return null}
 // who plays now. list: [{key,song,d,pan,own}], d is the distance, own marks the visitor's car, which always leads. track: one of TRACKS
 mix(list,track='own',rest=PIECES[track]?'own':track){const now=this.c.currentTime;if(PIECES[track]?.file&&!this.load(track))track=this.was&&(!PIECES[this.was]?.file||this.tape[this.was]?.buf)?this.was:rest;this.was=track;this.track=track;for(const x of this.decks)x.free(now);list=list.filter(x=>SONGS[x.song]).sort((a,b)=>a.d-b.d);
  // without a car of your own the main one only changes when another is clearly closer
  const own=list.find(x=>x.own),was=list.find(x=>x.key===this.lead),L=own||(was&&list[0]!==was&&was.d<list[0].d*1.15+1?was:list[0]);this.lead=L?L.key:null;
  const play=L?[L,...list.filter(x=>x!==L&&x.d<170&&!PIECES[track]?.solo)].slice(0,this.max):[];for(const x of this.decks)if(x.key&&!play.some(p=>p.key===x.key))x.stop();
  for(const p of play){let x=this.decks.find(x=>x.key===p.key);if(x&&x.off)x.off=0;if(!x){x=this.decks.find(x=>!x.key);if(!x)continue;x.play(p.key,p.song,p===L?track:rest)}else if(x.name!=p.song&&x.s){x.pads.gain.setTargetAtTime(0,now,.06);x.pads=this.G(1,x.duck);x.play(p.key,p.song,p===L?track:rest)}x.want=p===L?track:rest;x.place(p.d,p.pan,p===L,own?.24:.42)}}
 tick(){if(this.c.state!='running')return;const now=this.c.currentTime;for(const x of this.decks)x.tick(now,x.want??this.track);this.far.tick(now)}
 deck(key){return this.decks.find(x=>x.key===key&&!x.off)}
 // when the last kick of this car sounded, and how many seconds ago
 kick(key){return this.deck(key)?.kicks[0]}
 since(key=this.lead){return this.deck(key)?.since()??9}
}
