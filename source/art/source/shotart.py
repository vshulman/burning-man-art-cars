# python shotart.py <prefix> <view>... : pictures of the art in the page. view = piece:hour[:azimuth[:distance[:eye height[:look height[:fov]]]]]
import sys,shot
D={'tree-of-tenere':(20,1.7,5.6,55),'space-whale':(21,1.7,6,55),'big-rig-jig':(24,1.7,6.2,50),'believe':(22,1.7,2.2,55),'raygun-gothic-rocketship':(22,1.7,5.8,55),'church-trap':(20,1.7,4.6,55),'serpent-mother':(30,2.2,3.6,55),'the-orb':(62,1.7,14,55),'hybycozo':(13,1.7,1.4,55),'pulse-and-bloom':(20,1.7,3,55),'shrumen-lumen':(17,1.7,2.8,55),'red-hood':(8,1.7,1.6,50),'ursa-mater':(9,1.7,1.8,50),'im-fine':(30,1.7,3.6,58),'trojan-horse':(30,1.7,7.5,55),'steampunk-tree-house':(22,1.7,6,55),'black-rock-lighthouse':(34,1.7,7.5,55),'rose-wonders':(16,1.7,4,55),'looners-balloon':(44,1.7,15,58)}
pre=sys.argv[1];st=[('_wait',"new Promise(r=>{const a=__app,g=setInterval(()=>{if(a.art&&a.art.list.length>18&&a.fl.sheet.image.width>8){clearInterval(g);r(a.art.list.length)}},300)})"),
 ('_go',"""()=>{const a=__app;a.world.solid.length=0;const c=document.createElement('style');c.textContent='body>*:not(canvas):not(:has(canvas)){display:none!important}';document.head.append(c);a.setMode('drive');window.A=async(id,h,az,d,y,ty,fov)=>{const P=a.art.list.find(p=>p.id==id);az*=Math.PI/180;a.set(h);const r=a.rig;for(let i=0;i<5;i++){a.S.pos.set(P.x,0,P.z);a.S.h=0;a.S.v=0;a.S.rv=0;a.freecam=[Math.sin(az)*d,y,Math.cos(az)*d,ty,fov];r.root.scale.setScalar(.0001);a.car.visible=false;if(!i){a.tick(.033);for(let k=0;k<200&&P.has!=2;k++)await new Promise(r=>setTimeout(r,100))}Object.values(a.rigs).forEach(q=>q.root.position.y=-80);a.S.y=-80;a.art.stale=i<3;a.tick(i==2||i==3?.7:.033)}}}""")]
for i,v in enumerate(sys.argv[2:]):
    p=v.split(':');k=next(k for k in D if p[0] in k);d=D[k];f=[float(x) if x else None for x in p[1:]]+[None]*6
    g=lambda j,q:q if f[j] is None else f[j]
    st.append((f'{pre}{i}',f"A('{k}',{f[0]},{g(1,20)},{g(2,d[0])},{g(3,d[1])},{g(4,d[2])},{g(5,d[3])})"))
shot.run(st,1000,640,q='?still')
