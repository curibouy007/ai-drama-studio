// t24: your phone signal is how fast you move. Signal tags over heads; speed follows the bars.
function mkTag(){const c=document.createElement('canvas');c.width=512;c.height=300;const x=new THREE.CanvasTexture(c);x.colorSpace=THREE.SRGBColorSpace;const s=new THREE.Sprite(new THREE.SpriteMaterial({map:x,transparent:true,depthWrite:false,toneMapped:false}));S.add(s);return{s,g:c.getContext('2d'),x}}
const TG=[0,1,2,3].map(mkTag);
// sig(i,x,y,z,bars 0..4,w,pop): 4=5G, 2=3G, 1=one bar, 0=no service
function sig(i,x,y,z,n,w=2.0,pop=1){const b=TG[i],g=b.g;n=Math.max(0,Math.min(4,Math.round(n)));const col=n>=4?'#3ee07a':n>=2?'#ffc83d':n==1?'#ff9a3c':'#ff4b3a',lab=n>=4?'5G':n>=2?'3G':n==1?'1 BAR':'';b.s.visible=true;b.s.position.set(x,y,z);b.s.scale.set(w*pop,w*.586*pop,1);g.clearRect(0,0,512,300);
 g.fillStyle='#10151f';g.beginPath();g.roundRect(8,20,496,260,64);g.fill();g.fillStyle='#fff';g.beginPath();g.roundRect(24,36,464,228,52);g.fill();g.textAlign='center';g.textBaseline='middle';
 if(n==0){g.fillStyle='#ff4b3a';g.font='64px Bungee';g.fillText('NO',256,112);g.fillText('SERVICE',256,190);b.x.needsUpdate=true;return}
 g.fillStyle='#10151f';g.font=(n==1?'66px':'110px')+' Bungee';g.fillText(lab,n==1?160:150,156);
 for(let k=0;k<4;k++){const h=40+k*36,x0=290+k*46;g.fillStyle=k<n?col:'#d5dae3';g.beginPath();g.roundRect(x0,232-h,34,h,8);g.fill();g.lineWidth=5;g.strokeStyle='#10151f';g.stroke()}b.x.needsUpdate=true}
