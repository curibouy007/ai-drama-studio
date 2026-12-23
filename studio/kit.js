import * as THREE from './node_modules/three/build/three.module.js';
const W=1080,H=1920,FPS=30;
const out=document.getElementById('out'),o2=out.getContext('2d');
const R=new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});
R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFShadowMap;R.toneMapping=THREE.NoToneMapping;
const S=new THREE.Scene();S.background=new THREE.Color('#1c1f5c');S.fog=new THREE.Fog('#1c1f5c',16,42);
const cam=new THREE.PerspectiveCamera(50,W/H,.1,120);
// ---------- helpers
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const E={io:x=>x*x*(3-2*x),out:x=>1-(1-x)**3,in:x=>x*x*x,lin:x=>x,back:x=>1+2.7*(x-1)**3+1.7*(x-1)**2,step:x=>x<1?0:1};
function K(t,ks,e='io'){if(t<=ks[0][0])return ks[0][1];for(let i=1;i<ks.length;i++)if(t<ks[i][0]){const a=ks[i-1],b=ks[i],p=E[b[2]||e]((t-a[0])/(b[0]-a[0]));return Array.isArray(a[1])?a[1].map((v,j)=>v+(b[1][j]-v)*p):a[1]+(b[1]-a[1])*p}return ks[ks.length-1][1]}
const rnd=(n)=>{const x=Math.sin(n*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const sw=(t,ks)=>{let v=ks[0][1];for(const[k,x]of ks)if(t>=k)v=x;return v};
function pix(fn,n=16){const c=document.createElement('canvas');c.width=c.height=n;const g=c.getContext('2d');for(let y=0;y<n;y++)for(let x=0;x<n;x++){const v=fn(x,y);g.fillStyle=`rgb(${v},${v},${v})`;g.fillRect(x,y,1,1)}const t=new THREE.CanvasTexture(c);t.magFilter=THREE.NearestFilter;t.colorSpace=THREE.SRGBColorSpace;return t}
const edge=(x,y,v)=>(x==0||y==15)?v-34:(x==15||y==0)?v+0:v;
const Tn=pix((x,y)=>cl(edge(x,y,232+Math.floor(rnd(x*7+y*131)*4)*7-10),0,255));
const Tp=pix((x,y)=>cl((y%4==3?178:228+Math.floor(rnd((x>>2)+(y>>2)*57)*3)*9)-((x==(y>>2)*5%16)?36:0),0,255));
const L=(c,map=Tn,x={})=>new THREE.MeshLambertMaterial({color:c,map,...x});
const box=(w,h,d,m)=>{const b=new THREE.Mesh(new THREE.BoxGeometry(w,h,d),m);b.castShadow=b.receiveShadow=true;return b};
const put=(m,x,y,z,p=S)=>{m.position.set(x,y,z);p.add(m);return m};
function inst(list,mat,geo=new THREE.BoxGeometry(1,1,1)){const m=new THREE.InstancedMesh(geo,mat,list.length);const M=new THREE.Matrix4(),c=new THREE.Color();list.forEach((b,i)=>{M.makeScale(b[4]||1,b[5]||1,b[6]||1);M.setPosition(b[0],b[1],b[2]);m.setMatrixAt(i,M);m.setColorAt(i,c.set(b[3]).multiplyScalar(.88+.2*rnd(i*3.3+b[0]+b[2]*9)))});m.castShadow=m.receiveShadow=true;S.add(m);return m}
// ---------- world
const g=[];for(let x=-22;x<=22;x++)for(let z=-34;z<=16;z++)g.push([x,-.5,z,(rnd(x*13+z*71)>.93)?'#24c7b0':'#16a899']);inst(g,L('#fff'));
const tr=[];const trees=[[-4.6,-7.5],[4.9,-9],[-3.2,-15],[3.4,-17],[-7,-11],[7,-14],[0,-24],[-6,-22],[6,-23],[-5.6,1.5],[5.4,2.2],[-6.8,-2],[6.6,-3],[-4.2,-1.4-18],[10,-20],[-10,-18],[-7.5,6],[7,6.5]];
trees.forEach(([x,z],i)=>{const h=3+(i%3);for(let y=0;y<h;y++)tr.push([x,y+.5,z,'#5a3a86']);for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)for(let c=0;c<2;c++)if(!(Math.abs(a)==1&&Math.abs(b)==1&&c==1&&i%2))tr.push([x+a,h+c+.5,z+b,i%2?'#ff7d6e':'#b06bff']);tr.push([x,h+2.5,z,i%2?'#ff9b84':'#c78dff'])});inst(tr,L('#fff'));
const fl=[];for(let i=0;i<90;i++){const x=(rnd(i)-.5)*22,z=rnd(i+400)*34-24;if(Math.abs(x)<3.4&&z>-13&&z<9)continue;fl.push([x,.16,z,['#ffc22e','#ff6b5e','#fff6e0'][i%3],.22,.32,.22])}inst(fl,L('#fff'));
const bas=c=>new THREE.MeshBasicMaterial({color:c,fog:false});
put(new THREE.Mesh(new THREE.PlaneGeometry(4.6,4.6),bas('#fff1c4')),-3.6,13.5,-46);put(new THREE.Mesh(new THREE.PlaneGeometry(1.2,1.2),bas('#ecd79a')),-4.5,14.2,-45.9);
const moon2=put(new THREE.Mesh(new THREE.PlaneGeometry(5,5),bas('#fff1c4')),6,22,46);moon2.rotation.y=Math.PI;
for(let i=0;i<150;i++){const s=.14+.2*rnd(i),q=put(new THREE.Mesh(new THREE.PlaneGeometry(s,s),bas(i%4?'#cfd4ff':'#ffe9a8')),(rnd(i+9)-.5)*56,6+rnd(i+77)*32,i%2?-50:50);if(!(i%2))q.rotation.y=Math.PI}
// ---------- house: interior x -1.5..1.5, z -2.5..2.5, 4 high
const wall='#e39a5b',post='#5b34a6';const side=[],front=[],roof=[];
for(let y=0;y<4;y++){for(let z=-3;z<=3;z++)for(const x of[-2,2])side.push([x,y+.5,z,Math.abs(z)==3?post:wall]);for(let x=-1;x<=1;x++)if(!(x==0&&y<2))front.push([x,y+.5,3,wall])}
for(let x=-3;x<=3;x++)for(let z=-4;z<=4;z++)roof.push([x,4.25,z,'#128f84',1,.5,1]);for(let x=-2;x<=2;x++)for(let z=-3;z<=3;z++)roof.push([x,4.75,z,'#12b5a6',1,.5,1]);
for(let x=-1;x<=1;x++)for(let z=-2;z<=2;z++)side.push([x,.02,z,'#b9703f',1,.06,1]);
inst(side,L('#fff',Tp));const frontW=inst(front,L('#fff',Tp));inst(roof,L('#fff',Tp));
const door=new THREE.Group();put(door,-.5,0,3);const dm=box(1,2,.18,L('#ff6b5e',Tp));put(dm,.5,1,0,door);put(box(.12,.12,.34,L('#ffc22e')),.84,1,0,door);
const lampM=new THREE.MeshBasicMaterial({color:'#ffd879'});const lamp=put(new THREE.Mesh(new THREE.BoxGeometry(.4,.4,.4),lampM),0,3.55,.2);
// pictures and shelf
put(box(.06,.9,.7,L('#ffc22e')),1.47,2.2,.2);put(box(.07,.66,.48,L('#7a3ff2')),1.46,2.2,.2);put(box(.3,.1,1.2,L('#7b4a2a',Tp)),-1.35,2,.3);[['#ff6b5e',-.1],['#12b5a6',.25],['#ffc22e',.6]].forEach(([c,z])=>put(box(.2,.28,.2,L(c)),-1.35,2.19,z));
// bed (across x)
const bed=new THREE.Group();S.add(bed);put(box(2.9,.3,1.35,L('#7b4a2a',Tp)),0,.15,-.68,bed);put(box(2.86,.24,1.31,L('#ff6b5e')),0,.42,-.68,bed);put(box(2.88,.06,.3,L('#fff6e0')),0,.54,-.16,bed);put(box(.6,.2,1.1,L('#fff6e0')),1.1,.62,-.75,bed);
const mat=put(box(.9,.05,.6,L('#7a3ff2')),-.6,.05,-3.5);
// back wall built in shot F
const bw=[];for(let y=0;y<4;y++)for(let x=-1;x<=1;x++){const xi=y%2?-x:x;const win=(xi==0&&y==1);const m=win?new THREE.Group():box(1,1,1,L(new THREE.Color(wall).multiplyScalar(.92+.14*rnd(x*5+y*17)),Tp));if(win){const f=L('#fff6e0',Tp);put(box(1,.12,.5,f),0,.44,0,m);put(box(1,.12,.5,f),0,-.44,0,m);put(box(.12,1,.5,f),.44,0,0,m);put(box(.12,1,.5,f),-.44,0,0,m)}put(m,xi,y+.5,-3);bw.push(m)}
const T0=16.75,DT=.265;
// every world object so far (ground, trees, house, bed...). showWorld(false) hides it all so an episode can build its own set
const WORLD=[...S.children];const showWorld=v=>WORLD.forEach(o=>o.visible=v);
// ---------- lights
const hemi=new THREE.HemisphereLight('#9aa8ff','#3a2f7a',1.5);S.add(hemi);
const sun=new THREE.DirectionalLight('#c9d2ff',1.7);S.add(sun);S.add(sun.target);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);Object.assign(sun.shadow.camera,{left:-9,right:9,top:9,bottom:-9,near:1,far:50});sun.shadow.bias=-.0008;sun.shadow.normalBias=.03;
const warm=new THREE.PointLight('#ffb35c',22,9,1.6);put(warm,0,3.1,.4);
const key=new THREE.PointLight('#ffe2c0',0,7,1.4);S.add(key);
// ---------- glow sprites
const gc=document.createElement('canvas');gc.width=gc.height=128;{const c=gc.getContext('2d'),q=c.createRadialGradient(64,64,0,64,64,64);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(.3,'rgba(255,255,255,.35)');q.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=q;c.fillRect(0,0,128,128)}const gt=new THREE.CanvasTexture(gc);
const glow=(c,s,o)=>{const p=new THREE.Sprite(new THREE.SpriteMaterial({map:gt,color:c,opacity:o,transparent:true,blending:THREE.AdditiveBlending,depthWrite:false,fog:false}));p.scale.set(s,s,1);return p};
const lampG=put(glow('#ffb347',2.4,.6),0,3.5,.2);put(glow('#ffe7a0',13,.35),-3.6,13.5,-45);
// ---------- faces
function face(){const c=document.createElement('canvas');c.width=c.height=256;const t=new THREE.CanvasTexture(c);t.magFilter=THREE.NearestFilter;t.colorSpace=THREE.SRGBColorSpace;const g=c.getContext('2d');return{t,g,r:(x,y,w,h,f)=>{g.fillStyle=f;g.fillRect(x*16,y*16,w*16,h*16)}}}
function ckyFace(F,p){const r=F.r,ink='#1b1436',sk='#a5693f';r(0,0,16,16,sk);r(0,4,16,1.2,ink);r(0,4,1.6,3.6,ink);r(14.4,4,1.6,3.2,ink);
 const eye=(x,o,br)=>{const h=4*o,cy=9.6;if(o<.12)r(x,cy+.4,4,.7,ink);else{r(x,cy-h/2,4,h,'#fff');const pw=p.tiny?1:2,ph=Math.min(h,p.tiny?1.1:2.6),px=x+2-pw/2+p.px*(2-pw/2),py=cl(cy-ph/2+p.py*.8,cy-h/2,cy+h/2-ph);r(px,py,pw,ph,ink);if(!p.tiny)r(px,py,.7,.7,'#fff')}r(x-.2,5.9+br,4.4,.95,ink)};
 eye(2.6,p.oL,p.bL);eye(9.4,p.oR,p.bR);r(7.2,11,1.7,1,'#865131');
 const m=p.m;if(m=='smirk'){r(4.5,13.2,7,1,ink);r(11.3,12.2,1.6,1.6,ink);r(9,13.4,1.5,1,'#fff')}else if(m=='flat')r(5,13.4,6,.8,ink);else if(m=='wob'){for(let i=0;i<6;i++)r(4.6+i*1.1,13.2+(i%2)*.6,1.1,.8,ink)}else if(m=='smile'){r(4.6,13.4,6.8,.9,ink);r(3.7,12.6,1.1,1.1,ink);r(11.2,12.6,1.1,1.1,ink)}else if(m=='scream'){r(4,12,8,3.8,ink);r(8.6,12,1.5,.9,'#fff');r(5.6,14.5,4.8,1.3,'#ff6b5e')}else{const h=.8+p.talk*2.2;r(5,12.8,6,h,ink);if(p.talk>.3){r(8.6,12.8,1.4,.8,'#fff');r(6,12.8+h-.6,4,.6,'#ff6b5e')}}
 if(p.sweat){r(13.2,7.6+p.sweat*4,1,1.5,'#8fe3ff')}F.t.needsUpdate=true}
