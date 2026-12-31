import * as T from 'three';import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
const FPS=30,WW=1080,HH=1920;
const THEMES={candy:{bg:['#ffd9ec','#c9b6ff'],wall:'#6f58dd',wall2:'#7d67e8',bar:'#ffffff',peg:'#ffe08a',bump:'#ff5fa2',spin:'#25d0c4',side:'#4b38b5',crate:['#c98555','#b87246','#d99a68']},
 ocean:{bg:['#c8f4ff','#7cc7ff'],wall:'#2f9bd8',wall2:'#3daae6',bar:'#fff8e7',peg:'#ffd166',bump:'#ff7a59',spin:'#ffe14d',side:'#1c79b4',crate:['#c98555','#b87246','#d99a68']},
 mint:{bg:['#e9ffd9','#9ee8c4'],wall:'#39b58a',wall2:'#46c497',bar:'#ffffff',peg:'#ff9fb2',bump:'#ff6b6b',spin:'#ffd23f',side:'#22906b',crate:['#c98555','#b87246','#d99a68']},
 night:{bg:['#3a2b7a','#15103a'],wall:'#352a78',wall2:'#3e328a',bar:'#c9c2ff',peg:'#7df0ff',bump:'#ff4fa0',spin:'#ffe14d',side:'#241b58',crate:['#b9774c','#a5653d','#c98a5c']}};
let rev=[],MG,MM={},dy=[],D,cast,TH,R,sc,cam,sun,boxes=[],mv=[],cr=[],coins=[],lavaM,lavaL,parts=[],stat=[],out,g,season;
const mat=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.32,metalness:0,envMapIntensity:.42,...o});
const mesh=(geo,m,x,y,z=0,cast=true)=>{const k=new T.Mesh(geo,m);k.position.set(x,y,z);k.castShadow=cast;k.receiveShadow=true;sc.add(k);return k};
function face(c,st){const cv=document.createElement('canvas');cv.width=cv.height=256;const x=cv.getContext('2d'),ink=c.id=='tofu'?'#4a3524':'#1d1430';x.lineCap='round';x.lineJoin='round';
 const eye=(ex,ey,r,p=.5)=>{x.fillStyle='#fff';x.beginPath();x.ellipse(ex,ey,r,r*(st=='scare'?1.18:1.05),0,0,7);x.fill();x.fillStyle=ink;x.beginPath();x.arc(ex,ey+r*.1,r*(st=='scare'?.34:p),0,7);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(ex-r*.16,ey-r*.12,r*.17,0,7);x.fill()};
 const line=(w,...p)=>{x.strokeStyle=ink;x.lineWidth=w;x.beginPath();x.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)x.lineTo(p[i],p[i+1]);x.stroke()};
 const smile=(cx,cy,r,open)=>{x.beginPath();x.arc(cx,cy,r,.12*Math.PI,.88*Math.PI);if(open){x.closePath();x.fillStyle=ink;x.fill();x.fillStyle='#ff6f91';x.beginPath();x.ellipse(cx,cy+r*.78,r*.42,r*.2,0,0,7);x.fill()}else{x.strokeStyle=ink;x.lineWidth=11;x.stroke()}};
 const o=()=>{x.fillStyle=ink;x.beginPath();x.ellipse(128,190,22,28,0,0,7);x.fill()},happy=st=='happy',sc=st=='scare';
 if(c.id=='pip'){eye(80,112,37);eye(176,112,37);line(17,36,66,108,sc?56:88);line(17,220,66,148,sc?56:88);sc?o():happy?smile(128,162,42,1):line(12,94,190,128,176,162,190)}
 if(c.id=='moss'){eye(80,112,37);eye(176,112,37);if(!sc){x.fillStyle=c.d;for(const e of[80,176]){x.beginPath();x.arc(e,110,41,Math.PI,0);x.fill()}line(9,40,112,120,112);line(9,136,112,216,112)}sc?o():smile(128,162,happy?40:24,happy)}
 if(c.id=='zuzu'){eye(128,104,62,.45);sc?o():smile(128,168,34,happy)}
 if(c.id=='tofu'){x.fillStyle=ink;for(const e of[84,172]){x.beginPath();x.ellipse(e,118,sc?20:14,sc?26:20,0,0,7);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(e-4,111,5,0,7);x.fill();x.fillStyle=ink}x.fillStyle='#ff9f9f';for(const e of[48,208]){x.beginPath();x.ellipse(e,152,20,12,0,0,7);x.fill()}sc?o():happy?smile(128,150,30,1):line(10,112,160,144,160)}
 if(c.id=='bolt'){eye(78,108,40,.36);eye(178,108,40,.36);line(12,48,50,96,40);line(12,208,50,160,40);sc?o():happy?smile(128,164,38,1):line(12,78,184,98,170,118,190,138,170,158,190,178,172)}
 if(c.id=='honey'){eye(82,106,34);eye(174,106,34);if(sc)o();else{smile(128,146,54,1);x.fillStyle='#fff';x.fillRect(104,153,20,18);x.fillRect(132,153,20,18)}}
 const t=new T.CanvasTexture(cv);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;t.src=cv;return t}
