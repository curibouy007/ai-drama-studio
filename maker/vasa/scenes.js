const {W,H,x,C,cl,P,pop,E,IO,L,at,rr,ci,pl,tx,wd,pt,tag,bg,floor,man,arrow,line,cross,num,bubble,sheet,rows}=require('./lib');
const {sin,cos,PI}=Math;const S={},X0=505;const SEA='#1F6F78',SEA2='#17565E',SKY='#CFE3E0',WD='#8B5E3C',WD2='#6B4327';
function waves(y,t,c,a=14){x.fillStyle=c;x.beginPath();x.moveTo(0,1920);for(let X=0;X<=1080;X+=20)x.lineTo(X,y+a*sin(X/70+t*2));x.lineTo(1080,1920);x.fill()}
// side view, origin at waterline centre, ~700 wide
function ship(X,Y,s,r=0,o={}){at(X,Y,s,r,()=>{[-190,20,210].forEach((m,i)=>{const h=[470,580,430][i];rr(m-9,-h-60,18,h,3,WD2,5);const w=[180,230,160][i];[[.12,.42],[.5,.86]].forEach(([a,c],j)=>{const y0=-h-40+h*a,y1=-h-40+h*c,k=w*(j?1:.72);x.beginPath();x.moveTo(m-k/2,y0);x.lineTo(m+k/2,y0);x.quadraticCurveTo(m+k/2+46,(y0+y1)/2,m+k/2+8,y1);x.lineTo(m-k/2+8,y1);x.quadraticCurveTo(m-k/2+46,(y0+y1)/2,m-k/2,y0);x.fillStyle=C.C;x.fill();x.lineWidth=7;x.strokeStyle=C.K;x.stroke()});pl([[m,-h-60],[m+70,-h-44],[m,-h-28]],C.Y,5)});
 pl([[330,-90],[470,-170]],null,14,WD2,false);
 pl([[-360,-230],[-300,-225],[-250,-130],[250,-110],[340,-130],[300,30],[230,80],[-260,80],[-330,10]],WD,9);
 pl([[-354,-222],[-306,-218],[-262,-130],[-336,-110]],C.Y,6);for(let i=0;i<4;i++)ci(-318+i*10,-195+i*26,9,C.R,3);
 x.fillStyle=C.Y;x.fillRect(-326,-104,640,9);
 for(let i=0;i<10;i++){rr(-262+i*54,-82,26,24,2,C.K,3);if(o.guns)rr(-262+i*54+4,-76,18+10,12,3,'#B8862B',3)}
 for(let i=0;i<10;i++){rr(-244+i*52,-26,26,24,2,C.K,3);if(o.guns)rr(-244+i*52+4,-20,28,12,3,'#B8862B',3)}})}
// hull seen end-on, origin at waterline
function hull(X,Y,s,r=0,{thick=0,top=0,low=0}={}){at(X,Y,s,r,()=>{pl([[-190,-300],[190,-300],[230,-60],[170,130],[0,210],[-170,130],[-230,-60]],WD2,12);pl([[-160+thick*-1*0,-275],[160-0,-275],[196,-60],[140,112],[0,172],[-140+thick,112],[-196+thick,-60],[-160+thick,-275]],'#D9B98C',6);x.fillStyle=WD2;x.fillRect(-190,-160,380,14);x.fillRect(-206,-40,412,14);
  if(top){for(const k of[-1,1])for(const y of[-190,-70]){at(k*120,y,top,0,()=>rr(-46,-24,92,30,8,'#B8862B'))}}if(low)for(let i=0;i<5;i++)ci(-72+i*36,120,22*low,C.G,5)})}
function runners(t,n,Y,dir){for(let i=0;i<n;i++){const X=((i*137)%760)+110;man(X+150*sin(t*2.4),Y+(i%3)*36,X?.38:.38,{sh:[C.B,C.R,C.C,C.T][i%4],sk:[C.S,C.S3][i%2],hr:['#4A2F1C',C.K,C.G][i%3],arm:[sin(t*11+i),sin(t*11+i)],bob:-10*Math.abs(sin(t*11+i))})}}
S.a=(t,T,b)=>{bg(SKY);const p=IO(t,3.2,4.2);waves(1030,t*.6,'#2F838C');ship(L(370,560,p),1060,.98,.02*sin(t*1.5),{guns:1});waves(1105,t,SEA,18);
 if(t<3.3){tag('ONE OF THE MOST',X0,190,84,t,-.4,C.K,C.W);tag('POWERFUL WARSHIPS',X0,325,84,t,-.3,C.K,C.Y)}else{pt(num(1300*p)+' M',X0,240,250,t,3.3,C.R);}
 if(t>3.3){x.fillStyle=C.W;x.fillRect(110,1255,790,14);x.fillStyle=C.R;x.fillRect(110,1255,790*p,14);ci(110+790*p,1262,24,C.R)}};
