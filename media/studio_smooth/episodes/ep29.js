// t29: your GPS circle is how sure you are where you are. Blue circles on the ground, metres over every head; Tino 500 m -> flicker -> everywhere;
// Byte gives his GPS chip; flip NOT about Byte: a "DO NOT PEEL" sticker in Tino's own handwriting covered the antenna.
function mkTag(w=512,h=220){const c=document.createElement('canvas');c.width=w;c.height=h;const x=new THREE.CanvasTexture(c);x.colorSpace=THREE.SRGBColorSpace;const s=new THREE.Sprite(new THREE.SpriteMaterial({map:x,transparent:true,depthWrite:false,depthTest:false,toneMapped:false}));s.renderOrder=10;S.add(s);return{s,g:c.getContext('2d'),x}}
const TG=[0,1,2,3].map(()=>mkTag());
const fmt=v=>v>=1000?Math.round(v).toLocaleString('en-US'):String(Math.round(v));
function tag(i,x,y,z,v,w=1.5,pop=1,txt){const b=TG[i],g=b.g,col=txt?'#ff4b3a':v>=400?'#ff4b3a':v>=20?'#ffc83d':'#2f8fe0';b.s.visible=true;b.s.position.set(x,y,z);b.s.scale.set(w*pop,w*.43*pop,1);g.clearRect(0,0,512,220);
 g.fillStyle='#10151f';g.beginPath();g.roundRect(8,10,496,200,90);g.fill();g.fillStyle='#fff';g.beginPath();g.roundRect(22,24,468,172,78);g.fill();const s=txt||(fmt(v)+' m');g.font=(s.length>6?84:s.length>5?96:116)+'px Bungee';g.textAlign='center';g.textBaseline='middle';g.fillStyle=col;g.lineJoin='round';g.lineWidth=12;g.strokeStyle='#10151f';g.strokeText(s,256,118);g.fillText(s,256,118);b.x.needsUpdate=true}
