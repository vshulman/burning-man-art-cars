from shot import run
js="""(async()=>{const A=__app,w=t=>new Promise(r=>setTimeout(r,t));while(!A.fl.ready)await w(200);const o=[],r=()=>o.push([A.fl.level,!!A.fl.ease,document.querySelector('[data-q=fgrade] b').textContent]);r();for(let i=0;i<8;i++){document.querySelector('[data-q=fgrade]').click();await w(50);r()}return o})()"""
run([('e2',js)],390,760,True,q='?phone')
