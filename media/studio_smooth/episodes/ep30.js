// t30 (TikTok long test, ~60 s): my robot's memory is full; to save a new day he deletes an old one, good days first (cards fade from a strip behind him).
// Tino deletes all his own photos to free space; the last card (the day they met) stays; Byte: "Tino. I remember you."; outside he waves again.
function mkTag(w=512,h=220){const c=document.createElement('canvas');c.width=w;c.height=h;const x=new THREE.CanvasTexture(c);x.colorSpace=THREE.SRGBColorSpace;const s=new THREE.Sprite(new THREE.SpriteMaterial({map:x,transparent:true,depthWrite:false,depthTest:false,toneMapped:false}));s.renderOrder=10;S.add(s);return{s,g:c.getContext('2d'),x}}
const TG=[0,1].map(()=>mkTag(640,220));
function tag(i,x,y,z,s,col='#10151f',w=1.8,pop=1){const b=TG[i],g=b.g;b.s.visible=true;b.s.position.set(x,y,z);b.s.scale.set(w*pop,w*.344*pop,1);g.clearRect(0,0,640,220);
 g.fillStyle='#10151f';g.beginPath();g.roundRect(8,10,624,200,90);g.fill();g.fillStyle='#fff';g.beginPath();g.roundRect(22,24,596,172,78);g.fill();g.font=(s.length>10?76:s.length>7?92:110)+'px Bungee';g.textAlign='center';g.textBaseline='middle';g.fillStyle=col;g.lineJoin='round';g.lineWidth=12;g.strokeStyle='#10151f';g.strokeText(s,320,118);g.fillText(s,320,118);b.x.needsUpdate=true}
const mem=(x,y,z,v,w=1.9,pop=1)=>tag(0,x,y,z,'MEMORY '+Math.round(v)+'%',v>=95?'#ff4b3a':v>=80?'#ffc83d':'#2bb86a',w,pop);
// day cards: little drawings of our own days
function drawTino(g,x,y,s=1,arm=0){g.fillStyle='#33507f';g.fillRect(x-14*s,y+20*s,28*s,34*s);g.fillStyle='#ff7a1f';g.beginPath();g.roundRect(x-22*s,y-22*s,44*s,46*s,10*s);g.fill();if(arm){g.save();g.translate(x+20*s,y-14*s);g.rotate(-arm);g.fillRect(0,-5*s,30*s,10*s);g.restore()}g.fillStyle='#8d5535';g.beginPath();g.arc(x,y-38*s,17*s,0,7);g.fill();g.fillStyle='#17100d';g.beginPath();g.arc(x,y-44*s,17*s,Math.PI,0);g.fill()}
function drawByte(g,x,y,s=1,wave=0){g.fillStyle='#13bfb0';g.beginPath();g.arc(x,y,26*s,0,7);g.fill();g.fillStyle='#071a2c';g.beginPath();g.roundRect(x-18*s,y-11*s,36*s,22*s,8*s);g.fill();g.fillStyle='#7ff6ff';g.fillRect(x-10*s,y-6*s,5*s,9*s);g.fillRect(x+5*s,y-6*s,5*s,9*s);g.strokeStyle='#ffc83d';g.lineWidth=4*s;g.beginPath();g.ellipse(x,y+8*s,34*s,9*s,0,0,7);g.stroke();
 if(wave){g.fillStyle='#fff';g.beginPath();g.arc(x+34*s,y-26*s,8*s,0,7);g.fill();g.strokeStyle='#fff';g.lineWidth=3*s;[0,1,2].forEach(i=>{g.beginPath();g.arc(x+34*s,y-26*s,(14+7*i)*s,-1.2,-.3);g.stroke()})}}
