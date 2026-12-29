import sys
from shot import run
from t2 import G
if sys.argv[1]=='poster':
    run([('poster',"(()=>{"+G+"const A=__app;A.set(19.84);A.cam.fov=36;for(let i=0;i<9;i++)A.tick(.001)})()")],1600,900,q='?still')
elif sys.argv[1]=='dust':
    run([('dust',"(()=>{"+G.replace(',.shade','')+"const A=__app;A.set(19.0,1);for(let i=0;i<100;i++){A.quick=i<99;A.tick(.03)}})()")],1100,620,q='?still')
else:
    J="new Promise(r=>setTimeout(()=>r({t:+__app.state.t.toFixed(2),v:+__app.S.v.toFixed(2),x:+__app.S.pos.x.toFixed(1),z:+__app.S.pos.z.toFixed(1),mode:__app.state.mode,mph:document.querySelector('#mph').textContent}),%d))"
    K="for(const c of %s)dispatchEvent(Object.assign(new KeyboardEvent('%s',{code:c,bubbles:true})));"
    ev=lambda ty,c:f"document.body.dispatchEvent(new KeyboardEvent('{ty}',{{code:'{c}',bubbles:true}}));"
    run([('_a',"document.querySelector('#t3').click();"+J%9000),('_b',"document.querySelector('#go').click();"+ev('keydown','KeyW')+J%9000),('_c',ev('keydown','KeyA')+ev('keydown','Space')+J%7000),('live',ev('keyup','Space')+ev('keyup','KeyW')+ev('keydown','KeyC')+J%2500),('_d',ev('keydown','KeyR')+ev('keydown','Escape')+J%1500)],420,260,q='#mayan-warrior')
