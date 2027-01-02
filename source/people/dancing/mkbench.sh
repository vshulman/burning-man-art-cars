rm -rf bench; mkdir bench; cd bench; for f in people night lying fans load moves rides loose; do cp ../nd/$f.js .; done; ln -s ../nd/models ../nd/tex .; echo "export const PIECES=[];">art.js
cat > sky.js <<'J'
import * as THREE from 'three';export const haze=(m,ex)=>{m.onBeforeCompile=ex;m.customProgramCacheKey=()=>ex.key;return m};
export const FOG="",shared=new Proxy({uTime:{value:0},uNight:{value:0},uSunDir:{value:new THREE.Vector3(.5,.6,.5)}},{get:(t,k)=>t[k]||(t[k]={value:0})});
J
cat > index.html <<'J'
<body style="margin:0"><canvas id=c></canvas><script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.186.1/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.186.1/examples/jsm/"}}</script>
<script type=module>
import * as THREE from 'three';import{loadFolk}from'./people.js';import{FOLK_U,LEDTXT,Life}from'./night.js';import{haze,shared}from'./sky.js';
const R=new THREE.WebGLRenderer({canvas:c,antialias:true,preserveDrawingBuffer:true});R.setSize(innerWidth,innerHeight);R.toneMapping=THREE.ACESFilmicToneMapping;const sc=new THREE.Scene();sc.background=new THREE.Color('#8b8378');
sc.add(new THREE.HemisphereLight('#dfe6ff','#a08a70',1.6));const d=new THREE.DirectionalLight('#fff',2.6);d.position.set(3,6,5);sc.add(d);const g=new THREE.Mesh(new THREE.PlaneGeometry(200,200),new THREE.MeshLambertMaterial({color:'#b8ab98'}));g.rotation.x=-Math.PI/2;sc.add(g);
const cam=new THREE.PerspectiveCamera(30,innerWidth/innerHeight,.1,500);const t0=performance.now();
const F=await loadFolk({R,low:/phone/.test(location.search),u:FOLK_U,wire:LEDTXT,haze,max:140});F.loadMs=performance.now()-t0;sc.add(F.group);Object.assign(window,{THREE,F,R,sc,cam,Life,shared,FOLK_U});document.body.classList.add('ready')
</script>
J
