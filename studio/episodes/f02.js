// FIGHT 2, round of 16: Tiny Rex vs Mr. Monday (he boxes in his sleep)
const D=Math.round((NEND+.02)*10)/10;const {rex:A,monday:B}=F;const wd=(n,w)=>WORDS.find(x=>x[0]>=ST[n]-.01&&x[2].startsWith(w))[0];
const ry=.95;const g0=t=>GUARD(t,2);
const JABR={aR:[-1.62,.08,.25,-.05],turn:.5,lean:.3},JABL={aL:[-1.62,.08,-.25,-.05],turn:-.5,lean:.3};
const jab=(t,t0)=>{const a=t-t0;return a<-.12?0:a<0?E.in((a+.12)/.12):a<.07?1:Math.max(0,1-(a-.07)/.17)};
const J=[ST[3]+.15,wd(3,'AND')+.25];for(let x=ST[4]+.1;x<EN[4]-.1;x+=.3)J.push(x);
const WAKE=wd(6,'MONDAY'),RUN=wd(7,"I'M"),SPIN=wd(8,'TAIL')-.05,HIT=EN[8]-.05,FLOOR=HIT+.72,wi=wd(9,'TINY');
const SL={open:0,mouth:'smile',brow:-8,tilt:-8};
const zzz=(t,x,y,z)=>{const[a,b]=pr(x,y,z);G.BIG=(G.BIG||[]).concat([0,1,2].map(i=>{const q=(t*.7+i/3)%1;return['Z',a+40+110*q+18*Math.sin(q*9),b-190*q,34+46*q,'#bfe0ff',q<.85?1:(1-q)/.15]}))};
const sleep=(t,k=0)=>({squat:.05,lean:.12,aL:[-.05,.12,0,-.15],aR:[-.05,.12,0,-.15],lL:[0,0],lR:[0,0],hz:.32+.05*Math.sin(t*2.2+k),hx:.28});
function setup(t){hideF();light();bend(0);STS.forEach(m=>m.visible=false);
 const hb=t<HIT?1:Math.max(0,1-(t-HIT)/.25),en=t<ST[4]?1:mix(1,.35,cl((t-ST[4])/(EN[4]-ST[4])));bars(['TINY REX',1,'#38c25a'],['MR. MONDAY',hb,'#2f7bff']);
 const fa=x=>say('rex',t,{mouth:'smile',...x}),fb=x=>say('monday',t,{mouth:'flat',...x});
 // 0: the dinosaur
 if(t<ST[1]-.08){const r=E.back(cl((t-wd(0,'RAAAR')+.05)/.18));act(A,{x:0,y:.25*Math.abs(Math.sin(t*9)),ry:.12*Math.sin(t*5),...pose(g0(t),{aL:[-2.5,.7,0,-.6],aR:[-2.5,.7,0,-.6]},r),hz:.06*Math.sin(t*8),hx:-.08,f:fa({...FIERCE,mouth:'happy'})});look(-.15,2.9,6.7-1.1*r-.2*t,0,2.75,0,40);if(r>.5)shake(t,wd(0,'RAAAR'),.5,.12);return}
 // 1: the opponent
 if(t<ST[2]-.15){const a=t-ST[1];act(B,{x:0,ry:-.12,...sleep(t),aL:[-.35,.4,0,-1.2],aR:[-.35,.4,0,-1.2],hx:.05+.06*Math.sin(t*3),hz:.12*Math.sin(t*2),f:fb({open:.42+.1*Math.sin(t*4),brow:-14,tilt:-14,py:.2})});look(.1,4.4,7.0-.35*a,0,4.0,0,38);return}
 // 2: start
 if(t<ST[3]-.1){const g=wd(2,'GO'),a=cl((t-g)/.25);act(A,{x:-2.0+.4*a,ry,...g0(t*1.4),f:{...FIERCE,mouth:'happy'}});act(B,{x:1.7,ry:-ry,...pose(GUARD(t*.5,1),sleep(t),cl((t-g)/.3)),f:t<g+.1?{open:.4,mouth:'flat',brow:-10}:SL});look(0,3.0,13.4-1.1*E.io(cl((t-ST[2])/.8)),0,3.2,0,40);
  G.BIG=t<g?[['FIGHT 2',W/2,620,160,'#fff',.8+.2*E.back(cl((t-ST[2])/.12))]]:[['GO!',W/2,620,230,'#ffd23e',.7+.3*E.back(a)]];return}
 // 3-4: nobody can hit a sleeping man
 if(t<ST[5]-.12){let p=g0(t),m=0;J.forEach((x,i)=>{const q=jab(t,x);p=pose(p,i%2?JABL:JABR,q);m=Math.max(m,q)});const w=J.reduce((s,x,i)=>{const a=Math.abs(t-x-.02)/.24;return a<1?s+(1-a*a)*(i%3==0?-1:i%3==1?1:-.6):s},0);
  const s=t>=ST[4]-.05;act(A,{x:-1.05+.3*m,y:.55*m,ry,...p,f:fa({...FIERCE,mouth:s?'flat':'happy'})});act(B,{x:1.05,z:.5*w,ry:-ry,rx:-.24*Math.abs(w),rz:.26*w,...sleep(t),hz:.32-.5*w,f:SL});zzz(t,1.7,5.4,.2);
  if(s)look(.3+.5*Math.sin((t-ST[4])*1.1),3.2,11.4,.2,3.3,0,40);else look(.2,3.1,12.2,.1,3.2,0,40);
  J.forEach((x,i)=>POW(i%2?'MISS':'WHIFF',[800,280,760,320][i%4],[640,760,900,560][i%4],t,x,'#fff',70));return}
 // 5: he is comfortable
 if(t<ST[6]-.12){act(B,{x:.1,ry:-.2,...sleep(t),aR:[-1.9,.35,.5,-1.75],hz:.34,f:say('monday',t,SL)});look(.1,4.35,6.4-.2*(t-ST[5]),.05,4.05,0,38);zzz(t,.75,4.9,.3);return}
 // 6: she says it
 if(t<ST[7]-.12){const k=cl((t-WAKE)/.12),h=t<ST[6]+.2?E.out(cl((t-ST[6]+.12)/.3)):1;act(B,{x:.75,ry:-.25,...sleep(t),hz:.3*(1-k),hx:.2*(1-k),f:t>WAKE+.42?{mouth:'scared',eye:1.25,pupil:.4,brow:-34}:SL});act(A,{x:-.95,y:1.35*h+.12*Math.sin(t*16)*k,z:.35,ry:.75,...g0(t),aL:[-1.5,.45,0,-1.5],aR:[-2.2,.5,.1,-1.6],lL:[-.3,.9],lR:[-.2,1.0],f:fa({mouth:'happy',brow:k?10:-6})});look(-.05,4.35,8.3-.9*k,-.05,4.05,0,40);if(k<=.5)zzz(t,1.3,5.1,.3);else shake(t,WAKE,.5,.12);return}
 // 7: panic
 if(t<RUN-.1){const a=t-ST[7]+.12;act(B,{x:0,y:.2*Math.abs(Math.sin(t*18)),ry:0,aL:[-2.7,.55,0,-.9],aR:[-2.7,.55,0,-.9],f:say('monday',t,{mouth:'scared',eye:1.3,pupil:.38,brow:-36,tilt:-30})});look(0,4.4,7.2-1.3*E.out(cl(a/.4)),0,4.15,0,40);shake(t,ST[7],.6,.1);const[x,y]=pr(0,4.3,0);G.LINES=[x,y,540];return}
 const rn=(P,t,o)=>act(P,{...o,lean:.35,aL:[1.0*Math.sin(t*22),.2,0,-1.3],aR:[-1.0*Math.sin(t*22),.2,0,-1.3],lL:[-1.1*Math.sin(t*22),.5+.6*Math.cos(t*22)],lR:[1.1*Math.sin(t*22),.5-.6*Math.cos(t*22)]});
 if(t<ST[8]-.15){const k=(t-RUN+.1)/(ST[8]-.05-RUN),a=k*6.283*1.0;rn(B,t,{x:2.0*Math.cos(a),y:.22*Math.abs(Math.sin(t*22)),z:-.6-3.2*Math.sin(a),ry:Math.PI+a,f:say('monday',t,{mouth:'scared',eye:1.25,pupil:.45,brow:-34})});act(A,{x:0,z:-.6,ry:1.57+a,...g0(t),f:{mouth:'flat',brow:-16,px:.3}});look(0,4.4,14.6,0,3.0,0,42);return}
 // 8: dino tail
 if(t<HIT+.95){const q=t-HIT,k=cl((t-SPIN)/(HIT-SPIN+.12)),x0=mix(4.6,.55,cl((t-ST[8]+.15)/(HIT-ST[8]+.15)));
  act(A,{x:-1.35,y:.35*Math.sin(Math.PI*k),ry:t<SPIN?ry-.5:ry-.5-6.283*1.15*E.io(k)+(q>.12?.9*cl((q-.12)/.2):0),...pose(g0(t),{aL:[-.2,1.5,0,-.2],aR:[-.2,1.5,0,-.2],squat:.35},Math.sin(Math.PI*cl(k))),f:fa({...FIERCE,mouth:'happy'})});
  if(q<0)rn(B,t,{x:x0,y:.2*Math.abs(Math.sin(t*22)),ry:-1.4,f:{mouth:'scared',eye:1.25,pupil:.45,brow:-34}});
  else{const u=cl(q/.72),v=E.out(cl((q-.72)/.2));act(B,{x:.55+.55*u,y:3.6*u*(1-u)*1.7+.55*u+.25*Math.sin(Math.PI*v),z:-.3+1.6*u,ry:-1.4+1.4*u,rx:-1.5*u-6.283*E.io(u),aL:[-.3,1.4-.5*v,0,-.2],aR:[-.3,1.4-.5*v,0,-.2],lL:[-.4*(1-v),.3*(1-v)],lR:[.4*(1-v),.3*(1-v)],f:{mouth:u<1?'wave':'smile',eye:1.25,pupil:.45,brow:-30,open:u<1?1:.1}})}
  look(.1,3.5,12.9,.0,3.3,0,42);if(q>=0){shake(t,HIT,.35,.3);if(q<.07)G.FLASH=.9;const[a,b]=pr(.4,2.2,.3);POW('KA-SWISH',W/2,560,t,HIT,'#7af08a',130);G.LINES=q<.22?[a,b,430]:null;chips(t,HIT,.3,1.6,.4,['#38c25a','#ffd23e','#fff'],20,6,.9)}else if(t>SPIN){const[a,b]=pr(-1.3,2,0);G.LINES=[a,b,500]}
  if(t>FLOOR){shake(t,FLOOR,.4,.38);smoke(t,FLOOR,1.1,.3,.6,{n:12,life:.8});POW('FLOP',W/2+190,900,t,FLOOR,'#ffd23e',130)}return}
 const lie=(x,z)=>({x,z,y:.55,ry:0,rx:-1.5,squat:0,lean:0,aL:[.05,.9,0,-.15],aR:[.05,.9,0,-.15],lL:[0,0],lR:[0,0],hx:.5});
 // 9: count, winner
 if(t<wi-.06){act(B,{...lie(.4,2.6),f:SL});act(A,{x:-.6,z:-3.2,y:.5*Math.abs(Math.sin(t*8)),ry:.1,...g0(t*1.4),f:{mouth:'happy',py:.4}});look(.3,5.2,7.8,0,1.9,-1.2,40);const c=[['1','ONE'],['2','TWO'],['3','THREE']].filter(([,w])=>t>=wd(9,w)-.03).pop();if(c)G.BIG=[[c[0],W/2,560,360,'#fff',.6+.4*E.back(cl((t-wd(9,c[1])+.03)/.14))]];return}
 if(t<ST[10]-.1){const j=.8*Math.abs(Math.sin((t-wi)*8));act(A,{x:0,y:j,ry:.05,aL:[-2.9,.35,0,-.25],aR:[-2.9,.35,0,-.25],lL:[-.1,.2],lR:[.1,.2],hz:.08*Math.sin(t*9),f:{mouth:'happy',open:.6}});look(0,3.0,9.2,0,3.4,0,40);[[-1.8,0],[1.8,.12],[0,.25]].forEach(([x,d])=>chips(t,wi+d,x,6.0,.5,['#ffd23e','#38c25a','#5ad1ff','#ff8a5a'],8,4,1.3));G.BIG=[['WINNER',W/2,560,170,'#ffd23e',.7+.3*E.back(cl((t-wi)/.18))]];return}
 // 10: best sleep ever
 if(t<ST[11]-.12){act(B,{...lie(0,1.6),aL:[-2.7,.5,0,-1.9],aR:[-2.7,.5,0,-1.9],hz:.15,f:say('monday',t,SL)});look(.2,6.9,1.6,.0,1.0,-1.75,44);zzz(t,.5,1.6,-1.9);return}
 // 11: next
 {const a=cl((t-ST[11])/.2),n=t>EN[11]+.02;act(A,{x:0,ry:0,...pose(g0(t),{aR:[-1.5,.02,0,-.05],lean:.2,turn:.25},E.out(a)),hz:.05,f:fa({...FIERCE,mouth:'happy',brow:8})});look(.1,3.1,5.9,.05,2.95,0,38);G.BARS=null;
  if(n){const k=E.back(cl((t-EN[11]-.02)/.2));G.BIG=[['NEXT FIGHT',W/2,330,84,'#fff',k],['PROF. BOOM',W/2,450,112,'#8affc8',k],['VS',W/2,545,64,'#ffd23e',k],['QUEEN BEE',W/2,645,118,'#ffc928',k]]}}}
