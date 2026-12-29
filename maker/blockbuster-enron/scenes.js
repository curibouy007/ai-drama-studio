const {W,H,x,C,cl,P,pop,E,IO,L,at,rr,ci,pl,tx,wd,pt,tag,bg,floor,man,tv,note,bld,arrow,line,cross,num,tape,shop,crowd,bubble,sheet,rows}=require('./lib');
const {sin,cos,PI}=Math;const S={},X0=505;
S.a=(t,T,b)=>{if(t<b[1]){bg(C.Y);floor(1180,'#D99E0F');pt('2000',X0,215,260,t,-.4);shop(330,1180,.82);
  x.lineWidth=22;x.strokeStyle=C.K;x.beginPath();x.moveTo(560,1180);x.bezierCurveTo(700,1330,900,1300,880,1060);x.stroke();
  tv(770,890,.62,()=>{x.fillStyle=C.T;x.fillRect(-212,-142,344,294);pl([[-90,-90],[-90,90],[70,0]],C.W,8)});
  for(let i=0;i<4;i++){const q=((t*.5+i/4)%1),X=(1-q)**3*560+3*(1-q)**2*q*700+3*(1-q)*q*q*900+q**3*880,Y=(1-q)**3*1180+3*(1-q)**2*q*1330+3*(1-q)*q*q*1300+q**3*1060;tape(X,Y,.38,q*3)}
  if(t>1.6)tag('FILMS OVER THE INTERNET',X0,430,74,t,1.6,C.K,C.W)}
 else{bg(C.K);const d=t-b[1];tag('THE PARTNER',X0,420,90,d,0,C.Y,C.K);const p=pop(d,.55,.3);if(p>0)at(X0,760,p,-.05,()=>{tx('ENRON',0,0,360,C.R)})}};
S.b=(t,T,b)=>{if(t<b[1]){bg(C.C);const d=t-b[0];sheet(X0,740,720,880,-.03,pop(d,0,.4),()=>{tx('THE DEAL',0,-330,120);rows(-280,-230,560,4,40);pt('20',0,60,330,d,1.2,C.R);pt('YEARS',0,280,120,d,1.35,C.R);line([[-280,385],[-200,350],[-160,400],[-90,345],[-60,390]],E(d,1.9,.4),C.B,10);line([[60,385],[120,345],[170,400],[230,350],[290,385]],E(d,2.3,.4),C.K,10)});tag('JULY 2000',X0,215,90,d,.6,C.K,C.Y)}
 else{const d=t-b[1];bg('#2B4A52');floor(1180,'#1B3037');man(330,1190,1.4,{sh:C.D,tie:C.R,hr:C.G,arm:[.1,1.9+.12*sin(t*6)],bob:4*sin(t*5)});rr(180,960,300,230,8,'#8B5E3C');bubble(560,265,780,370,['THE','KILLER APP'],140,d,.9,C.R,-1)}};
S.c=(t,T,b)=>{bg(C.T);const n=Math.min(1000,Math.floor(cl((t-.3)/1.8)*1000));for(let i=0;i<n;i++){const X=78+(i%40)*21.7,Y=560+Math.floor(i/40)*24,pay=((i*7919)%100)<14;x.fillStyle=t>4.4?(pay?C.Y:'#4d8d95'):C.W;x.beginPath();x.arc(X,Y,8.5,0,7);x.fill()}
 pt('1,000',X0,185,230,t,.6,C.Y);pt('TESTERS',X0,350,110,t,.8,C.W);['NEW YORK','SEATTLE','PORTLAND','AMERICAN FORK'].forEach((s,i)=>tag(s,i%2?745:265,1190+Math.floor(i/2)*96,54,t,2.2+i*.3,C.W,C.K));if(t>4.4)tag('MOST PAID NOTHING',X0,476,64,t,4.5,C.R,C.W)};
S.d=(t,T,b)=>{bg(C.Y);pt('20 YEARS',X0,330,210,t,.05);if(t>1.2)line([[110,350],[900,310]],E(t,1.3,.25),C.R,30);rr(75,620,860,170,20,C.W,12);const q=(8/12)/20*860;x.fillStyle=C.R;x.fillRect(82,627,q*E(t,.5,.8),156);for(let i=1;i<20;i++){x.fillStyle='#CFC6B0';x.fillRect(75+i*43,628,4,154)}if(t>1.4){arrow(200,985,108,830,E(t,1.4,.3),C.K,18);pt('8 MONTHS',560,1080,190,t,1.5,C.R)}};
S.e=(t,T,b)=>{if(t<b[1]){bg(C.C);floor(1200,'#DCCDAE');const g=E(t,.6,5);const n=Math.floor(g*66);for(let i=0;i<n;i++){const c=i%6,r=Math.floor(i/6);note(150+c*142+(r%2)*22,1165-r*62,1,((i*37)%11-5)*.03)}
  tx('$'+num(111*IO(t,1.2,2.6))+'M',X0,260,250,C.R);if(t>4)tag('“EARNINGS”',X0,440,84,t,4,C.K,C.W);if(t>5.9)at(X0,840,pop(t,5.9),0,()=>{rr(-330,-120,660,240,20,C.W,12);tx('CUSTOMERS:',0,-48,84);tx('ABOUT 1,000',0,52,100,C.R)})}
 else{bg(C.C);const d=t-b[1];sheet(X0,740,740,900,.03,1,()=>{tx('COMPLAINT',0,-350,110);rows(-290,-250,580,15,44)});const p=1+1.6*(1-E(d,1.35,.22));if(d>1.35)at(X0,760,p,-.22,()=>{rr(-370,-170,740,340,22,'#F4EAD3EE',22,C.R);tx('A SHAM',0,8,240,C.R)});tag('THE REGULATORS',X0,215,84,d,0,C.K,C.W)}};
S.f=(t,T,b)=>{if(t<2.6){bg(C.K);const k=IO(t,.7,1.4);floor(1200,C.R);bld(X0,1200,1,1,C.D,1,1);at(X0,1200,1,-.05*k,()=>{bld(-210,k*60,420,820,C.G,11,5,1-k)});pt('BANKRUPT',X0,215,200,t,.9,C.W)}
 else if(t<b[1]){bg(C.Y);floor(1190,'#D99E0F');shop(X0,1190,1.28);tape(200,300,.9,-.15);tape(500,270,.9,.05,C.B);tape(800,300,.9,.14,C.T)}
 else{bg(C.Y);const d=t-b[1];pt('RIGHT',X0,330,230,d,.1);pt('IDEA',X0,570,230,d,.25);if(d>2)pt('WRONG',X0,900,250,d,2.1,C.R);if(d>2)pt('PARTNER',X0,1160,220,d,2.35,C.R)}};
module.exports=S;
