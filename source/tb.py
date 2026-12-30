# tb.py: Tab switches cars while driving, and only then
import time,glob,os,mimetypes
from playwright.sync_api import sync_playwright
from shot import SITE,T
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome')[0],args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport=dict(width=1400,height=700)); pg.on('pageerror',lambda e:print('ERR',e)); pg.set_default_timeout(200000)
    def r(route):
        u=route.request.url.split('?')[0]; f=os.path.join(SITE,u[16:] or 'index.html') if u.startswith('http://app.test/') else T+u.split('three@0.186.1')[1] if 'three@0.186.1' in u else None
        route.fulfill(status=200,body=open(f,'rb').read(),content_type=mimetypes.guess_type(f)[0] or 'application/octet-stream') if f and os.path.exists(f) else route.abort()
    pg.route('**/*',r); pg.goto('http://app.test/'); pg.wait_for_function("document.body.classList.contains('ready')")
    s=lambda t:(time.sleep(1.5),print(t,pg.evaluate("[__app.state.mode,__app.state.sel,'loaded '+Object.keys(__app.rigs),document.activeElement.id||document.activeElement.tagName,document.querySelector('#swn').textContent]")))
    pg.keyboard.press('Tab'); s('tab before driving'); pg.evaluate("document.activeElement.blur()")
    pg.wait_for_function("Object.keys(__app.rigs).length>2"); pg.click('#go',force=True); time.sleep(3); s('driving')
    for k in ['Tab','Tab','Tab','Shift+Tab','Shift+Tab']: pg.keyboard.press(k); s(k)
    pg.keyboard.down('ArrowUp'); pg.keyboard.press('Tab'); s('tab with gas held'); print('gas still on',pg.evaluate("__app.keys")); pg.screenshot(path='out/tb.png',timeout=120000); pg.keyboard.up('ArrowUp')
    pg.click('#perfb',force=True); time.sleep(2); pg.keyboard.press('Tab'); s('tab with settings open'); pg.click('#pdone',force=True); time.sleep(2); pg.keyboard.press('Tab'); s('tab after closing'); b.close()
