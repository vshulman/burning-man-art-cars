import sys
D=sys.argv[1]+'/'
def ed(f,L):
    s=open(D+f).read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:120]); s=s.replace(a,b)
    open(D+f,'w').write(s)
ed('index.html',[
('<button id="go" class="go">Test drive it</button><button class="alt fire">Fire</button>','<button id="go" class="go">Drive</button>'),
('<p id="msg">Rolling out the car</p><div><i id="bar"></i></div></div>','''<p id="msg">&nbsp;</p><div><i id="bar"></i></div></div><script>
// what is keeping us, a new line every moment while the page loads
{const L=['Securing tents','Picking up MOOP','Refilling generator','Digging up boots'],m=document.querySelector('#msg'),B=document.body.classList;let i=Math.floor(Math.random()*L.length);m.textContent=L[i];const h=setInterval(()=>{if(B.contains('ready')||B.contains('failed'))return clearInterval(h);m.textContent=L[i=(i+1)%L.length]},1500)}
</script>'''),
('<div id="tools" class="ui">','<div id="tools" class="ui"><button id="tm" aria-expanded="false" aria-controls="tools">Menu</button>'),
('#fps{margin:0 0 6px;','.edge{position:fixed;left:0;right:0;height:14px;background-clip:text;-webkit-background-clip:text;pointer-events:none}#tm{display:none}#fps{margin:0 0 6px;min-height:46px;'),
('@media(max-width:820px) and (min-height:561px){body:not(.driving) #tools{left:calc(10px + var(--sl));top:calc(98px + var(--st));display:flex;flex-wrap:wrap;column-gap:6px}',
 '@media(max-width:820px),(max-height:560px){#tools #tm{display:block}#tm::after{content:"";display:inline-block;width:7px;height:7px;margin:0 3px 3px 8px;border:solid;border-width:0 2px 2px 0;transform:rotate(45deg)}.tm #tm::after{transform:rotate(225deg);margin-bottom:-2px}body:not(.tm) #tools>:not(#tm):not(#exit){display:none}}\n@media(max-width:820px) and (min-height:561px){'),
])
ed('app.js',[
("if(ok)go.textContent='Test drive it'}","if(ok)go.textContent='Drive'}"),
("go.textContent='Test drive'}","go.textContent='Drive'}"),
("canvas.addEventListener('pointerdown',()=>{pick(false);","""const menu=v=>{document.body.classList.toggle('tm',v);$('#tm').setAttribute('aria-expanded',v)};$('#tm').onclick=()=>menu(!document.body.classList.contains('tm'));$('#stick').addEventListener('pointerdown',()=>menu(false));
canvas.addEventListener('pointerdown',()=>{pick(false);menu(false);"""),
("comp.render();if(hdr&&hdr.on)","comp.render();if(small)edges(dt);if(hdr&&hdr.on)"),
("// an iPhone starts with HDR","""// iPhone Safari paints the strips behind the clock and the address bar in the background colour of whatever is fixed along the top and bottom edge.
// It takes the colour from the style, so two strips that show nothing carry the colour the scene has there. New elements each time: Safari looks again only then
let edT=0,edC=[];function edges(dt){if((edT-=dt)>0)return;edT=state.to!=null?.7:2;const gl=R.getContext(),w=gl.drawingBufferWidth,h=gl.drawingBufferHeight,px=new Uint8Array(w*4),row=(y,sh)=>{gl.readPixels(0,y,w,1,gl.RGBA,gl.UNSIGNED_BYTE,px);const c=[0,0,0];for(let i=0;i<w;i+=4)for(let k=0;k<3;k++){let v=px[i*4+k]/255;if(hlv){v=Math.min(1,3.3*v*v);v=v<.0031308?12.92*v:1.055*Math.pow(v,1/2.4)-.055}c[k]+=v*255}const n=Math.ceil(w/4),a=sh*(state.mode=='drive'?.35:1),d=[20,11,7];return c.map((v,k)=>Math.round(v/n*(1-a)+d[k]*a))};
 R.setRenderTarget(null);const c=[row(h-2,.56),row(1,state.mode=='row'?.81:.85)];c.forEach((v,i)=>{const o=edC[i];if(o&&v.every((x,k)=>Math.abs(x-o.v[k])<5))return;const e=el('div','edge');e.style.backgroundColor=`rgb(${v})`;e.style[i?'bottom':'top']=0;if(o)o.e.remove();document.body.append(e);edC[i]={v,e};if(!i)document.documentElement.style.background=document.body.style.background=`rgb(${v})`})}
// an iPhone starts with HDR"""),
])
