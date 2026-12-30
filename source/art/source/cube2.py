import shot,sys
src=open('shotart.py').read()
import re
go=re.search(r"\('_go',\"\"\"(.*?)\"\"\"\)",src,re.S).group(1)
wait=re.search(r"\('_wait',\"(.*?)\"\)",src).group(1)
J="""()=>{const R=__app.R,t=__app.art.cube,n=t.width,c=document.createElement('canvas');c.id='zz';c.width=1536;c.height=1024;c.style='position:fixed;inset:0;z-index:99;width:960px;height:640px;display:block!important';const g=c.getContext('2d');for(let f=0;f<6;f++){const b=new Uint16Array(n*n*4);R.readRenderTargetPixels(t,0,0,n,n,b,f);const h=v=>{const e=v>>10&31,m=v&1023;return e?2**(e-15)*(1+m/1024):m/1024*2**-14};const d=g.createImageData(n,n);for(let i=0;i<n*n;i++){for(let k=0;k<3;k++)d.data[i*4+k]=255*Math.min(1,Math.sqrt(h(b[i*4+k])*%s));d.data[i*4+3]=255}g.putImageData(d,f%%3*512,(f/3|0)*512)}document.body.append(c)}"""
shot.run([('_wait',wait),('_go',go),('_a',"A('the-orb',12,20,62,1.7,14,55)"),('cube0',J%'1.'),('_x0',"()=>document.getElementById('zz').remove()"),('_b',"()=>{const a=__app,P=a.art.list.find(p=>p.id=='the-orb');for(const i of [5,4,3,2,1,0])a.art.side(P,i)}"),('cube1',J%'1.')],1000,640,q='?still')
