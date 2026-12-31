// t26: when your phone gets hot, so do you. Thermometer tags over heads; steam, melting ice cream, sizzling road, glow; Byte's fan.
function mkTag(){const c=document.createElement('canvas');c.width=512;c.height=300;const x=new THREE.CanvasTexture(c);x.colorSpace=THREE.SRGBColorSpace;const s=new THREE.Sprite(new THREE.SpriteMaterial({map:x,transparent:true,depthWrite:false,toneMapped:false}));S.add(s);return{s,g:c.getContext('2d'),x}}
const TG=[0,1,2,3].map(mkTag);
function thermo(i,x,y,z,v,w=2.0,pop=1){const b=TG[i],g=b.g,p=Math.round(v),col=p<=35?'#3ec6ff':p<=52?'#ff9a2e':'#ff3b2a';b.s.visible=true;b.s.position.set(x,y,z);b.s.scale.set(w*pop,w*.586*pop,1);g.clearRect(0,0,512,300);
 g.fillStyle='#10151f';g.beginPath();g.roundRect(8,20,496,260,64);g.fill();g.fillStyle='#fff';g.beginPath();g.roundRect(24,36,464,228,52);g.fill();
 const cx=104,f=Math.max(.12,Math.min(1,(p-20)/55));g.fillStyle='#10151f';g.beginPath();g.roundRect(cx-26,62,52,150,26);g.fill();g.beginPath();g.arc(cx,214,44,0,7);g.fill();
 g.fillStyle='#e8edf3';g.beginPath();g.roundRect(cx-15,74,30,140,15);g.fill();g.fillStyle=col;g.beginPath();g.arc(cx,214,32,0,7);g.fill();g.fillRect(cx-15,74+140*(1-f),30,140*f);
 g.font='112px Bungee';g.textAlign='center';g.textBaseline='middle';g.fillStyle=col;g.lineJoin='round';g.lineWidth=12;g.strokeStyle='#10151f';g.strokeText(p+'°',318,156);g.fillText(p+'°',318,156);b.x.needsUpdate=true}
