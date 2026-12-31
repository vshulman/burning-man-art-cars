# keeps the page open so a look takes seconds. python3 live.py [port] & ; then POST steps with ask.py
import sys,re,json,http.server
import shot
from playwright.sync_api import sync_playwright
src=open('/root/work/shotbig.py').read()
exec(src[src.index('D={'):src.index('for i,v')].replace('pre=sys.argv[1];',''))
SITE=shot.SITE;T=shot.T;import os,mimetypes,glob
port=int(sys.argv[1]) if len(sys.argv)>1 else 7001
p=sync_playwright().start();exe=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0]
b=p.chromium.launch(executable_path=exe,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--enable-features=Vulkan'])
pg=b.new_context(viewport={'width':320,'height':200},device_scale_factor=1).new_page();log=[]
pg.on('console',lambda m:log.append(m.text[:1500]) if m.type in('error','warning') and 'GPU stall' not in m.text and 'GL Driver' not in m.text else None);pg.on('pageerror',lambda e:log.append('ERR '+str(e)[:600]))
def r(route):
    u=route.request.url.split('?')[0]
    if u.startswith('http://localhost/'):f=os.path.join(SITE,u[17:] or 'index.html')
    elif 'three@0.186.1' in u:f=T+u.split('three@0.186.1')[1]
    else:return route.abort()
    if not os.path.exists(f):log.append('404 '+u);return route.fulfill(status=404)
    route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream',headers={'cache-control':'no-store'})
pg.route('**/*',r);pg.goto('http://localhost/?still');pg.wait_for_function("document.body.classList.contains('ready')",timeout=100000)
for n,js in st:pg.evaluate(js)
class H(http.server.BaseHTTPRequestHandler):
    def log_message(self,*a):pass
    def do_POST(self):
        q=json.loads(self.rfile.read(int(self.headers['content-length'])));out=[];log.clear()
        try:
            if q.get('fresh'):
                id=q['fresh'];pg.set_viewport_size({'width':320,'height':200});out.append(pg.evaluate("""async id=>{const m=await import('./art.js?v='+Math.random());const a=__app.art,P=a.list.find(p=>p.id.startsWith(id));a.mat=m.Art.prototype.mat;a.dropHq(P);P.hNo=0;if(P.mhq){P.mhq.dispose();P.mhq=null}P.hU=null;P.mlace=null;return P.id}""",id))
            for v in q.get('views',[]):
                name,v=v.split('=');c=v.split(':');k=next(k for k in D if c[0] in k);d=D[k];f=[float(x) if x else None for x in c[1:]]+[None]*6;g=lambda j,z:z if f[j] is None else f[j]
                a=f"('{k}',{f[0]},{g(1,20)},{g(2,d[0])},{g(3,d[1])},{g(4,d[2])},{g(5,d[3])})"
                pg.set_viewport_size({'width':320,'height':200});pg.evaluate('()=>{window.__h=[];for(const c of __app.scene.children)if(c!=__app.art.group&&!c.isLight&&c.visible){c.visible=false;__h.push(c)}}');out.append(pg.evaluate('L'+a));pg.evaluate("(k)=>{for(const c of __h)if(!k||c.type!='Group')c.visible=true}",q.get('bare',0));w,h=q.get('size',[1280,800]);pg.set_viewport_size({'width':w,'height':h});pg.wait_for_timeout(200);pg.evaluate('A'+a);pg.screenshot(path=f'/root/work/out/{name}.png',timeout=120000)
            if q.get('js'):out.append(pg.evaluate(q['js']))
        except Exception as e:out.append('FAIL '+str(e)[:1500])
        s=json.dumps([out,log[:8]]).encode();self.send_response(200);self.end_headers();self.wfile.write(s)
print('open',flush=True);http.server.HTTPServer(('127.0.0.1',port),H).serve_forever()
