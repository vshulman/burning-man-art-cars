# python3 game.py <port>  - shows driveplaya.com on this Mac only. With ?old it is as it is live; without, the colour strips lie on top of the hidden cover.
import http.server,sys,subprocess,threading
C={};L=threading.Lock()
def get(p):
    with L:
        if p in C:return C[p]
    r=subprocess.run(['curl','-s','--compressed','-w','\n%{http_code} %{content_type}','https://driveplaya.com'+p],capture_output=True).stdout
    b,_,m=r.rpartition(b'\n');s,_,t=m.decode().partition(' ');v=(int(s),t,b)
    if v[0]==200:
        with L:C[p]=v
    return v
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        p,_,q=self.path.partition('?');s,t,b=get(p)
        if p=='/' and 'old' not in q:
            n=b.replace(b'.edge{position:fixed;',b'.edge{z-index:10;position:fixed;');assert n!=b;b=n
        self.send_response(s);self.send_header('Content-Type',t);self.send_header('Content-Length',str(len(b)));self.send_header('Cache-Control','no-store');self.end_headers()
        try:self.wfile.write(b)
        except OSError:pass
    def log_message(self,*a):pass
http.server.ThreadingHTTPServer(('127.0.0.1',int(sys.argv[1])),H).serve_forever()