// GPS circles on the ground
const RG=[0,1,2,3].map(()=>{const G_=new THREE.Group();const f=new THREE.Mesh(new THREE.CircleGeometry(1,56),new THREE.MeshBasicMaterial({color:'#3aa0ff',transparent:true,opacity:.28,depthWrite:false,toneMapped:false}));const e=new THREE.Mesh(new THREE.RingGeometry(.94,1,64),new THREE.MeshBasicMaterial({color:'#8fd0ff',transparent:true,opacity:.95,depthWrite:false,toneMapped:false}));const d=new THREE.Mesh(new THREE.CircleGeometry(.12,20),new THREE.MeshBasicMaterial({color:'#1f7bff',toneMapped:false}));[f,e,d].forEach(m=>{m.rotation.x=-Math.PI/2;G_.add(m)});d.position.y=.01;G_.d=d;G_.e=e;G_.f=f;S.add(G_);return G_});
const rad=v=>.75+1.25*Math.log10(Math.max(1,v/3));
function ring(i,x,z,v,t=0){const R_=RG[i];R_.visible=true;const r=rad(v)*(1+.04*Math.sin(t*5+i));R_.position.set(x,.04,z);R_.f.scale.setScalar(r);R_.e.scale.setScalar(r);R_.d.scale.setScalar(1/Math.max(1,r)*1.5);R_.d.position.set(0,.01,0);R_.f.material.opacity=v>400?.22:.3}
// HOME sign on a post
const HOME=mkTag(512,300);{const g=HOME.g;g.fillStyle='#10151f';g.beginPath();g.roundRect(10,20,492,220,40);g.fill();g.fillStyle='#ffc83d';g.beginPath();g.roundRect(26,36,460,188,30);g.fill();g.fillStyle='#10151f';g.beginPath();g.moveTo(110,80);g.lineTo(170,130);g.lineTo(150,130);g.lineTo(150,190);g.lineTo(70,190);g.lineTo(70,130);g.lineTo(50,130);g.closePath();g.fill();g.font='96px Bungee';g.textAlign='center';g.textBaseline='middle';g.fillText('HOME',320,138);HOME.x.needsUpdate=true}
const POST=put(cyl(.07,.07,3.2,std('#3a4150',{roughness:.5})),0,1.6,0);
const homeAt=(x,z)=>{HOME.s.visible=POST.visible=true;HOME.s.position.set(x,3.6,z);HOME.s.scale.set(2.0,1.17,1);POST.position.set(x,1.6,z-.05)};
// GPS chip
const CHIP=new THREE.Group();{put(rb(.55,.55,.1,.05,std('#143a2a',{roughness:.4})),0,0,0,CHIP);put(rb(.3,.3,.12,.03,std('#7ff6ff',{emissive:'#2fd8e6',emissiveIntensity:1.6})),0,0,.03,CHIP);for(let i=0;i<4;i++){put(rb(.06,.18,.04,.01,std('#ffc83d',{metalness:.8,roughness:.3})),-.2+i*.13,-.32,0,CHIP);put(rb(.06,.18,.04,.01,std('#ffc83d',{metalness:.8,roughness:.3})),-.2+i*.13,.32,0,CHIP)}}S.add(CHIP);
function mkN(o,hair){const P=person(o);const m=std(hair,{roughness:.85});for(let i=0;i<70;i++){const a=Math.acos(1-1.1*(i+.5)/70),q=i*2.4,x=Math.sin(a)*Math.cos(q),y=Math.cos(a),z=Math.sin(a)*Math.sin(q);if(z>.3&&y<.55)continue;put(sph(.17,m),x*.6,.6+y*.58,z*.55-.03,P.Hd)}S.add(P.G);return P}
const N1=mkN({skin:'#c08257',jacket:'#3fb56a',trim:'#2a8a4c',pants:'#2b2f3a',closed:1},'#3a2212'),N2=mkN({skin:'#5e3823',jacket:'#e8753a',trim:'#b5521f',pants:'#3b4f6a',closed:1},'#120d0b');
const PH=new THREE.Group();{put(rb(.5,.92,.09,.05,std('#141a26',{roughness:.25})),0,0,0,PH);const s=new THREE.Mesh(new THREE.PlaneGeometry(.42,.82),new THREE.MeshBasicMaterial({color:'#5fe3e0'}));put(s,0,0,.05,PH);PH.scr=s;const b=new THREE.Mesh(new THREE.PlaneGeometry(.42,.82),new THREE.MeshBasicMaterial({color:'#2a3142'}));b.rotation.y=Math.PI;put(b,0,0,-.05,PH)}put(PH,0,-.42,.16,TI.aL.Hn);
const base=(sunI=2.9,tint)=>{TG.forEach(b=>b.s.visible=false);RG.forEach(r=>r.visible=false);HOME.s.visible=POST.visible=false;CHIP.visible=false;N1.G.visible=N2.G.visible=false;PH.visible=true;PH.rotation.set(0,0,0);PH.scr.material.color.set('#5fe3e0');setRoom(false);TAPE.forEach(o=>o.visible=false);sun.intensity=sunI;BY.tip.material.emissiveIntensity=.8;G.TINT=tint||null};
const BLUR='rgba(90,140,220,.14)';
const run=(t,f=13,k=1)=>({lL:[-.25+1.0*k*Math.sin(t*f),.75+.6*k*Math.cos(t*f)],lR:[-.25-1.0*k*Math.sin(t*f),.75-.6*k*Math.cos(t*f)],aL:[-.9*k*Math.sin(t*f)-.2,.15,0,-1.5],aR:[.9*k*Math.sin(t*f)-.2,.15,0,-1.5],y:.22*k*Math.abs(Math.sin(t*f))});
const SAD={open:.5,tilt:-22,mouth:'sad',py:.4},HAPPY={mouth:'happy',brow:-14,eye:1.06},LOST={open:.6,tilt:-14,mouth:'flat',brow:-10,eye:1.08};
const SIT={squat:1.52,lL:[-1.45,.25],lR:[-1.35,.12]};
const PHONE=[-1.15,-.1,0,-1.15],PHONE_HI=[-1.75,-.2,0,-1.1];
const walk=(P,t,x,z,dir,f,extra={})=>act(P,{x,z,ry:dir*1.35,...run(t,7,.55),...extra,f});
const at=(n,w)=>{const a=ST[n],b=ST[n+1]??NEND;return(WORDS.find(k=>k[0]>=a-.01&&k[0]<b&&k[2].replace(/[^A-Z]/g,'')==w)||[a])[0]};
const pk=(t,w,n)=>1+.2*Math.exp(-6*Math.max(0,t-at(n,w)));
const flk=(t,r=9)=>{const k=Math.floor(t*r);return rnd(k*3.1)};   // flicker random per step
// the phone back, drawn flat over the picture
function back(t,t0,peel){const p=E.back(cl((t-t0)/.3));if(p<=0)return;o2.save();o2.translate(560,860);o2.scale(1.3*p,1.3*p);o2.rotate(-.05);
 o2.fillStyle='rgba(0,0,0,.35)';o2.beginPath();o2.roundRect(-250,-470,520,960,80);o2.fill();o2.fillStyle='#2a3142';o2.beginPath();o2.roundRect(-270,-490,520,960,80);o2.fill();o2.strokeStyle='#4a5468';o2.lineWidth=10;o2.stroke();
 o2.fillStyle='#10151f';o2.beginPath();o2.roundRect(-220,-440,190,190,50);o2.fill();[[-170,-390],[-80,-390],[-125,-300]].forEach(([x,y])=>{o2.fillStyle='#000';o2.beginPath();o2.arc(x,y,34,0,7);o2.fill();o2.fillStyle='#3a5a8a';o2.beginPath();o2.arc(x,y,16,0,7);o2.fill()});
 // antenna band
 o2.fillStyle='#7ff6ff';o2.globalAlpha=.9;o2.fillRect(-270,-40,520,34);o2.globalAlpha=1;o2.font='28px Bungee';o2.fillStyle='#10151f';o2.textAlign='center';o2.fillText('GPS',-10,-14);
 // sticker, peeling off
 const k=cl(peel);o2.save();o2.translate(-10+k*420,-20-k*260);o2.rotate(-.12+k*1.4);o2.globalAlpha=1-k*.6;o2.fillStyle='#fff6c8';o2.beginPath();o2.roundRect(-210,-110,420,200,18);o2.fill();o2.strokeStyle='#d9c98a';o2.lineWidth=5;o2.stroke();
 o2.fillStyle='#1a2a6a';o2.font='italic bold 60px "Comic Sans MS", cursive, sans-serif';o2.textAlign='center';o2.textBaseline='middle';o2.fillText('DO NOT',0,-40);o2.fillText('PEEL!',0,30);o2.font='italic 34px sans-serif';o2.fillText('- Tino',120,74);o2.restore();o2.restore()}
