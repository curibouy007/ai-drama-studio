// FIGHT 1, round of 16: Granny Thunder vs Big Biscuit
const D=Math.round((NEND+.02)*10)/10;const {granny:A,biscuit:B}=F;const wd=(n,w)=>WORDS.find(x=>x[0]>=ST[n]-.01&&x[2].startsWith(w))[0];
const ry=.95;const g0=t=>GUARD(t,2),b0=t=>GUARD(t*.8,0);
const JABR={aR:[-1.62,.08,.25,-.05],turn:.5,lean:.3},JABL={aL:[-1.62,.08,-.25,-.05],turn:-.5,lean:.3};
const S1=ST[3]+.25,S2=EN[3]+.3,HIT=wd(5,'YOU'),BACK=ST[7]-.1,PUNCH=EN[7]+.12,FALL=EN[8]+.05,FLOOR=FALL+.45;
const jab=(t,t0)=>{const a=t-t0;return a<-.16?0:a<0?E.in((a+.16)/.16):a<.1?1:Math.max(0,1-(a-.1)/.25)};
function setup(t){hideF();light();bend(0);STS.forEach(m=>m.visible=false);B.hat.visible=true;B.hat.position.set(0,0,0);B.hat.rotation.set(0,0,0);
 const hb=t<PUNCH?1:Math.max(0,1-(t-PUNCH)/.25),hg=t<HIT?1:mix(1,.18,cl((t-HIT)/.25));bars(['BIG BISCUIT',hb,hb>.3?'#ff5a3a':'#ffd23e'],['GRANNY THUNDER',hg,hg>.3?'#a35bff':'#ffd23e']);
 const fb=x=>say('biscuit',t,{...FIERCE,...x}),fg=x=>say('granny',t,{mouth:'smile',...x});
 // 0: face to face, then his face, then hers
 if(t<ST[1]-.08){const c=t>wd(0,'I')-.05;act(B,{x:-1.25,ry,...b0(t),hx:c?.1:.42,hy:-.1,f:fb({tilt:c?-10:14,brow:c?-34:4,eye:c?1.1:1,py:.5})});act(A,{x:1.35,z:.1,ry:-ry,...g0(t),hx:-.42,f:fg({open:blink(t,[.7])})});
  if(!c)look(.0,2.6,13.6-.6*t,.0,3.35,0,40);else{look(.3,4.9,7.0,-1.0,5.2,.1,40);act(B,{x:-1.25,ry:.45,...b0(t),aL:[-.35,.5,0,-1.2],aR:[-.35,.5,0,-1.2],hx:.05,f:fb({tilt:-10,brow:-34,eye:1.1})})};if(c){A.G.visible=false}return}
 if(t<ST[2]-.12){act(A,{x:0,ry:-.25,...g0(t),hz:.1+.05*Math.sin(t*6),f:fg({brow:-8,open:blink(t,[ST[1]+.9]),mouth:'happy'})});look(-.2,3.7,4.9-.25*(t-ST[1]),0,3.35,0,38);return}
 if(t<ST[3]-.12){const a=cl((t-wd(2,'FIGHT'))/.3);act(B,{x:-1.7+.35*a,ry,...b0(t*1.3),f:FIERCE});act(A,{x:1.7-.35*a,ry:-ry,...g0(t*1.3),f:{...FIERCE,mouth:'smile'}});look(0,3.0,13.8-1.2*E.io(cl((t-ST[2])/1.2)),0,3.3,0,40);
  if(t>=ST[2]&&t<wd(2,'FIGHT'))G.BIG=[['ROUND 1',W/2,620,150,'#fff',.8+.2*E.back(cl((t-ST[2])/.12))]];if(a>0)G.BIG=[['FIGHT!',W/2,620,190,'#ffd23e',.7+.3*E.back(cl(a))]];return}
 // 3-4: he swings, she ducks and steps aside
 if(t<HIT-.32){const p=jab(t,S1),q=jab(t,S2);let b=b0(t);b=pose(b,JABR,p);b=pose(b,JABL,q);const s=t>ST[4]-.15;
  if(!s){const dk=Math.max(jab(t,S1+.02),0),sd=E.io(cl((t-S2+.2)/.18))*(1-cl((t-S2-.3)/.25));act(B,{x:-1.3+.35*Math.max(p,q),ry,...b,f:fb({mouth:p+q>.4?'happy':'flat'})});act(A,{x:1.25,z:1.3*sd,ry:-ry,...pose(g0(t),{squat:.95,lean:.55,lL:[-1.1,1.6],lR:[-1.0,1.6]},dk),hz:.2*sd,f:fg({px:-.3})});look(.4,3.2,12.8,.1,3.2,0,40);POW('WHIFF',W/2+230,640,t,S1,'#fff',84);POW('WHIFF',W/2+230,600,t,S2,'#fff',84)}
  else{act(A,{x:.55,z:1.2,ry:-.35,...g0(t),...{aR:[-.62,.2,0,-2.35]},hz:.12,hx:-.05,f:fg({open:.6,brow:-14})});act(B,{x:-1.9,z:-1.6,ry:.7,...b0(t*2),f:{mouth:'flat',tilt:30,brow:16,px:.4}});look(.5,3.7,5.9-.3*(t-ST[4]),.3,3.4,.6,40)}return}
 // 5: he lands one
 if(t<HIT+.22){const p=jab(t,HIT),k=cl((t-HIT)/.22);act(B,{x:-1.1+.5*p,ry,...pose(b0(t),{aR:[-1.35,.1,.3,-.05],turn:.7,lean:.45},p),f:fb({mouth:'happy'})});act(A,{x:1.25+2.6*k,y:1.3*k,ry:-ry,rx:-.7*k,...pose(g0(t),{aL:[-1.2,1.1,0,-.3],aR:[-1.2,1.1,0,-.3]},k*3),f:t<HIT?fg({}):{mouth:'scared',eye:1.2,pupil:.6}});look(.3,3.1,12.6,.1+.9*k,3.2,0,40);if(t>HIT){shake(t,HIT,.25,.25);const[x,y]=pr(1.4,3.4,.3);POW('THUMP',x,y-40,t,HIT,'#ffd23e',150);if(t<HIT+.07)G.FLASH=.7}return}
 // 6: into the ropes, stretch, hang there
 if(t<BACK+.32){const u=cl((t-HIT-.22)/.28),r=t<BACK?Math.min(1,u)*(1+.08*Math.sin((t-HIT)*9)*Math.exp(-(t-HIT)*.8)):1-E.in(cl((t-BACK)/.2)),b=1.5*(u<.5?0:(u-.5)*2)*r+(t>ST[7]-.45&&t<BACK?.35*cl((t-ST[7]+.45)/.35):0);const x=t<BACK?mix(3.2,7.0,E.out(u))+b:7.0+b-4.2*E.in(cl((t-BACK)/.32));bend(b,0);const an=t>ST[7]-.3;
  act(A,{x,y:1.55+.1*Math.sin(t*3),ry:-1.35,rx:-.35+(t>BACK?1.5*cl((t-BACK)/.2):0),...g0(0),aL:[-.4,1.5,0,-.3],aR:[-.4,1.5,0,-.3],lL:[-.5,.6],lR:[-.2,.5],f:an?{...FIERCE,mouth:'happy',px:-.4}:{mouth:'scared',eye:1.15,pupil:.65}});act(B,{x:-1.2,ry,...b0(t),aL:[-2.6,.5,0,-.4],aR:[-2.6,.5,0,-.4],f:fb({mouth:'happy',open:.15})});{const q=E.io(cl((t-BACK)/.32));look(mix(3.7,2.4,q),3.9,8.8,mix(8.2,4.2,q),3.6,0,44)};if(b>1.3&&u<1)shake(t,HIT+.4,.3,.12);return}
 // 7: she comes back as a rocket, slow motion, hit
 if(t<PUNCH+.9){const s=BACK+.32,k=cl((t-s)/(PUNCH-s)),q=t-PUNCH,x=mix(6.2,.62,k<.55?k*1.3:.715+(k-.55)*.633);
  if(q<0){act(B,{x:-1.6,ry,...b0(t*.5),...(k>.4?{aL:[-1.6,.9,0,-1.2],aR:[-1.6,.9,0,-1.2]}:{}),f:k>.35?{...SCARED}:{...FIERCE,mouth:'happy'}});act(A,{x:x+.75,y:2.35,ry:-1.45,rx:1.2,aL:[-3.05,.05,0,-.05],aR:[.3,.25,0,-.2],lL:[.1,.2],lR:[.35,.5],hx:-1.05,f:fg({...FIERCE,mouth:'happy'})});const c=cl((k-.5)/.3);look(mix(x-1.6,.0,c),mix(3.6,3.4,c),mix(8.6,12.2,c),mix(x-2.0,-.2,c),mix(3.5,3.9,c)-.3*c+.3*c,0,40);const[a,b]=pr(x-1,4.0,0);G.LINES=[a,b,520]}
  else{const w=E.out(cl(q/.35));B.hat.position.set(-.2*w,2.6*q-3*q*q,-1.9*q);B.hat.rotation.set(-3*q,0,2*q);act(B,{x:-1.6-.45*w,ry,rx:-.22*w,...b0(0),aL:[-.5,1.0*w+.1,0,-.4],aR:[-.5,1.0*w+.1,0,-.4],hy:-.7*w,hx:-.35*w,hz:.2*w,f:{mouth:'wave',eye:1.25,pupil:.45,brow:-30}});act(A,{x:1.0+.9*cl(q/.6),y:2.2*(1-E.in(cl(q/.5))),ry:-1.35,rx:1.1*(1-cl(q/.35)),...pose({aL:[-2.6,.1,0,-.05],aR:[.2,.3,0,-.2],lL:[0,.2],lR:[.2,.4]},g0(t),q/.5),f:{...FIERCE,mouth:'happy'}});look(-.5,3.5,13.0,-.75,4.0,0,40);shake(t,PUNCH,.5,.42);if(q<.08)G.FLASH=.95;const[a,b]=pr(-.9,4.9,.4);POW('KA-THUMP',W/2,480,t,PUNCH,'#ffd23e',140);G.LINES=q<.3?[a,b,430]:null;chips(t,PUNCH,-.8,4.7,.4,['#ffd23e','#ff5a3a','#fff'],22,6,.9)}return}
 // 8: dizzy, then timber
 if(t<ST[9]-.15){B.hat.visible=false;const fa=E.in(cl((t-FALL)/.45)),sw=.16*Math.sin(t*3.4)*(1-fa);act(B,{x:0,z:0,ry:.15,rx:-1.5*fa,rz:sw,y:.35*fa,...b0(0),squat:0,lean:0,aL:[.05,.25+.3*fa,0,-.15],aR:[.05,.25+.3*fa,0,-.15],lL:[0,0],lR:[0,0],hz:-sw*1.4,f:say('biscuit',t,{open:.6,px:.6*Math.sin(t*5),py:.5*Math.cos(t*5),brow:-20,mouth:'smile'})});
  if(fa<.6)dizzy(t,Math.sin(-sw)*6.2,6.05,.1,1.15);if(fa<.05)look(.2,5.0,8.6,0,5.0,0,40);else{look(.2,4.2,11.6,0,3.2,0,40);if(t>FLOOR){shake(t,FLOOR,.45,.4);smoke(t,FLOOR,0,.3,-2,{n:14,life:.9});POW('BOOM',W/2,760,t,FLOOR,'#ffd23e',170)}}return}
 // 9: the count
 const wi=wd(9,'GRANNY');if(t<wi-.06){B.hat.visible=false;act(B,{x:.4,z:2.6,y:.55,ry:0,rx:-1.5,...b0(0),squat:0,lean:0,aL:[.05,.9,0,-.15],aR:[.05,.9,0,-.15],lL:[0,0],lR:[0,0],hx:.5,f:{open:.1,mouth:'smile',brow:-10}});act(A,{x:-.55,z:-3.4,ry:.1,...g0(t*1.4),f:fg({mouth:'happy',py:.5})});dizzy(t,.4,1.7,-2.6,.8);look(.3,5.2,7.6,.0,1.9,-1.2,40);
  const c=[['1','ONE'],['2','TWO'],['3','THREE']].filter(([,w])=>t>=wd(9,w)-.03).pop();if(c)G.BIG=[[c[0],W/2,560,360,'#fff',.6+.4*E.back(cl((t-wd(9,c[1])+.03)/.14))]];return}
 if(t<ST[10]-.1){const j=Math.abs(Math.sin((t-wi)*8))*.5;act(A,{x:0,y:j,ry:.05,aL:[-2.9,.35,0,-.25],aR:[-2.9,.35,0,-.25],lL:[-.1,.2],lR:[.1,.2],hz:.08*Math.sin(t*9),f:{mouth:'happy',open:.12}});look(0,3.2,9.4,0,3.6,0,40);[[-1.8,0],[1.8,.12],[0,.25]].forEach(([x,d])=>chips(t,wi+d,x,6.2,.5,['#ffd23e','#ff5fa2','#5ad1ff','#a35bff'],8,4,1.3));G.BIG=[['WINNER',W/2,560,170,'#ffd23e',.7+.3*E.back(cl((t-wi)/.18))]];return}
 // 10: next
 {const a=cl((t-ST[10])/.2),n=t>EN[10]+.02;act(A,{x:0,ry:0,...g0(t),...pose(g0(t),{aR:[-1.5,.02,0,-.05],lean:.2,turn:.25},E.out(a)),hz:.05,f:fg({...FIERCE,mouth:'happy',brow:8})});look(.1,3.75,5.6,.05,3.5,0,38);G.BARS=null;
  if(n){const k=E.back(cl((t-EN[10]-.02)/.2));o2.fillStyle='#000';G.BIG=[['NEXT FIGHT',W/2,330,84,'#fff',k],['TINY REX',W/2,450,120,'#7af08a',k],['VS',W/2,545,64,'#ffd23e',k],['MR. MONDAY',W/2,645,112,'#7fc4ff',k]]}}}