function mkN(o,hair){const P=person(o);const m=std(hair,{roughness:.85});for(let i=0;i<70;i++){const a=Math.acos(1-1.1*(i+.5)/70),q=i*2.4,x=Math.sin(a)*Math.cos(q),y=Math.cos(a),z=Math.sin(a)*Math.sin(q);if(z>.3&&y<.55)continue;put(sph(.17,m),x*.6,.6+y*.58,z*.55-.03,P.Hd)}S.add(P.G);return P}
const N1=mkN({skin:'#c98d62',jacket:'#2fb5a0',trim:'#1f8a7a',pants:'#2b2f3a',closed:1},'#3a2216'),N2=mkN({skin:'#6e4128',jacket:'#9b5de5',trim:'#7340b8',pants:'#c9a06a',closed:1},'#14100e');
const PH=new THREE.Group();{put(rb(.5,.92,.09,.05,std('#141a26',{roughness:.25})),0,0,0,PH);const s=new THREE.Mesh(new THREE.PlaneGeometry(.42,.82),new THREE.MeshBasicMaterial({color:'#5fe3e0'}));put(s,0,0,.05,PH);PH.scr=s;const b=s.clone();b.rotation.y=Math.PI;put(b,0,0,-.05,PH)}put(PH,0,-.42,.16,TI.aL.Hn);
const base=(sunI=2.9,tint)=>{TG.forEach(b=>b.s.visible=false);N1.G.visible=N2.G.visible=false;PH.visible=true;setRoom(false);TAPE.forEach(o=>o.visible=false);sun.intensity=sunI;BY.tip.material.emissiveIntensity=.8;G.TINT=tint||null};
const run=(t,f=13,k=1)=>({lL:[-.25+1.0*k*Math.sin(t*f),.75+.6*k*Math.cos(t*f)],lR:[-.25-1.0*k*Math.sin(t*f),.75-.6*k*Math.cos(t*f)],aL:[-.9*k*Math.sin(t*f)-.2,.15,0,-1.5],aR:[.9*k*Math.sin(t*f)-.2,.15,0,-1.5],y:.22*k*Math.abs(Math.sin(t*f))});
const FROZEN=run(.3,1,1);
const SAD={open:.5,tilt:-22,mouth:'sad',py:.4},HAPPY={mouth:'happy',brow:-14,eye:1.06};
const PHONE=[-1.15,-.1,0,-1.15];
const walk=(P,t,x,z,dir,f,extra={})=>act(P,{x,z,ry:dir*1.35,...run(t,7,.55),...extra,f});
const zoom=(P,t,x,z,dir,f)=>act(P,{x,z,ry:dir*1.35,lean:.3,...run(t,18,1.1),f});
const at=(n,w)=>{const a=ST[n],b=ST[n+1]??NEND;return(WORDS.find(k=>k[0]>=a-.01&&k[0]<b&&k[2].replace(/[^A-Z]/g,'')==w)||[a])[0]};
const pk=(t,w,n)=>1+.2*Math.exp(-6*Math.max(0,t-at(n,w)));
function streaks(t,y0,z,n=7,dir=1){for(let i=0;i<n;i++){const k=(t*2.4+i*.37)%1,s=SM[SM.length-1-i];s.visible=true;s.material.map=cloudT;s.material.color.set('#fff');s.material.opacity=.55;s.position.set(dir*(5-10*k),y0+i*.75,z);s.scale.set(2.8,.12,1)}}
const ICE='rgba(120,190,255,.16)';
const CUSTOM={
0:(t,u,q)=>{base();look(.1-.2*q,4.0,13.4-1.4*q,0,3.6,0,38);act(TI,{z:1.2,ry:.25,aL:[-1.5,-.15,0,-1.15],aR:[-.1,.2,0,-.5],f:{mouth:'happy',px:.4,py:-.4,brow:-12,eye:1.06}});
 const k1=((t*.45)%1),k2=((t*.45+.5)%1);zoom(N1,t,-7+14*k1,-1.6,1,{mouth:'happy'});zoom(N2,t+1,7-14*k2,-2.4,-1,{mouth:'happy'});sig(1,-7+14*k1,5.7,-1.6,4,1.5);sig(2,7-14*k2,5.7,-2.4,4,1.5);sig(0,0,6.05,1.2,4,2.6,1+.06*Math.sin(t*9));streaks(t,1.2,-1.5);
 if(t<ST[1]-.1){const z=E.back(cl(t/.25));G.BIG=[['YOUR PHONE SIGNAL',504,1505,58,'#ffc83d',z],['IS HOW FAST YOU MOVE',504,1580,50,'#fff',z]]}},
1:(t,u,q)=>{base();const x=-1.4+2.4*q;look(1.2,2.9,10.4,x+.4,3.3,0,40);shake(t,ST[1],1.5,.03);act(TI,{x,z:1.0,ry:1.0,lean:.32,...run(t,19,1.15),f:{...HAPPY,px:.5}});for(let i=0;i<4;i++)smoke(t,ST[1]+i*.3,x-1.2,.3,.6,{n:5,r:.7,s:.7,life:.45,white:1,o:.7});streaks(t,.8,-.4,8);sig(0,x+.2,5.55,1.0,4,2.2)},
2:(t,u,q)=>{const d=at(2,'DROPPED'),n=t<d?4:2;base(2.6);const x=-.9+(t<d?2.0*cl(u/(d-ST[2])):2.0+.6*(t-d)/(ST[3]-d));look(x-.1,3.7,12.2,x+.2,3.4,0,38);
 if(t<d)act(TI,{x,z:1.2,ry:1.1,...run(t,19,1.1),lean:.3,f:HAPPY});else act(TI,{x,z:1.2,ry:1.1,...run(t,6,.45),aL:PHONE,f:{mouth:'flat',px:.5,py:-.3,brow:6}});
 if(t>d){const kk=((t*.5)%1);zoom(N1,t,-7+14*kk,-1.8,1,{mouth:'happy'});sig(1,-7+14*kk,5.6,-1.8,4,1.4)}sig(0,x,6.0,1.2,n,2.2,t>d?pk(t,'DROPPED',2):1)},
3:(t,u,q)=>{base(2.3,'rgba(18,16,80,.08)');const x=.4+.25*q;look(.3,3.7,12.0-.8*q,.3,3.4,0,38);act(TI,{x,z:1.2,ry:1.0,...run(t,1.1,.5),lean:.1,aL:PHONE,f:{mouth:'sad',tilt:-18,px:.5,py:-.4,open:.6}});
 const k1=((t*.6)%1),k2=((t*.6+.5)%1);zoom(N1,t,-7+14*k1,-1.6,1,{mouth:'happy'});zoom(N2,t+1,7-14*k2,-2.4,-1,{mouth:'smile'});sig(1,-7+14*k1,5.6,-1.6,4,1.4);sig(2,7-14*k2,5.6,-2.4,4,1.4);sig(0,x,6.0,1.2,1,2.2,pk(t,'ONE',3));streaks(t,1.3,-2,5,-1)},
4:(t,u,q)=>{const s0=at(4,'SERVICE')-.1,fr=t>s0;base(2.3,fr?ICE:null);look(.2,3.9,12.4-.9*q,0,3.4,-1,38);act(TI,{x:0,z:-1.2,ry:.35,...FROZEN,aL:PHONE,f:fr?{eye:1.15,mouth:'scared',brow:-18,tilt:-24,px:.2}:{mouth:'sad',px:.4}});
 const k1=((t*.55)%1);zoom(N1,t,-7+14*k1,-3.6,1,{mouth:'happy'});sig(1,-7+14*k1,5.0,-3.6,4,1.3);sig(0,0,5.9,-1.2,fr?0:1,2.3,fr?pk(t,'SERVICE',4):1);if(fr){streaks(t,.9,-3.4,6);chips(t,s0+.1,0,3.5,-1,['#cfeaff','#ffffff'],12,1.5,.8)}},
5:(t,u,q)=>{const h=at(5,'HOTSPOT'),on=t>h;base(2.3,on?null:ICE);const e=E.out(cl(u/.8));look(-.2,3.8,12.8-.6*q,-.3,3.3,-.6,38);
 act(TI,{x:.6,z:-1.0,ry:on?-.3:.35,...(on?{}:FROZEN),aL:on?[-.6,.4,0,-.5]:PHONE,f:on?{eye:1.15,mouth:'happy',brow:-14,px:-.6}:{eye:1.15,mouth:'scared',brow:-18,tilt:-24,px:.2}});
 const bx=-6+4.2*e;actByte(t,{x:bx,y:3.1,z:-.6,ry:.6,s:.85,f:{mouth:on?'smile':'flat',px:.6,brow:on?0:-.3}});sig(1,bx,5.2,-.6,on?0:4,1.8,on?pk(t,'HOTSPOT',5):1);sig(0,.6,5.7,-1.0,on?4:0,2.0,on?pk(t,'HOTSPOT',5):1);
 if(on){for(let i=0;i<3;i++){const k=((t-h)*1.3+i/3)%1,s=SM[SM.length-1-i];s.visible=true;s.material.map=cloudT;s.material.color.set('#7ff6ff');s.material.opacity=.7*(1-k);s.position.set(bx+.5+2*k,3.2,-.4);s.scale.set(.8+2.5*k,.8+2.5*k,1)}}},
6:(t,u,q)=>{base();look(-1.0,3.5,8.4-.3*q,-1.1,3.0,0,36);actByte(t,{x:-1.1,y:3.0,z:0,ry:.3,s:.85,hands:[[-1.4,-.3,.7,.3],[1.6,.3,.7,-.8]],f:{open:.95,mouth:'talk',talk:speaking(t,'byte'),px:.4}});sig(1,-1.1,5.1,0,0,1.6)},
7:(t,u,q)=>{base(2.6);const r=at(7,'RAN'),x=.6+9*cl((t-r)/1.2);look(-.6,3.7,12.4-.6*q,-.6,3.2,-.6,38);
 act(TI,{x,z:-.4,ry:1.2,lean:.32,...run(t,19,1.15),f:HAPPY});if(x<6)sig(0,x,5.8,-.4,4,1.7);
 const fz=t>at(7,'FROZE')-.1;actByte(fz?ST[7]:t,{x:-1.8,y:3.1,z:-.6,ry:.5,s:.85,f:fz?{mouth:'flat',open:.55,px:.8}:{mouth:'smile',px:.8}});G.TINT=fz?ICE:null;sig(1,-1.8,5.2,-.6,0,1.7,fz?pk(t,'FROZE',7):1);if(fz)chips(t,at(7,'FROZE'),-1.8,3.2,-.4,['#cfeaff','#fff'],10,1.4,.8)},
8:(t,u,q)=>{base(2.6);const p=at(8,'PICKED'),x=t<p?3.2-2.2*E.out(cl(u/(p-ST[8]))):1.0,l=E.io(cl((t-p)/.5));look(0,3.6,12.0-.5*q,0,3.0,-.4,38);
 act(TI,{x,z:-.2,ry:t<p?-1.1:-.5,...(t<p?run(t,12,.8):{}),lean:t<p?.15:.1*(1-l),aL:t<p?undefined:[-1.15*l,-.05,0,-.75*l],aR:t<p?undefined:[-1.15*l,-.05,0,-.75*l],f:{mouth:'smile',px:-.7,brow:-10}});PH.visible=t<p;
 actByte(ST[7],{x:-1.0+(.75)*l,y:3.1-.15*l,z:-.6+1.5*l,ry:.5*(1-l),s:.85-.2*l,f:{mouth:'flat',open:.55,px:.8}});G.TINT=null;sig(1,-1.0+.9*l,5.1-.2*l,-.6+1.4*l,0,1.6);sig(0,x-.6*l,5.9,-.2,4,1.5)},
9:(t,u,q)=>{base(2.6);const g=at(9,'THREE'),w=t>g-.1;look(.1,3.8,12.2-.8*q,0,3.4,0,38);act(TI,{z:1.0,ry:.1,aL:[-1.15,-.05,0,-.75],aR:[-1.15,-.05,0,-.75],f:{mouth:w?'happy':'smile',px:.2,brow:-10}});PH.visible=false;
 actByte(w?t:ST[7],{x:.12,y:3.0,z:2.1,ry:.1,s:.62,f:w?{mouth:'smile',eye:1.1,px:-.3}:{mouth:'flat',open:.55,px:.8}});sig(0,-.95,6.0,1.0,w?2:4,1.8,w?pk(t,'THREE',9):1);sig(1,1.05,5.35,2.1,w?2:0,1.5,w?pk(t,'THREE',9):1);if(w)chips(t,g,.2,4.6,2.1,['#ffc83d','#7ff6ff','#fff'],16,2.5,.9)},
10:(t,u,q)=>end10(t,q),end:t=>end10(t,1)};
function end10(t,q){base();const x=-1.2+1.2*q;look(x+.2,4.0,13.8-1.0*q,x+.2,3.5,0,38);act(TI,{x,z:1.2,ry:.7,...run(t,5,.35),aL:[-1.15,-.05,0,-.75],aR:[-1.15,-.05,0,-.75],f:{...HAPPY,px:.3}});PH.visible=false;
 actByte(t,{x:x+.45,y:3.0,z:1.95,ry:.5,s:.62,f:{mouth:'smile',eye:1.1,px:.4}});const k1=((t*.45)%1),k2=((t*.45+.5)%1);zoom(N1,t,-7+14*k1,-1.8,1,{mouth:'happy'});zoom(N2,t+1,7-14*k2,-2.6,-1,{mouth:'happy'});sig(1,-7+14*k1,5.6,-1.8,4,1.3);sig(2,7-14*k2,5.6,-2.6,4,1.3);
 sig(0,x-.8,6.05,1.2,2,1.8);sig(3,x+1.2,5.35,1.95,2,1.5);if(t>NEND+.1){const z=E.back(cl((t-NEND-.1)/.2));G.BIG=[['A NEW TECH STORY',504,1255,56,'#ffc83d',z],['EVERY DAY',504,1325,56,'#fff',z]]}}
