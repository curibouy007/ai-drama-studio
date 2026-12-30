// t23: your screen brightness is how bright your world is. Sun tags over heads; exposure follows Tino's number.
function mkTag(){const c=document.createElement('canvas');c.width=512;c.height=300;const x=new THREE.CanvasTexture(c);x.colorSpace=THREE.SRGBColorSpace;const s=new THREE.Sprite(new THREE.SpriteMaterial({map:x,transparent:true,depthWrite:false,toneMapped:false}));S.add(s);return{s,g:c.getContext('2d'),x}}
const TG=[0,1,2,3].map(mkTag);
function sunTag(i,x,y,z,v,w=2.0,pop=1){const b=TG[i],g=b.g,p=Math.max(0,Math.min(100,Math.round(v))),col=p>50?'#ffc83d':p>15?'#c9b27a':'#7a8294';b.s.visible=true;b.s.position.set(x,y,z);b.s.scale.set(w*pop,w*.586*pop,1);g.clearRect(0,0,512,300);
 g.fillStyle='#10151f';g.beginPath();g.roundRect(8,20,496,260,64);g.fill();g.fillStyle='#fff';g.beginPath();g.roundRect(24,36,464,228,52);g.fill();
 const cx=118,cy=150,r=30+16*p/100;g.strokeStyle=col;g.lineCap='round';g.lineWidth=14;for(let k=0;k<8;k++){const a=k*Math.PI/4,l=p>0?14+18*p/100:0;if(l){g.beginPath();g.moveTo(cx+Math.cos(a)*(r+10),cy+Math.sin(a)*(r+10));g.lineTo(cx+Math.cos(a)*(r+10+l),cy+Math.sin(a)*(r+10+l));g.stroke()}}
 g.fillStyle=col;g.beginPath();g.arc(cx,cy,r,0,7);g.fill();g.lineWidth=7;g.strokeStyle='#10151f';g.stroke();
 g.font=(p>99?'92px':'108px')+' Bungee';g.textAlign='center';g.textBaseline='middle';g.fillStyle='#10151f';g.fillText(p+'%',330,158);b.x.needsUpdate=true}