const CARDS=[['DAY 300','#8fd0ff','wave'],['DAY 200','#b9e6a6','out'],['DAY 30','#ffd28a','joke'],['DAY 1','#6a7fa8','met']];
const CD=CARDS.map(([lab,bg,k])=>{const T_=mkTag(256,320),g=T_.g;g.fillStyle='#fff';g.beginPath();g.roundRect(4,4,248,312,16);g.fill();g.fillStyle=bg;g.fillRect(18,18,220,220);g.save();g.beginPath();g.rect(18,18,220,220);g.clip();
 if(k=='wave'){g.fillStyle='#f3b84e';g.fillRect(18,190,220,48);drawTino(g,80,170,1);drawByte(g,170,130,1.2,1)}
 if(k=='out'){g.fillStyle='#ffd84a';g.beginPath();g.arc(200,60,24,0,7);g.fill();g.fillStyle='#c0674a';g.fillRect(18,110,70,100);g.fillStyle='#9aa3b0';g.fillRect(18,200,220,38);drawTino(g,110,175,1);drawByte(g,180,140,1)}
 if(k=='joke'){g.fillStyle='#f3b84e';g.fillRect(18,190,220,48);drawTino(g,80,170,1);drawByte(g,170,130,1.1);g.fillStyle='#ff5f7a';g.font='30px Bungee';g.fillText('HA',40,70);g.fillText('HA',150,60)}
 if(k=='met'){g.fillStyle='#4a5a78';g.fillRect(18,195,220,43);g.strokeStyle='rgba(200,230,255,.8)';g.lineWidth=2;for(let i=0;i<22;i++){const x=20+rnd(i)*215,y=20+rnd(i+9)*170;g.beginPath();g.moveTo(x,y);g.lineTo(x-4,y+14);g.stroke()}
  g.fillStyle='#b98252';g.fillRect(120,160,90,60);g.fillStyle='#8a5a34';g.fillRect(120,160,90,12);drawByte(g,165,150,.8);drawTino(g,70,175,1,.9);g.fillStyle='#ff4b3a';g.beginPath();g.arc(125,100,62,Math.PI,0);g.fill();g.strokeStyle='#333';g.lineWidth=4;g.beginPath();g.moveTo(125,100);g.lineTo(95,150);g.stroke()}
 g.restore();g.fillStyle='#10151f';g.font='38px Bungee';g.textAlign='center';g.fillText(lab,128,290);T_.x.needsUpdate=true;return T_});
