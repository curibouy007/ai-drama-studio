// t22: Wi-Fi only works next to someone who loves you. Wi-Fi bars over heads.
function mkTag(){const c=document.createElement('canvas');c.width=512;c.height=360;const x=new THREE.CanvasTexture(c);x.colorSpace=THREE.SRGBColorSpace;const s=new THREE.Sprite(new THREE.SpriteMaterial({map:x,transparent:true,depthWrite:false,toneMapped:false}));S.add(s);return{s,g:c.getContext('2d'),x}}
const TG=[0,1,2,3,4].map(mkTag);
// wifi(i,x,y,z,bars 0..5,w,pop)
function wifi(i,x,y,z,n,w=2.0,pop=1){const b=TG[i],g=b.g;n=Math.max(0,Math.min(5,Math.round(n)));b.s.visible=true;b.s.position.set(x,y,z);b.s.scale.set(w*pop,w*.703*pop,1);g.clearRect(0,0,512,360);
 g.fillStyle='#10151f';g.beginPath();g.roundRect(8,8,496,280,70);g.fill();g.beginPath();g.moveTo(200,280);g.lineTo(256,352);g.lineTo(312,280);g.fill();
 const col=n==0?'#ff4b3a':n<3?'#ffc83d':'#3ee07a';g.fillStyle='#ffffff';g.beginPath();g.roundRect(24,24,464,248,56);g.fill();g.beginPath();g.moveTo(222,268);g.lineTo(256,322);g.lineTo(290,268);g.fill();
 g.textAlign='center';g.textBaseline='middle';g.fillStyle='#5a6478';g.font='bold 44px sans-serif';g.fillText('WI-FI',256,66);
 for(let k=0;k<5;k++){const h=36+k*30,x0=106+k*62;g.fillStyle=k<n?col:'#d5dae3';g.beginPath();g.roundRect(x0,250-h,44,h,10);g.fill();g.lineWidth=6;g.strokeStyle='#10151f';g.stroke()}
 if(n==0){g.strokeStyle='#ff4b3a';g.lineWidth=18;g.lineCap='round';g.beginPath();g.moveTo(370,110);g.lineTo(430,170);g.moveTo(430,110);g.lineTo(370,170);g.stroke()}b.x.needsUpdate=true}
