# dl.py <case>: the page over a server that cuts connections or answers 404/503 for a while
import glob,os,sys,time,threading,mimetypes,socket
from http.server import ThreadingHTTPServer,BaseHTTPRequestHandler
from playwright.sync_api import sync_playwright
from shot import SITE,T
case=sys.argv[1]; hits={}
# file -> list of bad answers, one per request; 'cut' = body stops halfway
BAD={'none':{},
 'once':{'models/playa.json':['cut'],'models/golden-mean.json':[503],'models/man-classic.json':['drop'],'tex/playa_c.webp':['drop'],'tex/playa_n.webp':[404],'models/flame.json':['cut','cut'],'models/robot-heart.json':['cut']},
 'click':{'models/robot-heart.json':['cut']*4},
 'dead':{'models/playa.json':['cut']*99},
 'code':{'world.js':['drop']}, 'codedead':{'world.js':['drop']*99}}[case]
class H(BaseHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a): pass
    def do_GET(s):
        p=s.path.split('?')[0].lstrip('/') or 'index.html'; n=hits.get(p,0); hits[p]=n+1; b=BAD.get(p,[]); b=b[n] if n<len(b) else None; f=os.path.join(SITE,p)
        if b=='drop': s.close_connection=True; s.connection.shutdown(socket.SHUT_RDWR); return
        if isinstance(b,int) or not os.path.exists(f): s.send_response(b or 404); s.send_header('Content-Length','0'); s.send_header('Cache-Control','max-age=600'); s.end_headers(); return
        d=open(f,'rb').read(); s.send_response(200); s.send_header('Content-Type',mimetypes.guess_type(f)[0] or 'application/octet-stream'); s.send_header('Content-Length',str(len(d))); s.end_headers()
        try:
            if b=='cut': s.wfile.write(d[:len(d)//2]); s.wfile.flush(); s.close_connection=True; s.connection.shutdown(socket.SHUT_RDWR)
            else: s.wfile.write(d)
        except OSError: pass
sv=ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=sv.serve_forever,daemon=True).start(); U=f'http://127.0.0.1:{sv.server_port}/'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--no-proxy-server','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport=dict(width=800,height=500)); t0=time.time(); say=lambda *a:print(case,f'{time.time()-t0:.0f}s',*a,flush=True)
    pg.on('pageerror',lambda e:say('PAGEERROR',str(e)[:200])); pg.on('console',lambda m:('again' in m.text or m.type=='error') and 'ERR_FAILED' not in m.text and say(m.type,m.text[:140]))
    def cdn(r):
        u=r.request.url
        if 'three@0.186.1' in u: return r.fulfill(status=200,body=open(T+u.split('three@0.186.1')[1],'rb').read(),content_type='text/javascript')
        r.abort()
    pg.route(lambda u:'127.0.0.1' not in u,cdn); pg.goto(U,wait_until='commit')
    pg.wait_for_function("document.body&&(document.body.classList.contains('ready')||document.body.classList.contains('failed'))",timeout=200000)
    say(pg.evaluate("[document.body.className,document.querySelector('#msg')?.textContent]"),{k:v for k,v in hits.items() if v>1 or k in BAD})
    if case in('once','none'):
        pg.wait_for_function("__app.fl.ready",timeout=200000); say('fire ready'); pg.screenshot(path=f'out/dl_{case}.png',timeout=120000)
    if case=='once':
        pg.wait_for_function("Object.keys(__app.rigs).length>4",timeout=300000); say('cars',pg.evaluate("Object.keys(__app.rigs)"),{k:v for k,v in hits.items() if v>1})
    if case=='click':
        q="[...document.querySelectorAll('#rail button')].findIndex(b=>b.className=='no')"
        pg.wait_for_function(q+">=0",timeout=300000); i=pg.evaluate(q); say('failed car',i,pg.evaluate("Object.keys(__app.rigs)")); pg.evaluate(f"document.querySelector('#car{i}').click()"); time.sleep(1)
        pg.wait_for_function(f"!!__app.rigs[{i}]",timeout=200000); time.sleep(2); say('after click',pg.evaluate(f"[document.querySelector('#car{i}').className,document.querySelectorAll('#row .go')[{i}].textContent,__app.state.mode]")); pg.evaluate(f"document.querySelectorAll('#row .go')[{i}].click()"); time.sleep(3); say('mode',pg.evaluate("__app.state.mode"))
    b.close()
