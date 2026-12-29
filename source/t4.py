from shot import run
from t2 import G
import sys
t=sys.argv[1]
run([(f'fire{t}',"(()=>{"+G+"const A=__app;A.set(%s);A.freecam=[7.5,1.3,-5.5,2.9,48];A.keys.fire=1;for(let i=0;i<55;i++){A.quick=i<54;A.tick(.025)}})()"%t)],900,620,q='?still')