function mkN(o,hair){const P=person(o);const m=std(hair,{roughness:.85});for(let i=0;i<70;i++){const a=Math.acos(1-1.1*(i+.5)/70),q=i*2.4,x=Math.sin(a)*Math.cos(q),y=Math.cos(a),z=Math.sin(a)*Math.sin(q);if(z>.3&&y<.55)continue;put(sph(.17,m),x*.6,.6+y*.58,z*.55-.03,P.Hd)}S.add(P.G);return P}
const N1=mkN({skin:'#8a5a3a',jacket:'#d94f8a',trim:'#a8336a',pants:'#2b2f3a',closed:1},'#1a1210'),N2=mkN({skin:'#c98d62',jacket:'#3a8fd9',trim:'#2264a8',pants:'#c9a06a',closed:1},'#4a2a18'),N3=mkN({skin:'#6e4128',jacket:'#7c8a99',trim:'#56636f',pants:'#2b2f3a',closed:1},'#14100e');
const PH=new THREE.Group();{put(rb(.5,.92,.09,.05,std('#141a26',{roughness:.25})),0,0,0,PH);const s=new THREE.Mesh(new THREE.PlaneGeometry(.42,.82),new THREE.MeshBasicMaterial({color:'#5fe3e0'}));put(s,0,0,.05,PH);PH.scr=s;const b=s.clone();b.rotation.y=Math.PI;put(b,0,0,-.05,PH)}put(PH,0,-.42,.16,TI.aL.Hn);
const BEN=new THREE.Group();{const w=std('#b8743e',{roughness:.7}),m=std('#2f3a46',{roughness:.4,metalness:.5});for(let i=0;i<3;i++)put(rb(3.2,.14,.32,.04,w),0,1.05,-.4+i*.36,BEN);for(let i=0;i<2;i++)put(rb(3.2,.16,.1,.04,w),0,1.55+i*.32,-.6,BEN);for(const x of[-1.4,1.4]){put(rb(.12,1.05,.9,.03,m),x,.52,-.05,BEN);put(rb(.12,1.0,.1,.03,m),x,1.5,-.62,BEN)}S.add(BEN)}
const LAMP=new THREE.PointLight('#ffd98a',0,14,1.6);LAMP.position.set(3.5,5.4,-.2);S.add(LAMP);
const base=(sunI=2.9,tint)=>{TG.forEach(b=>b.s.visible=false);N1.G.visible=N2.G.visible=N3.G.visible=false;BEN.visible=false;PH.visible=true;PH.scr.material.color.set('#5fe3e0');LAMP.intensity=0;setRoom(false);TAPE.forEach(o=>o.visible=false);sun.intensity=sunI;BY.tip.material.emissiveIntensity=.8;G.TINT=tint||null};
const run=(t,f=13,k=1)=>({lL:[-.25+1.0*k*Math.sin(t*f),.75+.6*k*Math.cos(t*f)],lR:[-.25-1.0*k*Math.sin(t*f),.75-.6*k*Math.cos(t*f)],aL:[-.9*k*Math.sin(t*f)-.2,.15,0,-1.5],aR:[.9*k*Math.sin(t*f)-.2,.15,0,-1.5],y:.22*k*Math.abs(Math.sin(t*f))});
const SAD={open:.5,tilt:-22,mouth:'sad',py:.4},HAPPY={mouth:'happy',brow:-14,eye:1.06};
const SIT={squat:1.52,lL:[-1.45,.25],lR:[-1.35,.12]};
const PHONE=[-1.15,-.1,0,-1.15],PHONE_HI=[-1.75,-.2,0,-1.1];
const walk=(P,t,x,z,dir,f,extra={})=>act(P,{x,z,ry:dir*1.35,...run(t,7,.55),...extra,f});
const at=(n,w)=>{const a=ST[n],b=ST[n+1]??NEND;return(WORDS.find(k=>k[0]>=a-.01&&k[0]<b&&k[2].replace(/[^A-Z]/g,'')==w)||[a])[0]};
const DUSK='rgba(18,16,80,.26)',NIGHT='rgba(6,6,50,.62)';
const pk=(t,w,n)=>1+.2*Math.exp(-6*Math.max(0,t-at(n,w)));
const CUSTOM={
0:(t,u,q)=>{base();look(.1-.2*q,4.0,13.4-1.4*q,0,3.6,0,38);act(TI,{z:1.2,...run(t,7,.35),aL:PHONE_HI,hy:.3*Math.sin(t*3),f:{mouth:'flat',brow:8,px:.3,py:-.3}});
 walk(N1,t,-4.2+1.0*u,-1.6,1,{mouth:'happy'});walk(N2,t,-3.2+1.0*u,-1.6,1,{mouth:'happy'});wifi(0,0,6.05,1.2,0,2.6,1+.08*Math.sin(t*9));wifi(1,-3.7+1.0*u,5.7,-1.6,5,1.6);
 if(t<ST[1]-.1){const z=E.back(cl(t/.25));G.BIG=[['WI-FI ONLY WORKS',504,1505,58,'#ffc83d',z],['NEXT TO SOMEONE WHO LOVES YOU',504,1580,44,'#fff',z]]}},
1:(t,u,q)=>{base();const pan=E.io(cl((t-at(1,'MINE')+.2)/.5));look(-2.0+2.3*pan,3.8,12.4-.4*q,-2.0+2.2*pan,3.8,0,38);
 act(N1,{x:-3.3,z:.4,ry:.35,aR:[-.6,.5,0,-.4],f:{mouth:'happy',px:.4}});act(N2,{x:-2.0,z:.4,ry:-.2,aL:[-.6,.5,0,-.4],f:{mouth:'happy',px:-.4}});wifi(1,-2.65,5.75,.4,5,1.7);
 act(TI,{x:.8,z:1.2,ry:-.25,aL:PHONE_HI,f:{...SAD,px:.2,py:-.3}});wifi(0,.8,5.95,1.2,0,2.0,pk(t,'ZERO',1))},
2:(t,u,q)=>{base(2.6);look(-1.2,3.9,12.8-.6*q,-1.3,3.6,0,38);const s=E.io(cl((t-at(2,'STRANGERS'))/.5));act(N3,{x:-2.6-.9*s,z:.6,ry:.4+.6*s,aL:PHONE,f:{mouth:'flat',px:s>.3?.8:0,brow:6}});
 act(TI,{x:.4-.8*E.io(cl(u/.6)),z:1.0,ry:-.6,aL:PHONE,f:{mouth:'smile',px:-.6,py:-.2,brow:-6}});wifi(0,.4-.8*E.io(cl(u/.6)),5.95,1.0,0,1.8,pk(t,'NOTHING',2));wifi(1,-2.6-.9*s,5.6,.6,0,1.4)},
3:(t,u,q)=>{base(2.0,DUSK);const x=-3.0+5.5*q;look(x-.6,3.6,12.0,x+.6,3.3,-2,40);act(TI,{x,z:1.0,ry:1.25,...run(t,7,.5),aL:PHONE_HI,f:{...SAD,px:.6,py:-.3}});wifi(0,x,5.9,1.0,0,1.7);
 walk(N1,t,6-6*q,-2.2,-1,{mouth:'happy'});walk(N2,t,7-6*q,-2.2,-1,{mouth:'happy'});wifi(1,6.5-6*q,5.6,-2.2,5,1.4)},
4:(t,u,q)=>{base(.6,NIGHT);LAMP.intensity=40;BEN.visible=true;BEN.position.set(.3,0,.6);look(.8-.5*q,3.2,11.4-.8*q,.4,2.7,0,38);
 act(TI,{x:.0,z:.9,...SIT,lean:.25,hx:.4,aL:[-.95,-.05,0,-1.25],aR:[-.1,.3,0,-.5],f:{...SAD,open:.4,py:.7,tear:t*1.1}});PH.scr.material.color.set('#2a6c7a');wifi(0,0,4.9,.9,0,1.9)},
5:(t,u,q)=>{base(.6,NIGHT);LAMP.intensity=40;BEN.visible=true;BEN.position.set(.3,0,.6);const b=at(5,'BUZZED');look(.3,3.4,10.2-.6*q,.1,3.0,0,38);
 const n=t<at(5,'ONE')?0:t<at(5,'THREE')?1:t<at(5,'FIVE')?3:5;const w=t>b?Math.sin(t*60)*.05*Math.exp(-3*(t-b)):0;
 act(TI,{x:.0,z:.9,...SIT,lean:.05,hx:-.1,hz:w,aL:[-1.5,-.15,0,-1.2],aR:[-.1,.3,0,-.5],f:n?{eye:1.2,mouth:'scared',brow:-18,px:.5*Math.sin(t*4)}:{...SAD,open:.4,py:.7}});PH.scr.material.color.set(t>b?'#9ff3f1':'#2a6c7a');
 const k=n==1?'ONE':n==3?'THREE':'FIVE';wifi(0,0,5.0,.9,n,1.9,n?pk(t,k,5):1);if(n)chips(t,at(5,k),0,5.0,.9,['#3ee07a','#fff'],8,2,.5)},
6:(t,u,q)=>{base(.6,NIGHT);LAMP.intensity=40;BEN.visible=true;BEN.position.set(.3,0,.6);const r=E.io(cl(u/.6));look(.2,3.5,9.6,0,3.1,0,38);
 act(TI,{x:0,z:.9,...SIT,ry:r*.6,turn:-.5*r,hy:-1.0*r,aL:[-1.5,-.15,0,-1.2],f:{eye:1.15,mouth:'flat',px:-1,brow:-10}});PH.scr.material.color.set('#9ff3f1');wifi(0,0,5.0,.9,5,1.8)},
7:(t,u,q)=>{base(.6,NIGHT);LAMP.intensity=40;BEN.visible=true;BEN.position.set(1.2,0,.6);look(-.55,3.4,13.6-.8*q,-.55,2.9,0,38);
 act(TI,{x:.9,z:.9,...SIT,ry:-.8,hy:-.2,aL:PHONE,f:{eye:1.1,mouth:'smile',px:-.8,brow:-8}});const k=at(7,'WHOLE');
 actByte(t,{x:-2.0,y:2.6+.08*Math.sin(t*3),z:1.2,ry:.5,rz:.15,s:.8,hands:[[-1.4,-.8,.4,.3],[1.4,-.9,.4,-.3]],f:{open:.55,mouth:'flat',px:.6,brow:-.3,col:'#5fbfd0'}});BY.tip.material.emissiveIntensity=.3;
 wifi(0,.9,5.0,.9,5,1.6);wifi(1,-2.0,4.7,1.2,5,1.4,1+.15*Math.sin(t*6))},
8:(t,u,q)=>{base(.6,NIGHT);LAMP.intensity=40;look(-.6,3.1,7.4-.4*q,-.9,2.6,1.4,36);actByte(t,{x:-.9,y:2.3,z:1.4,ry:.25,s:.8,hands:[[-1.35,-.5,.7,.3],[1.3,-.6,.7,-.3]],f:{open:.8,mouth:'talk',talk:speaking(t,'byte'),px:.4,brow:-.3,col:'#7ff6ff'}});BY.tip.material.emissiveIntensity=.4},
9:(t,u,q)=>{end9(t,q)},end:(t)=>end9(t,1)};
function end9(t,q){base(1.2,'rgba(8,8,55,.35)');LAMP.intensity=50;BEN.visible=true;BEN.position.set(0,0,.2);look(.1,3.4,11.6-.8*q,0,2.9,0,38);
 act(TI,{x:-.6,z:.6,...SIT,ry:.3,lean:.1,aL:[-1.4,.6,0,-.9],aR:[-1.2,-.3,0,-.9],f:{...HAPPY,px:.6}});actByte(t,{x:.8,y:2.6+.1*Math.sin(t*4),z:.9,ry:-.3,s:.8,f:{mouth:'smile',eye:1.1,px:-.5}});PH.visible=false;
 wifi(0,-.15,5.1,.8,5,2.0,1+.06*Math.sin(t*5));if(t<NEND+.2)chips(t,ST[9]+.1,0,4.8,1.2,['#3ee07a','#ffc83d','#7ff6ff','#fff'],24,3.5,1.2);
 if(t>NEND+.1){const z=E.back(cl((t-NEND-.1)/.2));G.BIG=[['A NEW TECH STORY',504,1255,56,'#ffc83d',z],['EVERY DAY',504,1325,56,'#fff',z]]}}