function mkBox(c){const G=new T.Group(),b=new T.Mesh(new RoundedBoxGeometry(1,1,1,4,.16),mat(c.c,{roughness:.22}));b.castShadow=b.receiveShadow=true;G.add(b);
 const F={};for(const s of['ok','happy','scare'])F[s]=face(c,s);const f=new T.Mesh(new T.PlaneGeometry(.9,.9),new T.MeshBasicMaterial({map:F.ok,transparent:true,toneMapped:false}));f.position.z=.512;G.add(f);
 // small soft hat piece so every shape reads differently, not part of the physics
 const top=(geo,col,x,y,r=0)=>{const m=new T.Mesh(geo,mat(col));m.position.set(x,y,0);m.rotation.z=r;m.castShadow=true;G.add(m)};
 if(c.id=='pip'){for(const[i,h]of[[-.2,.24],[0,.36],[.2,.24]])top(new T.ConeGeometry(.11,h,10),'#ffb020',i,.5+h/2-.02)}
 if(c.id=='moss'){top(new T.CapsuleGeometry(.035,.18,4,8),c.d,0,.58);top(new T.SphereGeometry(.13,14,10).scale(1.3,.6,.5),'#8df06a',.14,.72,.5)}
 if(c.id=='zuzu'){for(const s of[-1,1])top(new T.ConeGeometry(.1,.3,12),'#ffe08a',s*.3,.6,-s*.3)}
 if(c.id=='tofu')top(new T.SphereGeometry(.22,16,10).scale(1,.55,1),'#ff7f7f',0,.54);
 if(c.id=='bolt'){top(new T.CapsuleGeometry(.03,.2,4,8),'#0d4fae',0,.6);top(new T.SphereGeometry(.09,14,10),'#ffe14d',0,.78)}
 if(c.id=='honey')for(const s of[-1,1])top(new T.SphereGeometry(.15,14,10),c.d,s*.36,.52);
 sc.add(G);return{G,f,F}}
