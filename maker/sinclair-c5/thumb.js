const {cv,x,C,cl,P,pop,E,IO,L,at,rr,ci,pl,tx,wd,pt,tag,bg,floor,man,note,bld,arrow,line,cross,num,crowd,bubble,sheet,rows,envl}=require('./r/lib');
const {sin,cos,PI,floor:fl,abs,min,max}=Math;const S={};
const ICE='#CFE3EC',SNOW='#F7FBFD',PLUM='#4B2E4F',ROSE='#E58C7A',MINT='#A9D6C0',GN='#3F8F63',NIGHT='#1C2440',BRK='#A8553C',ROAD='#5C6068',PAPER='#F2EAD6',LAV='#C9BBDD',SUN='#F7C948',WOOD='#9A6B3A';
const beats=f=>(t,T,b)=>{let i=0;while(i<b.length-1&&t>=b[i+1])i++;const d=i?t-b[i]:t-b[0];f[min(i,f.length-1)](max(d,-.5),t,T)};
const CL={sh:'#34495E',tie:ROSE,hr:'#B5532C'},EN={sh:'#7C8F5A',hr:C.K,tie:C.Y},DS={sh:PLUM,hr:'#2C1B12',sk:C.S3},WK={sh:'#3E6FA8',hr:'#4A2F1C'},WK2={sh:'#3E6FA8',hr:C.K,sk:C.S2,w:true},RP={sh:'#C9A24A',hr:C.K},SF={sh:C.D,hr:C.G,tie:C.R},KID={sh:C.R,hr:'#7A4A22'};
const clive=(X,Y,s,o={})=>man(X,Y,s,{...CL,...o});
// our own little white pod on three wheels, side view, front = right
function pod(X,Y,s=1,{t=0,drv=null,flag=0,f=1,r=0,c=C.W,spin=1,dead=0,ped=1}={}){at(X,Y,s,r,()=>{x.scale(f,1);
 const wh=(a,R)=>{ci(a,-R,R,C.D,8);ci(a,-R,R*.5,C.G,5);at(a,-R,1,spin?t*8:0,()=>pl([[-R*.5,0],[R*.5,0]],null,5,C.K,false))};
 if(flag){pl([[-196,-120],[-206,-400]],null,9,C.K,false);pl([[-206,-400],[-110,-368+8*sin(t*7)],[-204,-336]],C.R,7)}
 wh(-150,50);
 if(drv){at(-70,-108,1,-.32,()=>{rr(-46,-150,92,170,26,drv.sh,9);rr(-14,-176,28,36,6,drv.sk||C.S,7)});const hx=-136,hy=-300;ci(hx+10,hy,44,drv.sk||C.S,8);x.beginPath();x.arc(hx+10,hy-4,46,PI*.9,PI*1.95);x.closePath();x.fillStyle=drv.hr||C.K;x.fill();x.lineWidth=6;x.strokeStyle=C.K;x.stroke();ci(hx+34,hy+2,5,C.K,0);if(drv.sad){pl([[hx+26,hy+26],[hx+44,hy+22]],null,6,C.K,false)}else{x.lineWidth=6;x.beginPath();x.arc(hx+30,hy+10,14,.2,1.6);x.stroke()}pl([[-90,-210],[-40,-130],[20,-128]],null,26,drv.sh,false)}
 x.beginPath();x.moveTo(-236,-70);x.quadraticCurveTo(-240,-150,-180,-156);x.lineTo(-120,-104);x.lineTo(-10,-96);x.quadraticCurveTo(40,-150,110,-138);x.quadraticCurveTo(230,-112,252,-56);x.lineTo(236,-34);x.lineTo(-200,-34);x.closePath();x.fillStyle=c;x.fill();x.lineWidth=10;x.strokeStyle=C.K;x.stroke();x.fillStyle=SUN;x.fillRect(-196,-60,420,12);
 wh(178,38);if(ped){ci(60,-64,20,'#00000022',4)}if(dead){for(let i=0;i<3;i++){const q=(t*.5+i/3)%1;ci(-90+20*sin(i*3+t),-160-q*200,10+q*34,'#6b6f7788',0)}}})}