function nibFace(F,p){const r=F.r;r(0,0,16,16,'#8a52ff');r(0,12,2,1.2,'#6a34dd');r(1,1,1.2,2.4,'#6a34dd');r(13,2,1.4,1.4,'#6a34dd');r(13.5,12,2.5,2.4,'#6a34dd');const o=p.o;if(o<.15)r(4,6.6,8,.9,'#1b1436');else{const h=7*o;r(4,6.8-h/2,8,h,'#fff');const ph=Math.min(h,4.6),x=5.8+p.px*1.9;r(x,6.8-ph/2,4.4,ph,'#1b1436');r(x+.4,6.8-ph/2+.4,1.3,1.3,'#fff')}r(4,2.3+(p.b||0),8,1.1,'#5a22cc');
 if(p.sq>.2)r(6.4,11.6,3.2,2.6*p.sq+.6,'#1b1436');else{r(3.6,12.2,8.8,1,'#1b1436');r(3,11.4,1.1,1.1,'#1b1436');r(11.9,11.4,1.1,1.1,'#1b1436')}r(4.6,12.3,1.1,1.2,'#fff');r(10.3,12.3,1.1,1.2,'#fff');F.t.needsUpdate=true}
// ---------- rigs
function mkCky(){const G=new THREE.Group(),B=new THREE.Group();G.add(B);G.scale.setScalar(.85);S.add(G);const sk=L('#a5693f'),jk=L('#ffc22e'),pn=L('#3b2a86'),sh=L('#fff6e0');
 const limb=(w,h,d,m1,m2,x,y,k)=>{const q=new THREE.Group();q.position.set(x,y,0);put(box(w,h,d,m1),0,-h/2,0,q);put(box(w+.02,h*k,d+.04,m2),0,-h+h*k/2-.005,.01,q);B.add(q);return q};
 const lL=limb(.27,.45,.28,pn,sh,.16,.45,.35),lR=limb(.27,.45,.28,pn,sh,-.16,.45,.35);const body=put(box(.64,.62,.38,jk),0,.76,0,B);put(box(.66,.12,.4,L('#12b5a6')),0,.62,0,B);
 const aL=limb(.2,.56,.24,jk,sk,.43,1.04,.3),aR=limb(.2,.56,.24,jk,sk,-.43,1.04,.3);
 const Hd=new THREE.Group();Hd.position.set(0,1.07,0);B.add(Hd);const F=face(),fm=new THREE.MeshLambertMaterial({map:F.t,emissive:'#fff',emissiveMap:F.t,emissiveIntensity:.18}),hr=L('#1b1436');
 const hd=new THREE.Mesh(new THREE.BoxGeometry(.98,.98,.9),[sk,sk,sk,sk,fm,hr]);hd.castShadow=true;put(hd,0,.49,0,Hd);
 put(box(1.04,.3,.96,L('#12b5a6')),0,.89,0,Hd);for(let i=-2;i<=2;i++)put(box(.08,.3,.985,L('#0b9a8d')),i*.2,.891,0,Hd);put(box(1.1,.15,1.02,L('#fff6e0')),0,.735,0,Hd);const pom=put(box(.27,.27,.27,L('#fff6e0')),0,1.17,0,Hd);
 return{G,B,lL,lR,aL,aR,Hd,F,pom}}