function coinMesh(x,y,z=.1){const G=new T.Group();const m=mat('#ffc928',{metalness:.35,roughness:.25,emissive:'#7a4a00',emissiveIntensity:.35});const c=new T.Mesh(new T.CylinderGeometry(.42,.42,.13,28).rotateX(Math.PI/2),m),r=new T.Mesh(new T.TorusGeometry(.4,.065,10,28),mat('#ff9d1c'));const s=new T.Mesh(new RoundedBoxGeometry(.3,.3,.18,2,.05),mat('#fff3b8'));c.castShadow=true;G.add(c,r,s);G.position.set(x,y,z);sc.add(G);return G}
async function init(){D=await(await fetch('race.json')).json();season=await(await fetch('season.json')).json();cast=D.cast;TH=THEMES[D.theme||'candy'];await document.fonts.load('80px B');out=document.getElementById('out');g=out.getContext('2d');
 R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(WW,HH,false);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.NoToneMapping;
 sc=new T.Scene();const bc=document.createElement('canvas');bc.width=8;bc.height=512;const bx=bc.getContext('2d'),gr=bx.createLinearGradient(0,0,0,512);gr.addColorStop(0,TH.bg[0]);gr.addColorStop(1,TH.bg[1]);bx.fillStyle=gr;bx.fillRect(0,0,8,512);const bt=new T.CanvasTexture(bc);bt.colorSpace=T.SRGBColorSpace;sc.background=bt;
 const pm=new T.PMREMGenerator(R);sc.environment=pm.fromScene(new RoomEnvironment(),.04).texture;
 cam=new T.PerspectiveCamera(33,WW/HH,1,80);sc.add(new T.HemisphereLight('#ffffff',TH.side,.55));sun=new T.DirectionalLight('#fff3df',1.75);sun.castShadow=true;sun.shadow.mapSize.set(1536,1536);Object.assign(sun.shadow.camera,{left:-9,right:9,top:13,bottom:-13,near:1,far:50});sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;sun.shadow.radius=4;sc.add(sun,sun.target);
 const fin=D.C.finish,H=-fin+34,cy=(fin-10+20)/2;
 // back wall: big soft tiles
 const wc=document.createElement('canvas');wc.width=wc.height=256;const w=wc.getContext('2d');w.fillStyle=TH.wall;w.fillRect(0,0,256,256);w.fillStyle=TH.wall2;w.beginPath();w.roundRect(8,8,112,112,22);w.roundRect(136,136,112,112,22);w.fill();const wt=new T.CanvasTexture(wc);wt.colorSpace=T.SRGBColorSpace;wt.wrapS=wt.wrapT=T.RepeatWrapping;wt.repeat.set(2.6,H/4);wt.anisotropy=4;
 mesh(new T.PlaneGeometry(10.4,H),mat('#fff',{map:wt,roughness:.8}),0,cy,-.62,false);
 for(const s of[-1,1])mesh(new RoundedBoxGeometry(.8,H,1.9,3,.2),mat(TH.side),s*5.62,cy,0);
 if(!D.mode)mesh(new T.BoxGeometry(12,1,1.9),mat(TH.side),0,fin-9.5,0);if(D.mode=='ring')sc.children.filter(o=>o.isMesh&&Math.abs(o.position.x)>5.5&&o!==lavaM).forEach(o=>o.position.x*=1.25);
 for(const q of D.C.o){if(q.k=='bar'){const m=mesh(new RoundedBoxGeometry(q.w,q.h,1.2,3,.15),mat(TH.bar),q.x,q.y);m.rotation.z=q.a}
  if(q.k=='peg'){mesh(new T.CylinderGeometry(q.r,q.r,1.2,32).rotateX(Math.PI/2),mat(q.b?TH.bump:TH.peg),q.x,q.y);if(q.b)q.m=mesh(new T.TorusGeometry(q.r*.62,.09,10,32),mat('#fff'),q.x,q.y,.6,false)}
  if(q.k=='spin'){const G=new T.Group();G.position.set(q.x,q.y,0);for(const a of q.x4?[0,Math.PI/2]:[0]){const m=new T.Mesh(new RoundedBoxGeometry(q.L,.34,1.15,3,.15),mat(TH.spin));m.rotation.z=a;m.castShadow=m.receiveShadow=true;G.add(m)}const h=new T.Mesh(new T.CylinderGeometry(.3,.3,1.4,24).rotateX(Math.PI/2),mat('#fff'));G.add(h);sc.add(G);mv.push(['r',G])}
  if(q.k=='move'){mv.push(['x',mesh(new RoundedBoxGeometry(q.w,q.h,1.2,3,.15),mat(TH.spin),q.x,q.y)])}
  if(q.k=='crate')cr.push(mesh(new RoundedBoxGeometry(.93,.93,.93,2,.09),mat(TH.crate[q.hue],{roughness:.5}),q.x,q.y))}
 for(const c of D.C.coins)coins.push(coinMesh(c.x,c.y));
 if(D.mode)for(const q of D.spec){if(q.coin){dy.push(coinMesh(0,99));continue}if(q.mini!=null){MG=MG||new RoundedBoxGeometry(.56,.56,.56,2,.1);const c=cast[q.mini];MM[q.mini]=MM[q.mini]||[mat(c.c,{roughness:.25}),new T.MeshBasicMaterial({map:face(c,'ok'),transparent:true,toneMapped:false})];const G=new T.Group(),m=new T.Mesh(MG,MM[q.mini][0]),fc=new T.Mesh(new T.PlaneGeometry(.5,.5),MM[q.mini][1]);m.castShadow=true;fc.position.z=.29;G.add(m,fc);sc.add(G);dy.push(G);continue}const G=new T.Group(),m=new T.Mesh(new RoundedBoxGeometry(q.w,q.h,q.c=='hp'?1:1.2,2,.1),mat(q.col||(q.c=='hp'?HP[Math.min(5,q.hp)]:TH[q.c])));m.castShadow=m.receiveShadow=true;G.add(m);G.m=m;sc.add(G);dy.push(G)}
 if(D.C.reveal)rev=D.C.reveal.map(([x,y,col,px])=>mesh(new RoundedBoxGeometry((px||1.3)-.06,.8,.3,2,.1),mat(col||'#ffc928',{emissive:col||'#a06000',emissiveIntensity:col?.25:.45}),x,y,-.62));
 // finish: checkered band
 if(!D.mode)for(let i=0;i<10;i++)for(let j=0;j<2;j++)mesh(new T.BoxGeometry(1.04,.5,.1),mat((i+j)%2?'#1d1430':'#ffffff'),-4.68+i*1.04,fin-.25-j*.5,-.56,false);
 boxes=cast.map(mkBox);
 const ls=new T.Shape();lavaM=new T.Mesh(new T.PlaneGeometry(10.5,22,60,1),new T.ShaderMaterial({uniforms:{t:{value:0}},transparent:true,vertexShader:'varying vec2 p;uniform float t;void main(){vec3 q=position;p=q.xy;if(q.y<0.)q.y+=.28*sin(q.x*1.7+t*4.)+.16*sin(q.x*3.9-t*5.);p.y=q.y;gl_Position=projectionMatrix*modelViewMatrix*vec4(q,1.);}',fragmentShader:'varying vec2 p;uniform float t;float n(vec2 q){return sin(q.x*1.3+t*1.4+sin(q.y*1.1-t))*sin(q.y*1.7+t*.9+sin(q.x*.9+t*.6));}void main(){float e=p.y+11.;float k=n(p*1.1)*.5+.5;vec3 a=mix(vec3(1.,.24,.04),vec3(1.,.56,.06),smoothstep(.35,.8,k));a=mix(vec3(1.,.93,.45),a,smoothstep(.0,.85,e));gl_FragColor=vec4(a,.97);}'}));lavaM.position.z=.75;sc.add(lavaM);
 lavaL=new T.PointLight('#ff5a1a',60,14,1.6);sc.add(lavaL);
 for(let i=0;i<90;i++)parts.push(mesh(new T.BoxGeometry(.2,.2,.2),new T.MeshBasicMaterial({color:'#fff'}),0,99,0,false));
 let cyv=0;const n=D.fr.length;D.cam=[];let y=-1.2;for(let f=0;f<n;f++){const a=D.fr[f],ys=[];for(let i=0;i<6;i++)if(a[i])ys.push(a[i][1]);ys.sort((p,q)=>p-q);let tg=ys.length?ys[0]*.72+(ys[1]??ys[0])*.28:y;tg=Math.max(tg+1.7,fin-2.6);if(f<10)tg=-1.6;const nv=(tg-y)*.085;y+=nv;D.cam.push(D.mode?({ring:-.6,tiles:-.6,dig:.8,rain:-1.2,split:-1.2,smash:-.5}[D.mode]):y)}
 D.dur=n;window.LEN=n+(D.notable?0:Math.round(2.6*FPS));window.ready=1}