// card i: k = 1 shown, 0 gone; strip behind Byte
function card(i,x,y,z,k=1,sc=1,rot=0){const C=CD[i];if(k<=.01){C.s.visible=false;return}C.s.visible=true;C.s.position.set(x,y-.6*(1-k),z);C.s.scale.set(1.0*sc,1.25*sc,1);C.s.material.opacity=k;C.s.material.rotation=rot}
function strip(t,cx,cy,cz,gone,sc=.9){CD.forEach((C,i)=>{const k=1-gone[i];const x=cx+(i-1.5)*1.12*sc;card(i,x,cy+.12*Math.sin(t*1.5+i),cz,k,sc,.06*Math.sin(t+i))})}
const del=(t,t0)=>E.in(cl((t-t0)/.8));
function mkN(o,hair){const P=person(o);const m=std(hair,{roughness:.85});for(let i=0;i<70;i++){const a=Math.acos(1-1.1*(i+.5)/70),q=i*2.4,x=Math.sin(a)*Math.cos(q),y=Math.cos(a),z=Math.sin(a)*Math.sin(q);if(z>.3&&y<.55)continue;put(sph(.17,m),x*.6,.6+y*.58,z*.55-.03,P.Hd)}S.add(P.G);return P}
const N1=mkN({skin:'#b9774c',jacket:'#9b5de5',trim:'#7238bd',pants:'#2b2f3a',closed:1},'#2a1810');
const PH=new THREE.Group();{put(rb(.5,.92,.09,.05,std('#141a26',{roughness:.25})),0,0,0,PH);const s=new THREE.Mesh(new THREE.PlaneGeometry(.42,.82),new THREE.MeshBasicMaterial({color:'#5fe3e0'}));put(s,0,0,.05,PH);PH.scr=s;const b=s.clone();b.rotation.y=Math.PI;put(b,0,0,-.05,PH)}put(PH,0,-.42,.16,TI.aL.Hn);
const base=(room=true,sunI=2.9,tint)=>{TG.forEach(b=>b.s.visible=false);CD.forEach(c=>c.s.visible=false);N1.G.visible=false;PH.visible=true;PH.scr.material.color.set('#5fe3e0');setRoom(room);TAPE.forEach(o=>o.visible=false);sun.intensity=sunI;BY.tip.material.emissiveIntensity=.8;G.TINT=tint||null};
const NIGHT='rgba(20,30,70,.28)';
const run=(t,f=13,k=1)=>({lL:[-.25+1.0*k*Math.sin(t*f),.75+.6*k*Math.cos(t*f)],lR:[-.25-1.0*k*Math.sin(t*f),.75-.6*k*Math.cos(t*f)],aL:[-.9*k*Math.sin(t*f)-.2,.15,0,-1.5],aR:[.9*k*Math.sin(t*f)-.2,.15,0,-1.5],y:.22*k*Math.abs(Math.sin(t*f))});
const SAD={open:.5,tilt:-22,mouth:'sad',py:.4},HAPPY={mouth:'happy',brow:-14,eye:1.06};
const PHONE=[-1.15,-.1,0,-1.15],PHONE_HI=[-1.75,-.2,0,-1.1];
const walk=(P,t,x,z,dir,f,extra={})=>act(P,{x,z,ry:dir*1.35,...run(t,7,.55),...extra,f});
const at=(n,w)=>{const a=ST[n],b=ST[n+1]??NEND;return(WORDS.find(k=>k[0]>=a-.01&&k[0]<b&&k[2].replace(/[^A-Z]/g,'')==w)||[a])[0]};
const pk=(t,w,n)=>1+.2*Math.exp(-6*Math.max(0,t-at(n,w)));
const HOLD=[[-.7,-.5,1.1,.5],[.7,-.5,1.1,-.5]],WAVE=t=>[[-1.55,-.55,.55,.25],[1.5,1.0,.7,-.6+.35*Math.sin(t*9)]],STUCK=t=>[[-1.55,-.55,.55,.25],[1.55,-.2+.08*Math.sin(t*20),.6,-.3]];
// gone[i] for cards at time t
const GONE=t=>[del(t,at(2,'GONE')),del(t,at(3,'GONE')),del(t,at(4,'GONE')),0];
// phone screen, drawn flat
function screen(t,t0,k){const p=E.back(cl((t-t0)/.3));if(p<=0)return;o2.save();o2.translate(540,820);o2.scale(p,p);o2.fillStyle='#141a26';o2.beginPath();o2.roundRect(-250,-420,500,840,60);o2.fill();o2.fillStyle='#0c1220';o2.beginPath();o2.roundRect(-225,-390,450,780,40);o2.fill();
 for(let i=0;i<12;i++){const x=-180+(i%3)*150,y=-330+Math.floor(i/3)*130,a=1-cl(k*1.6-i*.05);if(a<=0)continue;o2.globalAlpha=a;o2.fillStyle=['#8fd0ff','#ffd28a','#b9e6a6','#ffb3c7','#c9b8ff','#9fe8de'][i%6];o2.beginPath();o2.roundRect(x-60,y-50-80*(1-a),120,110,12);o2.fill()}o2.globalAlpha=1;
 o2.fillStyle='rgba(255,255,255,.96)';o2.beginPath();o2.roundRect(-200,200,400,150,26);o2.fill();o2.fillStyle='#10151f';o2.font='34px Bungee';o2.textAlign='center';o2.fillText(k>0?'DELETING...':'DELETE ALL PHOTOS?',0,250);o2.fillStyle='#ff4b3a';o2.beginPath();o2.roundRect(-90,278,180,56,20);o2.fill();o2.fillStyle='#fff';o2.font='32px Bungee';o2.fillText('DELETE',0,316);o2.restore()}