function mkN(o,hair){const P=person(o);const m=std(hair,{roughness:.85});for(let i=0;i<70;i++){const a=Math.acos(1-1.1*(i+.5)/70),q=i*2.4,x=Math.sin(a)*Math.cos(q),y=Math.cos(a),z=Math.sin(a)*Math.sin(q);if(z>.3&&y<.55)continue;put(sph(.17,m),x*.6,.6+y*.58,z*.55-.03,P.Hd)}S.add(P.G);return P}
const N1=mkN({skin:'#a86a43',jacket:'#2fb3c9',trim:'#1d8597',pants:'#2b2f3a',closed:1},'#2a1810'),N2=mkN({skin:'#6b4026',jacket:'#9b5de5',trim:'#7238bd',pants:'#3b4f6a',closed:1},'#120d0b');
const PH=new THREE.Group();{put(rb(.5,.92,.09,.05,std('#141a26',{roughness:.25})),0,0,0,PH);const s=new THREE.Mesh(new THREE.PlaneGeometry(.42,.82),new THREE.MeshBasicMaterial({color:'#5fe3e0'}));put(s,0,0,.05,PH);PH.scr=s;const b=s.clone();b.rotation.y=Math.PI;put(b,0,0,-.05,PH)}put(PH,0,-.42,.16,TI.aL.Hn);
// ice cream in the right hand
const IC=new THREE.Group();{const cn=sh(new THREE.Mesh(new THREE.ConeGeometry(.2,.62,18),std('#d9a35a',{roughness:.8,bumpMap:fab,bumpScale:2})));cn.rotation.x=Math.PI;put(cn,0,0,0,IC);IC.ball=put(sph(.27,std('#ff9ec4',{roughness:.45})),0,.36,0,IC)}put(IC,0,-.48,.22,TI.aR.Hn);
// Byte's chest fan
const FAN=new THREE.Group();{const rm=std('#cfd6de',{roughness:.3,metalness:.6});put(sh(new THREE.Mesh(new THREE.TorusGeometry(.5,.07,12,40),rm)),0,0,0,FAN);put(new THREE.Mesh(new THREE.CircleGeometry(.5,32),std('#0c1a28',{roughness:.6})),0,0,-.02,FAN);FAN.bl=new THREE.Group();FAN.add(FAN.bl);for(let i=0;i<5;i++){const b=rb(.16,.44,.03,.02,std('#7ff6ff',{emissive:'#2fd8e6',emissiveIntensity:.5,roughness:.3}));b.position.set(Math.cos(i*1.2566)*.22,Math.sin(i*1.2566)*.22,.01);b.rotation.set(0,.5,i*1.2566-Math.PI/2);FAN.bl.add(b)}put(cyl(.09,.09,.06,rm),0,0,.03,FAN).rotation.x=Math.PI/2}
FAN.position.set(0,-.55,1.32);FAN.rotation.x=-.15;FAN.scale.setScalar(.8);BY.B.add(FAN);
const BL=new THREE.PointLight('#ff7a2a',0,14,1.2);S.add(BL);const GL=spr(gl(),0,0,0,3,3,.6,1);GL.material.toneMapped=false;
const tintH=v=>v<=40?null:`rgba(255,96,24,${(.04+.2*Math.min(1,(v-40)/30)).toFixed(3)})`;
const base=(v=31,sunI=2.9)=>{TG.forEach(b=>b.s.visible=false);N1.G.visible=N2.G.visible=false;PH.visible=true;IC.visible=false;FAN.visible=false;FAN.scale.setScalar(.8);PH.scr.material.color.set(v>45?'#ff8a3a':'#5fe3e0');BL.intensity=0;GL.visible=false;setRoom(false);TAPE.forEach(o=>o.visible=false);sun.intensity=sunI;BY.tip.material.emissiveIntensity=.8;BY.o.material.emissiveIntensity=1.5;G.TINT=tintH(v)};
const glow=(x,y,z,k,col='#ff7a2a')=>{if(k<=0)return;BL.color.set(col);BL.position.set(x,y,z+1.3);BL.intensity=k*90;GL.visible=true;GL.material.color.set(col);GL.position.set(x,y,z+1.1);GL.scale.set(6*k,6*k,1);GL.material.opacity=.4*k};
// steady steam from a head (uses the smoke sprites)
function steam(t,x,y,z,k=1,n=6){for(let i=0;i<n&&si<SM.length;i++){const a=(t*.9+i/n)%1,s=SM[si++];s.visible=true;s.material.map=cloudT;s.material.color.set('#f4f4f4');s.position.set(x+.35*Math.sin(i*2.1+a*3),y+a*1.6,z+.6);const r=(.8+1.4*a)*k;s.scale.set(r,r,1);s.material.opacity=Math.min(1,.95*(1-a)*k)}}
// wind from Byte's fan to the left
function wind(t,x,y,z,len,k=1){for(let i=0;i<8&&si<SM.length;i++){const a=(t*2.4+i*.37)%1,s=SM[si++];s.visible=true;s.material.map=cloudT;s.material.color.set('#dffbff');s.position.set(x-len*a,y+.5*Math.sin(i*1.7)+.15*Math.sin(t*6+i),z+.3);s.scale.set(1.8*k,.14,1);s.material.opacity=.55*k*Math.sin(Math.PI*a)}}
const run=(t,f=13,k=1)=>({lL:[-.25+1.0*k*Math.sin(t*f),.75+.6*k*Math.cos(t*f)],lR:[-.25-1.0*k*Math.sin(t*f),.75-.6*k*Math.cos(t*f)],aL:[-.9*k*Math.sin(t*f)-.2,.15,0,-1.5],aR:[.9*k*Math.sin(t*f)-.2,.15,0,-1.5],y:.22*k*Math.abs(Math.sin(t*f))});
const SAD={open:.5,tilt:-22,mouth:'sad',py:.4},HAPPY={mouth:'happy',brow:-14,eye:1.06},HEAT={open:.55,tilt:-16,mouth:'flat',brow:4};
const SIT={squat:1.52,lL:[-1.45,.25],lR:[-1.35,.12]};
const PHONE=[-1.15,-.1,0,-1.15],PHONE_HI=[-1.75,-.2,0,-1.1],CONE=[-1.2,.05,0,-1.25];
const walk=(P,t,x,z,dir,f,extra={})=>act(P,{x,z,ry:dir*1.35,...run(t,7,.55),...extra,f});
const at=(n,w)=>{const a=ST[n],b=ST[n+1]??NEND;return(WORDS.find(k=>k[0]>=a-.01&&k[0]<b&&k[2].replace(/[^A-Z]/g,'')==w)||[a])[0]};
const pk=(t,w,n)=>1+.2*Math.exp(-6*Math.max(0,t-at(n,w)));
const ramp=(t,a,b,v0,v1)=>v0+(v1-v0)*E.io(cl((t-a)/Math.max(.05,b-a)));
const CUSTOM={
0:(t,u,q)=>{base(48);look(.1-.2*q,4.0,13.4-1.4*q,0,3.6,0,38);act(TI,{z:1.2,aL:PHONE_HI,aR:[-.3,.3,0,-.6],hy:.1,f:{...HEAT,px:.3,py:-.5}});steam(t,0,6.6,1.2,.9);
 walk(N1,t,-4.2+1.0*u,-1.6,1,{mouth:'smile'});walk(N2,t,3.8-1.0*u,-2.2,-1,{mouth:'smile'});thermo(0,0,6.05,1.2,48,2.6,pk(t,'HEAT',0));thermo(1,-4.2+1.0*u,5.7,-1.6,31,1.6);thermo(2,3.8-1.0*u,5.7,-2.2,33,1.6);
 if(t<ST[1]-.1){const z=E.back(cl(t/.25));G.BIG=[['WHEN YOUR PHONE GETS HOT',504,1505,50,'#ffc83d',z],['SO DO YOU',504,1580,60,'#fff',z]]}},
1:(t,u,q)=>{base(48);const pan=E.io(cl((t-at(1,'MINE')+.2)/.5));look(-2.0+2.3*pan,3.8,12.4-.4*q,-2.0+2.2*pan,3.8,0,38);
 act(N1,{x:-3.3,z:.4,ry:.35,aR:[-.6,.5,0,-.4],f:{mouth:'smile',px:.4}});act(N2,{x:-2.0,z:.4,ry:-.2,aL:[-.6,.5,0,-.4],f:{mouth:'smile',px:-.4}});thermo(1,-3.3,5.75,.4,31,1.5);thermo(2,-2.0,5.75,.4,31,1.5);
 act(TI,{x:.8,z:1.2,ry:-.25,aL:PHONE_HI,aR:[-.3,.3,0,-.6],f:{...HEAT,px:.2,py:-.4}});steam(t,.8,6.6,1.2,1);thermo(0,.8,5.95,1.2,48,2.0,pk(t,'FORTY',1))},
2:(t,u,q)=>{const v=ramp(t,ST[2],at(2,'FIVE')+.2,48,55);base(v);const m=E.in(cl((t-at(2,'MELTED')+.15)/.7));look(.2,4.3,9.4-.4*q,.1,3.7,1.2,36);
 act(TI,{x:.35,z:1.2,ry:-.2,aL:PHONE,aR:[-1.55,.3,0,-1.25],f:m>.3?{eye:1.15,mouth:'scared',brow:-16,px:.7,py:.5}:{...HEAT,px:.7,py:.4}});IC.visible=true;IC.ball.scale.set(1+.5*m,1-.85*m,1+.5*m);IC.ball.position.y=.36-.2*m;steam(t,.35,6.4,1.2,1,5);
 if(m>0)for(let i=0;i<5&&ci<CH.length;i++){const a=((t-at(2,'MELTED'))*1.6+i/5)%1,c=CH[ci++];c.visible=true;pos(IC.ball);c.position.set(PV.x+.1*Math.sin(i*2),PV.y-.3-3.2*a*a,PV.z+.05);c.scale.setScalar(.9);c.rotation.set(0,0,0);c.material.color.set('#ff9ec4')}
 thermo(0,.35,5.75,1.2,v,1.6,pk(t,'FIVE',2))},
3:(t,u,q)=>{const v=ramp(t,ST[3],at(3,'TWO')+.2,55,62);base(v);const x=-2.4+3.2*q,bk=E.out(cl((t-at(3,'STEPPED')+.1)/.6));look(x+.4,3.9,13.0-.5*q,x+.4,3.0,0,40);
 act(TI,{x,z:1.0,ry:1.2,...run(t,6,.45),aL:PHONE,f:{...HEAT,open:.45,px:.6}});steam(t,x,6.5,1.0,1.1,5);for(let i=0;i<6&&si<SM.length;i++){const a=(t*1.6+i/6)%1,s=SM[si++];s.visible=true;s.material.map=cloudT;s.material.color.set('#fff3e0');s.position.set(x-1.2*a+.3*Math.sin(i),.2+a*1.2,1.0+.4*Math.cos(i*2));const r=.6+.8*a;s.scale.set(r,r,1);s.material.opacity=.6*(1-a)}
 act(N1,{x:x+2.4+2.0*bk,z:-.4,ry:-1.0-.4*bk,lean:-.25*bk,aL:[-1.6*bk,.6,0,-.6],aR:[-1.6*bk,.6,0,-.6],f:{eye:1.15,mouth:'scared',brow:-16,px:-.8}});act(N2,{x:x-2.6-1.6*bk,z:-1.4,ry:1.0+.4*bk,lean:-.25*bk,aL:[-1.4*bk,.6,0,-.6],f:{eye:1.15,mouth:'scared',brow:-16,px:.8}});
 thermo(0,x,5.9,1.0,v,1.8,pk(t,'TWO',3));thermo(1,x+2.4+2.0*bk,5.4,-.4,31,1.3);thermo(2,x-2.6-1.6*bk,5.4,-1.4,30,1.3)},
4:(t,u,q)=>{const v=ramp(t,ST[4],at(4,'SEVENTY')+.2,62,70);base(v,2.4);const sd=E.in(cl((t-at(4,'SAT'))/.45)),gw=E.io(cl((t-at(4,'GLOWED')+.2)/.5));look(.3-.5*q,3.4,11.0-.8*q,0,2.9-.4*sd,0,38);
 act(TI,{z:1.0,ry:.15,squat:1.52*sd,lL:[-1.45*sd,.25*sd],lR:[-1.35*sd,.12*sd],lean:.15,hx:.25*sd,aL:[-.9,-.05,0,-1.1],aR:[-.1,.3,0,-.5],f:{...SAD,open:.45,tilt:-26}});steam(t,0,6.4-1.5*sd,1.0,1.2,6);glow(0,3.2-1.2*sd,1.0,gw);
 thermo(0,0,6.0-1.5*sd,1.0,v,2.2,1+.08*Math.abs(Math.sin(t*8))+(pk(t,'SEVENTY',4)-1))},
5:(t,u,q)=>{base(70,2.2);const e=E.out(cl(u/.6)),op=E.back(cl((t-at(5,'OPENED')+.05)/.35)),on=t>at(5,'TURNED');look(.2,3.4,13.4-.6*q,.2,3.0,0,38);
 act(TI,{x:-1.35,z:1.2,ry:.38,...SIT,lean:.12,hx:.1,aL:[-.85,-.05,0,-.9],aR:[-.1,.3,0,-.5],f:{...SAD,open:.55,px:.8,py:-.3}});steam(t,-1.35,3.9,1.2,on?.5:.8,4);glow(-1.35,1.9,1.2,on?.6:.9);
 const bx=1.4+3.6*(1-e);actByte(t,{x:bx,y:3.1+1.0*(1-e),z:1.5,ry:-.35,rz:.3*(1-e),s:.92,hands:[[-1.6,-.1,.7,.4],[1.6,-.1,.7,-.4]],f:{mouth:'flat',brow:.35,px:-.5}});FAN.visible=op>0;FAN.scale.setScalar(Math.max(.01,.8*op));FAN.bl.rotation.z=on?-t*24:-t*3;
 if(on)wind(t,bx-.9,2.7,1.5,3.0,E.io(cl((t-at(5,'TURNED'))/.4)));thermo(0,-1.3,5.0,1.2,70,2.0,1+.08*Math.abs(Math.sin(t*8)));thermo(1,bx,5.3,1.5,30,1.9)},
6:(t,u,q)=>{base(70,2.2);look(-.3-.2*q,3.4,9.6-.6*q,.4,3.2,1.4,36);act(TI,{x:-2.0,z:.8,ry:.5,...SIT,f:{...SAD,open:.85,mouth:'flat',px:.8,py:-.3}});glow(-2.0,1.9,.8,.5);
 actByte(t,{x:.7,y:3.05,z:1.5,ry:-.3,s:.95,hands:[[-1.5,-.1,.7,.4],[1.5,-.1,.7,-.4]],f:{open:.95,mouth:'talk',talk:speaking(t,'byte'),px:-.4,eye:1.05}});FAN.visible=true;FAN.bl.rotation.z=-t*24;wind(t,-.1,2.7,1.6,2.6,1);thermo(1,.7,5.15,1.5,30,1.9)},
7:(t,u,q)=>{const a=at(7,'NUMBER'),b=ST[8]-.1,p=E.io(cl((t-a)/(b-a))),tv=70-39*p,bv=30+40*p;base(tv,2.4);look(.15-.3*q,3.5,13.5-.6*q,0,3.05,0,38);
 act(TI,{x:-1.35,z:1.2,ry:.38,...SIT,lean:.12*(1-p),hx:.15*(1-p),aL:[-.85,-.05,0,-.9],aR:[-.1,.3,0,-.5],f:p>.6?{eye:1.12,mouth:'flat',brow:-14,px:.8}:{...SAD,open:.6,px:.8}});glow(-1.35,1.9,1.2,.6*(1-p));glow(1.35,3.1,1.5,.0);if(p<.7)steam(t,-1.35,3.9,1.2,.7*(1-p),4);
 actByte(t,{x:1.35,y:3.1,z:1.5,ry:-.35,s:.92,hands:[[-1.5,-.1,.7,.4],[1.5,-.1,.7,-.4]],f:{open:1-.4*p,mouth:p>.5?'flat':'smile',px:-.5,col:p>.5?'#ffb27a':'#7ff6ff'}});FAN.visible=true;FAN.bl.rotation.z=-t*24*(1-.5*p);wind(t,.45,2.7,1.6,2.4,1);if(p>.3)steam(t,1.35,4.4,1.5,p,4);
 thermo(0,-1.3,5.0,1.2,tv,2.0);thermo(1,1.35,5.35,1.5,bv,2.0,1+.06*p*Math.abs(Math.sin(t*9)))},
8:(t,u,q)=>{base(31,2.4);const d0=at(8,'OUT'),fall=E.in(cl((t-d0)/.4));look(.2+.2*q,3.4,13.0-1.0*q,.1+.25*q,2.95,0,38);
 act(TI,{x:-1.35,z:1.2,ry:.38,...SIT,aL:[-.85,-.05,0,-.9],aR:[-.1,.3,0,-.5],f:fall>.2?{eye:1.15,mouth:'scared',tilt:-34,brow:-20,px:.7}:{eye:1.1,mouth:'flat',tilt:-20,brow:-16,px:.7}});
 actByte(fall>=1?0:t,{x:1.35,y:3.1-1.95*fall,z:1.5,ry:-.35,rz:-.5*fall,s:.92,hands:[[-1.2,-.7,.6,.3],[1.2,-.8,.6,-.3]],f:{open:.1,mouth:'flat',col:fall>.3?'#17344a':'#ffb27a'}});BY.tip.material.emissiveIntensity=.8*(1-fall);BY.o.material.emissiveIntensity=1.5*(1-.7*fall);FAN.visible=true;FAN.bl.rotation.z=-Math.min(t,d0)*12;steam(t,1.35,4.4-1.9*fall,1.5,.8*(1-fall),4);
 thermo(0,-1.3,5.0,1.2,31,2.0);thermo(1,1.35,5.35-1.9*fall,1.5,70,1.9,pk(t,'OUT',8));smoke(t,d0+.38,1.4,.4,1.9,{n:8,r:1.3,s:.8,life:.7,white:1})},
9:(t,u,q)=>{base(31,2.4);const it=at(9,'IT')-.1,hm=at(9,'HIM');look(-.5,4.1,9.0-.5*q,-.8,3.2,1.2,36);
 act(TI,{x:-1.35,z:1.2,ry:.38,...SIT,aL:PHONE_HI,aR:[-.1,.3,0,-.5],f:t>hm?{eye:1.2,mouth:'scared',brow:-18,px:.3,py:-.6}:{mouth:'flat',px:.3,py:-.6,brow:4}});PH.scr.material.color.set('#ff8a3a');
 actByte(0,{x:1.35,y:1.15,z:1.5,ry:-.35,rz:-.5,s:.92,hands:[[-1.2,-.7,.6,.3],[1.2,-.8,.6,-.3]],f:{open:.1,mouth:'flat',col:'#17344a'}});BY.tip.material.emissiveIntensity=0;BY.o.material.emissiveIntensity=.45;FAN.visible=true;
 if(t>it){const pc=t<hm?99:100;G.panel=panel({title:'DOWNLOADING',sub:'new fan for Byte',rows:[['progress',pc+'%',pc>99?'good':'gold'],['heat','because of this','hot']]},it)}},
10:(t,u,q)=>end10(t,q),end:t=>end10(t,1)};
const PV=new THREE.Vector3();const pos=o=>{S.updateMatrixWorld(true);o.getWorldPosition(PV);return PV};
function end10(t,q){base(31);const b=at(10,'BOTH'),w=t>ST[10]+.1;look(.1-.2*q,4.0,13.4-1.2*q,0,3.5,0,38);
 act(TI,{x:-.95,z:1.2,ry:.25,aL:PHONE,aR:w?[-2.5+.15*Math.sin(t*9),.5,0,-.5]:[-.3,.2,0,-.7],y:w?.08*Math.abs(Math.sin(t*7)):0,f:{...HAPPY,px:.5}});
 actByte(t,{x:1.3,y:3.1+(w?.25*E.back(cl((t-ST[10]-.1)/.3)):0),z:1.7,ry:-.35,s:.88,f:{mouth:'smile',eye:1.12,px:-.4}});FAN.visible=true;FAN.bl.rotation.z=-t*8;
 walk(N1,t,-4.6+1.0*q,-1.8,1,{mouth:'happy'});walk(N2,t,4.4-1.0*q,-2.4,-1,{mouth:'happy'});thermo(2,-4.6+1.0*q,5.6,-1.8,31,1.4);thermo(3,4.4-1.0*q,5.6,-2.4,31,1.4);
 thermo(0,-.95,6.05,1.2,31,2.0,pk(t,'BOTH',10));thermo(1,1.3,5.5,1.7,31,1.9,pk(t,'BOTH',10));if(t>b&&t<NEND+.4)chips(t,b,.2,4.8,2.0,['#3ec6ff','#7ff6ff','#ffc83d','#ffffff'],26,4,1.3);
 if(t>NEND+.1){const z=E.back(cl((t-NEND-.1)/.2));G.BIG=[['A NEW TECH STORY',504,1255,56,'#ffc83d',z],['EVERY DAY',504,1325,56,'#fff',z]]}}
