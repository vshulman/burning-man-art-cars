import sys
src=open('hype-video/source/reel/patch.py').read()
src=src.replace("r('let dprCap=low?1.25:1.75,','let dprCap=window.__cap||(low?1.25:1.75),')","r('async function queue(far){await far;for(;;){','async function queue(far){await far;for(;;){if(window.__app.film)return;')")
exec(compile(src,'patch','exec'))
