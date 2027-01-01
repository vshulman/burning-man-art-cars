import sys,os
from playwright.sync_api import sync_playwright
from st import R
t0,n,out,view,q=float(sys.argv[1]),int(sys.argv[2]),sys.argv[3],sys.argv[4],sys.argv[5];os.makedirs(out,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);pg=b.new_page(viewport={'width':640,'height':560});pg.on('pageerror',lambda e:print('ERR',e));pg.route('**/*',R);pg.goto('http://app.test/?w=640&h=560&'+q);pg.wait_for_function('window.ok',timeout=60000)
    pg.evaluate("S_.at=[[-1.4,0,-1.57],[1.4,0,-1.57],[80,0,0]];S_.who=[5,4,2];S_.shared.uTime.value=%f;for(let i=0;i<20;i++)S_.tick(.04)"%(t0-.8))
    for i in range(n): pg.evaluate(f"S_.tick(1/25);S_.draw({view})");pg.screenshot(path=f'{out}/{int(round(t0*25))+i:04d}.jpg',type='jpeg',quality=90)
    b.close()
