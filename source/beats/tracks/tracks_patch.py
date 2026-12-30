# Four tracks for every car, a track button, and quieter small cars. Run: python3 tracks_patch.py <site folder>. Changes nothing unless every line it needs is there.
import sys,os
d=sys.argv[1];T={n:open(os.path.join(d,n)).read() for n in('music.js','app.js','index.html')}
def rep(n,o,x,c=1):
    assert T[n].count(o)==c,(n,T[n].count(o),o[:100]);T[n]=T[n].replace(o,x)
M='music.js';A='app.js';H='index.html'
rep(M,"const SLOW=.92;\n","""const SLOW=.92;
// ---- Tracks. Every car can play each of them in its own key, at its own speed and with its own sounds, so no two cars match.
//  own: the car's song   chill: the morning version   deep: dark, driving night music   bass: half-time with a wobbling bass
export const TRACKS=[['own','Car’s song'],['chill','Slow sunrise'],['deep','Deep night'],['bass','Heavy bass']];
// what plays if the visitor has not chosen, by the hour on the time slider
export const byHour=h=>h<11?'chill':h>=20.6?'deep':'own';
// how loud each car is. The big sound systems are at 1, a small cart is about half
const SIZE={heart:1,maya:1,galaxy:1,cumbia:.94,disco:.94,rainbow:.83,contessa:.78,pans:.78,guide:.78,pulpo:.75,sepia:.70,haul:.64,beacon:.64,forge:.61,fusion:.59,snail:.56,arcade:.52,ghost:.50,stride:.48};
export const size=name=>SIZE[name]??.68;
const soft=p=>p&&p.replace(/o/g,'.').replace(/x/g,'o'),made={};
function song(name,track){const s=SONGS[name];if(!s||track=='own'||track=='chill')return s;const id=name+track;if(made[id])return made[id];
 const i=Object.keys(SONGS).indexOf(name);let r=s.root[0]%12;while(r<30)r+=12;const c=r+(r>35?12:24),up=i%2?1:-2,last=i%2?[c+1,c+5,c+8,c+13]:[c-2,c+2,c+5,c+10],m=[c,c+7,c+10,c+15];
 // the drums a car is known for stay, further back
 const own={clk:soft(s.clk),cga:soft(s.cga),scr:soft(s.scr),tom:soft(s.tom),seq:null,arp:null,lead:null,lt:s.lt||'square',lo:s.lo??1,ch:[m,m,m,last],root:[r,r,r,r+up]};
 const thin=[[4,R,R,R,R,R,3,R,R,R,R,R,2,R,R,R,R,R,R,R,R,R,R,R,1,R,R,2,R,R,R,R],[0,R,R,2,R,R,3,R,R,R,2,R,R,R,R,R],[3,R,R,3,R,R,R,R,4,R,R,R,R,R,2,R]][i%3];
 if(track=='bass')return made[id]={...own,bpm:138+i%5,sw:.06,kt:'hard',kick:['x.....x.........','x.........x.....','x..x......x.....'][i%3],snr:'........x.......',clap:'........x.......',hat:['x.x.x.x.x.x.x.xx','x.xxx.x.x.xxx.x.'][i%2],open:'..............x.',shk:'',
  bass:[[[0,0],[6,0],[10,3],[12,0]],[[0,0],[3,0],[8,0],[14,1]],[[0,0],[4,0],[7,12],[8,0],[12,-2]]][i%3],bt:'wobble',stab:[[4],[6,14],[11]][i%3],st:'saw',cut:700,arp:thin,v:.92,punch:Math.max(.5,s.punch*1.1)};
 return made[id]={...own,bpm:122+i*5%8,sw:.08,kt:'hard',kick:F4,snr:'',clap:BC,hat:['xoxoxoxoxoxoxoxo','x.xox.xox.xox.xo','oxoxoxoxoxoxoxox'][i%3],open:OFF,shk:i%2?'xoxoxoxoxoxoxoxo':'',rumble:i%2,
  bass:[[[2,0],[3,0],[6,0],[7,0],[10,0],[11,0],[14,0],[15,1]],[[2,0],[6,0],[10,0],[13,3],[14,0]],[[2,0],[3,0],[6,0],[8,0],[10,0],[11,10],[14,-2]],[[3,0],[6,0],[9,0],[11,0],[14,12]]][i%4],bt:['growl','reese','acid','reese','saw'][i%5],
  stab:[[3],[3,6],[10],[0,3,6,11]][i%4],st:'saw',cut:480,arp:thin,v:.98,punch:Math.max(.5,s.punch*1.15)}}
""")
rep(M,"""export const tempo=(name,dawn)=>SONGS[name]?SONGS[name].bpm*(dawn?SLOW:1):120;
export const punch=(name,dawn)=>(SONGS[name]?.punch??0)*(dawn?.6:1);""","""export const tempo=(name,track='own')=>SONGS[name]?song(name,track).bpm*(track=='chill'?SLOW:1):120;
export const punch=(name,track='own')=>(song(name,track)?.punch??0)*(track=='chill'?.6:1);""")
rep(M,"this.duck=G(1,this.bus);","this.duck=G(1,this.bus);this.pads=G(1,this.duck);")
rep(M,"play(key,name,dawn){this.key=key;this.name=name;this.s=SONGS[name];this.dawn=dawn;const C=this.M.clock(name,dawn),","play(key,name,track){this.key=key;this.name=name;this.amp=size(name);this.set(track);const C=this.M.clock(name,track),")
rep(M," tune(){"," set(track){this.track=track;this.dawn=track=='chill';this.s=song(this.name,track)}\n tune(){")
rep(M," stab(t,six,ch,type,e){"," // a held note whose brightness swings n times\n"
" wobble(t,len,m,n,e){const f=N(m),b=this.F('lowpass',e*.55,7,this.duck),l=this.c.createOscillator(),g=this.c.createGain();l.type='triangle';l.frequency.value=n/len;g.gain.value=e*.48;l.connect(g);g.connect(b.frequency);l.start(t);l.stop(t+len+.02);for(const[w,x]of[['sawtooth',-9],['square',8]]){const o=this.osc(t,len*.96,w,f*2,.15,b,.01);o.detune.value=x}this.osc(t,len*.96,'sine',f,.52,this.low,.012)}\n"
" stab(t,six,ch,type,e){")
rep(M,"  const L={saw:","  if(type=='reese'){const b=this.F('lowpass',e*.8,2,d);for(const x of[-14,13]){const o=this.osc(t,six*1.7,'sawtooth',f,.20,b,.008);o.detune.value=x}this.osc(t,six*1.7,'sine',f,.42,this.low,.006);return}\n  const L={saw:")
rep(M,"  if(s.tom&&drums){","  if(s.rumble&&drums&&q%4)this.osc(t,six*.95,'sine',N(rt),[0,.16,.22,.12][q%4],this.low,.02);\n  if(s.tom&&drums){")
rep(M,"for(const[p,o]of s.bass)if(p==q&&(!dawn||p%4==0||p==6||p==14))","if(s.bt=='wobble'){const j=s.bass.findIndex(x=>x[0]==q);if(j>=0){const n=(s.bass[j+1]?.[0]??16)-q,w=[1,2,3,4,1.5][(j*3+b*2+(b>>2))%5]*n/4;this.wobble(t,six*n,rt+s.bass[j][1],Math.max(1,Math.round(w*2)/2),full?1500:900)}}else for(const[p,o]of s.bass)if(p==q&&(!dawn||p%4==0||p==6||p==14))")
rep(M,"const f=this.F('lowpass',brk||dawn?1500:520,.5,this.duck);","const f=this.F('lowpass',brk||dawn?1500:520,.5,this.pads);")
rep(M," tick(now,dawn){"," tick(now,track){")
rep(M,"this.play(this.key,this.name,this.dawn);","this.play(this.key,this.name,this.track);")
rep(M,"if(this.dawn!=dawn&&this.step%16==0){this.dawn=dawn;this.C=this.M.clock(this.name,dawn,this.step,this.next);this.tune()}",
"""if(this.track!=track&&this.step%4==0){// a new track comes in on the next beat, at a full part; the old long chords fade
   this.set(track);const t=this.next,g=this.pads.gain;g.setTargetAtTime(0,t,.06);this.pads=this.G(1,this.duck);this.step=384;this.C=this.M.clock(this.name,track,this.step,t);this.tune()}""")
