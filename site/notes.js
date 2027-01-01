// Anonymous notes about how the game runs, sent to driveplaya.com/note (telemetry/worker.js). Exactly what is in a note: telemetry/README.md.
// No name, no cookie, no IP address, nothing that recognises a visitor who comes back. The visit number is made up when the page opens and is gone when it closes.
// Only on driveplaya.com. It asks for nothing while the game loads: the first note goes out four seconds after the start screen is up.
const H=location.hostname,Q=new URLSearchParams(location.search),live=/^(www\.)?driveplaya\.com$/.test(H)||Q.get('notes')=='1'&&/^(localhost|127\.0\.0\.1)$/.test(H);
const get=(s,k)=>{try{return s().getItem(k)}catch(e){return null}},put=(s,k,v)=>{try{v==null?s().removeItem(k):s().setItem(k,v)}catch(e){}},L=()=>localStorage,S=()=>sessionStorage,MARK='artcars-open';
if(Q.has('me'))put(L,'artcars-me',Q.get('me')=='0'?null:'1');// driveplaya.com/?me=1, once on each of our own devices, keeps them apart; ?me=0 takes it back
function run(){
 const who=navigator.webdriver||Q.has('test')?'test':get(L,'artcars-me')?'me':'visitor',ua=navigator.userAgent,v=re=>(ua.match(re)||[])[1]||'';
 const ipad=/iPad/.test(ua)||/Mac/.test(ua)&&navigator.maxTouchPoints>1,dev=/iPhone|iPod/.test(ua)?'iPhone':ipad?'iPad':/Android/.test(ua)?/Mobile/.test(ua)?'Android phone':'Android tablet':'computer';
 const os=dev=='iPhone'||ipad?'iOS '+(v(/Version\/(\d+)/)||v(/OS (\d+)_/)):/Android/.test(ua)?'Android '+v(/Android (\d+)/):/Mac/.test(ua)?'macOS':/Windows/.test(ua)?'Windows':/CrOS/.test(ua)?'ChromeOS':/Linux/.test(ua)?'Linux':'other';
 const br=/FBA[NV]/.test(ua)?'Facebook app':/Instagram/.test(ua)?'Instagram app':/Twitter/.test(ua)?'X app':/Edg/.test(ua)?'Edge '+v(/Edg\w*\/(\d+)/):/Firefox|FxiOS/.test(ua)?'Firefox '+v(/(?:Firefox|FxiOS)\/(\d+)/):/Chrome|CriOS/.test(ua)?'Chrome '+v(/(?:Chrome|CriOS)\/(\d+)/):/Version\/\d+.*Safari/.test(ua)?'Safari '+v(/Version\/(\d+)/):'other';
 const id=Array.from(crypto.getRandomValues(new Uint8Array(6)),b=>b.toString(16).padStart(2,'0')).join(''),build=(import.meta.url.match(/app\.(\w+)\.js/)||[])[1]||'';
 // how the page before this one in the same tab ended: a page that closes properly takes its mark away
 const old=get(S,MARK);let prev=old=='lost'?'picture lost':old=='shown'?'crashed':old=='hidden'?'dropped in background':'';
 let gone=0;const mark=()=>gone||put(S,MARK,document.hidden?'hidden':'shown');mark();addEventListener('pageshow',e=>{if(e.persisted){gone=0;mark()}});
 let ready=0,said=0,sent=0,err=0,n=0,sum=0,max=0,frozen=0,last=0,car='',mode='',pick='',t0=0;const hist=new Uint32Array(251);
 const app=()=>window.__app||{},now_=()=>{const a=app(),s=a.state;return[a.carId?.()||'',a.tour?.on?'tour':s?.mode||'',get(L,'artcars-quality')||'auto']};
 const send=(kind,o)=>{if(sent>=60)return;sent++;try{navigator.sendBeacon('/note',JSON.stringify({kind,visit:id,build,who,device:dev,os,browser:br,...o}))}catch(e){}};
 const r1=x=>Math.round(x*10)/10,clear=()=>{hist.fill(0);n=sum=max=frozen=0};
 // the stretch since the last note
 function ride(){if(sum<5000){return}let k=n*.95,p=0;while(p<250&&(k-=hist[p])>0)p++;const a=app(),cv=a.R?.domElement;
  send('ride',{car,mode,quality:pick,seconds:Math.round(sum/1e3),fps:r1(n/sum*1e3),slow:p,longest:Math.round(max),freezes:frozen,mpx:cv?Math.round(cv.width*cv.height/1e4)/100:0,scale:a.R?Math.round(a.R.getPixelRatio()/devicePixelRatio*100):0,since:Math.round((performance.now()-ready)/1e3),errors:err});err=0;clear()}
 const start=()=>{if(said||!ready)return;said=1;send('start',{load:r1(ready/1e3),before:prev,test:r1(app().gauge?.ms||0),errors:err});err=0};
 function frame(t){requestAnimationFrame(frame);if(last&&!document.hidden){const d=t-last;n++;sum+=d;hist[d>250?250:d|0]++;if(d>max)max=d;if(d>250)frozen++}last=t}
 function up(){ready=performance.now();[car,mode,pick]=now_();t0=ready;setTimeout(start,4000);requestAnimationFrame(frame);
  setInterval(()=>{if(document.hidden)return;const x=now_(),t=performance.now();if(x[0]!=car||x[1]!=mode||x[2]!=pick||t-t0>(sent<12?60e3:300e3)){ride();clear();[car,mode,pick]=x;t0=t}},1000)}
 const b=document.body,look=()=>{if(b.classList.contains('failed')){o.disconnect();send('failed',{load:r1(performance.now()/1e3),before:prev,errors:err})}else if(b.classList.contains('ready')){o.disconnect();up()}},o=new MutationObserver(look);o.observe(b,{attributes:true,attributeFilter:['class']});look();
 if(prev=='crashed')send('restart',{before:prev});// at once: a page that crashes again while loading would never tell
 addEventListener('error',e=>{if(e.message)err++});addEventListener('unhandledrejection',()=>err++);
 let left=0;const away=()=>{if(ready){start();ride();clear();t0=performance.now()}else if(!left){left=1;send('left early',{load:r1(performance.now()/1e3),before:prev})}last=0};
 document.addEventListener('visibilitychange',()=>{last=0;mark();if(document.hidden)away()});addEventListener('pagehide',()=>{away();gone=1;put(S,MARK,get(S,'artcars-back')?'lost':null)});
}
if(live&&navigator.sendBeacon)try{run()}catch(e){}
