// t28: your phone's cloud is a real cloud over your head; full = rain of old photos. Byte deletes his own files (all photos of the two of them).
function mkTag(w=512,h=300){const c=document.createElement('canvas');c.width=w;c.height=h;const x=new THREE.CanvasTexture(c);x.colorSpace=THREE.SRGBColorSpace;const s=new THREE.Sprite(new THREE.SpriteMaterial({map:x,transparent:true,depthWrite:false,depthTest:false,toneMapped:false}));s.renderOrder=10;S.add(s);return{s,g:c.getContext('2d'),x}}
const TG=[0,1,2,3].map(()=>mkTag(512,220));
function pct(i,x,y,z,v,w=1.5,pop=1){const b=TG[i],g=b.g,p=Math.max(0,Math.round(v)),col=p>=95?'#ff4b3a':p>=60?'#ffc83d':'#3ee07a';b.s.visible=true;b.s.position.set(x,y,z);b.s.scale.set(w*pop,w*.43*pop,1);g.clearRect(0,0,512,220);
 g.fillStyle='#10151f';g.beginPath();g.roundRect(8,10,496,200,90);g.fill();g.fillStyle='#fff';g.beginPath();g.roundRect(22,24,468,172,78);g.fill();g.font='120px Bungee';g.textAlign='center';g.textBaseline='middle';g.fillStyle=col;g.lineJoin='round';g.lineWidth=12;g.strokeStyle='#10151f';g.strokeText(p+'%',256,116);g.fillText(p+'%',256,116);b.x.needsUpdate=true}
// 3D clouds: puffy spheres, grey when full
const CL=[0,1,2,3].map(k=>{const G_=new THREE.Group(),m=std('#ffffff',{roughness:.9});[[0,0,0,.62],[.62,-.1,0,.48],[-.62,-.1,0,.5],[.3,.32,0,.46],[-.3,.3,.05,.44],[1.05,-.22,0,.32],[-1.05,-.22,0,.34],[0,-.2,.32,.42]].forEach(([x,y,z,r])=>put(sph(r,m),x,y,z,G_));G_.m=m;S.add(G_);return G_});
function cloud(i,x,y,z,v,k=1){const C=CL[i];if(k<=.01){C.visible=false;return}C.visible=true;const s=(.55+.95*Math.min(1,v/100))*k;C.position.set(x,y,z);C.scale.set(s,s*.9,s);const g=Math.min(1,Math.max(0,(v-60)/40));C.m.color.setRGB(1-.45*g,1-.42*g,1-.35*g)}
// rain drops (chips) and falling photo cards
function rain(t,x,y,z,k=1,w=1.6){for(let i=0;i<22&&ci<CH.length;i++){const a=(t*1.5+i*.137)%1,c=CH[ci++];c.visible=true;c.position.set(x+(rnd(i)-.5)*2*w,y-a*(y-.2),z+(rnd(i+5)-.5)*1.2);c.scale.set(.5*k,1.7*k,.5*k);c.rotation.set(0,0,0);c.material.color.set('#2f8fe0')}}
const PHOTO=[0,1,2,3,4,5].map(i=>{const T_=mkTag(256,300),g=T_.g;g.fillStyle='#fff';g.beginPath();g.roundRect(4,4,248,292,14);g.fill();g.fillStyle=['#8fd0ff','#ffd28a','#b9e6a6','#ffb3c7','#c9b8ff','#9fe8de'][i];g.fillRect(20,20,216,200);
 g.fillStyle='#4f9a35';g.fillRect(20,180,216,40);g.fillStyle='#ff7a1f';g.beginPath();g.roundRect(60,110,52,74,12);g.fill();g.fillStyle='#8d5535';g.beginPath();g.arc(86,94,22,0,7);g.fill();g.fillStyle='#17100d';g.beginPath();g.arc(86,84,20,Math.PI,0);g.fill();
 g.fillStyle='#13bfb0';g.beginPath();g.arc(166,128,36,0,7);g.fill();g.fillStyle='#071a2c';g.beginPath();g.roundRect(144,114,44,30,10);g.fill();g.fillStyle='#7ff6ff';g.fillRect(154,121,6,10);g.fillRect(172,121,6,10);
 g.fillStyle='#ff5f7a';g.font='40px sans-serif';g.textAlign='center';g.fillText('♥',128,268);T_.x.needsUpdate=true;return T_});
