// t20: every message you delete floats over your head. Speech-bubble counters over heads.
function mkTag(){const c=document.createElement('canvas');c.width=512;c.height=360;const x=new THREE.CanvasTexture(c);x.colorSpace=THREE.SRGBColorSpace;const s=new THREE.Sprite(new THREE.SpriteMaterial({map:x,transparent:true,depthWrite:false,toneMapped:false}));S.add(s);return{s,g:c.getContext('2d'),x}}
const TG=[0,1,2,3,4].map(mkTag);
// tag(i,x,y,z,value,w,pop,label): white bubble, small label, big number (or word)
function tag(i,x,y,z,v,w=2.2,pop=1,lab='DELETED'){const b=TG[i],g=b.g;b.s.visible=true;b.s.position.set(x,y,z);b.s.scale.set(w*pop,w*.703*pop,1);g.clearRect(0,0,512,360);const n=typeof v=='number',big=n&&v>=40,zero=n&&v<=0;
 g.fillStyle='#10151f';g.beginPath();g.roundRect(8,8,496,280,70);g.fill();g.beginPath();g.moveTo(200,280);g.lineTo(256,352);g.lineTo(312,280);g.fill();
 g.fillStyle=zero?'#3ee07a':big?'#ff5a4a':'#ffffff';g.beginPath();g.roundRect(24,24,464,248,56);g.fill();g.beginPath();g.moveTo(222,268);g.lineTo(256,322);g.lineTo(290,268);g.fill();
 g.textAlign='center';g.textBaseline='middle';g.fillStyle=zero||big?'#ffffff':'#5a6478';g.font='bold 46px sans-serif';g.fillText(zero?'SENT':lab,256,72);
 const s=n?String(Math.max(0,Math.round(v))):v;g.font=(s.length>3?96:150)+'px Bungee';g.lineJoin='round';g.lineWidth=22;g.strokeStyle='#10151f';g.strokeText(s,256,178);g.fillStyle='#fff';g.fillText(s,256,178);b.x.needsUpdate=true}
