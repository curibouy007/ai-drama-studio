// t25: every notification you ignore ties a red balloon to you. Unread badge over the head, balloons lift him.
function mkTag(w=512,h=300){const c=document.createElement('canvas');c.width=w;c.height=h;const x=new THREE.CanvasTexture(c);x.colorSpace=THREE.SRGBColorSpace;const s=new THREE.Sprite(new THREE.SpriteMaterial({map:x,transparent:true,depthWrite:false,toneMapped:false}));S.add(s);return{s,g:c.getContext('2d'),x}}
const TG=[0,1].map(()=>mkTag());
function badge(i,x,y,z,n,w=2.0,pop=1){const b=TG[i],g=b.g,v=Math.max(0,Math.round(n)),s=v>999?'999+':String(v);b.s.visible=true;b.s.position.set(x,y,z);b.s.scale.set(w*pop,w*.586*pop,1);g.clearRect(0,0,512,300);
 g.fillStyle='#10151f';g.beginPath();g.roundRect(8,20,496,260,120);g.fill();g.fillStyle=v?'#ff3b3b':'#3ee07a';g.beginPath();g.roundRect(24,36,464,228,104);g.fill();g.textAlign='center';g.textBaseline='middle';
 g.fillStyle='#fff';g.font='bold 40px sans-serif';g.fillText(v?'UNREAD':'ALL READ',256,82);g.font=(s.length>3?'100px':'118px')+' Bungee';g.lineJoin='round';g.lineWidth=14;g.strokeStyle='#8a1010';if(v)g.strokeText(s,256,178);g.fillText(s,256,178);b.x.needsUpdate=true}
const CARDS=[0,1,2,3].map(()=>mkTag(512,170)),CT=['hi','hi :)','you ok?','hi again'];
CARDS.forEach((c,i)=>{const g=c.g;g.fillStyle='#10151f';g.beginPath();g.roundRect(6,6,500,158,40);g.fill();g.fillStyle='#fff';g.beginPath();g.roundRect(18,18,476,134,30);g.fill();g.fillStyle='#13bfb0';g.beginPath();g.arc(88,85,46,0,7);g.fill();g.fillStyle='#071a2c';g.beginPath();g.roundRect(58,62,60,44,16);g.fill();g.fillStyle='#7ff6ff';g.fillRect(72,74,10,16);g.fillRect(94,74,10,16);
 g.textAlign='left';g.textBaseline='middle';g.fillStyle='#5a6478';g.font='bold 34px sans-serif';g.fillText('BYTE',152,56);g.fillStyle='#10151f';g.font='bold 52px sans-serif';g.fillText(CT[i],152,112);c.x.needsUpdate=true});
const BMt=std('#ff3b3b',{roughness:.22,envMapIntensity:1.3}),BAL=[];for(let i=0;i<36;i++){const m=sph(.42,BMt);m.scale.set(1,1.18,1);S.add(m);const kn=put(new THREE.Mesh(new THREE.ConeGeometry(.08,.14,8),BMt),0,-.52,0,m);kn.rotation.x=Math.PI;
 const l=new THREE.Line(new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(),new THREE.Vector3()]),new THREE.LineBasicMaterial({color:'#f2f2f2'}));S.add(l);BAL.push({m,l})}
ROOM.children.forEach(o=>{if(Math.abs(o.position.x+1.5)<.01&&Math.abs(o.position.y-5.4)<.01)o.visible=false});
const nOf=c=>c<=0?0:Math.min(36,Math.ceil(1+35*Math.log10(Math.max(1,c))/3));
function balloons(n,x,y,z,t,sw=1){for(let i=0;i<36;i++){const B=BAL[i],on=i<n;B.m.visible=B.l.visible=on;if(!on)continue;const a=i*2.39996,r=.25+.36*Math.sqrt(i),px=x+Math.cos(a)*r*.95+.12*Math.sin(t*1.7+i)*sw,py=y+6.0+.3*Math.sqrt(i)+.12*Math.sin(t*2.1+i*1.3)*sw,pz=z-.7+Math.sin(a)*r*.5;
 B.m.position.set(px,py,pz);const p=B.l.geometry.attributes.position;p.setXYZ(0,x,y+3.45,z-.35);p.setXYZ(1,px,py-.55,pz);p.needsUpdate=true}}
