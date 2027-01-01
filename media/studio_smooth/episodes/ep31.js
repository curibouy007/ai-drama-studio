// t31: phone updates happen to you. Version tags over every head; Tino v1.0 updates: antenna (v2), grey hoodie like everyone (v9), beeping steps (v18).
// Byte's face scan can't find him ("UNKNOWN"); he rolls back to v1.0, scan "TINO", the only v1 on the street, Byte holds his hand.
function mkTag(w=512,h=220){const c=document.createElement('canvas');c.width=w;c.height=h;const x=new THREE.CanvasTexture(c);x.colorSpace=THREE.SRGBColorSpace;const s=new THREE.Sprite(new THREE.SpriteMaterial({map:x,transparent:true,depthWrite:false,depthTest:false,toneMapped:false}));s.renderOrder=10;S.add(s);return{s,g:c.getContext('2d'),x}}
const TG=[0,1,2,3,4].map(()=>mkTag());
function tag(i,x,y,z,s,col='#10151f',w=1.4,pop=1){const b=TG[i],g=b.g;b.s.visible=true;b.s.position.set(x,y,z);b.s.scale.set(w*pop,w*.43*pop,1);g.clearRect(0,0,512,220);
 g.fillStyle='#10151f';g.beginPath();g.roundRect(8,10,496,200,90);g.fill();g.fillStyle='#fff';g.beginPath();g.roundRect(22,24,468,172,78);g.fill();g.font=(s.length>6?80:s.length>4?100:120)+'px Bungee';g.textAlign='center';g.textBaseline='middle';g.fillStyle=col;g.lineJoin='round';g.lineWidth=12;g.strokeStyle='#10151f';g.strokeText(s,256,118);g.fillText(s,256,118);b.x.needsUpdate=true}
