# hooks747.py <site>: the small page changes the 747 needs, all neutral for every other car
import sys; S=sys.argv[1].rstrip('/')+'/'
def R(f,*ab):
    s=open(S+f,encoding='utf8').read()
    for a,b in ab: assert s.count(a)==1,(f,s.count(a),a[:70]); s=s.replace(a,b)
    open(S+f,'w',encoding='utf8').write(s)
# tw: turning wheelbase, for vehicles whose nose wheels steer much further than a car's. up: how high the belly is, for a softer, fainter shade under it
R('app.js',('const yr=f/C.wb*Math.tan','const yr=f/(C.tw||C.wb)*Math.tan'),('u.uBox.value[i].set(...c.box);','u.uBox.value[i].set(...c.box,c.up||0);'))
R('world.js',('()=>new THREE.Vector3(-.35,1.55,.52)','()=>new THREE.Vector4(-.35,1.55,.52,0)'),('uniform vec3 uBox[','uniform vec4 uBox['),('if(dot(q,q)>420.)continue;','if(dot(q,q)>420.+uBox[i].w*500.)continue;'),('float bb=dot(bx,bx);occ=max(occ,exp(-bb*5.5));','float bb=dot(bx,bx),bh=1.+uBox[i].w*uBox[i].w*.9;occ=max(occ,exp(-bb*5.5/bh)/(1.+.35*uBox[i].w));'),('under+=uUnder[i]*exp(-bb*2.2)','under+=uUnder[i]*exp(-bb*2.2/bh)'))
# ln: a long vehicle bumps into things with three circles along its length, not one in the middle. ht: how wide a berth it keeps when it drives itself
R('app.js',('for(const[x,z,r]of solids()){const dx=S.pos.x-x,dz=S.pos.z-z,q=','for(const[x,z,r]of solids())for(const o of C.ln||[0]){const ox=Math.cos(S.h)*o,oz=-Math.sin(S.h)*o,dx=S.pos.x+ox-x,dz=S.pos.z+oz-z,q='),('S.pos.x=x+nx*m;S.pos.z=z+nz*m;const vn=S.vx*nx+S.vz*nz;','S.pos.x=x+nx*m-ox;S.pos.z=z+nz*m-oz;const vn=S.vx*nx+S.vz*nz;'))
s=open(S+'traffic.js',encoding='utf8').read(); assert 'X.ht' not in s and 'X.hit' in s; open(S+'traffic.js','w',encoding='utf8').write(s.replace('X.hit','(X.ht||X.hit)').replace('r.c.hit','(r.c.ht||r.c.hit)'))
# od: how far back the show camera may stand; the plane is 45 m long and an upright phone is narrow
R('app.js',('orb.maxDistance=26*Math.sqrt(C.k)+C.k*4;','orb.maxDistance=C.od||26*Math.sqrt(C.k)+C.k*4;'))
# no stripes in the glow under a high belly
R('world.js',('*(.55+.45*sin(cp.x*2.+1.))','*(.55+(uBox[i].w>0.?.0:.45)*sin(cp.x*2.+1.))'))