function mkN(o,hair){const P=person(o);const m=std(hair,{roughness:.85});for(let i=0;i<70;i++){const a=Math.acos(1-1.1*(i+.5)/70),q=i*2.4,x=Math.sin(a)*Math.cos(q),y=Math.cos(a),z=Math.sin(a)*Math.sin(q);if(z>.3&&y<.55)continue;put(sph(.17,m),x*.6,.6+y*.58,z*.55-.03,P.Hd)}S.add(P.G);return P}
const N1=mkN({skin:'#c98d62',jacket:'#4a7bd9',trim:'#2f58a8',pants:'#2b2f3a',closed:1},'#5a2f1a'),N2=mkN({skin:'#6e4128',jacket:'#f2b51f',trim:'#c48c0a',pants:'#3b4f6a',closed:1},'#14100e');
const PH=new THREE.Group();{put(rb(.5,.92,.09,.05,std('#141a26',{roughness:.25})),0,0,0,PH);const s=new THREE.Mesh(new THREE.PlaneGeometry(.42,.82),new THREE.MeshBasicMaterial({color:'#5fe3e0'}));put(s,0,0,.05,PH);PH.scr=s;const b=s.clone();b.rotation.y=Math.PI;put(b,0,0,-.05,PH)}put(PH,0,-.42,.16,TI.aL.Hn);
const base=(street,sunI=2.9,tint)=>{TG.forEach(b=>b.s.visible=false);CARDS.forEach(c=>c.s.visible=false);BAL.forEach(B=>B.m.visible=B.l.visible=false);N1.G.visible=N2.G.visible=false;PH.visible=true;PH.scr.material.color.set('#5fe3e0');setRoom(!street);TAPE.forEach(o=>o.visible=false);sun.intensity=sunI;BY.tip.material.emissiveIntensity=.8;G.TINT=tint||null};
const HAPPY={mouth:'happy',brow:-14,eye:1.06},SIT={squat:1.52,lL:[-1.45,.25],lR:[-1.35,.12]};
const PHONE=[-1.15,-.1,0,-1.15],PHONE_HI=[-1.75,-.2,0,-1.1],DANGLE={lL:[.15,.35],lR:[-.1,.5]};
const at=(n,w)=>{const a=ST[n],b=ST[n+1]??NEND;return(WORDS.find(k=>k[0]>=a-.01&&k[0]<b&&k[2].replace(/[^A-Z]/g,'')==w)||[a])[0]};
const pk=(t,w,n)=>1+.2*Math.exp(-6*Math.max(0,t-at(n,w)));
const buzz=(t,t0)=>t>t0&&t<t0+.35?.05*Math.sin(t*70):0;
const CUSTOM={
0:(t,u,q)=>{base(0);const ig=at(0,'IGNORE'),c=1;look(.1-.2*q,4.6,14.0-1.2*q,0,4.4,0,38);act(TI,{z:1.2,ry:.1,aL:PHONE,aR:[-.1,.2,0,-.5],hz:buzz(t,ig-.3),f:{mouth:'flat',px:-.5,py:.3,brow:8}});
 PH.scr.material.color.set(Math.sin(t*14)>0&&t<ig+.6?'#ffffff':'#5fe3e0');balloons(nOf(c),0,0,1.2,t);badge(0,-1.3,6.4,1.2,c,1.6,pk(t,'IGNORE',0));
 if(t<ST[1]-.1){const z=E.back(cl(t/.25));G.BIG=[['EVERY NOTIFICATION YOU IGNORE',504,1505,44,'#ffc83d',z],['TIES A BALLOON TO YOU',504,1575,54,'#fff',z]]}},
1:(t,u,q)=>{base(0);const a=at(1,'NINE'),b=at(1,'NINETY'),c=t<a?1:t<b?9:99;look(.1,4.8,14.6-.6*q,0,4.8,0,38);act(TI,{z:1.2,ry:.1,aL:PHONE,aR:[-.3,.4,0,-.6],hz:buzz(t,a)+buzz(t,b),f:{eye:1.1,mouth:c>50?'scared':'flat',px:.3,py:-.6,brow:-10}});
 balloons(nOf(c),0,0,1.2,t);badge(0,-1.35,6.2,1.2,c,1.6,pk(t,c==99?'NINETY':c==9?'NINE':'ONE',1))},
2:(t,u,q)=>{base(0);const f=at(2,'FEET'),L=1.4*E.io(cl((t-f)/1.2)),c=Math.round(99+101*cl(u/.6));look(.2,5.0+.6*L,14.4-.5*q,0,4.8+L*.8,0,38);
 act(TI,{y:L,z:1.2,ry:.1,aL:PHONE,aR:[-.4,.5,0,-.6],...(L>.05?DANGLE:{}),f:{eye:1.15,mouth:'scared',brow:-18,tilt:-24,px:.2,py:.6}});balloons(nOf(c),0,L,1.2,t);badge(0,-1.35,6.2+L,1.2,c,1.6)},
3:(t,u,q)=>{base(1);const c=Math.round(200+300*cl(u/.8)),L=6.5+.6*q,x=-.6+1.0*q;look(x+1.2,6.0,16.5-.6*q,x,10.2,0,42);act(TI,{x,y:L,z:1.2,ry:.25,aL:PHONE,aR:[-.6,.6,0,-.4],...DANGLE,hz:.05*Math.sin(t*2),f:{eye:1.15,mouth:'scared',brow:-18,tilt:-24,py:.8}});
 balloons(nOf(c),x,L,1.2,t);badge(0,x-1.6,L+4.6,1.2,c,1.6);act(N1,{x:-2.6,z:4.4,ry:.4,hx:-.5,aR:[-2.6,.3,0,-.2],f:{eye:1.15,mouth:'scared',py:-1}});act(N2,{x:1.8,z:4.6,ry:-.5,hx:-.5,aL:[-2.4,.4,0,-.3],f:{eye:1.15,mouth:'happy',py:-1}})},
4:(t,u,q)=>{base(1);const bz=at(4,'BUZZ'),L=7.1,c=t<bz?500:501;look(.5,9.0,16.0-.6*q,.4,11.0,1.2,38);act(TI,{x:.4,y:L,z:1.2,ry:.05,aL:PHONE_HI,aR:[-.6,.6,0,-.4],...DANGLE,hz:buzz(t,bz),f:t>at(4,'ROBOT')?{eye:1.15,mouth:'smile',px:-.2,py:-.6,brow:-10}:{eye:1.1,mouth:'flat',py:-.6,brow:6}});
 PH.scr.material.color.set(t>bz?'#ffffff':'#5fe3e0');balloons(nOf(c),.4,L,1.2,t);badge(0,-1.3,L+4.6,1.2,c,1.5,t>bz?pk(t,'BUZZ',4):1)},
5:(t,u,q)=>{base(1);look(-.2,2.0,8.8-.3*q,0,3.6,1.4,40);actByte(t,{x:0,y:3.0,z:1.4,s:.9,hands:[[-1.5,.4,.7,.6],[1.5,.4,.7,-.6]],f:{open:.95,mouth:'talk',talk:speaking(t,'byte'),py:-1,px:0}});
 for(let i=0;i<5;i++){const B=BAL[i];B.m.visible=true;B.m.position.set(-1.6+i*.8+.1*Math.sin(t+i),11.5+.4*Math.sin(i*2),-2)}},
6:(t,u,q)=>{base(1);const L=7.1,c=Math.round(501-260*cl(u/(ST[7]-ST[6])));look(.5,9.0,15.6-.4*q,.4,11.0,1.2,38);act(TI,{x:.4,y:L,z:1.2,ry:.05,aL:PHONE_HI,aR:[-1.3,.1,0,-1.3],...DANGLE,f:{mouth:'smile',px:-.2,py:-.6,brow:-6}});
 PH.scr.material.color.set(Math.sin(t*20)>0?'#ffffff':'#bff');balloons(nOf(c),.4,L,1.2,t);badge(0,-1.3,L+4.6,1.2,c,1.5)},
7:(t,u,q)=>{base(1);const p=[at(7,'POP'),ST[7]+(ST[8]-ST[7])*.38,ST[7]+(ST[8]-ST[7])*.7],k=t<p[0]?0:t<p[1]?1:t<p[2]?2:3,c=[240,120,20,0][k],fall=E.in(cl((t-p[2])/(ST[8]-p[2]+.3))),L=7.1-6*fall;
 look(.5,8.6-4.4*fall,15.6-2.5*fall,.4,10.6-6.2*fall,1.2,40);act(TI,{x:.4,y:L,z:1.2,ry:.05,aL:[-2.6,.6,0,-.3],aR:[-2.6,.6,0,-.3],...DANGLE,f:{eye:1.2,mouth:'scared',brow:-20,tilt:-30,py:-.4}});PH.visible=false;
 balloons(nOf(c),.4,L,1.2,t);badge(0,-1.95,4.0+L,1.2,c,1.5,1+.15*Math.exp(-6*Math.max(0,t-p[Math.max(0,k-1)])));for(const pp of p)chips(t,pp,.4,L+7,.5,['#ff3b3b','#ff8a7a','#fff'],12,4,.7)},
8:(t,u,q)=>{base(1);const ld=ST[8]+.15,sq=Math.exp(-6*Math.max(0,t-ld))*Math.sin(Math.max(0,t-ld)*24);look(.2,3.8,11.4-.6*q,0,3.4,1.2,38);shake(t,ld,.35,.06);
 actByte(t,{x:0,y:1.6,z:1.2,s:.9,hands:[[-1.35,.95,.6,.7],[1.35,.95,.6,-.7]],f:{mouth:'smile',eye:1.0,brow:-.2,open:.7}});BY.G.scale.set(.9*(1+.18*sq),.9*(1-.22*sq),.9*(1+.18*sq));
 act(TI,{x:0,y:1.75,z:1.9,ry:0,...SIT,aL:[-1.9,.5,0,-.6],aR:[-1.9,.5,0,-.6],f:{...HAPPY,eye:1.15,py:.4}});PH.visible=false;badge(0,-1.3,6.4,1.2,0,1.5,pk(t,'AND',8));chips(t,ld,0,3.6,1.6,['#ffc83d','#7ff6ff','#ff3b3b'],18,3,1)},
9:(t,u,q)=>{base(0);look(.1,3.8,13.0-.7*q,0,3.6,0,38);act(TI,{x:-.9,z:1.2,...SIT,ry:.3,aL:PHONE,aR:[-.3,.3,0,-.6],f:{mouth:t>at(9,'HI')-.1?'happy':'smile',px:.2,py:.6,brow:-8}});actByte(t,{x:1.1,y:2.7,z:1.4,ry:-.4,s:.85,f:{mouth:'smile',px:-.4,eye:1.05}});
 CARDS.forEach((c,i)=>{const t0=ST[9]+.2+i*.45,a=E.back(cl((t-t0)/.3));if(a<=0)return;c.s.visible=true;c.s.position.set((i%2?1:-1)*.55+.1,5.0+i*.8+.1*Math.sin(t*2+i),.6);c.s.scale.set(2.0*a,2.0*.332*a,1)})},
10:(t,u,q)=>end10(t,q),end:t=>end10(t,1)};
function end10(t,q){base(0);const bz=ST[10]+.15,rd=at(10,'READ')+.05,c=t>bz&&t<rd?1:0;look(.1,3.6,12.8-.8*q,0,3.3,0,38);
 act(TI,{x:-.9,z:1.2,...SIT,ry:.3,aL:PHONE_HI,aR:t>rd&&t<rd+.3?[-1.4,.1,0,-1.2]:[-.3,.3,0,-.6],hz:buzz(t,bz),f:t>rd?{...HAPPY,px:.6}:{mouth:'smile',px:.2,py:-.4}});PH.scr.material.color.set(c?'#ffffff':'#5fe3e0');
 actByte(t,{x:1.1,y:2.7+(t>rd?.25*E.back(cl((t-rd)/.3)):0),z:1.4,ry:-.4,s:.85,f:{mouth:'smile',px:-.5,eye:t>rd?1.12:1}});balloons(c,-.9,-1.5,1.2,t);badge(0,-.9,5.3,1.2,c,1.5,pk(t,c?'NOW':'READ',10));
 if(t>NEND+.1){const z=E.back(cl((t-NEND-.1)/.2));G.BIG=[['A NEW TECH STORY',504,1255,56,'#ffc83d',z],['EVERY DAY',504,1325,56,'#fff',z]]}}