function photos(t,x,y,z,n=6,k=1,fall=1){PHOTO.forEach((P,i)=>{if(i>=n){P.s.visible=false;return}P.s.visible=true;const a=fall?(t*.45+i/6)%1:0;P.s.position.set(x+(rnd(i+2)-.5)*3+.3*Math.sin(t*2+i),y-a*(y-.6),z+.4+(rnd(i+7)-.5));P.s.scale.set(.9*k,1.05*k,1);P.s.material.rotation=.4*Math.sin(t*3+i*1.7)})}
function mkN(o,hair){const P=person(o);const m=std(hair,{roughness:.85});for(let i=0;i<70;i++){const a=Math.acos(1-1.1*(i+.5)/70),q=i*2.4,x=Math.sin(a)*Math.cos(q),y=Math.cos(a),z=Math.sin(a)*Math.sin(q);if(z>.3&&y<.55)continue;put(sph(.17,m),x*.6,.6+y*.58,z*.55-.03,P.Hd)}S.add(P.G);return P}
const N1=mkN({skin:'#b9774c',jacket:'#f2b51f',trim:'#c48c0a',pants:'#2b2f3a',closed:1},'#2a1810'),N2=mkN({skin:'#6e4128',jacket:'#e2553a',trim:'#b03a22',pants:'#3b4f6a',closed:1},'#120d0b');
const PH=new THREE.Group();{put(rb(.5,.92,.09,.05,std('#141a26',{roughness:.25})),0,0,0,PH);const s=new THREE.Mesh(new THREE.PlaneGeometry(.42,.82),new THREE.MeshBasicMaterial({color:'#5fe3e0'}));put(s,0,0,.05,PH);PH.scr=s;const b=s.clone();b.rotation.y=Math.PI;put(b,0,0,-.05,PH)}put(PH,0,-.42,.16,TI.aL.Hn);
const base=(sunI=2.9,tint)=>{TG.forEach(b=>b.s.visible=false);CL.forEach(c=>c.visible=false);PHOTO.forEach(p=>p.s.visible=false);N1.G.visible=N2.G.visible=false;PH.visible=true;PH.scr.material.color.set('#5fe3e0');setRoom(false);TAPE.forEach(o=>o.visible=false);sun.intensity=sunI;BY.tip.material.emissiveIntensity=.8;G.TINT=tint||null};
const GREY='rgba(60,70,95,.18)';
const run=(t,f=13,k=1)=>({lL:[-.25+1.0*k*Math.sin(t*f),.75+.6*k*Math.cos(t*f)],lR:[-.25-1.0*k*Math.sin(t*f),.75-.6*k*Math.cos(t*f)],aL:[-.9*k*Math.sin(t*f)-.2,.15,0,-1.5],aR:[.9*k*Math.sin(t*f)-.2,.15,0,-1.5],y:.22*k*Math.abs(Math.sin(t*f))});
const SAD={open:.5,tilt:-22,mouth:'sad',py:.4},HAPPY={mouth:'happy',brow:-14,eye:1.06};
const PHONE=[-1.15,-.1,0,-1.15],PHONE_HI=[-1.75,-.2,0,-1.1],COVER=[-2.7,.55,0,-1.9];
const walk=(P,t,x,z,dir,f,extra={})=>act(P,{x,z,ry:dir*1.35,...run(t,7,.55),...extra,f});
const at=(n,w)=>{const a=ST[n],b=ST[n+1]??NEND;return(WORDS.find(k=>k[0]>=a-.01&&k[0]<b&&k[2].replace(/[^A-Z]/g,'')==w)||[a])[0]};
const pk=(t,w,n)=>1+.2*Math.exp(-6*Math.max(0,t-at(n,w)));
const CUSTOM={
0:(t,u,q)=>{base();look(.1-.2*q,4.6,14.0-1.4*q,0,4.6,0,38);act(TI,{z:1.2,aL:PHONE_HI,aR:[-.1,.2,0,-.5],hy:.1,hx:-.2,f:{mouth:'flat',px:.1,py:-.9,brow:-6,eye:1.08}});
 walk(N1,t,-4.2+1.0*u,-1.6,1,{mouth:'smile'});walk(N2,t,3.8-1.0*u,-2.2,-1,{mouth:'smile'});cloud(0,0,7.0,1.0,99);pct(0,0,5.75,1.6,99,1.4,pk(t,'CLOUD',0));cloud(1,-4.2+1.0*u,6.1,-1.6,12);cloud(2,3.8-1.0*u,6.1,-2.2,30);
 if(t<ST[1]-.1){const z=E.back(cl(t/.25));G.BIG=[["YOUR PHONE'S CLOUD",504,1505,54,'#ffc83d',z],['IS A REAL CLOUD',504,1580,58,'#fff',z]]}},
1:(t,u,q)=>{base();const pan=E.io(cl((t-at(1,'MINE')+.2)/.5));look(-2.0+2.3*pan,4.4,13.2-.4*q,-2.0+2.2*pan,4.4,0,40);
 act(N1,{x:-3.3,z:.4,ry:.35,aR:[-.6,.5,0,-.4],f:{mouth:'smile',px:.4}});act(N2,{x:-2.0,z:.4,ry:-.2,aL:[-.6,.5,0,-.4],f:{mouth:'smile',px:-.4}});cloud(1,-3.3,6.0,.4,12);cloud(2,-1.9,6.0,.4,8);pct(1,-3.3,6.0,1.3,12,.9);pct(2,-1.9,6.0,1.3,8,.9);
 act(TI,{x:.8,z:1.2,ry:-.25,aL:PHONE_HI,aR:[-.1,.2,0,-.5],f:{mouth:'flat',px:-.2,py:-.8,brow:-4}});cloud(0,.8,7.0,1.0,99);pct(0,.8,6.9,2.0,99,1.4,pk(t,'NINETY',1))},
2:(t,u,q)=>{const h=at(2,'HUNDRED'),r=at(2,'RAIN')-.1,wet=t>r;base(2.4,wet?GREY:null);look(.2,4.9,13.4-.5*q,0,4.6,0,40);
 act(TI,{z:1.2,ry:.1,aL:wet?COVER:PHONE,aR:wet?[-2.7,.55,0,-1.9]:[-.1,.2,0,-.5],hx:wet?.25:-.2,f:wet?{eye:1.12,mouth:'scared',brow:-16,tilt:-20,py:-.4}:{mouth:'flat',py:-.9}});
 cloud(0,0,7.0,1.0,t>h?100:99);pct(0,0,6.9,2.0,t>h?100:99,1.4,pk(t,'HUNDRED',2));if(wet){rain(t,0,6.4,1.2,1);if(t>at(2,'PHOTOS')-.3)photos(t,0,6.4,1.2,4,.8)}},
3:(t,u,q)=>{const a=at(3,'EIGHT'),b=at(3,'FIVE'),f=at(3,'FILLED'),v=t<a?100:t<b?98:t<f?95:Math.min(100,95+Math.round(5*cl((t-f)/.6)));base(2.4,v>=100?GREY:null);look(.6,4.8,12.6-.5*q,.2,4.5,1.0,40);
 act(TI,{x:0,z:1.2,ry:-.15,aL:PHONE_HI,aR:[-1.3,.1,0,-1.3+.25*Math.sin(t*16)],f:v>=100?{...SAD,open:.7,py:-.6}:{mouth:'flat',py:-.4,brow:8,eye:1.05}});PH.scr.material.color.set(Math.sin(t*18)>0?'#ff8a7a':'#5fe3e0');
 cloud(0,0,7.0,1.0,v);pct(0,0,6.9,2.0,v,1.4,1+.15*Math.exp(-6*Math.max(0,t-(t<b?a:t<f?b:f))));if(v>=100){rain(t,0,6.4,1.2,1);photos(t,0,6.4,1.2,3,.8)}},
4:(t,u,q)=>{const d=at(4,'DELETED'),k=1-E.in(cl((t-d)/1.2));base(2.4,GREY);look(.3,4.7,14.4-.5*q,.3,4.3,0,40);
 act(TI,{x:-1.4,z:1.2,ry:.4,aL:COVER,aR:COVER,hx:.25,f:{...SAD,open:.7,px:.8}});cloud(0,-1.4,7.0,1.0,100);rain(t,-1.4,6.4,1.2,1,1.3);
 actByte(t,{x:1.6,y:3.1,z:1.3,ry:-.4,s:.85,hands:[[-1.5,-.1,.7,.4],[.6,1.0,.7,-.4]],f:{mouth:'flat',px:-.5,brow:.3}});cloud(1,1.6,5.9,1.1,40,k);if(k>.05)pct(1,1.6,5.9,1.9,Math.round(40*k),1.1);
 if(t>d)chips(t,d+.1,1.6,5.9,1.1,['#ffffff','#dfe8f2','#9fd8ff'],16,2.6,1.0)},
5:(t,u,q)=>{base(2.4,GREY);look(.25-.2*q,3.7,8.7-.7*q,0,3.05,1.6,36);actByte(t,{x:0,y:3.1,z:1.6,s:.95,hands:[[-1.5,-.1,.7,.4],[1.5,-.1,.7,-.4]],f:{open:.95,mouth:'talk',talk:speaking(t,'byte'),px:-.1,brow:-.2}});rain(t,-2.6,6.6,1.0,.8,.8)},
6:(t,u,q)=>{const s=at(6,'STOPPED'),v=t<s?100:Math.max(60,100-Math.round(40*cl((t-s)/.6)));base(t<s?2.4:2.9,t<s?GREY:null);look(.1,4.8,14.4-.6*q,0,4.4,0,40);
 act(TI,{x:-1.2,z:1.2,ry:.35,aL:t<s?COVER:PHONE,aR:t<s?COVER:[-.3,.3,0,-.6],hx:t<s?.25:0,f:t<s?{...SAD,px:.8}:{eye:1.1,mouth:'flat',px:.8,brow:-10}});cloud(0,-1.2,7.0,1.0,v);pct(0,-1.2,6.9,2.0,v,1.3,t>s?pk(t,'STOPPED',6):1);if(t<s)rain(t,-1.2,6.4,1.2,1,1.3);
 actByte(t,{x:1.4,y:3.0,z:1.3,ry:-.4,s:.85,f:{mouth:'smile',px:-.5,eye:.95}});pct(1,1.4,5.4,1.6,0,1.1)},
7:(t,u,q)=>{const e=at(7,'EVERY')-.1,k=E.out(cl((t-e)/.5));base();look(0,4.4,12.6-.5*q,0,4.2,1.0,40);
 act(TI,{x:-1.3,z:1.2,ry:.45,aL:PHONE,aR:[-.3,.3,0,-.6],f:t>e?{eye:1.15,mouth:'sad',tilt:-24,brow:-18,px:.8,tear:t>e+.5?t*1.1:0}:{mouth:'flat',px:.8,brow:-6}});cloud(0,-1.3,7.0,1.0,60);
 actByte(t,{x:1.2,y:3.0,z:1.3,ry:-.4,s:.85,f:{mouth:'smile',px:-.4}});if(t>e)PHOTO.forEach((P,i)=>{P.s.visible=true;const a=i*1.047+t*.6;P.s.position.set(1.2+Math.cos(a)*1.9*k,4.0+Math.sin(a)*1.1*k,1.6+Math.sin(a)*.4);P.s.scale.set(.85*k,1.0*k,1);P.s.material.opacity=.55+.45*k;P.s.material.rotation=.15*Math.sin(t*2+i)})},
8:(t,u,q)=>{const b=at(8,'BACK'),k=E.io(cl((t-b+.2)/.8));base(2.6,k>.6?GREY:null);look(.1,4.8,14.2-.5*q,0,4.5,0,40);
 act(TI,{x:-1.1,z:1.2,ry:.35,aL:PHONE_HI,aR:[-1.3,.1,0,-1.3],f:{mouth:'smile',px:.6,py:-.5,brow:-8}});cloud(0,-1.1,7.0,1.0,60+40*k);pct(0,-1.1,6.9,2.0,60+40*k,1.3);
 actByte(t,{x:1.3,y:3.0,z:1.3,ry:-.4,s:.85,f:{mouth:'flat',px:-.5,eye:1.1,brow:-.3}});cloud(1,1.3,5.9,1.1,40,k);PHOTO.forEach((P,i)=>{const a=cl(k*1.2-i*.04);if(a>=1||k<=0){P.s.visible=false;return}P.s.visible=true;P.s.position.set(1.3+(-2.4)*a+.6*Math.sin(i),4.0+3.0*a+.4*Math.cos(i*2),1.4);P.s.scale.set(.7,.82,1)});if(k>.6)rain(t,-1.1,6.4,1.2,1,1.3)},
9:(t,u,q)=>end9(t,q),end:t=>end9(t,1)};
function end9(t,q){base(2.6,'rgba(60,70,95,.12)');const m=at(9,'MIND'),w=t>m-.1;look(.1-.2*q,5.0,15.2-1.2*q,0,4.8,0,40);
 act(TI,{x:-.95,z:1.2,ry:.25,aL:w?[-2.5,.4,0,-.6]:PHONE,aR:[-.3,.2,0,-.7],hx:-.25,y:w?.06*Math.abs(Math.sin(t*6)):0,f:{...HAPPY,py:-.6,px:.3}});
 actByte(t,{x:1.25,y:3.0,z:1.5,ry:-.35,s:.85,hands:[[-1.5,.5,.7,.6],[1.5,-.1,.7,-.4]],f:{mouth:'smile',eye:1.1,px:-.3,py:-.6}});
 walk(N1,t,-4.6+1.0*q,-1.8,1,{mouth:'smile'});walk(N2,t,4.4-1.0*q,-2.4,-1,{mouth:'smile'});cloud(2,-4.6+1.0*q,6.0,-1.8,12);cloud(3,4.4-1.0*q,6.0,-2.4,30);
 cloud(0,.15,7.3,1.2,100,1.35);pct(0,.15,7.2,2.3,100,1.3,pk(t,'BOTH',9));rain(t,.15,6.6,1.4,1,2.0);photos(t,.15,6.6,1.6,6,.75);if(w&&t<NEND+.4)chips(t,m,.2,5.2,2.2,['#7ff6ff','#ffc83d','#ff7a5c'],14,3,1.1);
 if(t>NEND+.1){const z=E.back(cl((t-NEND-.1)/.2));G.BIG=[['A NEW TECH STORY',504,1255,56,'#ffc83d',z],['EVERY DAY',504,1325,56,'#fff',z]]}}