const CUSTOM={
0:(t,u,q)=>{base();look(.2,4.3,12.8-1.2*q,.2,4.1,1.0,38);actByte(t,{x:.3,y:3.3,z:1.6,s:.95,f:{mouth:'flat',eye:1.05,py:-.2}});strip(t,.3,5.3,.2,[0,0,0,0],.95);mem(.3,6.7,1.0,100,1.9,pk(t,'FULL',0));
 if(t<ST[1]-.1){const z=E.back(cl(t/.25));G.BIG=[["MY ROBOT'S MEMORY",504,1505,56,'#ffc83d',z],['IS FULL',504,1580,64,'#fff',z]]}},
1:(t,u,q)=>{base();const pan=E.io(cl((t-at(1,'MINE')+.2)/.5));look(-1.2+1.6*pan,4.2,13.0-.4*q,-1.0+1.4*pan,3.9,1.0,38);act(TI,{x:-1.6,z:1.2,ry:.45,aL:[-.3,.3,0,-.6],f:{mouth:'flat',px:.8,brow:-6}});
 actByte(t,{x:1.0,y:3.2,z:1.5,ry:-.3,s:.85,f:{mouth:'flat',px:-.3}});strip(t,1.0,5.2,.2,[0,0,0,0],.8);mem(1.0,6.75,1.0,100,1.6)},
2:(t,u,q)=>{const g=at(2,'GONE');base();look(.5,4.3,11.8-.5*q,.6,4.1,1.0,38);strip(t,.6,5.3,.2,GONE(t),.95);mem(.6,6.7,1.0,100,1.8);
 actByte(t,{x:.6,y:3.2,z:1.6,s:.9,hands:t>at(2,'WAVE')-.3?STUCK(t):WAVE(t),f:t>g?{mouth:'sad',brow:-.4,eye:1.1}:{mouth:'smile'}});if(t>g)chips(t,g,.6-2.0,5.3,.4,['#8fd0ff','#fff'],14,2,1.0)},
3:(t,u,q)=>{const g=at(3,'GONE'),ou=t>at(3,'OUTSIDE')-.4;base(false);look(.2,4.2,12.4-.5*q,.2,3.8,0,40);strip(t,.2,6.2,-.6,GONE(t),.85);
 act(TI,{x:-1.3,z:1.2,ry:.5,aR:[-1.2,.6,0,-.6],f:{mouth:'smile',px:.8}});actByte(t,{x:1.3,y:3.0,z:1.2,ry:-.4,s:.85,f:t>g?{mouth:'flat',eye:1.15,brow:.3,px:.6}:{mouth:'smile',px:-.5}});if(t>g){chips(t,g,.2-.55,6.2,-.4,['#b9e6a6','#fff'],14,2,1.0);if(ou)tag(1,1.3,5.3,1.6,'OUTSIDE?','#ff4b3a',1.5)}},
4:(t,u,q)=>{const g=at(4,'GONE');base();look(.25-.2*q,3.9,10.4-.7*q,0,3.6,1.6,36);strip(t,0,5.1,-.2,GONE(t),.85);actByte(t,{x:0,y:3.1,z:1.6,s:.95,f:t>g?{mouth:'flat',brow:-.2,eye:.9}:{mouth:'happy',eye:1.08}});if(t>g)chips(t,g,.6,5.4,0,['#ffd28a','#fff'],14,2,1.0)},
5:(t,u,q)=>{const r=at(5,'READING');base(true,2.7);look(0,4.1,13.6-.6*q,-.1,3.8,1.4,38);act(TI,{x:-1.1,z:1.2,ry:.5,aL:[-.2,.2,0,-.5],f:{mouth:'smile',px:.8,eye:1.05}});
 actByte(t,{x:.9,y:3.4,z:1.9,ry:-.55,s:.85,f:{mouth:'flat',eye:1.1+.05*Math.sin(t*3),brow:.25,px:-.8}});if(t>r-.2)tag(1,.9,5.2,2.2,'TI..NO?','#ffc83d',1.4,pk(t,'READING',5))},
6:(t,u,q)=>{const d=at(6,'DELETE');base();look(-.6,4.0,8.8-.5*q,-.8,3.7,1.2,36);act(TI,{x:-1.0,z:1.2,ry:.3,aL:PHONE_HI,aR:[-.1,.2,0,-.5],f:{mouth:'flat',px:.5,py:-.7,brow:-8}});
 actByte(t,{x:1.4,y:3.2,z:1.2,ry:-.4,s:.85,f:{mouth:'flat',px:-.5}});strip(t,1.4,5.2,.2,GONE(t),.8);if(t>d-.3)G.panel=tt=>{o2.fillStyle='rgba(8,12,24,.4)';o2.fillRect(0,0,W,H);screen(tt,d-.3,0)}},
7:(t,u,q)=>{base();look(.25,3.7,8.6-.5*q,0,3.2,1.6,36);actByte(t,{x:0,y:3.1,z:1.6,s:.95,ry:.35*Math.sin(t*7),f:{mouth:'smile',eye:1.0,brow:-.3}});strip(t,0,5.4,-.2,GONE(t),.9)},
8:(t,u,q)=>{const h=at(8,'HELD');base(true,2.6);look(.2,3.9,10.0-.6*q,0,3.6,1.6,36);actByte(t,{x:0,y:3.2,z:1.6,s:.95,hands:t>h?HOLD:undefined,f:{mouth:'flat',eye:1.05,py:.5}});
 const m=E.io(cl((t-h+.6)/.6));card(3,0,5.0-2.0*m,-.2+2.8*m,1,.95)},
9:(t,u,q)=>{base(true,2.4);look(0,3.3,5.0-.4*q,0,3.2,1.6,34);card(3,0,3.25,2.6,1,1.0+.1*q);actByte(t,{x:0,y:3.2,z:1.6,s:.95,hands:HOLD,f:{mouth:'smile',eye:1.0,py:.6}})},
10:(t,u,q)=>{base(true,1.6,NIGHT);look(.3,4.0,11.2-.5*q,.3,3.7,1.0,38);act(TI,{x:-1.4,z:1.2,ry:.45,aL:PHONE,f:{...SAD,px:.8}});
 actByte(t,{x:1.1,y:3.2,z:1.4,ry:-.3,s:.85,hands:HOLD,f:{mouth:'sad',brow:-.5,py:.5}});card(3,1.1,2.9,2.5,1,.7);mem(1.1,5.6,1.2,100,1.6,pk(t,'MORE',10));if(t>at(10,'DELETE')-.2)tag(1,1.1,6.4,1.2,'DELETE 1?','#ff4b3a',1.5)},
11:(t,u,q)=>{const d=at(11,'DELETE');base(true,1.6,NIGHT);look(-.6,4.0,8.8,-.8,3.7,1.2,36);act(TI,{x:-1.0,z:1.2,ry:.3,aL:PHONE_HI,aR:[-1.4,.1,0,-1.2],f:{mouth:'flat',px:.5,py:-.7,brow:-12}});
 G.panel=tt=>{o2.fillStyle='rgba(8,12,24,.4)';o2.fillRect(0,0,W,H);screen(tt,ST[11]-1,cl((tt-d)/1.2))}},
12:(t,u,q)=>{const dr=at(12,'DROPPED'),v=100-30*E.io(cl((t-dr)/.8));base(true,2.2,t>dr?null:NIGHT);look(.2,3.8,9.8-.5*q,.3,3.6,1.4,38);act(TI,{x:-1.3,z:1.2,ry:.45,aL:PHONE,f:{mouth:'flat',px:.8,eye:1.08}});
 actByte(t,{x:1.0,y:3.2,z:1.5,ry:-.3,s:.85,hands:HOLD,f:{mouth:'flat',eye:1.1,py:.3}});card(3,1.0,2.9,2.6,1,.7);mem(1.0,5.6,1.2,v,1.6,pk(t,'SEVENTY',12));if(t>dr)chips(t,dr,-1.0,4.6,1.6,['#8fd0ff','#ffd28a','#b9e6a6','#ffb3c7'],18,3,1.2)},
13:(t,u,q)=>{base(true,2.6);look(.25-.2*q,3.7,8.7-.7*q,0,3.05,1.6,36);actByte(t,{x:0,y:3.1,z:1.6,s:.95,hands:HOLD,f:{open:.95,mouth:'talk',talk:speaking(t,'byte'),px:-.1,eye:1.1,brow:-.3}});card(3,0,2.75,2.7,1,.75)},
14:(t,u,q)=>{const w=at(14,'WAVED');base(false);const x=-2.6+2.4*q;look(x+.9,4.2,12.8-.5*q,x+.9,3.6,0,40);
 walk(TI,t,x,1.2,1,{...HAPPY,px:.6});actByte(t,{x:x+2.2,y:3.0,z:1.2,ry:-.5,s:.85,hands:t>w-.2?WAVE(t):undefined,f:{mouth:'happy',eye:1.1,px:-.4}});
 walk(N1,t,x+5.5-1.2*q,-.6,-1,{mouth:'smile',px:-.5},t>w?{aR:[-2.6,.5,0,-.4+.3*Math.sin(t*9)]}:{});if(t>w)tag(1,x+2.2,5.2,1.6,'DAY 300 ✓','#2bb86a',1.5,pk(t,'WAVED',14))},
15:(t,u,q)=>end15(t,q),end:t=>end15(t,1)};
function end15(t,q){base(false,3.0);look(.1-.2*q,4.6,14.0-1.0*q,0,4.0,0,40);act(TI,{x:-.95,z:1.2,ry:.25,aL:[-2.5,.4,0,-.6+.3*Math.sin(t*8)],f:{...HAPPY,px:.3}});
 actByte(t,{x:1.25,y:3.0,z:1.5,ry:-.35,s:.85,hands:WAVE(t),f:{mouth:'happy',eye:1.1,px:-.3}});mem(1.25,5.45,1.6,70,1.5);
 card(3,1.25,6.9+.1*Math.sin(t*1.5),1.2,1,.7);
 if(t>NEND+.1){const z=E.back(cl((t-NEND-.1)/.2));G.BIG=[['A NEW TECH STORY',504,1255,56,'#ffc83d',z],['EVERY DAY',504,1325,56,'#fff',z]]}}