const ver=(i,x,y,z,v,w,pop)=>tag(i,x,y,z,v<2?'v1.0':'v'+Math.round(v),v<2?'#ff7a1f':v<10?'#ffc83d':'#7a8394',w,pop);
function mkN(o,hair){const P=person(o);const m=std(hair,{roughness:.85});for(let i=0;i<70;i++){const a=Math.acos(1-1.1*(i+.5)/70),q=i*2.4,x=Math.sin(a)*Math.cos(q),y=Math.cos(a),z=Math.sin(a)*Math.sin(q);if(z>.3&&y<.55)continue;put(sph(.17,m),x*.6,.6+y*.58,z*.55-.03,P.Hd)}S.add(P.G);return P}
const GR={jacket:'#8a909b',trim:'#6b717c',pants:'#4a4f5a',closed:1};
const N1=mkN({skin:'#c08257',...GR},'#3a2212'),N2=mkN({skin:'#5e3823',...GR},'#120d0b'),N3=mkN({skin:'#9a6240',...GR},'#2a1810');
// Tino's hoodie colours, so an update can turn them grey
const HOOD=[];{const seen=new Set();TI.G.traverse(m=>{const M=m.material;if(M&&M.color&&!seen.has(M)){const c={};M.color.getRGB(c,THREE.SRGBColorSpace);if(c.r>.75&&c.g>.25&&c.g<.6&&c.b<.3){seen.add(M);HOOD.push([M,M.color.clone()])}}})}
const GREYC=new THREE.Color('#8a909b');const grey=k=>HOOD.forEach(([M,c])=>M.color.copy(c).lerp(GREYC,k));
// antenna on Tino's head
const ANT=new THREE.Group();{put(cyl(.04,.04,.7,std('#cfd6de',{metalness:.6,roughness:.3})),0,.35,0,ANT);ANT.b=put(sph(.13,std('#ff4b3a',{emissive:'#ff2a1a',emissiveIntensity:1.4})),0,.74,0,ANT)}ANT.position.set(.15,1.15,0);TI.Hd.add(ANT);
// Byte's scan beam (cone from his face to a target)
const BEAM=new THREE.Group();{const g=new THREE.ConeGeometry(.55,1,32,1,true);g.translate(0,-.5,0);g.rotateX(-Math.PI/2);const m=new THREE.Mesh(g,new THREE.MeshBasicMaterial({color:'#7ff6ff',transparent:true,opacity:.22,side:THREE.DoubleSide,depthWrite:false,toneMapped:false}));BEAM.add(m);BEAM.m=m}S.add(BEAM);
function beam(fx,fy,fz,tx,ty,tz,col='#7ff6ff'){BEAM.visible=true;BEAM.position.set(fx,fy,fz);BEAM.lookAt(tx,ty,tz);BEAM.scale.set(1,1,Math.hypot(tx-fx,ty-fy,tz-fz));BEAM.m.material.color.set(col)}
const PH=new THREE.Group();{put(rb(.5,.92,.09,.05,std('#141a26',{roughness:.25})),0,0,0,PH);const s=new THREE.Mesh(new THREE.PlaneGeometry(.42,.82),new THREE.MeshBasicMaterial({color:'#5fe3e0'}));put(s,0,0,.05,PH);PH.scr=s;const b=s.clone();b.rotation.y=Math.PI;put(b,0,0,-.05,PH)}put(PH,0,-.42,.16,TI.aL.Hn);
// v = Tino's version now: 1 orange, 2+ antenna, 9+ grey
const look_=v=>{ANT.visible=v>=2;ANT.scale.setScalar(v>=2?1:0);grey(v>=9?1:v>=5?(v-5)/4:0)};
const base=(v=1,sunI=2.9,tint)=>{TG.forEach(b=>b.s.visible=false);BEAM.visible=false;N1.G.visible=N2.G.visible=N3.G.visible=false;PH.visible=true;PH.scr.material.color.set('#5fe3e0');look_(v);setRoom(false);TAPE.forEach(o=>o.visible=false);sun.intensity=sunI;BY.tip.material.emissiveIntensity=.8;G.TINT=tint||null};
const run=(t,f=13,k=1)=>({lL:[-.25+1.0*k*Math.sin(t*f),.75+.6*k*Math.cos(t*f)],lR:[-.25-1.0*k*Math.sin(t*f),.75-.6*k*Math.cos(t*f)],aL:[-.9*k*Math.sin(t*f)-.2,.15,0,-1.5],aR:[.9*k*Math.sin(t*f)-.2,.15,0,-1.5],y:.22*k*Math.abs(Math.sin(t*f))});
const SAD={open:.5,tilt:-22,mouth:'sad',py:.4},HAPPY={mouth:'happy',brow:-14,eye:1.06},BLANK={open:.75,mouth:'flat',brow:0};
const PHONE=[-1.15,-.1,0,-1.15],PHONE_HI=[-1.75,-.2,0,-1.1];
const walk=(P,t,x,z,dir,f,extra={})=>act(P,{x,z,ry:dir*1.35,...run(t,7,.55),...extra,f});
const at=(n,w)=>{const a=ST[n],b=ST[n+1]??NEND;return(WORDS.find(k=>k[0]>=a-.01&&k[0]<b&&k[2].replace(/[^A-Z]/g,'')==w)||[a])[0]};
const pk=(t,w,n)=>1+.2*Math.exp(-6*Math.max(0,t-at(n,w)));
const sp=(t,a,b)=>{const k=E.back(cl((t-a)/.3));return k>0?k:0};
// grey crowd standing in the street
function crowd(t,tags=1,dz=0){[[N1,-2.4,-.6],[N2,2.4,-.4],[N3,-1.2,-2.2]].forEach(([P,x,z],i)=>{act(P,{x,z:z+dz,ry:-.3*Math.sign(x),hx:.15,f:{...BLANK,py:-.6}});if(tags)ver(1+i,x,5.2,z+dz+.4,18,1.0)})}
const CUSTOM={
0:(t,u,q)=>{base(1);look(.1-.2*q,4.6,14.0-1.4*q,0,4.0,0,38);act(TI,{z:1.2,aL:PHONE_HI,aR:[-.1,.2,0,-.5],f:{mouth:'smile',px:.1,py:-.9}});ver(0,0,5.5,1.6,1,1.5,pk(t,'UPDATES',0));
 walk(N1,t,-4.2+1.0*u,-1.6,1,BLANK);walk(N2,t,3.8-1.0*u,-2.2,-1,BLANK);ver(1,-4.2+1.0*u,5.2,-1.2,18,1.0);ver(2,3.8-1.0*u,5.2,-1.8,17,1.0);
 if(t<ST[1]-.1){const z=E.back(cl(t/.25));G.BIG=[['PHONE UPDATES',504,1505,60,'#ffc83d',z],['HAPPEN TO YOU',504,1580,58,'#fff',z]]}},
1:(t,u,q)=>{base(1);const pan=E.io(cl((t-at(1,'MINE')+.2)/.5));look(-2.0+2.3*pan,4.4,13.2-.4*q,-2.0+2.2*pan,4.0,0,40);
 act(N1,{x:-3.4,z:.4,ry:.35,hx:.15,f:{...BLANK,py:-.6}});act(N2,{x:-2.0,z:.4,ry:-.2,hx:.15,f:{...BLANK,py:-.6}});ver(1,-3.4,5.2,.8,18,.95);ver(2,-2.0,5.2,.8,18,.95);
 act(TI,{x:.8,z:1.2,ry:-.25,aL:PHONE_HI,aR:[-.1,.2,0,-.5],f:{mouth:'smile',px:-.2,py:-.8}});ver(0,.8,5.5,1.6,1,1.4,pk(t,'STILL',1))},
2:(t,u,q)=>{const a=at(2,'TWO'),v=t<a?1:2,g=sp(t,at(2,'ANTENNA')-.3);base(v);look(.2,4.5,10.8-.6*q,0,4.0,1.2,36);ANT.scale.set(1,v>=2?Math.max(.05,g):0,1);
 act(TI,{z:1.2,ry:.1,aL:PHONE_HI,aR:[-1.4,.2,0,-1.0],hx:-.1,f:v>=2?{eye:1.15,mouth:'scared',brow:-16,py:-.9}:{mouth:'flat',py:-.9}});PH.scr.material.color.set(t<a?'#5fe3e0':'#ffc83d');ver(0,0,5.9,1.4,v,1.2,pk(t,'TWO',2));
 if(t>a)chips(t,a,0,5.6,1.4,['#7ff6ff','#ffc83d'],10,2,.7)},
3:(t,u,q)=>{const a=at(3,'NINE'),gk=E.io(cl((t-at(3,'HOODIE'))/.7)),v=t<a?2:9;base(2);grey(gk);look(-.3,4.1,11.6-.5*q,-.4,3.4,0,38);
 act(TI,{x:.6,z:1.2,ry:-.2,aL:PHONE,aR:[-1.6,.6,0,-.8],hx:.2,f:{eye:1.1,mouth:'flat',px:-.4,py:.6,brow:-8}});ver(0,.6,6.0,1.6,v,1.3,pk(t,'NINE',3));
 act(N1,{x:-2.2,z:-.2,ry:.4,hx:.15,f:{...BLANK,py:-.6}});ver(1,-2.2,5.2,.2,18,.95)},
4:(t,u,q)=>{base(18);const x=-2.0+3.0*q;look(0,4.7,14.6-.8*q,0,3.6,0,40);crowd(t,1);
 walk(TI,t,x,1.0,1,{...BLANK,py:-.7},{aL:PHONE});ver(0,x,5.6,1.4,18,1.2,pk(t,'EIGHTEEN',4));
 if(t>at(4,'BEEP')-.2){const k=sp(t,at(4,'BEEP')-.2);G.BIG=[['BEEP',330,1505,64,'#7ff6ff',k],['BEEP',680,1540,64,'#7ff6ff',k*(t>at(4,'BEEP')+.2?1:0)]]}},
5:(t,u,q)=>{base(18);const x=4.8-2.6*q;look(.6,4.4,13.6-.5*q,.6,3.6,0,40);crowd(t,0);act(TI,{x:.3,z:1.0,ry:.2,aL:PHONE,f:{...BLANK,py:-.6}});
 actByte(t,{x,y:2.9,z:1.6,ry:-1.0,s:.85,f:{mouth:'smile',px:-.6,eye:1.05}})},
6:(t,u,q)=>{base(18);look(.2,4.6,14.2-.5*q,0,3.6,0,40);crowd(t,0);act(TI,{x:.3,z:1.0,ry:.2,aL:PHONE,f:{...BLANK,py:-.6}});const bx=2.2,by=3.2,bz=2.4;
 const T=[[-2.4,3.6,-.6],[-1.2,3.6,-2.2],[2.4,3.6,-.4]],k=Math.min(2,Math.floor(cl(u/(ST[7]-ST[6]))*3)),[tx,ty,tz]=T[k];
 actByte(t,{x:bx,y:by,z:bz,ry:Math.atan2(tx-bx,tz-bz)*.6,s:.8,f:{mouth:'flat',px:tx<bx?-.6:.4,eye:1.05,brow:.2}});beam(bx,by+.2,bz+.4,tx,ty,tz);
 if(t>at(6,'UNKNOWN')-.1)tag(1,-2.4,5.3,-.2,'UNKNOWN','#ff4b3a',1.5,pk(t,'UNKNOWN',6));if(k>=1)tag(2,-1.2,5.9,-1.8,'UNKNOWN','#ff4b3a',1.5);if(k>=2)tag(3,2.4,5.3,0,'UNKNOWN','#ff4b3a',1.5)},
7:(t,u,q)=>{base(18);const s=at(7,'UNKNOWN'),bk=E.out(cl((t-s)/.6));look(.6,4.4,12.8-.4*q,.6,3.7,1.0,38);act(TI,{x:-.9,z:1.2,ry:.4,aL:[-.3,.3,0,-.6],f:t>s?{...SAD,px:.7}:{...BLANK,px:.7,eye:1.1}});
 actByte(t,{x:1.6+.8*bk,y:3.0,z:1.8-.4*bk,ry:-.6,s:.85,f:t>s?{mouth:'sad',brow:-.5,eye:1.1,px:-.6}:{mouth:'flat',px:-.6}});beam(1.5+.8*bk,3.2,2.2-.4*bk,-.9,3.9,1.2,t>s?'#ff6a5a':'#7ff6ff');if(t>s)tag(0,-.9,5.8,1.6,'UNKNOWN','#ff4b3a',1.3,pk(t,'UNKNOWN',7))},
8:(t,u,q)=>{base(18);look(.25-.2*q,3.7,8.7-.7*q,0,3.05,1.6,36);actByte(t,{x:0,y:3.1,z:1.6,s:.95,hands:[[-1.5,.3,.7,.6],[1.5,.3,.7,-.6]],f:{open:.95,mouth:'talk',talk:speaking(t,'byte'),px:-.1,brow:-.6,eye:1.1}})},
9:(t,u,q)=>{const a=at(9,'NINE'),b=at(9,'ONE'),v=t<a?18:t<b?9:1;base(v);if(t>=a&&t<b)grey(1-E.io(cl((t-a)/.5)));look(.2,4.5,10.8-.5*q,0,4.0,1.2,36);
 act(TI,{z:1.2,ry:.1,aL:PHONE_HI,aR:[-1.4,.2,0,-1.0],f:v<2?{eye:1.1,mouth:'smile',py:-.9,brow:-8}:{mouth:'flat',py:-.9,brow:-6}});PH.scr.material.color.set(v<2?'#5fe3e0':'#ffc83d');
 ver(0,0,5.9,1.4,v,1.2,t<a?pk(t,'EIGHTEEN',9):t<b?pk(t,'NINE',9):pk(t,'ONE',9));if(t>b)chips(t,b,0,5.6,1.4,['#ff7a1f','#ffc83d'],12,2.2,.8)},
10:(t,u,q)=>{base(1);const s=at(10,'TINO');look(.6,4.4,12.8-.4*q,.6,3.7,1.0,38);act(TI,{x:-.9,z:1.2,ry:.4,aL:[-.3,.3,0,-.6],f:t>s?{...HAPPY,px:.7}:{mouth:'flat',px:.7,eye:1.08}});
 actByte(t,{x:1.6,y:3.0,z:1.6,ry:-.6,s:.85,f:t>s?{mouth:'smile',eye:1.12,px:-.6}:{mouth:'flat',px:-.6}});beam(1.5,3.2,2.0,-.9,3.9,1.2,t>s?'#5ff0a8':'#7ff6ff');if(t>s){tag(0,-.9,5.8,1.6,'TINO ✓','#2bb86a',1.4,pk(t,'TINO',10));chips(t,s,-.9,4.6,1.6,['#5ff0a8','#ffc83d'],12,2.4,.9)}},
11:(t,u,q)=>end11(t,q),end:t=>end11(t,1)};
function end11(t,q){base(1);const h=at(11,'HELD'),hd=t>h-.1;look(.1-.2*q,4.8,15.0-1.2*q,0,4.0,0,40);crowd(t,1,-.4);
 act(TI,{x:-.75,z:1.3,ry:.2,aL:PHONE,aR:hd?[-.5,.6,0,-.3]:[-.1,.2,0,-.5],f:{...HAPPY,py:-.3,px:.3}});ver(0,-.75,5.6,1.7,1,1.3,pk(t,'ONLY',11));
 actByte(t,{x:1.05,y:2.9,z:1.5,ry:-.35,s:.82,hands:[[hd?-1.9:-1.5,hd?-.7:-.1,.7,.6],[1.5,-.1,.7,-.4]],f:{mouth:'smile',eye:1.1,px:-.3,py:-.4}});
 if(hd&&t<NEND+.4)chips(t,h,.1,4.4,2.2,['#ff7a1f','#ffc83d','#7ff6ff'],14,3,1.1);
 if(t>NEND+.1){const z=E.back(cl((t-NEND-.1)/.2));G.BIG=[['A NEW TECH STORY',504,1255,56,'#ffc83d',z],['EVERY DAY',504,1325,56,'#fff',z]]}}
