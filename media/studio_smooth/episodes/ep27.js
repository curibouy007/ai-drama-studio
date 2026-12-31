// t27: your screen time floats over your head. Hour tags over heads; Byte (whose face is a screen) switches himself off; the flip: it was him.
function mkTag(){const c=document.createElement('canvas');c.width=512;c.height=300;const x=new THREE.CanvasTexture(c);x.colorSpace=THREE.SRGBColorSpace;const s=new THREE.Sprite(new THREE.SpriteMaterial({map:x,transparent:true,depthWrite:false,toneMapped:false}));S.add(s);return{s,g:c.getContext('2d'),x}}
const TG=[0,1,2,3].map(mkTag);
// icon: 0 = phone, 1 = Byte's face; m blends (0..1)
function hours(i,x,y,z,v,w=2.0,pop=1,m=0){const b=TG[i],g=b.g,p=Math.round(v),col=p<=3?'#3ee07a':p<=10?'#ffc83d':'#ff4b3a';b.s.visible=true;b.s.position.set(x,y,z);b.s.scale.set(w*pop,w*.586*pop,1);g.clearRect(0,0,512,300);
 g.fillStyle='#10151f';g.beginPath();g.roundRect(8,20,496,260,64);g.fill();g.fillStyle='#fff';g.beginPath();g.roundRect(24,36,464,228,52);g.fill();
 const cx=112,cy=150;if(m<1){g.save();g.globalAlpha=1-m;g.fillStyle='#10151f';g.beginPath();g.roundRect(cx-40,cy-70,80,140,18);g.fill();g.fillStyle='#5fe3e0';g.beginPath();g.roundRect(cx-30,cy-58,60,110,10);g.fill();g.restore()}
 if(m>0){g.save();g.globalAlpha=m;g.fillStyle='#13bfb0';g.beginPath();g.arc(cx,cy,70,0,7);g.fill();g.fillStyle='#071a2c';g.beginPath();g.roundRect(cx-50,cy-36,100,72,24);g.fill();g.fillStyle='#7ff6ff';g.beginPath();g.roundRect(cx-30,cy-22,14,26,7);g.fill();g.beginPath();g.roundRect(cx+16,cy-22,14,26,7);g.fill();g.strokeStyle='#7ff6ff';g.lineWidth=6;g.lineCap='round';g.beginPath();g.moveTo(cx-14,cy+16);g.quadraticCurveTo(cx,cy+26,cx+14,cy+16);g.stroke();g.restore()}
 g.font='112px Bungee';g.textAlign='center';g.textBaseline='middle';g.fillStyle=col;g.lineJoin='round';g.lineWidth=12;g.strokeStyle='#10151f';g.strokeText(p+'h',330,156);g.fillText(p+'h',330,156);b.x.needsUpdate=true}
