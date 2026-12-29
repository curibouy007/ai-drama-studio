// t21: every hour on your phone makes your room smaller. ROOM scales in; hours tag over Tino.
function mkTag(){const c=document.createElement('canvas');c.width=512;c.height=360;const x=new THREE.CanvasTexture(c);x.colorSpace=THREE.SRGBColorSpace;const s=new THREE.Sprite(new THREE.SpriteMaterial({map:x,transparent:true,depthWrite:false,toneMapped:false}));S.add(s);return{s,g:c.getContext('2d'),x}}
const TG=[0,1,2,3].map(mkTag);
function tag(i,x,y,z,v,w=2.2,pop=1,lab='ON PHONE',col='#ffffff'){const b=TG[i],g=b.g;b.s.visible=true;b.s.position.set(x,y,z);b.s.scale.set(w*pop,w*.703*pop,1);g.clearRect(0,0,512,360);const dark=col!='#ffffff';
 g.fillStyle='#10151f';g.beginPath();g.roundRect(8,8,496,280,70);g.fill();g.beginPath();g.moveTo(200,280);g.lineTo(256,352);g.lineTo(312,280);g.fill();
 g.fillStyle=col;g.beginPath();g.roundRect(24,24,464,248,56);g.fill();g.beginPath();g.moveTo(222,268);g.lineTo(256,322);g.lineTo(290,268);g.fill();
 g.textAlign='center';g.textBaseline='middle';g.fillStyle=dark?'#fff':'#5a6478';g.font='bold 46px sans-serif';g.fillText(lab,256,72);
 const s=String(v);g.font=(s.length>3?110:150)+'px Bungee';g.lineJoin='round';g.lineWidth=22;g.strokeStyle='#10151f';g.strokeText(s,256,178);g.fillStyle='#fff';g.fillText(s,256,178);b.x.needsUpdate=true}
