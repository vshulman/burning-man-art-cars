import sys,json
from playwright.sync_api import sync_playwright
# v.py steps.json W H : [[name|null, js],...]
steps=json.load(open(sys.argv[1]));W=int(sys.argv[2]);H=int(sys.argv[3])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport=dict(width=W,height=H));pg.on('pageerror',lambda e:print('ERR',e));pg.on('console',lambda m:m.type in('error','warning') and print(m.text[:1500]))
    pg.goto('http://127.0.0.1:8123/view.html');pg.wait_for_function('window.ok',timeout=20000);print('tri',pg.evaluate('tri'))
    for n,j in steps:
        r=pg.evaluate(j); 
        if r is not None:print(n,r)
        if n:pg.screenshot(path=f'out/{n}.png')
    b.close()