function mkNib(){const G=new THREE.Group(),B=new THREE.Group();G.add(B);S.add(G);const v=L('#8a52ff'),F=face(),fm=new THREE.MeshLambertMaterial({map:F.t,emissive:'#fff',emissiveMap:F.t,emissiveIntensity:.18});const m=new THREE.Mesh(new THREE.BoxGeometry(.78,.78,.7),[v,v,v,v,fm,v]);m.castShadow=true;put(m,0,.53,0,B);
 for(const s of[-1,1]){put(box(.12,.2,.12,L('#fff6e0')),s*.27,1.0,0,B);put(box(.11,.13,.11,L('#fff6e0')),s*.35,1.13,0,B)}
 const ft=[-1,1].map(s=>put(box(.22,.16,.3,L('#5a22cc')),s*.2,.08,.05,B));const ar=[-1,1].map(s=>{const q=new THREE.Group();q.position.set(s*.45,.5,.08);put(box(.13,.32,.15,L('#7a3ff2')),0,-.14,0,q);B.add(q);return q});return{G,B,F,ft,ar}}
const C=mkCky(),N=mkNib();
// mobs with glowing eyes
const mobs=[0,1,2,3,4].map(i=>{const G=new THREE.Group();S.add(G);const h=.9+.28*(i%3);put(box(.85,h,.7,new THREE.MeshLambertMaterial({color:'#231a4d'})),0,h/2,0,G);const es=[-1,1].map(s=>{const e=put(new THREE.Mesh(new THREE.PlaneGeometry(.2,.16),new THREE.MeshBasicMaterial({color:i%2?'#ffd23e':'#ff5a4a',fog:false})),s*.2,h-.28,.36,G);return e});const gl=put(glow(i%2?'#ffd23e':'#ff5a4a',1.1,.55),0,h-.28,.45,G);return{G,es,gl}});
function mob(i,x,z,ry,o,y=0){const m=mobs[i];m.G.visible=o>0;m.G.position.set(x,y,z);m.G.rotation.y=ry;const bl=o;m.es.forEach(e=>e.scale.y=Math.max(.05,bl));m.gl.material.opacity=.5*bl}
// dust
const dust=[];for(let i=0;i<60;i++)dust.push(put(new THREE.Mesh(new THREE.BoxGeometry(1,1,1),new THREE.MeshLambertMaterial({color:'#e9e4ff'})),0,0,0));
let di=0;function puff(t,t0,x,y,z,n=10,sp=1.4,c='#e9e4ff'){const a=t-t0;if(a<0||a>.7)return;for(let i=0;i<n&&di<60;i++){const d=dust[di++];d.visible=true;const an=i/n*6.283+rnd(i+t0)*1.2,r=sp*E.out(a/.7)*(.5+.6*rnd(i*3+t0));d.position.set(x+Math.cos(an)*r,y+.1+rnd(i*7)*.5+a*.9-a*a,z+Math.sin(an)*r*.6);d.scale.setScalar(.17*(1-a/.7)*(.6+rnd(i*5)));d.material.color.set(c);d.rotation.set(a*4,i,a*3)}}
// ---------- pose
function pose(p){C.G.visible=true;C.G.position.set(p.x,p.y||0,p.z);C.G.rotation.y=p.ry||0;const s=p.sq||0;C.B.scale.set(1+s*.5,1-s,1+s*.5);C.B.rotation.x=p.lean||0;C.B.rotation.z=p.tilt||0;C.Hd.rotation.set(p.hx||0,p.hy||0,p.hz||0);const A=(q,v)=>q.rotation.set(v[0],0,v[1]||0);A(C.aL,p.aL||[0,.08]);A(C.aR,p.aR||[0,-.08]);A(C.lL,p.lL||[0,0]);A(C.lR,p.lR||[0,0]);C.pom.position.x=-(p.hz||0)*.2;ckyFace(C.F,{oL:.75,oR:1,bL:.6,bR:0,px:.4,py:.1,m:'smirk',talk:0,...p.f})}
const run=(t,a=1)=>{const w=Math.sin(t*2*Math.PI*3.5)*a;return{y:Math.abs(Math.cos(t*2*Math.PI*3.5))*.14*a,lL:[w*1.1,0],lR:[-w*1.1,0],aL:[-w*1.2,.2],aR:[w*1.2,-.2],lean:.18*a}};
function nib(p){N.G.visible=true;N.G.position.set(p.x,p.y||0,p.z);N.G.rotation.y=p.ry||0;const s=p.sq||0;N.B.scale.set(1+s*.5,1-s,1+s*.5);N.B.rotation.z=p.tilt||0;N.ft[0].position.z=.05+(p.f0||0);N.ft[1].position.z=.05+(p.f1||0);N.ar[0].rotation.set(p.a0||0,0,-(p.r0??.2));N.ar[1].rotation.set(p.a1||0,0,p.r1??.2);nibFace(N.F,{o:1,px:0,sq:0,...p.f})}
const blink=(t,ts)=>{for(const b of ts){const a=(t-b)/.14;if(a>0&&a<1)return Math.abs(a-.5)*2}return 1};
const hop=(t,t0,t1,n,h)=>{const p=cl((t-t0)/(t1-t0));return p<=0||p>=1?0:Math.abs(Math.sin(p*n*Math.PI))*h};
const look=(px,py,pz,tx,ty,tz,f=50)=>{cam.position.set(px,py,pz);cam.fov=f;cam.updateProjectionMatrix();cam.lookAt(tx,ty,tz)};
const shake=(t,t0,d,a)=>{const k=cl(1-(t-t0)/d);if(t<t0||k<=0)return;cam.position.x+=Math.sin(t*91)*a*k;cam.position.y+=Math.sin(t*117+1)*a*k};
const talkAt=(t,a,b)=>t<a||t>b?0:.25+.75*Math.abs(Math.sin((t-a)*15+Math.sin((t-a)*7)));
