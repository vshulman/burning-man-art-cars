import sys
def patch_music(s,here):
    p=open(here+'pieces.js').read(); m=open(here+'methods.js').read()
    def r(a,b):
        nonlocal s
        assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
    r("class Deck{\n",p+"class Deck{\n")
    r(" one(t,st){const s=this.s,",m+" one(t,st){if(this.s.piece)return this.part(t,st);const s=this.s,")
    r("this.kicks=[];this.key=null;","// where the whole pieces sound: dry, with a little echo and room\n  this.fx=G(1,this.duck);this.fx.connect(G(.55,this.send));this.fx.connect(G(.8,this.rv));this.drive=c.createWaveShaper();{const a=new Float32Array(257);for(let i=0;i<257;i++)a[i]=Math.tanh((i/128-1)*3.2)*.42;this.drive.curve=a}this.drive.connect(this.fx);this.warm=c.createWaveShaper();{const a=new Float32Array(257);for(let i=0;i<257;i++)a[i]=Math.tanh((i/128-1)*2.6)*.5;this.warm.curve=a}this.warm.connect(F('lowpass',900,.5,G(1,this.duck)));\n  this.kicks=[];this.key=null;")
    r("this.clocks={};","this.str={};this.clocks={};")
    r("x.place(p.d,p.pan,p===L,own?.24:.42)","x.want=p===L?track:rest;x.place(p.d,p.pan,p===L,own?.24:.42)")
    r("x.play(p.key,p.song,track)","x.play(p.key,p.song,p===L?track:rest)")
    r("mix(list,track='own'){","mix(list,track='own',rest=PIECES[track]?'own':track){")
    r("x.tick(now,this.track)","x.tick(now,x.want??this.track)")
    r("let C=this.clocks[name];","if(PIECES[track])name=track;let C=this.clocks[name];")
    r("export const tempo=(name,track='own')=>","export const tempo=(name,track='own')=>PIECES[track]?PIECES[track].bpm:")
    r("export const punch=(name,track='own')=>","export const punch=(name,track='own')=>PIECES[track]?PIECES[track].punch:")
    i=s.index("export const TRACKS="); j=s.index("\n",i)
    s=s[:j].rstrip(';')[:-1]+""",
 ['shade','Shade structure'],['dusk','Last light'],['fence','Trash fence']];
// what the icon offers, by the hour: morning, day, evening, night
export const offer=h=>h<11?['chill','own','shade','dusk']:h<17?['own','shade','chill','bass']:h<20.6?['own','dusk','shade','bass']:['deep','own','fence','dusk','bass'];
// what every other car plays: a whole piece is only for your own
export const rest=(track,h)=>PIECES[track]?byHour(h):track;"""+s[j:]
    i=s.index("function song(") ; k=s.index("{",i)
    s=s[:k+1]+"if(PIECES[track])return PIECES[track];"+s[k+1:]
    return s
def patch_morning(s):
    """the slow sunrise of every car, with a fuller kick and bass"""
    def r(a,b):
        nonlocal s
        assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
    r("if(dawn)this.drum(t,.34,105,46,.80*k,this.low);else{","if(dawn)this.thud(t,.9*k,far);else{")
    r("(!dawn||p%4==0||p==6||p==14))this.bassNote(u,six,rt+o,dawn?'sub':s.bt||'saw',full?760:460)","(!dawn||p%2==0||s.bass.length<4))dawn?this.deep(u,six*2.3,rt+o+(rt+o<28?12:0)):this.bassNote(u,six,rt+o,s.bt||'saw',full?760:460)")
    r("(this.dawn?.80:1)","(this.dawn?.92:1)")
    r("g.setValueAtTime(dawn?.6:.34,t)","g.setValueAtTime(dawn?.45:.34,t)")
    return s
def patch_app(s):
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
    r("import {tempo,punch,TRACKS,byHour,subs} from './music.js'","import {tempo,punch,TRACKS,byHour,subs,offer,rest as others} from './music.js'")
    r("const trackNow=()=>state.track||byHour(state.to??state.t);","const trackNow=()=>state.track||byHour(state.to??state.t),trackOf=r=>snd.music&&snd.music.deck(r.key)?.track||(r==rig?trackNow():others(trackNow(),state.to??state.t));")
    r("if(M)M.mix(snd.on?L:[],track);","const rest=others(track,state.to??state.t);if(M)M.mix(snd.on?L:[],track,rest);")
    r("M.far.hear(F,track)","M.far.hear(F,rest)")
    r("const p=punch(r.c.song,track),x=live&&M.deck(k);","const x=live&&M.deck(k),own=x&&x.track||(r==rig?track:rest),p=punch(r.c.song,own);")
    r("const T=60/tempo(r.c.song,track),e=t%T;","const T=60/tempo(r.c.song,own),e=t%T;")
    r("tempo(r.c.song,trackNow()):120","tempo(r.c.song,r==rig?trackNow():others(trackNow(),state.to??state.t)):120")
    r("const trackNow=()=>state.track||byHour(state.to??state.t),trackOf=r=>snd.music&&snd.music.deck(r.key)?.track||(r==rig?trackNow():others(trackNow(),state.to??state.t));","const trackNow=()=>state.track||byHour(state.to??state.t);")
    r("const showTrack=()=>{const i=TRACKS.findIndex(x=>x[0]==trackNow()),","// the Track row in the menu and the N key go through the tracks that suit the hour; one picked earlier stays in the list\nconst tracksNow=()=>{const l=offer(state.to??state.t),n=trackNow();return l.includes(n)?l:[...l.slice(0,-1),n]};\nconst showTrack=()=>{const i=tracksNow().indexOf(trackNow()),")
    r("n=on?TRACKS[i][1]:'Music off'","n=on?TRACKS.find(x=>x[0]==trackNow())[1]:'Music off'")
    r("const i=TRACKS.findIndex(x=>x[0]==trackNow()),n=TRACKS[(i+1)%TRACKS.length][0];","const l=tracksNow(),n=l[(l.indexOf(trackNow())+1)%l.length];")
    return s
if __name__=='__main__':
    import os
    h=os.path.dirname(os.path.abspath(__file__))+'/'; d=sys.argv[1].rstrip('/')+'/'
    f={'music.js':lambda s:patch_morning(patch_music(s,h)) if '--morning' in sys.argv else patch_music(s,h),'app.js':patch_app}
    new={k:f[k](open(d+k).read()) for k in f}   # everything must match before anything is written
    for k in new: open(d+k,'w').write(new[k])
    print('new tracks in',d)