function mkN(o,hair){const P=person(o);const m=std(hair,{roughness:.85});for(let i=0;i<70;i++){const a=Math.acos(1-1.1*(i+.5)/70),q=i*2.4,x=Math.sin(a)*Math.cos(q),y=Math.cos(a),z=Math.sin(a)*Math.sin(q);if(z>.3&&y<.55)continue;put(sph(.17,m),x*.6,.6+y*.58,z*.55-.03,P.Hd)}S.add(P.G);return P}
const N1=mkN({skin:'#b9774c',jacket:'#e0b11f',trim:'#b58a0c',pants:'#2b2f3a',closed:1},'#2a1810'),N2=mkN({skin:'#5e3a24',jacket:'#e2553a',trim:'#b03a22',pants:'#3b4f6a',closed:1},'#120d0b');
const PH=new THREE.Group();{put(rb(.5,.92,.09,.05,std('#141a26',{roughness:.25})),0,0,0,PH);const s=new THREE.Mesh(new THREE.PlaneGeometry(.42,.82),new THREE.MeshBasicMaterial({color:'#5fe3e0'}));put(s,0,0,.05,PH);PH.scr=s;const b=s.clone();b.rotation.y=Math.PI;put(b,0,0,-.05,PH)}put(PH,0,-.42,.16,TI.aL.Hn);
const BL=new THREE.PointLight('#a8f6ff',0,16,1.2);S.add(BL);const GL=spr(gl(),0,0,0,3,3,.6,1);GL.material.toneMapped=false;
const EXP=v=>.74*(.13+.87*Math.pow(Math.max(0,v)/100,1.1));
const tintFor=v=>v>=60?null:v>=12?`rgba(100,100,112,${(.42*(60-v)/48).toFixed(3)})`:`rgba(6,8,34,${(.42+.2*(12-v)/12).toFixed(3)})`;
const base=(v=100,extra)=>{TG.forEach(b=>b.s.visible=false);N1.G.visible=N2.G.visible=false;PH.visible=true;PH.scr.material.color.set('#5fe3e0');BL.intensity=0;GL.visible=false;setRoom(false);TAPE.forEach(o=>o.visible=false);sun.intensity=2.9;R.toneMappingExposure=EXP(v);BY.o.material.emissiveIntensity=1.5;BY.tip.material.emissiveIntensity=.8;G.TINT=extra||tintFor(v)};
const glow=(x,y,z,k)=>{if(k<=0)return;BL.position.set(x,y,z+1.3);BL.intensity=k*120*.74/R.toneMappingExposure;GL.visible=true;GL.position.set(x,y,z+1.15);GL.scale.set(5*k,5*k,1);GL.material.opacity=.32*k;BY.o.material.emissiveIntensity=1.5+2.2*k};
const run=(t,f=13,k=1)=>({lL:[-.25+1.0*k*Math.sin(t*f),.75+.6*k*Math.cos(t*f)],lR:[-.25-1.0*k*Math.sin(t*f),.75-.6*k*Math.cos(t*f)],aL:[-.9*k*Math.sin(t*f)-.2,.15,0,-1.5],aR:[.9*k*Math.sin(t*f)-.2,.15,0,-1.5],y:.22*k*Math.abs(Math.sin(t*f))});
const SAD={open:.5,tilt:-22,mouth:'sad',py:.4},HAPPY={mouth:'happy',brow:-14,eye:1.06};
const SIT={squat:1.52,lL:[-1.45,.25],lR:[-1.35,.12]};
const PHONE=[-1.15,-.1,0,-1.15],PHONE_HI=[-1.75,-.2,0,-1.1];
const walk=(P,t,x,z,dir,f,extra={})=>act(P,{x,z,ry:dir*1.35,...run(t,7,.55),...extra,f});
const at=(n,w)=>{const a=ST[n],b=ST[n+1]??NEND;return(WORDS.find(k=>k[0]>=a-.01&&k[0]<b&&k[2].replace(/[^A-Z]/g,'')==w)||[a])[0]};
const pk=(t,w,n)=>1+.2*Math.exp(-6*Math.max(0,t-at(n,w)));
const CUSTOM={
0:(t,u,q)=>{base(100);look(.1-.2*q,4.0,13.4-1.4*q,0,3.6,0,38);act(TI,{z:1.2,aL:PHONE_HI,aR:[-.1,.2,0,-.5],hy:.1,f:{mouth:'happy',px:.3,py:-.5,brow:-12,eye:1.06}});
 walk(N1,t,-4.2+1.0*u,-1.6,1,{mouth:'happy'});walk(N2,t,3.8-1.0*u,-2.2,-1,{mouth:'happy'});sunTag(0,0,6.05,1.2,100,2.6,1+.06*Math.sin(t*9));sunTag(1,-4.2+1.0*u,5.7,-1.6,100,1.6);sunTag(2,3.8-1.0*u,5.7,-2.2,100,1.6);
 if(t<ST[1]-.1){const z=E.back(cl(t/.25));G.BIG=[['YOUR SCREEN BRIGHTNESS',504,1505,54,'#ffc83d',z],['IS HOW BRIGHT YOUR WORLD IS',504,1580,44,'#fff',z]]}},
1:(t,u,q)=>{const a=at(1,'SAVE'),b=at(1,'TWENTY')+.2,v=100-80*E.io(cl((t-a)/(b-a)));base(v);const pan=E.io(cl((t-at(1,'TO')+.2)/.5));look(-2.0+2.3*pan,3.8,12.4-.4*q,-2.0+2.2*pan,3.8,0,38);
 act(N1,{x:-3.3,z:.4,ry:.35,aR:[-.6,.5,0,-.4],f:{mouth:'happy',px:.4}});act(N2,{x:-2.0,z:.4,ry:-.2,aL:[-.6,.5,0,-.4],f:{mouth:'happy',px:-.4}});sunTag(1,-3.3,5.75,.4,100,1.5);sunTag(2,-2.0,5.75,.4,100,1.5);
 act(TI,{x:.8,z:1.2,ry:-.25,aL:PHONE_HI,aR:[-1.3,.1,0,-1.3],f:{mouth:v>50?'smile':'flat',px:.2,py:-.4,brow:v>50?-6:6}});sunTag(0,.8,5.95,1.2,v,2.0)},
2:(t,u,q)=>{base(5);const h=at(2,'POLE'),x=t<h?.2+2.75*cl(u/(h-ST[2])):2.95-.7*E.out(cl((t-h)/.4)),k=t>h?Math.exp(-5*(t-h)):0;look(1.6,3.7,11.6-.5*q,2.2,3.2,0,38);shake(t,h,.4,.08);
 act(TI,{x,z:-.05,ry:t<h?1.35:1.35-.6*k,...(t<h?run(t,6,.45):{}),lean:t<h?0:-.25*k,aL:t<h?PHONE:[-1.6,.3,0,-1.0],hz:.2*k*Math.sin(t*20),f:t<h?{mouth:'flat',open:.35,px:.6,brow:8}:{eye:1.15,mouth:'scared',tilt:-20,brow:-16}});
 sunTag(0,x,6.0,-.05,5,1.8,t>h?1+.2*k:1);chips(t,h,3.3,4.6,0,['#ffe14d','#fff7a8'],10,1.8,.8)},
3:(t,u,q)=>{base(0);look(.3-.5*q,3.3,11.2-.8*q,0,2.8,0,38);act(TI,{z:1.0,...SIT,lean:.2,hx:.35,aL:[-.9,-.05,0,-1.1],aR:[-.1,.3,0,-.5],f:{...SAD,open:.4,py:.6,tear:t>at(3,'NOON')-.2?t*1.1:0}});PH.scr.material.color.set('#1b3a44');
 walk(N1,t,-4.8+3.2*u,-1.2,1,{mouth:'happy'});walk(N2,t,4.8-3.0*u,-2.2,-1,{mouth:'smile'});sunTag(1,-4.8+3.2*u,5.6,-1.2,100,1.5);sunTag(2,4.8-3.0*u,5.6,-2.2,100,1.5);sunTag(0,0,4.6,1.0,0,2.1,1+.1*Math.abs(Math.sin(t*6)))},
4:(t,u,q)=>{base(0);const e=E.out(cl(u/.7)),up=at(4,'UP'),k=t<at(4,'SCREEN')?.25*e:t<up?.25+.75*E.io(cl((t-at(4,'SCREEN'))/(up-at(4,'SCREEN')))):1;look(.1,3.3,12.6-.6*q,.1,2.9,0,38);
 act(TI,{x:-1.3,z:1.0,...SIT,lean:.1,hx:.1,ry:.4,aL:[-.9,-.05,0,-1.1],aR:[-.1,.3,0,-.5],f:k>.6?{eye:1.2,mouth:'scared',brow:-18,px:.8}:{...SAD,open:.5,px:.7}});PH.scr.material.color.set('#1b3a44');
 const bx=5-3.8*e;actByte(t,{x:bx,y:3.0+.8*(1-e),z:1.4,ry:-.35,s:.9,f:{mouth:'smile',eye:1+.1*k,px:-.5}});glow(bx,3.0,1.4,k);sunTag(0,-1.3,4.6,1.0,0,1.9);sunTag(1,bx,5.25,1.4,Math.round(25+75*cl((k-.25)/.75)),1.9,t>up?pk(t,'UP',4):1);if(t>up)chips(t,up,bx,5.2,1.4,['#ffc83d','#fff7a8','#7ff6ff'],14,2.5,.8)},
5:(t,u,q)=>{base(0);look(-.6,3.4,9.8-.4*q,-.3,3.0,1.4,36);act(TI,{x:-2.0,z:1.0,...SIT,ry:.5,aL:[-.9,-.05,0,-1.1],aR:[-.1,.3,0,-.5],f:{eye:1.15,mouth:'smile',px:.8,brow:-10}});PH.scr.material.color.set('#1b3a44');actByte(t,{x:.1,y:3.0,z:1.4,ry:-.1,s:.9,hands:[[-1.4,-.3,.7,.3],[1.5,.2,.7,-.6]],f:{open:.95,mouth:'talk',talk:speaking(t,'byte'),px:-.2}});glow(.1,3.0,1.4,.55)},
6:(t,u,q)=>{const v=100-70*q;base(0);const x=-3.2+5.2*q;look(x-.2,3.7,12.2,x+.6,3.1,0,40);act(TI,{x,z:1.0,ry:1.2,...run(t,6,.45),aL:PHONE,f:{mouth:'smile',px:.7,py:-.2,brow:-8}});PH.scr.material.color.set('#1b3a44');
 const bx=x+2.0;actByte(t,{x:bx,y:3.1,z:1.3,ry:-.6,s:.85,f:{mouth:'smile',open:.6+.4*v/100,px:-.6}});glow(bx,3.1,1.3,v/100);sunTag(0,x,5.9,1.0,0,1.6);sunTag(1,bx,5.2,1.3,v,1.8)},
7:(t,u,q)=>{base(0);const z0=at(7,'ZERO'),d0=at(7,'DARK'),v=t<z0?30-28*cl(u/(z0-ST[7])):0,fall=E.in(cl((t-d0)/.4));look(0,3.5,12.6-.8*q,0,2.7,0,38);
 act(TI,{x:-1.0,z:1.0,ry:.6,aL:[-1.3,.2,0,-.6],aR:[-1.0,.2,0,-.6],lean:.15*fall,f:fall>.2?{eye:1.2,mouth:'scared',brow:-20,tilt:-30,px:.8}:{mouth:'flat',px:.8,brow:-6}});PH.visible=false;
 const bx=1.05;actByte(fall>=1?0:t,{x:bx,y:3.1-2.0*fall,z:1.3,ry:-.4,rz:-.5*fall,s:.85,hands:fall>0?[[-1.2,-.7,.6,.3],[1.2,-.8,.6,-.3]]:undefined,f:{open:t<z0?.6:.15,mouth:'flat',col:t>d0?'#17344a':'#7ff6ff'}});
 const k=t<d0?.3*(v/30)+(t>z0?.05:0):0;glow(bx,3.1,1.3,k);if(t>d0)BY.tip.material.emissiveIntensity=.8*(1-fall);sunTag(1,bx,5.2-1.9*fall,1.3,v,1.7,t>z0?pk(t,'ZERO',7):1);sunTag(0,-1.0,5.9,1.0,0,1.6);if(t>d0)smoke(t,d0+.38,bx,.5,1.8,{n:8,r:1.3,s:.8,life:.7,white:1})},
8:(t,u,q)=>{const a=at(8,'BACK')-.1,b=at(8,'HUNDRED')+.3,v=100*E.io(cl((t-a)/(b-a)));base(v);look(0,3.2,11.6-.8*q,0,2.5,0,38);
 act(TI,{x:-.75,z:1.0,...SIT,ry:.3,lean:.1,aL:PHONE_HI,aR:[-.6,.2,0,-.9],f:v>60?{eye:1.15,mouth:'happy',brow:-14,px:.5}:{mouth:'flat',tilt:-12,px:.3,py:-.4}});PH.scr.material.color.set(v>10?'#9ff3f1':'#1b3a44');
 actByte(0,{x:1.1,y:1.05,z:1.3,ry:-.4,rz:-.5,s:.85,hands:[[-1.2,-.7,.6,.3],[1.2,-.8,.6,-.3]],f:{open:.1,mouth:'flat',col:'#17344a'}});BY.tip.material.emissiveIntensity=0;sunTag(0,-.75,4.7,1.0,v,2.0,t>b-.3?pk(t,'HUNDRED',8):1);sunTag(1,1.1,3.3,1.3,0,1.5);
 if(t>b-.3)chips(t,b-.3,-.9,4.6,1.2,['#ffc83d','#fff7a8'],18,3,.9)},
9:(t,u,q)=>end9(t,q),end:t=>end9(t,1)};
function end9(t,q){base(100);const tw=at(9,'TWO'),w=t>tw-.15,k=E.io(cl((t-ST[9])/(tw-ST[9])));look(.1-.2*q,4.0,13.4-1.2*q,0,3.5,0,38);
 act(TI,{z:1.2,ry:.15,aL:[-1.15,-.05,0,-.75],aR:[-1.15,-.05,0,-.75],y:w?.08*Math.abs(Math.sin(t*7)):0,f:{...HAPPY,px:.3}});PH.visible=false;
 actByte(w?t:0,{x:.15,y:3.0+(w?.3*E.back(cl((t-tw+.15)/.3)):0),z:2.35,ry:.1,s:.62,f:w?{mouth:'smile',eye:1.12,px:-.2}:{open:.15+.4*k,mouth:'flat',col:k>.5?'#7ff6ff':'#2b5a70'}});BY.tip.material.emissiveIntensity=.8*k;
 walk(N1,t,-4.6+1.0*q,-1.8,1,{mouth:'happy'});walk(N2,t,4.4-1.0*q,-2.4,-1,{mouth:'happy'});sunTag(1,-4.6+1.0*q,5.6,-1.8,100,1.4);sunTag(2,4.4-1.0*q,5.6,-2.4,100,1.4);
 sunTag(0,-.95,6.05,1.2,100,2.1);sunTag(3,1.25,5.6,2.3,100*k,1.7,w?pk(t,'TWO',9):1);if(w&&t<NEND+.4)chips(t,tw,.2,4.6,2.3,['#ffc83d','#3ee07a','#7ff6ff','#ff7a5c'],26,4,1.3);
 if(t>NEND+.1){const z=E.back(cl((t-NEND-.1)/.2));G.BIG=[['A NEW TECH STORY',504,1255,56,'#ffc83d',z],['EVERY DAY',504,1325,56,'#fff',z]]}}