const box=(X,Y,s,o=0,c='#C99A5B')=>at(X,Y,s,0,()=>{rr(-150,-300,300,300,4,c,11);rr(-18,-300,36,120,0,'#E8D3A6',5);if(o){pl([[-150,-300],[-250,-360],[-180,-400],[-90,-300]],c,9);pl([[150,-300],[250,-360],[180,-400],[90,-300]],c,9)}});
const snow=(d,n=80)=>{for(let i=0;i<n;i++){const q=(d*.22+i*.173)%1;ci((i*277+50*sin(d+i))%1920,q*1120-20,5+(i%4)*2.4,C.W,0)}};
const street=(d,y=780)=>{bg(ICE);for(let i=0;i<7;i++){rr(-20+i*290,y-420+(i%3)*60,280,460,0,[BRK,'#B9694E','#8E4A38'][i%3],9);for(let k=0;k<4;k++)rr(20+i*290+(k%2)*120,y-370+(i%3)*60+fl(k/2)*130,70,84,2,C.C,7)}floor(y,'#A9ADB5');floor(y+50,ROAD);for(let i=0;i<9;i++){x.fillStyle=C.W;x.fillRect(((i*260-d*300)%2340+2340)%2340-200,y+170,140,14)}};
function truck(X,Y,s=1,t=0,f=1){at(X,Y,s,0,()=>{x.scale(f,1);rr(-520,-620,700,520,10,C.R,14);rr(190,-470,240,370,24,C.B,14);rr(270,-430,140,140,12,ICE,9);rr(410,-190,40,60,8,C.Y,7);for(const a of[-400,-240,310]){ci(a,-70,74,C.D,12);ci(a,-70,34,C.G,7)}})}
const batt=(X,Y,s,l=1,r=0)=>at(X,Y,s,r,()=>{rr(-150,-110,300,220,14,C.D,12);rr(-150,-110,300,60,14,C.R,12);for(const k of[-90,90])rr(k-22,-140,44,34,6,C.G,8);tx(l>.5?'12V':'…',0,26,110,C.W)});
const gauge=(X,Y,s,q)=>at(X,Y,s,0,()=>{rr(-170,-60,340,120,16,C.W,12);rr(174,-26,26,52,4,C.K,0);x.fillStyle=q>.5?GN:q>.2?C.Y:C.R;x.fillRect(-154,-44,308*q,88)});
const washer=(X,Y,s,t=0)=>at(X,Y,s,0,()=>{rr(-150,-360,300,360,18,C.W,12);rr(-130,-340,260,54,8,'#D8DEE2',7);ci(90,-313,16,C.R,6);ci(0,-150,96,C.G,10);ci(0,-150,72,'#7FB4D0',8);for(let i=0;i<3;i++)at(0,-150,1,t*3+i*2.1,()=>rr(18,-14,40,28,10,[C.R,C.Y,C.W][i],5))});
const lawb=(X,Y,s,f)=>at(X,Y,s,0,()=>{rr(-360,-420,720,840,14,'#7A1F2B',14);rr(-326,-390,652,780,8,PAPER,8);f&&f()});
const tick=(X,Y,d,s,c=GN)=>line([[X-34,Y],[X-8,Y+28],[X+44,Y-44]],E(d,s,.3),c,18);
const quote=(ls,who,z,d,b=PLUM,f=C.W)=>{bg(b);tx('“',190,300,420,SUN);ls.forEach((s,i)=>pt(s,960,490+(i-(ls.length-1)/2)*z*1.25,z,d,.3+i*.7,f));if(who)tag(who,960,940,60,9,0,SUN,C.K)};
const hall=(d)=>{bg('#8E7FA6');for(let i=0;i<7;i++)rr(60+i*290,60,180,430,90,'#B9ACCB',10);floor(720,'#C9A06B');for(let i=0;i<10;i++){x.fillStyle='#00000018';x.fillRect(i*210,720,8,360)}};
const hill=(d,sk='#B7CCDA')=>{bg(sk);x.fillStyle=SNOW;x.beginPath();x.moveTo(0,1080);x.lineTo(0,560);x.quadraticCurveTo(700,480,1920,1010);x.lineTo(1920,1080);x.fill();x.lineWidth=12;x.strokeStyle=C.K;x.beginPath();x.moveTo(0,560);x.quadraticCurveTo(700,480,1920,1010);x.stroke()};
const palace=(X,Y,s)=>at(X,Y,s,0,()=>{rr(-420,-190,840,190,0,BRK,11);for(let i=0;i<9;i++)rr(-396+i*92,-150,50,110,[24,24,0,0],C.C,7);rr(-120,-300,240,300,0,'#B9694E',11);ci(0,-200,62,C.C,10);pl([[-140,-300],[0,-380],[140,-300]],'#5E7F78',10)});
const fam=(X,Y,s,k=0)=>at(X,Y,s,0,()=>{man(-60,0,.5,{sh:[C.R,C.B,GN,PLUM][k%4],sk:[C.S,C.S2,C.S3][k%3]});man(20,0,.46,{sh:[C.Y,ROSE,C.T][k%3],w:true,sk:[C.S,C.S2,C.S3][k%3],hr:'#4A2F1C'});man(84,0,.3,{sh:[C.T,C.R,C.Y][k%3],sk:[C.S,C.S2,C.S3][k%3]})});
const stamp=(s,X,Y,z,d,st,c=C.R,r=-.1)=>{const k=E(d,st,.2);if(d>st)at(X,Y,1+1.2*(1-k),r,()=>{const w=wd(s,z)+z*.8;rr(-w/2,-z*.75,w,z*1.5,14,'#FFFDF6EE',z*.11,c);tx(s,0,z*.04,z,c)})};
const micro=(X,Y,s)=>at(X,Y,s,0,()=>{rr(-300,-130,600,260,22,C.D,13);for(let j=0;j<4;j++)for(let i=0;i<10;i++)rr(-266+i*52+j*6,-86+j*50,40,34,5,'#8E939B',5);rr(-90,142,0,0,0,null,0)});

bg(SUN);x.save();x.translate(560,700);for(let i=0;i<18;i++){x.rotate(PI/9);x.fillStyle='#EDB52C';x.beginPath();x.moveTo(0,0);x.lineTo(1900,-150);x.lineTo(1900,150);x.fill()}x.restore();floor(930,ROAD);
truck(1590,1040,1.12,0,-1);pod(500,1040,1.75,{drv:{...KID,sad:1},spin:0,flag:0});
tx('LEGAL',70,190,270,C.K,{a:'left'});tx('AT 14',700,190,270,C.R,{a:'left'});
const c=require('@napi-rs/canvas').createCanvas(1280,720);c.getContext('2d').drawImage(cv,0,0,1280,720);require('fs').writeFileSync(__dirname+'/thumb.jpg',c.toBuffer('image/jpeg',90));