rep(M,"near*(lead?.82:.42)","near*(lead?.82:.42)*this.amp")
rep(M,"this.dawn=false;this.lead=null;","this.track='own';this.lead=null;")
rep(M,"clock(name,dawn,p,t){","clock(name,track,p,t){");rep(M,"C.dawn==dawn)return C","C.track==track)return C");rep(M,"bpm:tempo(name,dawn),dawn}","bpm:tempo(name,track),track}")
rep(M,"dawn: play the morning version","track: one of TRACKS")
rep(M,"mix(list,dawn=false){","mix(list,track='own'){");rep(M,"this.dawn=dawn;for(const x of this.decks)x.free(now)","this.track=track;for(const x of this.decks)x.free(now)")
rep(M,"x.play(p.key,p.song,dawn)","x.play(p.key,p.song,track)");rep(M,"x.tick(now,this.dawn)","x.tick(now,this.track)")
# the page
rep(A,"import {tempo,punch} from './music.js';","import {tempo,punch,TRACKS,byHour} from './music.js';")
rep(A,"function music(dt){","// the track the visitor picked, or the one that fits the hour\nconst trackNow=()=>state.track||byHour(state.to??state.t);\nfunction music(dt){")
rep(A,"dawn=(state.to??state.t)<11,live=","track=trackNow(),live=")
rep(A,"M.mix(snd.on?L:[],dawn)","M.mix(snd.on?L:[],track)");rep(A,"punch(r.c.song,dawn)","punch(r.c.song,track)");rep(A,"tempo(r.c.song,dawn)","tempo(r.c.song,track)")
rep(A,"tempo(r.c.song,(state.to??state.t)<11)","tempo(r.c.song,trackNow())")
rep(A,"Mornings (before 11) play the gentler version","The track is picked by the hour, or by the visitor")
rep(A,"const syncTools=()=>{$('#mus').setAttribute('aria-pressed',want&&song);","""// the note icon: each press plays the next track. Landing on the one that fits the hour hands the choice back to the clock
let trkT=0;const showTrack=()=>{const i=TRACKS.findIndex(x=>x[0]==trackNow()),b=$('#trk'),on=want&&song,n=on?TRACKS[i][1]:'Music off';b.dataset.n=i;b.classList.toggle('off',!on);b.title='Track: '+n;b.setAttribute('aria-label','Track: '+n+'. Press for the next one');return n},sayTrack=()=>{const s=$('#trk span');s.textContent=showTrack();s.classList.add('on');clearTimeout(trkT);trkT=setTimeout(()=>s.classList.remove('on'),2200)};
function nextTrack(){if(want&&song){const i=TRACKS.findIndex(x=>x[0]==trackNow()),n=TRACKS[(i+1)%TRACKS.length][0];state.track=n==byHour(state.to??state.t)?null:n}else{want=song=true;keep('artcars-sound');keep('artcars-music');mute()}sound();syncTools();sayTrack()}
const syncTools=()=>{showTrack();$('#mus').setAttribute('aria-pressed',want&&song);""")
rep(A,"e.target.closest?.('#snd,#mus')","e.target.closest?.('#snd,#mus,#trk')")
rep(A,"$('#mus').onclick=toggleMusic;","$('#mus').onclick=toggleMusic;$('#trk').onclick=nextTrack;showTrack();")
rep(A,"if(e.code=='KeyM')toggleMusic();","if(e.code=='KeyM')toggleMusic();if(e.code=='KeyN')nextTrack();")
rep(A,"function syncTime(){","function syncTime(){showTrack();")
rep(H,'<div id="sun" role="group" aria-label="Time of day">','<div id="sun" role="group" aria-label="Time of day"><button id="trk" aria-label="Next track" title="Next track"><svg viewBox="0 0 28 26" aria-hidden="true"><path d="M11 16V4.500l10-2V14M8.300 13.500a2.700 2.500 0 1 1 0 5 2.700 2.500 0 0 1 0-5zM18.300 11.500a2.700 2.500 0 1 1 0 5 2.700 2.500 0 0 1 0-5z"/><g><circle cx="6.500" cy="24" r="1.700"/><circle cx="11.500" cy="24" r="1.700"/><circle cx="16.500" cy="24" r="1.700"/><circle cx="21.500" cy="24" r="1.700"/></g></svg><span aria-live="polite"></span></button>')
rep(H,'M music, X lasers','M music, N next track, X lasers')
s=T[H];i=s.rindex('</style>');T[H]=s[:i]+"""#sun{position:relative}#sun #trk{position:absolute;right:100%;top:0;height:42px}#sun #trk svg{height:26px}#trk g{fill:currentColor;stroke:none;opacity:.4}#trk[data-n="0"] circle:nth-child(1),#trk[data-n="1"] circle:nth-child(2),#trk[data-n="2"] circle:nth-child(3),#trk[data-n="3"] circle:nth-child(4){fill:#ff8a3c}#trk[data-n] g{opacity:1}#trk circle{fill:#fff9}#sun #trk.off{opacity:.4}#trk span{position:absolute;top:45px;right:6px;white-space:nowrap;font-size:14px;font-weight:600;line-height:1.1;text-shadow:0 0 6px #000a,0 1px 3px #0008;opacity:0;transition:opacity .25s;pointer-events:none}#trk span.on{opacity:1}
"""+s[i:]
for n in T:open(os.path.join(d,n),'w').write(T[n])
print('ok')
