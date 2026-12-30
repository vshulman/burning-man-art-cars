# python3 serve.py <port>  - serves this folder on this Mac only and prints what the test pages report
import http.server,sys,os,functools
os.chdir(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith('/log'):
            open('log.txt','a').write(self.path+'\n');self.send_response(204);self.end_headers();return
        super().do_GET()
    def end_headers(self):
        self.send_header('Cache-Control','no-store');super().end_headers()
    def log_message(self,*a):pass
http.server.ThreadingHTTPServer(('127.0.0.1',int(sys.argv[1])),H).serve_forever()