function mkN(o,hair){const P=person(o);const m=std(hair,{roughness:.85});for(let i=0;i<70;i++){const a=Math.acos(1-1.1*(i+.5)/70),q=i*2.4,x=Math.sin(a)*Math.cos(q),y=Math.cos(a),z=Math.sin(a)*Math.sin(q);if(z>.3&&y<.55)continue;put(sph(.17,m),x*.6,.6+y*.58,z*.55-.03,P.Hd)}S.add(P.G);return P}
const N1=mkN({skin:'#c98d62',jacket:'#e0457b',trim:'#b02a5a',pants:'#2b2f3a',closed:1},'#3a2010'),N2=mkN({skin:'#5e3a24',jacket:'#3f8f5a',trim:'#2a6a40',pants:'#c9a06a',closed:1},'#120d0b');
const PH=new THREE.Group();{put(rb(.5,.92,.09,.05,std('#141a26',{roughness:.25})),0,0,0,PH);const s=new THREE.Mesh(new THREE.PlaneGeometry(.42,.82),new THREE.MeshBasicMaterial({color:'#5fe3e0'}));put(s,0,0,.05,PH);PH.scr=s;const b=s.clone();b.rotation.y=Math.PI;put(b,0,0,-.05,PH)}put(PH,0,-.42,.16,TI.aL.Hn);
ROOM.children.forEach(o=>{if(Math.abs(o.position.x+1.5)<.01&&Math.abs(o.position.y-5.4)<.01)o.visible=false});
const base=(street,sunI=2.9,tint)=>{TG.forEach(b=>b.s.visible=false);N1.G.visible=N2.G.visible=false;PH.visible=true;PH.scr.material.color.set('#5fe3e0');setRoom(!street);TAPE.forEach(o=>o.visible=false);sun.intensity=sunI;BY.tip.material.emissiveIntensity=.8;BY.o.material.emissiveIntensity=1.5;G.TINT=tint||null};
const run=(t,f=13,k=1)=>({lL:[-.25+1.0*k*Math.sin(t*f),.75+.6*k*Math.cos(t*f)],lR:[-.25-1.0*k*Math.sin(t*f),.75-.6*k*Math.cos(t*f)],aL:[-.9*k*Math.sin(t*f)-.2,.15,0,-1.5],aR:[.9*k*Math.sin(t*f)-.2,.15,0,-1.5],y:.22*k*Math.abs(Math.sin(t*f))});
const SAD={open:.5,tilt:-22,mouth:'sad',py:.4},HAPPY={mouth:'happy',brow:-14,eye:1.06};
const SIT={squat:1.52,lL:[-1.45,.25],lR:[-1.35,.12]};
const PHONE=[-1.15,-.1,0,-1.15],PHONE_HI=[-1.75,-.2,0,-1.1],HIDE=[.55,.12,0,-.4];
const walk=(P,t,x,z,dir,f,extra={})=>act(P,{x,z,ry:dir*1.35,...run(t,7,.55),...extra,f});
const at=(n,w)=>{const a=ST[n],b=ST[n+1]??NEND;return(WORDS.find(k=>k[0]>=a-.01&&k[0]<b&&k[2].replace(/[^A-Z]/g,'')==w)||[a])[0]};
const pk=(t,w,n)=>1+.2*Math.exp(-6*Math.max(0,t-at(n,w)));
const DARK={open:.1,mouth:'flat',col:'#17344a'};
const NIGHT='rgba(18,22,70,.22)';
const byteOff=(x,y,z,ry,s=.85)=>{actByte(0,{x,y,z,ry,rz:-.35,s,hands:[[-1.2,-.7,.6,.3],[1.2,-.8,.6,-.3]],f:DARK});BY.tip.material.emissiveIntensity=0;BY.o.material.emissiveIntensity=.45};
const CUSTOM={
0:(t,u,q)=>{base(1);look(.1-.2*q,4.0,13.4-1.4*q,0,3.6,0,38);act(TI,{z:1.2,aL:PHONE_HI,aR:[-.1,.2,0,-.5],hy:.1,f:{mouth:'smile',px:.3,py:-.6,brow:-6}});
 walk(N1,t,-4.2+1.0*u,-1.6,1,{mouth:'smile'});walk(N2,t,3.8-1.0*u,-2.2,-1,{mouth:'smile'});hours(0,0,6.05,1.2,14,2.6,pk(t,'SCREEN',0));hours(1,-4.2+1.0*u,5.7,-1.6,2,1.6);hours(2,3.8-1.0*u,5.7,-2.2,1,1.6);
 if(t<ST[1]-.1){const z=E.back(cl(t/.25));G.BIG=[['YOUR SCREEN TIME',504,1505,58,'#ffc83d',z],['FLOATS OVER YOUR HEAD',504,1580,50,'#fff',z]]}},
1:(t,u,q)=>{base(1);const pan=E.io(cl((t-at(1,'MINE')+.2)/.5));look(-2.0+2.3*pan,3.8,12.4-.4*q,-2.0+2.2*pan,3.8,0,38);
 act(N1,{x:-3.3,z:.4,ry:.35,aR:[-.6,.5,0,-.4],f:{mouth:'smile',px:.4}});act(N2,{x:-2.0,z:.4,ry:-.2,aL:[-.6,.5,0,-.4],f:{mouth:'smile',px:-.4}});hours(1,-3.3,5.75,.4,2,1.5);hours(2,-2.0,5.75,.4,2,1.5);
 act(TI,{x:.8,z:1.2,ry:-.25,aL:PHONE_HI,aR:[-.1,.2,0,-.5],f:{mouth:'flat',px:-.3,py:-.4,brow:4}});hours(0,.8,5.95,1.2,14,2.0,pk(t,'FOURTEEN',1))},
2:(t,u,q)=>{base(1);const h=at(2,'HID')-.05,k=E.io(cl((t-h)/.35));look(.2,4.0,14.2-.6*q,.1,3.4,0,40);
 act(N1,{x:-2.6,z:-.4,ry:.7,aR:[-1.6,.1,0,-.2],f:{eye:1.12,mouth:'flat',brow:6,px:.9}});act(N2,{x:2.8,z:-.8,ry:-.7,f:{eye:1.12,mouth:'scared',brow:-10,px:-.9}});hours(1,-2.6,5.5,-.4,2,1.3);hours(2,2.8,5.5,-.8,3,1.3);
 act(TI,{x:.1,z:1.3,ry:.1,aL:k>.5?HIDE:PHONE,aR:[-.1,.2,0,-.5],hz:.05*Math.sin(t*3),f:{eye:1.1,mouth:'flat',tilt:-14,brow:-10,px:(Math.sin(t*2.2)>0?.7:-.7)}});hours(0,.1,6.0,1.3,14,2.0)},
3:(t,u,q)=>{const a=at(3,'FIFTEEN'),b=at(3,'SIXTEEN'),c=at(3,'SEVENTEEN'),v=t<a?14:t<b?15:t<c?16:17;
 if(t<b){base(1);const x=-2.0+2.0*cl(u/(b-ST[3]));look(x+.3,3.8,12.4,x+.3,3.2,0,40);act(TI,{x,z:1.0,ry:1.2,...run(t,7,.55),aL:HIDE,f:{mouth:'flat',px:-.4,py:-.8,brow:-4}});hours(0,x,5.95,1.0,v,1.9,pk(t,v==15?'FIFTEEN':'STILL',3))}
 else if(t<c){base(1,2.2,'rgba(255,140,60,.10)');look(-2.6,3.6,9.6,-3.0,3.2,-1.0,38);act(TI,{x:-3.0,z:-.6,ry:.4,aL:HIDE,aR:[-.1,.2,0,-.5],f:{eye:1.1,mouth:'scared',brow:-12,py:-.8}});hours(0,-3.0,5.5,-.6,v,1.7,pk(t,'SIXTEEN',3))}
 else{base(0,2.4);look(.2,3.8,12.6,0,3.4,0,38);act(TI,{x:-1.2,z:1.2,ry:.4,aL:HIDE,aR:[-.3,.3,0,-.6],f:{...SAD,open:.7,py:-.7}});actByte(t,{x:1.3,y:3.0,z:1.2,ry:-.4,s:.85,hands:[[-1.5,-.1,.7,.4],[1.6,.5,.7,-.9]],f:{mouth:'smile',px:-.5,eye:1.05}});hours(0,-1.2,5.95,1.2,v,1.9,pk(t,'SEVENTEEN',3))}},
4:(t,u,q)=>{base(0,2.4);const sw=at(4,'SWITCHED'),off=E.io(cl((t-sw-.15)/.5));look(.1-.2*q,3.7,12.4-.6*q,.1,3.2,0,38);
 act(TI,{x:-1.3,z:1.2,ry:.45,aL:HIDE,aR:[-.3,.3,0,-.6],f:off>.5?{eye:1.15,mouth:'scared',brow:-16,px:.8}:{mouth:'flat',px:.8,brow:-6}});
 if(off<1){actByte(t,{x:1.3,y:3.0-.6*off,z:1.2,ry:-.4,s:.85,hands:[[-1.5,-.1,.7,.4],[.25,1.35,.2,-.2]],f:{open:1-.9*off,mouth:off>.5?'flat':'smile',px:-.4,col:off>.6?'#17344a':'#7ff6ff'}});BY.tip.material.emissiveIntensity=.8*(1-off)}else byteOff(1.3,1.8,1.2,-.4);
 hours(0,-1.3,5.95,1.2,17,1.9)},
5:(t,u,q)=>{const n=at(5,'NINE'),f=at(5,'FIVE'),w=at(5,'TWO'),v=t<n?17:t<f?9:t<w?5:2;base(0,2.2,NIGHT);look(-.8,3.2,8.8-.4*q,-1.1,4.4,1.2,38);
 act(TI,{x:-1.3,z:1.2,ry:.3,hx:-.35,aL:HIDE,aR:[-.3,.3,0,-.6],f:{eye:1.08,mouth:v<=2?'flat':'smile',py:-1,brow:v<=2?6:-6}});byteOff(1.3,1.8,1.2,-.4);
 hours(0,-1.3,5.85,1.2,v,2.1,pk(t,v==9?'NINE':v==5?'FIVE':'TWO',5));if(t>at(5,'NORMAL'))G.BIG=[['NORMAL',504,1130,64,'#3ee07a',E.back(cl((t-at(5,'NORMAL'))/.25))]]},
6:(t,u,q)=>{base(0,1.8,'rgba(18,22,70,.32)');look(.2,4.4,15.4-1.2*q,0,3.0,0,40);act(TI,{x:-.9,z:1.0,...SIT,ry:.35,lean:.2,hx:.3,aL:[-.85,-.05,0,-.9],aR:[-.1,.3,0,-.5],f:{...SAD,open:.55,px:.7}});PH.visible=false;
 byteOff(1.2,1.6,1.2,-.4);hours(0,-.9,4.3,1.0,2,1.7)},
7:(t,u,q)=>{const on=at(7,'ON'),k=E.back(cl((t-on)/.35)),v=t<on?2:17;base(0,t<on?1.8:2.4,t<on?'rgba(18,22,70,.26)':null);look(.3,3.5,10.4-.5*q,.4,2.7,1.2,38);
 act(TI,{x:-.8,z:1.4,...SIT,ry:.55,lean:.25,aL:[-1.5,.15,0,-.4],aR:[-.1,.3,0,-.5],f:t>on?{...HAPPY,px:.7}:{mouth:'flat',px:.7,py:-.3,brow:-4}});PH.visible=false;
 if(t<on)byteOff(1.0,1.6,1.4,-.4);else{actByte(t,{x:1.0,y:1.6+1.3*k,z:1.4,ry:-.4,s:.85,f:{mouth:'smile',eye:1.12,px:-.5}});chips(t,on,1.0,3.4,1.6,['#7ff6ff','#ffc83d','#3ee07a'],18,3,.9)}
 hours(0,-.8,4.3+(t>on?.3:0),1.4,v,1.8,t>on?1+.35*Math.exp(-5*(t-on)):1)},
8:(t,u,q)=>{base(0,2.4);look(.25-.2*q,3.7,8.7-.7*q,0,3.05,1.6,36);actByte(t,{x:0,y:3.1,z:1.6,s:.95,hands:[[-1.5,-.1,.7,.4],[1.6,.7,.7,-1.0+.3*Math.sin(t*9)]],f:{open:.95,mouth:'talk',talk:speaking(t,'byte'),eye:1.08,px:-.1}})},
9:(t,u,q)=>{const hm=at(9,'HIM')-.15,m=E.io(cl((t-hm)/.4));base(0,2.4);look(.1,3.9,12.6-.6*q,0,3.6,0,38);
 act(TI,{x:-1.1,z:1.2,ry:.35,aL:PHONE,aR:[-.3,.3,0,-.6],f:m>.5?{...HAPPY,px:.7}:{mouth:'smile',px:.7,brow:-4}});actByte(t,{x:1.25,y:3.0,z:1.3,ry:-.4,s:.85,f:{mouth:'smile',eye:1.05+.07*m,px:-.5}});
 hours(0,-1.1,6.0,1.2,17,2.2,1+.25*Math.exp(-5*Math.max(0,t-hm-.3))*(t>hm?1:0),m)},
10:(t,u,q)=>end10(t,q),end:t=>end10(t,1)};
function end10(t,q){base(1);const b=at(10,'BEST');look(.1-.2*q,4.0,13.4-1.2*q,0,3.5,0,38);
 act(TI,{x:-.95,z:1.2,ry:.2,aL:PHONE_HI,aR:t>b?[-2.5+.15*Math.sin(t*9),.5,0,-.5]:[-.3,.2,0,-.7],y:t>b?.08*Math.abs(Math.sin(t*7)):0,f:{...HAPPY,px:.5}});
 actByte(t,{x:1.3,y:3.1,z:1.7,ry:-.35,s:.85,hands:[[-1.5,-.1,.7,.4],[1.6,.6,.7,-.9+.3*Math.sin(t*8)]],f:{mouth:'smile',eye:1.1,px:-.4}});
 walk(N1,t,-4.6+1.0*q,-1.8,1,{mouth:'smile'});walk(N2,t,4.4-1.0*q,-2.4,-1,{mouth:'smile'});hours(2,-4.6+1.0*q,5.6,-1.8,2,1.4);hours(3,4.4-1.0*q,5.6,-2.4,2,1.4);
 hours(0,-.95,6.05,1.2,17,2.2,pk(t,'BEST',10),1);if(t>b&&t<NEND+.4)chips(t,b,.2,4.8,2.0,['#7ff6ff','#ffc83d','#3ee07a','#ff7a5c'],26,4,1.3);
 if(t>NEND+.1){const z=E.back(cl((t-NEND-.1)/.2));G.BIG=[['A NEW TECH STORY',504,1255,56,'#ffc83d',z],['EVERY DAY',504,1325,56,'#fff',z]]}}