const hcol=h=>h>=9?'#ff4b3a':h>=5?'#ff9d2e':h>=1?'#ffc83d':'#3ee07a';
function mkN(o,hair){const P=person(o);const m=std(hair,{roughness:.85});for(let i=0;i<70;i++){const a=Math.acos(1-1.1*(i+.5)/70),q=i*2.4,x=Math.sin(a)*Math.cos(q),y=Math.cos(a),z=Math.sin(a)*Math.sin(q);if(z>.3&&y<.55)continue;put(sph(.17,m),x*.6,.6+y*.58,z*.55-.03,P.Hd)}S.add(P.G);return P}
const N1=mkN({skin:'#c98d62',jacket:'#2f7de1',trim:'#1d5fb5',pants:'#2b2f3a',closed:1},'#3a2214'),N2=mkN({skin:'#5e3a24',jacket:'#f2c12e',trim:'#c79a12',pants:'#3a3f52',closed:1},'#120c0a');
const PH=new THREE.Group();{put(rb(.5,.92,.09,.05,std('#141a26',{roughness:.25})),0,0,0,PH);const s=new THREE.Mesh(new THREE.PlaneGeometry(.42,.82),new THREE.MeshBasicMaterial({color:'#5fe3e0'}));put(s,0,0,.05,PH);PH.scr=s;const b=s.clone();b.rotation.y=Math.PI;put(b,0,0,-.05,PH)}put(PH,0,-.42,.16,TI.aL.Hn);
// ball for the street ending
// closing side walls + a door in the back wall
const WM=std('#e8b23a',{roughness:.8,bumpMap:fab,bumpScale:.3}),BMW=std('#fbf7ee',{roughness:.5});const mkW=()=>{const g=new THREE.Group();put(rb(.4,9,11,.05,WM),0,4.5,-1.2,g);put(rb(.5,.5,11,.05,BMW),0,.25,-1.2,g);put(rb(.5,.25,11,.05,BMW),0,5.8,-1.2,g);S.add(g);return g};const WL=mkW(),WR=mkW();
const DOOR=new THREE.Group(),DL=new THREE.Group();{put(rb(1.7,3.7,.14,.05,std('#8a4b2a',{roughness:.6})),.85,1.85,0,DL);put(sph(.12,std('#ffd24a',{metalness:.6,roughness:.3})),1.5,1.8,.12,DL);DOOR.add(DL);put(new THREE.Mesh(new THREE.PlaneGeometry(1.7,3.7),new THREE.MeshBasicMaterial({color:'#fff6d8'})),.85,1.85,-.08,DOOR);put(rb(2.0,.2,.25,.05,BMW),.85,3.8,0,DOOR);for(const x of[-.08,1.78])put(rb(.18,3.8,.25,.05,BMW),x,1.9,0,DOOR);DOOR.position.set(-2.4,0,-3.8);ROOM.add(DOOR)}
const squeeze=s=>{ROOM.position.z=2.4*(1-s);WL.visible=WR.visible=true;const x=.95+6*(s-.3);WL.position.x=-x-.2;WR.position.x=x+.2};
const BALL=sph(.45,std('#ffffff',{roughness:.5}));S.add(BALL);
// charger cable from the wall to the phone
const cm=std('#f4f4f4',{roughness:.4});let CB=null;const wire=(a,b,sag)=>{const m=[(a[0]+b[0])/2,(a[1]+b[1])/2-sag,(a[2]+b[2])/2+.3];CB=new THREE.Mesh(new THREE.TubeGeometry(new THREE.QuadraticBezierCurve3(new THREE.Vector3(...a),new THREE.Vector3(...m),new THREE.Vector3(...b)),40,.05,8),cm);S.add(CB)};
const v3=new THREE.Vector3(),pos=o=>{S.updateMatrixWorld(true);o.getWorldPosition(v3);return[v3.x,v3.y,v3.z]};
ROOM.children.forEach(o=>{if(Math.abs(o.position.x+1.5)<.01&&Math.abs(o.position.y-5.4)<.01)o.visible=false});// old-show $20 poster off
const base=(street,sunI=2.9,tint)=>{if(CB){S.remove(CB);CB.geometry.dispose();CB=null}TG.forEach(b=>b.s.visible=false);N1.G.visible=N2.G.visible=false;BALL.visible=false;PH.visible=true;PH.scr.material.color.set('#5fe3e0');ROOM.scale.set(1,1,1);ROOM.position.z=0;WL.visible=WR.visible=false;DL.rotation.y=0;setRoom(!street);TAPE.forEach(o=>o.visible=false);sun.intensity=sunI;BY.tip.material.emissiveIntensity=.8;G.TINT=tint||null};
const run=(t,f=13,k=1)=>({lL:[-.25+1.0*k*Math.sin(t*f),.75+.6*k*Math.cos(t*f)],lR:[-.25-1.0*k*Math.sin(t*f),.75-.6*k*Math.cos(t*f)],aL:[-.9*k*Math.sin(t*f)-.2,.15,0,-1.5],aR:[.9*k*Math.sin(t*f)-.2,.15,0,-1.5],y:.22*k*Math.abs(Math.sin(t*f))});
const HAPPY={mouth:'happy',brow:-14,eye:1.06},GLUED={mouth:'flat',px:.3,py:.7,open:.7,brow:4};
const PHONE=[-1.15,-.1,0,-1.15];
const at=(n,w)=>{const a=ST[n],b=ST[n+1]??NEND;return(WORDS.find(k=>k[0]>=a-.01&&k[0]<b&&k[2].replace(/[^A-Z]/g,'')==w)||[a])[0]};
// room size over time: 1 -> .82 (one hour) -> .5 (five) -> .3 (nine) -> back to 1
const roomS=t=>{const k=(w,n,d=.5)=>E.io(cl((t-at(n,w)+.1)/d));let s=1-.28*k('ONE',1)-.22*k('FIVE',2)-.15*k('NINE',3);s+= .65*k('WALLS',6,.8);return s};
const hours=t=>t<at(1,'ONE')?0:t<at(2,'FIVE')?1:t<at(3,'NINE')?5:9;
const glow=s=>{G.TINT='rgba(40,200,255,'+(.10*(1-s))+')'};
const CUSTOM={
0:(t,u,q)=>{base(0,2.4);const s=1-.12*E.io(cl((t-at(0,'SMALLER'))/.5));squeeze(s);look(.3-.3*q,4.0,13.0-1.0*q,0,3.4,0,38);act(TI,{x:-.4,z:1.3,ry:.2,aL:PHONE,hx:.3,f:GLUED});actByte(t,{x:1.9,y:3.4,z:1.2,ry:-.4,s:.8,f:{mouth:'flat',brow:.3,px:-.6}});tag(0,-.4,5.7,1.3,(t<1.2?0:1)+'H',2.0,1,'ON PHONE',hcol(t<1.2?0:1));
 if(t<ST[1]-.1){const z=E.back(cl(t/.25));G.BIG=[['EVERY HOUR ON YOUR PHONE',504,1505,50,'#ffc83d',z],['SHRINKS YOUR ROOM',504,1580,58,'#fff',z]]}},
1:(t,u,q)=>{base(0,2.4);const s=roomS(t);squeeze(s);look(0,4.0,13.6-.6*q,0,3.4,0,40);act(TI,{x:-.4,z:1.3,ry:.2,aL:PHONE,hx:.3,f:GLUED});const h=hours(t);tag(0,-.4,5.7,1.3,h+'H',2.0,1+.18*Math.exp(-5*Math.max(0,t-at(1,'ONE'))),'ON PHONE',hcol(h));glow(s)},
2:(t,u,q)=>{base(0,2.2);const s=roomS(t);squeeze(s);const k=E.io(cl((t-at(2,'TOUCH'))/.4));look(0,3.8,11.4-.6*q,0,3.5,0,38);act(TI,{x:0,z:.4,ry:0,aL:[-1.15+(-.4)*k,-.1+1.2*k,0,-1.15*(1-k)],aR:[-.05-.4*k,.13+1.2*k,0,-.3*(1-k)],f:k>.5?{eye:1.2,mouth:'scared',brow:-16}:GLUED});const h=hours(t);tag(0,0,5.7,.4,h+'H',2.0,1+.18*Math.exp(-5*Math.max(0,t-at(2,'FIVE'))),'ON PHONE',hcol(h));glow(s)},
3:(t,u,q)=>{base(0,2.0);const s=roomS(t);squeeze(s);look(1.2,4.2,10.6-.6*q,.7,3.3,0,38);act(TI,{x:-.2,z:.3,ry:.15,aL:PHONE,hx:.3,f:GLUED});const sq=E.io(cl((t-at(3,'SQUEEZED'))/.4));actByte(t,{x:1.6-.6*sq,y:3.0-.8*sq,z:.2,ry:-.5,rz:.3*sq,s:.8-.25*sq,f:{mouth:'sad',brow:-.5,eye:1.12,px:-.6}});const h=hours(t);tag(0,-.2,5.7,.3,h+'H',1.9,1+.18*Math.exp(-5*Math.max(0,t-at(3,'NINE'))),'ON PHONE',hcol(h));glow(s);if(t>at(3,'SQUEEZED'))smoke(t,at(3,'SQUEEZED'),1.3,2.2,0,{n:6,r:.8,s:.5,life:.5,white:1})},
4:(t,u,q)=>{base(0,2.0);squeeze(.35);glow(.35);const p=at(4,'PULLED'),k=E.back(cl((t-p)/.3));look(.4,3.7,11.0-.5*q,.3,3.0,0,38);act(TI,{x:-.2,z:.3,ry:.15,aL:PHONE,hx:.3,f:t>p+.2?{eye:1.2,mouth:'scared',brow:-16,px:.3}:GLUED});
 actByte(t,{x:1.0,y:2.0,z:.2,ry:-.6,rz:.3,s:.5,hands:[[-1.6-.6*k,-1.0+.6*k,.4,.6],[1.4,-.6,.5,-.3]],f:{mouth:'flat',brow:.6,px:-.6,col:'#7ff6ff'}});
 const ph=pos(PH);if(t<p+.1)wire([1.1,.5,-.9],ph,.4);else{wire([1.1-.5*k,.5+.8*k,-.6],[.4-.2*k,1.2+.4*k,0],.3);PH.scr.material.color.set('#1b2130')}if(t>p)chips(t,p,.5,1.4,.2,['#ffffff','#7ff6ff'],10,2,.5);tag(0,-.2,5.4,.3,'9H',1.8,1,'ON PHONE',hcol(9))},
5:(t,u,q)=>{base(0,2.0);squeeze(.35);glow(.35);PH.scr.material.color.set('#1b2130');look(.4,3.6,6.4-.4*q,.5,3.3,0,36);actByte(t,{x:.6,y:3.3,z:.6,ry:-.2,s:.62,hands:[[-1.35,.2,.9,.4],[1.35,-.4,.7,-.3]],f:{open:.95,mouth:'talk',talk:speaking(t,'byte'),px:-.3,py:-.2}})},
6:(t,u,q)=>{base(0,2.0);const s=roomS(t);squeeze(s);glow(s);PH.scr.material.color.set('#1b2130');const up=E.io(cl((t-at(6,'UP'))/.35));look(0,4.1,13.6-.6*q,0,3.4,0,38);
 act(TI,{x:-.6,z:1.2,ry:.25,hx:.3*(1-up)-.15*up,aL:[-1.15+.9*up,-.1,0,-1.15*(1-up)],f:up>.5?{eye:1.15,mouth:'smile',px:.6,py:-.4,brow:-10}:GLUED});actByte(t,{x:1.4,y:3.2+.4*E.io(cl((t-at(6,'WALLS'))/.6)),z:1.0,ry:-.4,s:.55+.3*E.io(cl((t-at(6,'WALLS'))/.6)),f:{mouth:'smile',px:-.6}});
 const h=t<at(6,'WALLS')?9:0;tag(0,-.6,5.7,1.2,h?'9H':'OFF',1.9,1+.2*Math.exp(-5*Math.max(0,t-at(6,'WALLS'))),h?'ON PHONE':'PHONE',hcol(h));if(t>at(6,'WALLS'))chips(t,at(6,'WALLS'),0,5,0,['#ffc83d','#7ff6ff','#fff'],18,4,1)},
7:(t,u,q)=>{base(0,2.6);PH.scr.material.color.set('#1b2130');const o=E.io(cl((t-at(7,'OPENED')+.05)/.45));DL.rotation.y=-1.7*o;look(-.4,3.6,9.5-1.4*q,-1.4,2.6,-3,38);act(TI,{x:.4,z:.8,ry:-2.6,aL:[-.2,.12],f:{...HAPPY,px:.5}});actByte(t,{x:-.9,y:2.6,z:-2.6,ry:.4,s:.7,hands:[[-1.5,-.1,.6,.3],[1.6,.4,.3,-.3]],f:{mouth:'smile',px:.6}});
 const w=cl((t-(ST[8]-.35))/.35);if(w>0)G.TINT='rgba(255,246,210,'+(.9*w)+')'},
8:(t,u,q)=>{end8(t,q)},end:(t)=>end8(t,1)};
function end8(t,q){base(1,3.0);look(-.2+.4*q,3.9,13.6-1.0*q,0,3.2,0,38);const f=at(8,'SAVED'),w=E.io(cl((t-ST[8])/.9));const fl=cl(1-(t-ST[8])/.25);if(fl>0)G.TINT='rgba(255,246,210,'+(.9*fl)+')';
 const k=t*1.6;BALL.visible=true;BALL.position.set(.4+2.2*Math.sin(k),.45+1.6*Math.abs(Math.sin(k*2)),-1.0);
 act(N1,{x:2.6,z:-1.2,ry:-1.0,...(t<f?run(t,9,.5):{}),aL:t>f?[-2.4,.4,0,-.5]:undefined,f:{mouth:'happy',px:-.6}});act(N2,{x:-1.6,z:-1.6,ry:.9,...(t<f?run(t+1,9,.5):{}),aR:t>f?[-2.4,.4,0,-.5]:undefined,f:{mouth:'happy',px:.6}});
 act(TI,{x:-.4+.8*w,z:1.6,ry:-.2,...(w<1?run(t,8,.5):{}),aL:[-.2,.12],aR:t>f?[-2.6+.2*Math.sin(t*9),.4,0,-.5]:undefined,f:{...HAPPY,px:.2}});PH.visible=false;
 actByte(t,{x:-1.6,y:3.4,z:2.0,s:.7,f:{mouth:'smile',eye:1.1}});tag(0,.4,5.8,1.6,'OFF',1.7,1,'PHONE',hcol(0));
 if(t>f)chips(t,f,.4,4.5,1,['#ffc83d','#3ee07a','#7ff6ff','#ff7a5c'],22,4,1.2);
 if(t>NEND+.1){const z=E.back(cl((t-NEND-.1)/.2));G.BIG=[['A NEW TECH STORY',504,1255,56,'#ffc83d',z],['EVERY DAY',504,1325,56,'#fff',z]]}}