S.b=(t,T,b)=>{if(t<b[1]){bg(C.Y);ship(500,1060,.88,.015*sin(t*2),{guns:1});waves(1110,t,SEA,16);tag('STOCKHOLM, 1628',X0,190,90,t,0,C.K,C.W);if(t>2.2){pt('64',210,375,190,t,2.3,C.R);pt('BRONZE GUNS',620,385,110,t,2.5)}}
 else{const d=t-b[1];bg(SKY);const a=.09*sin(d*2.4)*cl(d/2);waves(1240,t,SEA2,16);at(X0,1000,1,a,()=>{x.save();x.translate(-X0,-1000);[180,820].forEach(X=>rr(X,330,34,620,4,WD2));rr(-60,985,1130,190,10,WD,10);for(let i=0;i<9;i++){x.fillStyle=WD2;x.fillRect(-50+i*126,1090,6,80)}runners(d,30,945,1);x.restore()});tag('THE TEST',X0,190,100,d,0,C.K,C.Y);if(d>.9)pt('30 MEN',X0,385,150,d,1,C.R)}};
S.c=(t,T,b)=>{const a=.09*sin(t*2.6)+.17*sin(t*2.6)*cl(t/2.4);bg(SKY);if(t<3){hull(X0,900,1.35,a*(t>2.7?1:1),{top:1});waves(960,t,SEA+'DD',18);tag('SHE ROLLED',X0,215,110,t,0,C.R,C.W);}
 else{bg(C.R);man(340,1330,1.7,{sh:C.D,tie:C.Y,hr:C.G,arm:[.2,2.5],bob:4*sin(t*8)});pl([[190,600],[490,600],[420,535],[260,535]],C.K,6);bubble(600,270,700,280,['STOP!'],190,t,3.05,C.R,-1)}};
S.d=(t,T,b)=>{if(t<b[1]){bg('#5A2A22');floor(1200,'#43201A');man(400,1230,1.7,{sh:C.R,hr:'#4A2F1C',arm:[.2,1.5],bob:3*sin(t*3)});pl([[290,515],[305,420],[352,468],[400,400],[448,468],[495,420],[510,515]],C.Y,8);bubble(620,215,560,210,['SAIL HER'],120,t,.7,C.K,-1)}
 else{const d=t-b[1];const l=IO(d,.2,2.2),k=IO(d,3.2,2.6);bg(L(0,1,k)>.5?'#A9BFBF':SKY);ship(X0,1010+k*640,1.05,-.05-l*.55-k*.35);waves(1050,t,SEA,16);x.globalAlpha=.25;waves(1200,t*.7,C.K,10);x.globalAlpha=1;if(d<5.2)tag('10 AUGUST 1628',X0,200,90,d,0,C.K,C.W);else{pt('30 PEOPLE',X0,300,170,d,5.4);pt('DIED',X0,490,170,d,5.6)}}};
const ruler=(X,Y,n,c,t,s,len)=>{const p=pop(t,s);if(p>0)at(X,Y,p,0,()=>{rr(-len/2,-50,len,100,6,c,8);for(let i=0;i<=n;i++){x.fillStyle=C.K;x.fillRect(-len/2+len*i/n-3,-46,6,i%n?34:92)}for(let i=0;i<n;i++)tx(String(i+1),-len/2+len*(i+.5)/n,20,40)})};
S.e=(t,T,b)=>{if(t<b[1]){bg(C.T);tag('THE CLUE',X0,200,110,t,.1,C.Y,C.K);ruler(X0,460,12,'#D9B98C',t,2.1,840);ruler(X0,590,12,'#D9B98C',t,2.3,840);if(t>3.5)tag('12 INCHES IN A FOOT',X0,720,72,t,3.6,C.K,C.W);ruler(X0,910,11,C.C,t,2.5,800);ruler(X0,1040,11,C.C,t,2.7,800);if(t>5.3)tag('11 INCHES IN A FOOT',X0,1170,72,t,5.4,C.R,C.W)}
 else{const d=t-b[1];bg(SKY);hull(X0,850,1.45,0,{thick:58*E(d,.6,.8)});waves(1130,t,SEA+'66',10);tag('MORE TIMBER',400,215,90,d,.4,C.R,C.W);arrow(230,320,215,520,E(d,.9,.4),C.R,20)}};
S.f=(t,T,b)=>{if(t<b[1]){bg(SKY);const a=.13*sin(t*1.5)*cl(t/1.5);hull(X0,880,1.4,a,{top:pop(t,1.4),low:t>3?.75*pop(t,3.2):.001});waves(960,t,SEA+'99',14);if(t>1.3)tag('TOO HEAVY UP HIGH',X0,200,84,t,1.5,C.R,C.W);if(t>3.1)tag('TOO LIGHT BELOW',X0,1240,84,t,3.2,C.K,C.W)}
 else{const d=t-b[1];if(d<2.2){bg(C.C);sheet(X0,740,720,860,-.02,1,()=>{tx('THE INQUIRY',0,-320,120);rows(-270,-210,540,4,42);tx('GUILTY:',0,60,120,C.G);pt('NOBODY',0,230,190,d,.5,C.R)})}else{bg(C.Y);const q=d-2.2;ship(X0,1040,.95,-.35*E(q,1.7,1.6));waves(1060,t,SEA,16);tag('THEY SAW THE TEST',X0,190,84,q,0,C.K,C.W);if(q>1.6)tag('SHE SAILED ANYWAY',X0,330,84,q,1.7,C.R,C.W)}}};
module.exports=S;
