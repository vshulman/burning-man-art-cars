# galaxy_laser_patch.py <site folder>: thick center laser and photo-matched fans for the new Mayan Warrior. Stops if a line it needs has changed.
import sys
d=sys.argv[1].rstrip('/')+'/'
def ed(f,L):
    s=open(d+f).read()
    for a,b in L:
        assert s.count(a)==1,(f,s.count(a),a[:80]); s=s.replace(a,b)
    open(d+f,'w').write(s)
ed('world.js',[("export const beamGeo=","""// The new Mayan Warrior's center laser: eight parallel beams (yellow-green, red, blue-violet) that merge into one white column from far away.
// uP: camera distance, how the row of beams is turned to the camera (x, z), size of a pixel at one metre
export const midMat=()=>new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.AdditiveBlending,uniforms:{uC:{value:new THREE.Color(.80,.92,1.)},uNight:{value:0},uP:{value:new THREE.Vector4(20,1,0,.001)},uT:shared.uTime},
 vertexShader:'varying vec2 vU;varying float vW;void main(){vU=uv;vec4 p=modelViewMatrix*vec4(position,1.);vW=length(modelMatrix[0].xyz);gl_Position=projectionMatrix*p;}',
 fragmentShader:`varying vec2 vU;varying float vW;uniform vec3 uC;uniform float uNight,uT;uniform vec4 uP;
 void main(){float x=(vU.x-.5)*vW,y=vU.y*${'${MIDL}'}.,D=length(vec2(uP.x,y)),px=D*uP.w,far=smoothstep(9.,28.,uP.x);vec3 c=vec3(0.);
  for(int i=0;i<8;i++){float f=float(i),o=(f-3.5)*.056,q=mod(f,2.)*.05-.025;vec3 k=i==3?vec3(.20,.03,1.5):i==1||i==4||i==6?vec3(.70,.0,.03):vec3(.46,.85,.0);float r0=i==3?.021:.013,r=max(r0,px*.75),t=(x-(o*uP.y+q*uP.z))/r;c+=k*exp(-t*t)*r0/r*(.86+.14*sin(y*31.+f*9.-uT*23.)*sin(y*7.3-uT*11.+f));}
  c*=mix(.62,.35,far);float w=max(.085,px*1.1),h=x/w;c+=uC*(exp(-h*h)*far*2.6+exp(-abs(x)*5.5)*mix(.012,.034,far)*(1.-smoothstep(vW*.32,vW*.5,abs(x))));
  gl_FragColor=vec4(c*uNight*pow(clamp(1.-vU.y,1e-4,1.),.9)*smoothstep(0.,.004,vU.y),1.);}`});
export const beamGeo=""".replace("${'${MIDL}'}","420"))])
ed('app.js',[("beamGeo,beamMat,aim}","beamGeo,beamMat,midMat,aim}"),
 ("const m=new THREE.Mesh(beamGeo,beamMat(new THREE.Color(...(i<22?[.05,1,.16]:[.06,.22,1])).multiplyScalar(.5),'3.'));","const mid=c.mid&&i==43,m=new THREE.Mesh(beamGeo,mid?midMat():beamMat(new THREE.Color(...(c.fan?c.fan[i<22?0:1]:i<22?[.05,1,.16]:[.06,.22,1])).multiplyScalar(.5),'3.'));if(!mid)"),
 ("tmp.set(...r.c.lz[g])","tmp.set(...r.c.lz[(g+(i%3?2:0))%r.c.lz.length])"),
 ("if(sc==3&&!calm)pw*=(i+Math.floor(t*8))%3?.25:1.7}","if(sc==3&&!calm)pw*=(i+Math.floor(t*8))%3?.25:1.7}if(r.c.lz&&r.c.lz.length>2&&i%3){a=n*1.15+(a-n*.75)*.35;e=.62+.30*Math.sin(n*5+g*2)+e*.5}"),
 ("tmp.set(0,11.5,0).applyMatrix4(r.body.matrixWorld);dirF.set(0,1,0);aim(m,dirF,tmp,cam.position,.24,260);m.material.uniforms.uNight.value=[1,1.9,3.6][hlv]*vis*(2.2+beat);if(r==lsr)GL_.beam(tmp,dirF,120,m.material.uniforms.uC.value,vis*GB*2.2,0);continue}",
  "tmp.set(...r.c.mid).applyMatrix4(r.body.matrixWorld);dirF.set(0,1,0).transformDirection(r.body.matrixWorld);const D=Math.hypot(cam.position.x-tmp.x,cam.position.z-tmp.z),u=m.material.uniforms,q=r.body.matrixWorld.elements;aim(m,dirF,tmp,cam.position,2.4+D*.012,420);const e=m.matrix.compose(m.position,m.quaternion,m.scale).elements,w=m.scale.x;u.uP.value.set(D,(e[0]*q[0]+e[1]*q[1]+e[2]*q[2])/w,(e[0]*q[8]+e[1]*q[9]+e[2]*q[10])/w,2*Math.tan(cam.fov*Math.PI/360)/innerHeight);u.uNight.value=[1,1.9,3.6][hlv]*vis*(1.5+.35*beat);if(r==lsr)GL_.beam(tmp,dirF,120,u.uC.value,vis*GB*1.6,0);continue}")])
ed('cars.js',[("lz:[[-5.72,7.75,-.9],[5.72,7.75,-.9]],","lz:[[-5.72,7.75,-.9],[5.72,7.75,-.9],[-2.45,3.0,-1.75],[2.45,3.0,-1.75]],mid:[0,2.0,.85],fan:[[.05,.34,1],[.12,.50,1]],")])
ed('cars.js',[('size:6.6e6','size:7.3e6')])
print('ok')