const at=(t,e)=>D.ev.filter(v=>v.e==e&&v.t<=t);
const HP={1:'#ffd9a0',2:'#e39a52',3:'#9c5a34',4:'#6b3a24',5:'#ffc928'};
const pop=(t,d=.25)=>{t=Math.max(0,Math.min(1,t/d));return t<1?1+2.2*Math.pow(t-1,3)+1.2*Math.pow(t-1,2):1};
function txt(s,x,y,z,c='#fff',st='#1d1430',al='center',lw=.2){g.font=z+'px B';g.textAlign=al;g.textBaseline='middle';g.lineJoin='round';if(st){g.strokeStyle=st;g.lineWidth=z*lw;g.strokeText(s,x,y+z*.045)}g.fillStyle=c;g.fillText(s,x,y)}
function chip(i,x,y,s,st='ok',dead=0){const c=cast[i];g.save();g.translate(x,y);g.fillStyle='#1d1430';g.beginPath();g.roundRect(-s/2-6,-s/2-6,s+12,s+16,s*.26);g.fill();g.fillStyle=dead?'#7a7488':c.c;g.beginPath();g.roundRect(-s/2,-s/2,s,s,s*.2);g.fill();if(dead)g.globalAlpha=.45;g.drawImage(boxes[i].F[st].src,-s*.46,-s*.46,s*.92,s*.92);g.globalAlpha=1;if(dead){txt('OUT',0,0,s*.42,'#ffdf4d')}g.restore()}
const hpOf=(i,t)=>{let v=D.spec[i].hp,T=-9;for(const e of D.ev)if(e.e=='hit'&&e.k==i&&e.t<=t){v=e.hp;T=e.t}return{v,t:T}};
window.draw=f=>{const n=D.fr.length,k=Math.min(f,n-1),a=D.fr[k],t=k/FPS,tt=f/FPS,fin=D.C.finish;
 const cy=D.cam[k];let sx=0,sy=0;const shake=D.ev.filter(e=>e.e=='out'&&t-e.t>=0&&t-e.t<.35);if(shake.length){const q=(1-(t-shake.at(-1).t)/.35)*.16;sx=Math.sin(f*2.9)*q;sy=Math.cos(f*3.7)*q}
 cam.position.set(sx,cy+2.6+sy,33.5);cam.lookAt(sx*.5,cy,0);sun.position.set(-6,cy+13,17);sun.target.position.set(0,cy,0);
 sc.children.forEach(o=>{if(o.isMesh&&o.geometry.parameters?.height!==undefined&&(o.geometry.parameters.height>20))return;if((o.isMesh||o.isGroup)&&!parts.includes(o)&&o!==lavaM)o.visible=Math.abs(o.position.y-cy)<14});
 const done=at(t,'finish').map(e=>e.i),outs=at(t,'out');
 const rf=D.ev.find(e=>e.e=='finish');rev.forEach((o,i)=>{const u=rf?t-rf.t-.1-i*.012:-1;o.visible=u>0;o.scale.setScalar(Math.max(.01,pop(u,.25)))});
 boxes.forEach((b,i)=>{const p=a[i];b.G.visible=!!p;if(!p)return;b.G.position.set(p[0],p[1],.02*i);b.G.rotation.z=p[2];const danger=a[7]-p[1]<4.2;b.f.material.map=done.includes(i)?b.F.happy:danger&&t>3?b.F.scare:(D.ev.some(e=>e.e=='coin'&&e.i==i&&t-e.t>=0&&t-e.t<.7)?b.F.happy:b.F.ok);
  const h=D.hits.filter(h=>h[1]==i&&t-h[0]>=0&&t-h[0]<.16).at(-1);const s=h?Math.min(h[2],10)*.014*(1-(t-h[0])/.16):0;b.G.scale.set(1+s,1-s,1)});
 if(!D.mode)mv.forEach(([m,o],i)=>{const v=a[6][i];m=='r'?o.rotation.z=v:o.position.x=v});if(!D.mode)cr.forEach((o,i)=>{const p=D.cr[k][i];o.position.set(p[0],p[1],0);o.rotation.z=p[2];o.visible=Math.abs(p[1]-cy)<14});
 coins.forEach((c,i)=>{const q=D.got[i];c.rotation.y=.75*Math.sin(tt*4+i);const u=q<0?-1:t-q;if(u<0)return;if(u<.35){c.position.y=D.C.coins[i].y+u*5;c.scale.setScalar(1+u);c.rotation.y=u*30}else c.visible=false});
 for(const q of D.C.o)if(q.m){const h=D.hits.some(h=>h[3]=='bump'&&t-h[0]>=0&&t-h[0]<.15&&Math.hypot((D.fr[Math.min(n-1,Math.round(h[0]*30))][h[1]]||[99,99])[0]-q.x,(D.fr[Math.min(n-1,Math.round(h[0]*30))][h[1]]||[99,99])[1]-q.y)<2);q.m.scale.setScalar(h?1.35:1)}
 if(D.mode){const E=D.cr[k];dy.forEach((o,i)=>{const p=E[i];o.visible=!!p;if(!p)return;o.position.set(p[0],p[1],0);if(D.spec[i].coin)o.rotation.y=tt*4+i;else o.rotation.z=p[2];if(D.spec[i].mini!=null)o.scale.setScalar(Math.max(.05,pop(t-D.spec[i].t+.04,.22)));if(D.spec[i].c=='hp'){const h=hpOf(i,t);if(D.spec[i].col){o.m.material.color.set(D.spec[i].col);if(h.v>1)o.m.material.color.multiplyScalar(.62)}else o.m.material.color.set(HP[D.spec[i].hp>4?5:Math.max(1,h.v)]);const u=t-h.t;o.scale.setScalar(u<.12?1-.12*(1-u/.12):1)}})}
 lavaM.position.y=a[7]+11;lavaM.material.uniforms.t.value=tt;lavaM.visible=a[7]-cy<14;lavaM.rotation.z=0;if(D.C.lavaB!=null){lavaM.visible=true;lavaM.rotation.z=Math.PI;lavaM.position.y=D.C.lavaB-11+.25*Math.sin(tt*2)}lavaL.position.set(0,a[7]-.5,2.5);
 parts.forEach(p=>p.position.y=999);let pi=0;for(const e of D.ev){const u=t-e.t;if(u<0||u>1)continue;if(e.e=='out')for(let j=0;j<26&&pi<90;j++){const p=parts[pi++],an=j*2.4,sp=3+(j*7%5);p.position.set(e.x+Math.cos(an)*sp*u,e.y+Math.sin(an)*sp*u+2*u-7*u*u,1);p.material.color.set(j%3?cast[e.i].c:'#ffcf3d');p.scale.setScalar(1.3*(1-u));p.rotation.set(u*9,u*7+j,0)}}
 for(const e of D.ev)if(e.e=='smash'){const u=t-e.t;if(u<0||u>.55)continue;for(let j=0;j<6&&pi<84;j++){const p=parts[pi++],an=j*1.05+.4;p.position.set(e.x+Math.cos(an)*3.2*u,e.y+Math.sin(an)*3*u+2.5*u-9*u*u,1);p.material.color.set(j%2?'#e39a52':'#ffd9a0');p.scale.setScalar(1.3*(1-u/.6));p.rotation.set(u*9,u*7+j,0)}}
 const fe=D.ev.find(e=>e.e=='finish'),fu=fe?t-fe.t:-1;if(fu>=0&&fu<1.6)for(let j=0;j<34&&pi<90;j++){const p=parts[pi++];p.position.set(-4.8+(j*2.93%9.6)+Math.sin(j+fu*5)*.3,(D.mode?7:fin+7)-(j*1.7%5)-fu*6,1.2);p.material.color.set(cast[j%6].c);p.scale.setScalar(1.1);p.rotation.set(fu*8+j,fu*6,j)}
 R.render(sc,cam);g.drawImage(R.domElement,0,0);
 if(D.mode=='dig'&&f<n)D.spec.forEach((q,i)=>{if(q.hp>4&&D.cr[k][i]){const v=new T.Vector3(D.cr[k][i][0],D.cr[k][i][1],.5).project(cam);txt(hpOf(i,t).v+'',540+v.x*540,960-v.y*960,70,'#fff')}});
 // ---- race HUD
 const alive=[0,1,2,3,4,5].filter(i=>a[i]&&!done.includes(i)).sort((p,q)=>a[p][1]-a[q][1]),ord=D.rank?(done.length?D.place:D.rank[k]):[...done,...alive,...outs.map(e=>e.i).reverse()];
 boxes.forEach((b,i)=>{b.hx=b.hx??0});ord.forEach((i,p)=>stat[i]=p);
 const X=p=>540+(p-2.5)*148;if(f<n){g.fillStyle='rgba(20,12,45,.82)';g.beginPath();g.roundRect(78,196,924,190,44);g.fill();
  [5,4,3,2,1,0].forEach(p=>{const i=ord[p];let hx=0;for(let q=0;q<8;q++){const ff=Math.max(0,k-q);hx+=ordAt(ff).indexOf(i)}hx/=8;chip(i,X(hx),280,100,done.includes(i)?'happy':'ok',outs.some(e=>e.i==i))});for(let p=0;p<6;p++){const i=ord[p];D.score?txt(D.score[k][i]+'',X(p),366,D.mode=='split'?48:42,'#ffdf4d',null):txt(p+1+'',X(p),364,34,'#ffffff',null)}if(D.C.timer){const s=Math.max(0,Math.ceil(D.C.timer-t));txt(s+'',540,470,s<4?120:90,s<4?'#ff5a3c':'#fff')}}
 if(tt<1.9){const q=pop(tt+.12,.2);g.save();g.translate(540,D.mode=='dig'||D.mode=='tiles'?1500:D.mode=='ring'?1480:D.mode=='rain'?700:D.mode=='split'?1440:D.mode=='smash'?1610:1560);g.scale(q,q);const fit=(x,z)=>{g.font=z+'px B';return Math.min(z,z*900/g.measureText(x).width)};txt(D.hook[0],0,0,fit(D.hook[0],92));txt(D.hook[1],0,122,fit(D.hook[1],120),'#ffdf4d');g.restore()}
 if(f<n)boxes.forEach((b,i)=>{if(t<3&&a[i]&&D.mode!='smash'){const v=new T.Vector3(a[i][0],a[i][1]+(i%2?1.25:1.25),0).project(cam);if(t<1.7)txt(cast[i].name,540+v.x*540,960-v.y*960,40,cast[i].c,'#1d1430')}});
 for(const e of D.ev)if(e.e=='coin'){const u=t-e.t;if(u>=0&&u<.6&&f<n){const c=e.x!=null?e:D.C.coins[e.k],v=new T.Vector3(c.x,c.y+1.2+u*2,0).project(cam);txt('+1',540+v.x*540,960-v.y*960,64*pop(u,.12),'#ffdf4d')}}
 let msg=null;for(const e of D.ev){const u=t-e.t;if(u<0||u>1.15||f>=n||t<2)continue;const nm=cast[e.i]?.name;if(e.e=='out'){const both=D.ev.filter(v=>v.e=='out'&&Math.abs(v.t-e.t)<.8&&v.t<=t).map(v=>cast[v.i].name);msg=[both.length>2?both.length+' OUT AT ONCE!':both.length>1?both.join(' + ')+' OUT!':nm+' IS OUT!','#ff5a3c',u,9]}else if(e.e=='lead'&&(!msg||msg[3]<5))msg=[nm+' LEADS!',cast[e.i].c,u,1];else if(e.e=='finish'&&e.pl==1)msg=[nm+' WINS!',cast[e.i].c,u,20];if(msg&&msg[3]==20)break}
 if(!D.mode&&t>2&&t<3.1){const q=pop(t-2,.18);g.save();g.translate(540,500);g.scale(q,q);txt('THE LAVA IS COMING!',0,0,88,'#ff7a3c');g.restore()}else if(msg){const q=pop(msg[2],.18);g.save();g.translate(540,D.C.timer?620:500);g.scale(q,q);const z=msg[3]>5?(msg[0].length>14?96:128):92;txt(msg[0],0,0,z,msg[1]);g.restore()}
 if(D.notable&&fu>1.15){const q=pop(fu-1.15,.2);g.save();g.translate(540,1560);g.scale(q,q);txt(D.next[0],0,0,96,'#ffdf4d');txt(D.next[1],0,104,72);g.restore()}
 // ---- season table
 if(!D.notable&&f>=n-6){const u=(f-n+6)/FPS;g.fillStyle=`rgba(24,14,58,${Math.min(.86,u*5)})`;g.fillRect(0,0,WW,HH);const q=pop(u,.25);g.save();g.translate(540,330);g.scale(q,q);txt('BOXBUX LEAGUE',0,0,112,'#ffdf4d');txt('AFTER ROUND '+D.no,0,96,58);g.restore();
  const before=season.before,gain=[0,0,0,0,0,0];D.place.forEach((i,p)=>gain[i]=D.pay[p]+D.bux[i]);const rows=[0,1,2,3,4,5].sort((p,r)=>before[r]+gain[r]-before[p]-gain[p]||D.place.indexOf(p)-D.place.indexOf(r));
  rows.forEach((i,p)=>{const v=u-.05-p*.05;if(v<0)return;const x=(1-Math.min(1,pop(v,.25)))*700,y=560+p*158;g.fillStyle=p?'rgba(255,255,255,.16)':'rgba(255,223,77,.28)';g.beginPath();g.roundRect(90+x,y-68,860,136,36);g.fill();txt(p+1+'',146+x,y,66);chip(i,250+x,y-3,94,p?'ok':'happy');txt(cast[i].name,330+x,y,70,cast[i].c,'#1d1430','left');const c=Math.min(1,Math.max(0,(v-.12)/.45));txt(before[i]+Math.round(gain[i]*c)+'',800+x,y,76,'#ffdf4d','#1d1430','right');txt('BUX',820+x,y+6,40,'#fff','#1d1430','left')});
  if(u>.6){const q=pop(u-.6,.2);g.save();g.translate(540,1560);g.scale(q,q);txt(D.next[0],0,0,72);txt(D.next[1],0,84,72,'#ffdf4d');g.restore()}}
};
const oc={};function ordAt(f){if(D.rank){const o=D.rank[Math.min(f,D.rank.length-1)];return o}if(oc[f])return oc[f];const a=D.fr[f],t=f/FPS,d=at(t,'finish').map(e=>e.i),o=at(t,'out').map(e=>e.i).reverse();return oc[f]=[...d,...[0,1,2,3,4,5].filter(i=>a[i]&&!d.includes(i)).sort((p,q)=>a[p][1]-a[q][1]),...o]}
init();
