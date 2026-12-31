const v=require('./v.js'),{execFileSync}=require('child_process');
v(async(pg,i,bb)=>{const [lo,hi]=bb,W=1000,H=560,cx=(lo[0]+hi[0])/2,cy=(lo[1]+hi[1])/2,h=Math.max((hi[1]-lo[1])/2,(hi[0]-lo[0])/2/(W/H))*1.03,s=H/2/h;
 for(const z of [.05,.6]){await pg.evaluate(([c,h,z])=>ort('s',c,h,1000,560,null,z),[[cx,cy,0],h,z]);const f=`/tmp/w/out/e_${i}_${z}.png`;await pg.locator('canvas').screenshot({path:f});const d=[];
  for(let n=-14;n<15;n++){const x=W/2+(n-cx)*s;if(x>0&&x<W)d.push('-stroke',n%5?'#ff000050':'red','-draw',`line ${x},0 ${x},${H}`,'-stroke','none','-fill','black','-draw',`text ${x+2},12 '${n}'`)}
  for(let n=0;n<15;n++){const y=H/2-(n-cy)*s;if(y>0&&y<H)d.push('-stroke',n%5?'#0000ff50':'blue','-draw',`line 0,${y} ${W},${y}`,'-stroke','none','-fill','black','-draw',`text 2,${y-2} '${n}'`)}
  execFileSync('convert',[f,...d,'-pointsize','22','-fill','red','-draw',`text 60,34 '${i} cut z=${z}'`,f.replace('png','jpg')])}},process.argv[2].split(','))