const CUSTOM={
0:(t,u,q)=>{base();look(.1-.2*q,7.4,15.4-1.4*q,0,2.8,0,40);act(TI,{z:1.2,aL:PHONE_HI,aR:[-.1,.2,0,-.5],hy:.1,hx:-.2,f:{...LOST,px:.1,py:-.9}});ring(0,0,1.2,500,t);
 walk(N1,t,-4.4+1.0*u,-1.6,1,{mouth:'smile'});walk(N2,t,4.0-1.0*u,-2.2,-1,{mouth:'smile'});ring(1,-4.4+1.0*u,-1.6,5,t);ring(2,4.0-1.0*u,-2.2,3,t);
 tag(0,0,5.5,1.6,500,1.5,pk(t,'GPS',0));tag(1,-4.4+1.0*u,5.1,-1.6,5,1.0);tag(2,4.0-1.0*u,5.1,-2.2,3,1.0);
 if(t<ST[1]-.1){const z=E.back(cl(t/.25));G.BIG=[['YOUR GPS CIRCLE',504,1505,58,'#ffc83d',z],['IS WHERE YOU ARE',504,1580,56,'#fff',z]]}},
1:(t,u,q)=>{base();const pan=E.io(cl((t-at(1,'MINE')+.2)/.5));look(-2.2+2.6*pan,6.2,13.6-.4*q,-2.2+2.4*pan,2.6,0,40);
 act(N1,{x:-3.5,z:.4,ry:.35,aR:[-.6,.5,0,-.4],f:{mouth:'smile',px:.4}});act(N2,{x:-2.0,z:.4,ry:-.2,aL:[-.6,.5,0,-.4],f:{mouth:'smile',px:-.4}});ring(1,-3.5,.4,5,t);ring(2,-2.0,.4,5,t);tag(1,-3.5,5.1,.6,5,.95);tag(2,-2.0,5.1,.6,5,.95);
 act(TI,{x:1.0,z:1.2,ry:-.25,aL:PHONE_HI,aR:[-.1,.2,0,-.5],f:{...LOST,px:-.2,py:-.8}});ring(0,1.0,1.2,500,t);tag(0,1.0,5.4,1.6,500,1.4,pk(t,'FIVE',1))},
2:(t,u,q)=>{base();const x=-3.2+6.0*q;homeAt(-.2,-.3);look(x*.5+.3,4.6,12.6,x*.5,3.0,0,40);
 walk(TI,t,x,1.0,1,{...LOST,py:-.9,px:.2},{aL:PHONE_HI});ring(0,x,1.0,500,t);tag(0,x,5.4,1.4,500,1.3);
 if(t>at(2,'DOOR')-.2){const k=E.back(cl((t-at(2,'DOOR')+.2)/.3));G.BIG=[['← THAT WAS HOME',504,1505,56,'#ffc83d',k]]}},
3:(t,u,q)=>{const f0=at(3,'FLICKER')-.15,on=t>f0;base(2.9,on?BLUR:null);look(.2,4.8,12.4-.6*q,0,3.2,0,40);const j=on?flk(t,8):0,x=on?(j-.5)*2.4:0;
 act(TI,{x,z:1.0,ry:.1,aL:PHONE,aR:[-.1,.2,0,-.5],f:on?{...LOST,eye:1.15,mouth:'scared',brow:-16}:{...LOST}});if(on&&flk(t,11)<.28)TI.G.visible=false;ring(0,x,1.0,2000,t);tag(0,x,5.6,1.4,2000,1.5,pk(t,'THOUSAND',3))},
4:(t,u,q)=>{base(2.7,BLUR);look(0,8.2,18.0-.8*q,0,2.6,0,42);const P=[[-2.2,.6],[2.0,-.8],[0,1.6],[-1.2,-1.6],[1.4,1.8]],k=Math.floor(t*6)%P.length,[x,z]=P[k];
 act(TI,{x,z,ry:(k-2)*.5,aL:PHONE,f:{...LOST,tilt:-20,mouth:'sad'}});if(flk(t,14)<.2)TI.G.visible=false;ring(0,0,0,9000,t);tag(0,x,5.5,z+.4,9000,2.4,pk(t,'NINE',4));
 walk(N1,t,-5+2.0*q,-2.6,1,{mouth:'smile'});ring(1,-5+2.0*q,-2.6,5,t)},
5:(t,u,q)=>{base(2.5,BLUR);look(.6,3.6,11.6-.6*q,0,2.6,0,40);act(TI,{x:0,z:1.0,ry:.1,...SIT,lean:.15,hx:.25,aL:[-.9,-.05,0,-1.1],aR:[-.1,.3,0,-.5],f:{...SAD,tilt:-26}});if(flk(t,9)<.3)TI.G.visible=false;ring(0,0,1.0,9000,t);
 walk(N1,t,-4.2+8.4*q,1.0,1,{mouth:'smile',px:.6});walk(N2,t,4.6-8.0*q,.4,-1,{mouth:'smile',px:-.6});tag(0,0,4.2,1.4,0,1.4,1,'LOST')},
6:(t,u,q)=>{base(2.6,BLUR);look(.3,4.2,12.6-.5*q,.3,3.0,0,40);const p=at(6,'GAVE')-.6,g=at(6,'GAVE'),a=E.io(cl((t-g+.1)/.8)),out_=t>p-.1;
 act(TI,{x:-1.4,z:1.2,ry:.4,...SIT,lean:.1,aL:[-.9,-.05,0,-1.1],aR:t>g?[-1.2,.5,0,-1.0]:[-.1,.3,0,-.5],f:t>g+.6?{eye:1.12,mouth:'flat',px:.8,brow:-10}:{...SAD,px:.8}});if(t<g&&flk(t,9)<.3)TI.G.visible=false;ring(0,-1.4,1.2,t>g+.8?600:9000,t);
 actByte(t,{x:1.5,y:2.8,z:1.3,ry:-.4,s:.85,hands:[[-1.5,-.1+.5*(out_?1:0),.8,.4],[1.5,-.1,.7,-.4]],f:{mouth:'smile',px:-.5}});ring(1,1.5,1.3,3,t);
 if(out_){CHIP.visible=true;const s=[.9,3.2,2.2],e=[-1.0,2.2,2.1];CHIP.position.set(s[0]+(e[0]-s[0])*a,s[1]+(e[1]-s[1])*a+.6*Math.sin(Math.PI*a),s[2]+(e[2]-s[2])*a);CHIP.rotation.set(0,t*2,0);CHIP.scale.setScalar(.9)}},
7:(t,u,q)=>{base();look(.25-.2*q,3.7,8.7-.7*q,0,3.05,1.6,36);actByte(t,{x:0,y:3.1,z:1.6,s:.95,hands:[[-1.5,-.1,.7,.4],[1.5,-.1,.7,-.4]],f:{open:.95,mouth:'talk',talk:speaking(t,'byte'),px:-.1,brow:-.2}})},
8:(t,u,q)=>{const s=at(8,'SHRANK'),gr=at(8,'GREW'),a=E.io(cl((t-s+.1)/.6)),b=E.io(cl((t-gr+.1)/.6));base(2.9,b>.3?BLUR:null);look(0,6.8,14.6-.6*q,0,2.6,0,40);
 act(TI,{x:-1.6,z:1.2,ry:.35,aL:PHONE,aR:[-.3,.3,0,-.6],f:{eye:1.1,mouth:'flat',px:.8,brow:-10}});const vt=600-594*a;ring(0,-1.6,1.2,vt,t);tag(0,-1.6,5.2,1.6,vt,1.2,pk(t,'SHRANK',8));
 const vb=3+497*b;actByte(t,{x:1.6,y:2.9,z:1.2,ry:-.4,s:.85,f:{mouth:'smile',px:-.5,eye:.95}});if(b>.5&&flk(t,10)<.3)BY.G.visible=false;ring(1,1.6,1.2,vb,t);tag(1,1.6,5.2,1.6,vb,1.2,pk(t,'GREW',8))},
9:(t,u,q)=>{base(2.6,BLUR);look(-.4,3.8,9.6-.6*q,-.7,3.2,1.2,36);const f=E.io(cl((t-at(9,'TURNED'))/.5));
 act(TI,{x:-.6,z:1.2,ry:.35,aL:PHONE_HI,aR:[-1.5,.2,0,-1.2],hx:.2,f:{eye:1.1,mouth:'flat',px:.5,py:-.6,brow:-6}});PH.rotation.y=Math.PI*f;
 actByte(t,{x:1.6,y:2.9,z:.6,ry:-.5,s:.85,f:{mouth:'smile',px:-.5}});if(flk(t,10)<.3)BY.G.visible=false},
10:(t,u,q)=>{base(2.6,BLUR);look(-.6,3.9,6.4,-.9,3.3,1.2,34);act(TI,{x:-.6,z:1.2,ry:.35,aL:PHONE_HI,aR:[-1.5,.2,0,-1.2],hx:.2,f:{eye:1.15,mouth:'scared',px:.5,py:-.6,brow:-16}});PH.rotation.y=Math.PI;
 G.panel=tt=>{o2.fillStyle='rgba(8,12,24,.45)';o2.fillRect(0,0,W,H);back(tt,ST[10],0)};if(t>at(10,'HANDWRITING')-.2){const k=E.back(cl((t-at(10,'HANDWRITING')+.2)/.3));G.BIG=[['MY OWN HANDWRITING',504,1505,52,'#ffc83d',k]]}},
11:(t,u,q)=>{const p=at(11,'PEELED'),th=at(11,'THREE'),k=cl((t-p)/.7);if(t<th-.15){base(2.6,BLUR);look(-.6,3.9,6.4,-.9,3.3,1.2,34);act(TI,{x:-.6,z:1.2,ry:.35,aL:PHONE_HI,aR:[-1.5,.5,0,-1.0],f:{eye:1.1,mouth:'flat',px:.5,py:-.6}});G.panel=tt=>{o2.fillStyle='rgba(8,12,24,.45)';o2.fillRect(0,0,W,H);back(tt,ST[10]-1,k)};return}
 end11(t,q)},
end:t=>end11(t,1)};
function end11(t,q){base(3.0);const th=at(11,'THREE');look(.1-.2*q,7.0,15.2-1.0*q,0,2.8,0,40);const b=t>at(11,'BOTH')-.1;
 act(TI,{x:-.95,z:1.2,ry:.25,aL:b?[-2.5,.4,0,-.6]:PHONE,aR:[-.3,.2,0,-.7],hx:-.25,y:b?.06*Math.abs(Math.sin(t*6)):0,f:{...HAPPY,py:-.6,px:.3}});
 actByte(t,{x:1.25,y:2.9,z:1.5,ry:-.35,s:.85,hands:[[-1.5,.5,.7,.6],[1.5,-.1,.7,-.4]],f:{mouth:'smile',eye:1.1,px:-.3,py:-.6}});
 walk(N1,t,-4.6+1.0*q,-1.8,1,{mouth:'smile'});walk(N2,t,4.4-1.0*q,-2.4,-1,{mouth:'smile'});ring(2,-4.6+1.0*q,-1.8,5,t);ring(3,4.4-1.0*q,-2.4,3,t);
 ring(0,-.95,1.2,3,t);ring(1,1.25,1.5,3,t);tag(0,-.95,5.2,1.6,3,1.1,pk(t,'THREE',11));tag(1,1.25,5.2,1.8,3,1.1,pk(t,'BOTH',11));if(t>th&&t<NEND+.4)chips(t,th,.2,4.6,2.2,['#7ff6ff','#ffc83d','#3aa0ff'],14,3,1.1);
 if(t>NEND+.1){const z=E.back(cl((t-NEND-.1)/.2));G.BIG=[['A NEW TECH STORY',504,1255,56,'#ffc83d',z],['EVERY DAY',504,1325,56,'#fff',z]]}}