function mkN(o,hair){const P=person(o);const m=std(hair,{roughness:.85});for(let i=0;i<70;i++){const a=Math.acos(1-1.1*(i+.5)/70),q=i*2.4,x=Math.sin(a)*Math.cos(q),y=Math.cos(a),z=Math.sin(a)*Math.sin(q);if(z>.3&&y<.55)continue;put(sph(.17,m),x*.6,.6+y*.58,z*.55-.03,P.Hd)}S.add(P.G);return P}
const N1=mkN({skin:'#7a4a2c',jacket:'#7a4fd6',trim:'#5a35b0',pants:'#2b2f3a',closed:1},'#120c0a'),N2=mkN({skin:'#c98d62',jacket:'#1fa56a',trim:'#137a4c',pants:'#c9a06a',closed:1},'#5a2f1a'),N3=mkN({skin:'#5e3a24',jacket:'#e84a6a',trim:'#b52f4c',pants:'#3a3f52',closed:1},'#1a1210');
const mkPh=(P)=>{const g=new THREE.Group();put(rb(.5,.92,.09,.05,std('#141a26',{roughness:.25})),0,0,0,g);const s=new THREE.Mesh(new THREE.PlaneGeometry(.42,.82),new THREE.MeshBasicMaterial({color:'#5fe3e0'}));put(s,0,0,.05,g);const b=s.clone();b.rotation.y=Math.PI;put(b,0,0,-.05,g);g.scr=s;put(g,0,-.42,.16,P.aL.Hn);return g};
const PH=mkPh(TI),PH1=mkPh(N1);
// bench (new place: the bench outside his house) and a door
const BEN=new THREE.Group();{const w=std('#b8743e',{roughness:.7}),m=std('#2f3a46',{roughness:.4,metalness:.5});for(let i=0;i<3;i++)put(rb(3.2,.14,.32,.04,w),0,1.05,-.4+i*.36,BEN);for(let i=0;i<2;i++)put(rb(3.2,.16,.1,.04,w),0,1.55+i*.32,-.6,BEN);for(const x of[-1.4,1.4]){put(rb(.12,1.05,.9,.03,m),x,.52,-.05,BEN);put(rb(.12,1.0,.1,.03,m),x,1.5,-.62,BEN)}S.add(BEN)}
const v3=new THREE.Vector3();ROOM.children.forEach(o=>{if(Math.abs(o.position.x+1.5)<.01&&Math.abs(o.position.y-5.4)<.01)o.visible=false});// old-show $20 poster off
const base=(street,sunI=2.9,tint)=>{TG.forEach(b=>b.s.visible=false);N1.G.visible=N2.G.visible=N3.G.visible=false;BEN.visible=false;PH.visible=true;PH1.visible=false;setRoom(!street);TAPE.forEach(o=>o.visible=false);sun.intensity=sunI;BY.tip.material.emissiveIntensity=.8;G.TINT=tint||null};
const run=(t,f=13,k=1)=>({lL:[-.25+1.0*k*Math.sin(t*f),.75+.6*k*Math.cos(t*f)],lR:[-.25-1.0*k*Math.sin(t*f),.75-.6*k*Math.cos(t*f)],aL:[-.9*k*Math.sin(t*f)-.2,.15,0,-1.5],aR:[.9*k*Math.sin(t*f)-.2,.15,0,-1.5],y:.22*k*Math.abs(Math.sin(t*f))});
const SAD={open:.5,tilt:-22,mouth:'sad',py:.4},HAPPY={mouth:'happy',brow:-14,eye:1.06};
const SIT={squat:1.52,lL:[-1.45,.25],lR:[-1.35,.12]};
const walk=(P,t,x,z,dir,f)=>act(P,{x,z,ry:dir*1.35,...run(t,7,.55),f});
const at=(n,w)=>{const a=ST[n],b=ST[n+1]??NEND;return(WORDS.find(k=>k[0]>=a-.01&&k[0]<b&&k[2].replace(/[^A-Z]/g,'')==w)||[a])[0]};
const DUSK='rgba(18,16,80,.26)',NIGHT='rgba(10,10,60,.42)';
const PHONE_UP=[-1.15,-.1,0,-1.15];// left arm raised, phone in front of face
const rule=(t)=>{if(t<ST[1]-.1){const z=E.back(cl(t/.25));G.BIG=[['DELETED MESSAGES',504,1505,58,'#ffc83d',z],['FLOAT OVER YOUR HEAD',504,1580,52,'#fff',z]]}};
const CUSTOM={
0:(t,u,q)=>{base(1);look(.1-.2*q,4.0,13.2-1.6*q,0,3.7,0,38);const w=run(t,7,.4);act(TI,{z:1.2-.3*q,...w,aL:PHONE_UP,f:{mouth:'flat',px:.2,py:-.2,brow:6}});
 walk(N2,t,-4.0+1.3*u,-1.2,1,{mouth:'smile'});walk(N3,t+1,4.0-1.1*u,-2.4,-1,{mouth:'smile'});
 tag(0,0,6.2,1.0-.3*q,47,2.9,1+.1*Math.sin(t*9));tag(1,-4.0+1.3*u,5.75,-1.2,2,1.5);tag(2,4.0-1.1*u,5.75,-2.4,3,1.5);rule(t)},
1:(t,u,q)=>{base(1);const k=E.back(cl((t-at(1,'MINE')+.05)/.3));const pan=E.io(cl((t-at(1,'MINE')+.2)/.5));look(-2.0+2.2*pan,3.8,12.0-.4*q,-2.0+2.1*pan,3.8,0,38);
 act(N2,{x:-3.0,z:.6,ry:.3,f:{mouth:'smile',px:.3}});act(N3,{x:-1.6,z:-.6,ry:.2,f:{mouth:'happy'}});tag(1,-3.0,5.7,.6,1,1.6);tag(2,-1.6,5.7,-.6,4,1.6);
 act(TI,{x:.7,z:1.1,ry:-.2,aL:[-1.1,-.15,0,-1.0],f:{...SAD,px:-.2}});tag(0,.7,5.9,1.1,47,2.2*(.3+.7*k),1+.15*Math.exp(-4*Math.max(0,t-at(1,'MINE'))))},
2:(t,u,q)=>{base(1,1.9,DUSK);BEN.visible=true;BEN.position.set(0,0,.6);look(.6-.6*q,3.2,11.6-.8*q,0,2.7,0,38);
 act(TI,{x:.3,z:.9,...SIT,lean:.25,hx:.35,aL:[-.95,-.05,0,-1.25],aR:[-.1,.3,0,-.5],f:{...SAD,open:.45,py:.6}});tag(0,.3,4.9,.9,47,2.3);
 // the fight, as a memory bubble: two tiny angry faces
 const p=E.back(cl((t-at(2,'FIGHT')+.15)/.3));if(p>0)tag(1,-1.3,4.5,1.4,'!!',1.3*p,1,'THE FIGHT')},
3:(t,u,q)=>{base(0,1.6,NIGHT);look(-.2+.3*q,3.8,14.0-.7*q,.05,3.35,1.0,38);const s1=at(3,'SORRY'),d1=at(3,'DELETED');
 const n=t<s1?47:t<d1?48:t<d1+.35?49:50;act(TI,{x:-.6,z:1.3,ry:.25,aL:PHONE_UP,hx:.2,f:{mouth:'flat',tilt:-18,px:.3,py:.3,open:.55}});PH.scr.material.color.set('#9ff3f1');
 const pp=Math.exp(-6*Math.abs(t-(t<d1?s1:d1)));tag(0,-.6,5.75,1.3,n,2.1,1+.18*pp);
 const sw=cl((t-s1+.05)/.2),gone=cl((t-d1-.05)/.25);if(sw>0&&gone<1)tag(1,1.2,4.1,1.8,'SORRY',1.7*E.back(sw)*(1-gone),1,'TYPING...');if(gone>0&&gone<1)chips(t,d1+.05,1.2,4.1,1.8,['#ffffff','#9ff3f1'],12,2,.6)},
4:(t,u,q)=>{base(1,2.2,DUSK);const x=1.2-3.4*q;look(-.6,3.4,13.0,-1.2,3.2,-1,38);act(TI,{x,z:1.0,ry:-1.25,...run(t,7,.5),aL:[-.9,-.1,0,-1.2],f:{...SAD,px:-.6}});tag(0,x,5.9,1.0,50,1.9)},
5:(t,u,q)=>{base(1,2.2,DUSK);const e=E.out(cl(u/.6)),k=E.back(cl((t-at(5,'FIFTY')+.05)/.3));look(-1.5,3.6,14.0-.8*q,-1.5,3.5,0,38);
 act(TI,{x:-.2,z:1.2,ry:-1.0,aL:[-.9,-.1,0,-1.2],f:k>.2?{eye:1.2,mouth:'scared',brow:-18,px:-.8}:{...SAD,px:-.8}});tag(0,-.2,5.9,1.2,50,1.7);
 act(N1,{x:-3.4+.6*e,z:.9,ry:1.0,aL:PHONE_UP,f:{mouth:'flat',tilt:-16,px:.2,py:.4}});PH1.visible=true;tag(1,-3.4+.6*e,5.9,.9,50,1.7*(.35+.65*k),1+.15*Math.exp(-4*Math.max(0,t-at(5,'FIFTY'))))},
6:(t,u,q)=>{base(1,2.2,DUSK);look(-1.4,3.6,13.4-.6*q,-1.4,3.6,1,38);act(TI,{x:.3,z:.9,ry:-.9,aL:[-.9,-.1,0,-1.2],f:{eye:1.1,mouth:'flat',px:.4,py:-.3}});act(N1,{x:-3.1,z:.6,ry:.9,aL:PHONE_UP,f:{mouth:'flat',tilt:-16,py:.4}});PH1.visible=true;
 actByte(t,{x:-1.4,y:3.6,z:2.2,ry:0,s:.8,hands:[[-1.35,-.35,.9,.4],[1.35,.25,.9,-.4]],f:{open:.95,mouth:'talk',talk:speaking(t,'byte'),px:.3}});tag(0,.3,5.9,.9,50,1.6);tag(1,-3.1,5.9,.6,50,1.6)},
7:(t,u,q)=>{base(1,2.2,DUSK);const tap=at(7,'SEND');look(.6,4.9,7.0-.8*q,.1,3.9,1.2,36);act(TI,{x:0,z:1.2,ry:-.3,aL:[-.95,-.1,0,-1.35],aR:t>tap-.25?[-1.55,.2,0,-1.2]:[-.1,.2,0,-.5],f:{mouth:'flat',brow:-8,px:.4,py:.5,open:.8}});
 PH.scr.material.color.set(t>tap?'#3ee07a':'#9ff3f1');if(t>tap)chips(t,tap,-.5,4.4,2.4,['#3ee07a','#ffffff'],14,2.2,.7)},
8:(t,u,q)=>{base(1,2.4,'rgba(18,16,80,.14)');const z1=at(8,'ZERO'),h1=at(8,'HIS');look(-1.4,3.8,14.2-.8*q,-1.4,3.7,0,38);
 const a=50*(1-E.io(cl((t-z1+.45)/.45))),b=50*(1-E.io(cl((t-h1+.3)/.45)));act(TI,{x:0,z:1.1,ry:-.8,aL:PHONE_UP,f:a<1?{...HAPPY,px:-.4}:{mouth:'flat',px:.3,py:.4}});act(N1,{x:-2.8,z:.8,ry:.9,aL:PHONE_UP,f:b<1?{mouth:'happy',eye:1.1}:{mouth:'flat',py:.4}});PH1.visible=true;
 tag(0,0,5.9,1.1,a,1.7,1+.2*Math.exp(-5*Math.max(0,t-z1)));tag(1,-2.8,5.9,.8,b,1.7,1+.2*Math.exp(-5*Math.max(0,t-h1)));if(t>z1)chips(t,z1,0,5.9,1.1,['#3ee07a','#ffc83d','#fff'],16,3,.9);if(t>h1)chips(t,h1,-2.8,5.9,.8,['#3ee07a','#ffc83d','#fff'],16,3,.9)},
9:(t,u,q)=>{end9(t,q)},end:(t)=>end9(t,1)};
function end9(t,q){base(1,2.8);look(-1.3,3.9,14.2-.6*q,-1.3,3.6,0,38);const j=Math.abs(Math.sin(t*6));
 act(TI,{x:.0,z:1.1,ry:-.6,y:.15*j,aL:[-2.5+.2*Math.sin(t*8),.4,0,-.6],aR:[-1.2,.3,0,-.6],f:{...HAPPY,px:-.5}});act(N1,{x:-2.7,z:.9,ry:.7,y:.15*Math.abs(Math.sin(t*6+1)),aL:[-2.5+.2*Math.sin(t*8+1),.4,0,-.6],f:{mouth:'happy',eye:1.1,px:.5}});PH1.visible=true;
 actByte(t,{x:-1.35,y:3.4+.2*j,z:2.4,s:.7,f:{mouth:'smile',eye:1.1}});tag(0,0,5.9,1.1,0,1.6);tag(1,-2.7,5.9,.9,0,1.6);
 if(t<NEND+.2)chips(t,ST[9]+.1,-1.3,5.5,1.5,['#ffc83d','#3ee07a','#7ff6ff','#ff7a5c'],26,4,1.3);
 if(t>NEND+.1){const z=E.back(cl((t-NEND-.1)/.2));G.BIG=[['A NEW TECH STORY',504,1255,56,'#ffc83d',z],['EVERY DAY',504,1325,56,'#fff',z]]}}
