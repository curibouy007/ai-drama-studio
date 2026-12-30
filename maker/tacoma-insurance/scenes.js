const {W,H,x,C,cl,P,pop,E,IO,L,at,rr,ci,pl,tx,wd,pt,tag,bg,floor,man,note,bld,arrow,line,cross,num,bubble,sheet,rows,phone,crowd}=require('./lib');
const {sin,cos,PI,abs,min,max}=Math;const S={},X0=505;const SEA='#1F6F78',SKY='#CFE3E0',GR='#5F8F7A',HL='#3F5F55';
function waves(y,t,c,a=12){x.fillStyle=c;x.beginPath();x.moveTo(0,1920);for(let X=0;X<=1080;X+=20)x.lineTo(X,y+a*sin(X/80+t*2));x.lineTo(1080,1920);x.fill()}
// suspension bridge, deck at y=Y, twist = amplitude, brk 0..1
function bridge(Y,t,{tw=0,wv=0,brk=0,top=430,x1=190,x2=820}={}){
 const m=(x1+x2)/2,cab=X=>{if(X<x1)return L(top,Y-20,(x1-X)/(x1+60));if(X>x2)return L(top,Y-20,(X-x2)/(1140-x2));const u=(X-m)/(x2-m);return L(Y-70,top,u*u)};
 const dy=X=>{const u=(X-x1)/(x2-x1);if(u<0||u>1)return 0;return wv*sin(u*PI*4+t*4)*sin(u*PI)};
 const tt=X=>{const u=(X-x1)/(x2-x1);if(u<0||u>1)return 0;return tw*sin(u*PI*2)*sin(t*4.2)};
 const gap=X=>brk>0&&abs(X-m)<130*cl(brk*3);
 x.strokeStyle=C.K;x.lineWidth=5;for(let X=x1-120;X<=1000;X+=42){if(gap(X))continue;x.beginPath();x.moveTo(X,cab(X));x.lineTo(X,Y+dy(X)-tt(X)*.5);x.stroke()}
 for(let X=-20;X<1080;X+=30){if(gap(X+15))continue;const a=X,b=X+30,h=24;pl([[a,Y+dy(a)-tt(a)-h/2],[b,Y+dy(b)-tt(b)-h/2],[b,Y+dy(b)+tt(b)+h/2],[a,Y+dy(a)+tt(a)+h/2]],GR,5);pl([[a+8,Y+dy(a)],[a+22,Y+dy(b)]],null,4,C.Y,false)}
 [x1,x2].forEach(q=>{rr(q-26,top-30,20,Y+260-top,3,HL,6);rr(q+8,top-30,20,Y+260-top,3,HL,6);[0,.33,.66].forEach(k=>rr(q-26,top+k*(Y-top),54,16,2,HL,5));rr(q-50,Y+190,100,200,6,C.G,7)});
 x.lineWidth=12;x.beginPath();for(let X=-20;X<=1100;X+=12)X<0?x.moveTo(X,cab(X)):x.lineTo(X,cab(X));x.stroke();
 if(brk>0)for(let i=0;i<5;i++){const q=brk*1.5-i*.12;if(q>0){at(m-110+i*55,Y+q*q*650,1,(i%2?1:-1)*q*1.6,()=>rr(-30,-14,60,28,2,GR,6))}}}
const FR={sh:'#3A4A5C',tie:C.R,hr:'#4A2F1C'};
const bag=(X,Y,s)=>at(X,Y,s,0,()=>{pl([[-90,90],[-110,0],[-50,-70],[50,-70],[110,0],[90,90]],'#B98A56',9);rr(-46,-96,92,34,8,'#8B5E3C',7);tx('$',0,18,110)});
S.a=t=>{bg(SKY);const f=IO(t,3.1,.5);bridge(860,t,{wv:10+16*f,tw:26*f,top:440});waves(1080,t,SEA);
 if(t<3.1){tag('HE INSURED A BRIDGE',X0,170,82,t,-.4,C.K,C.W);if(t>1.35)tag('AND KEPT THE MONEY',X0,316,82,t,1.4,C.R,C.W)}else tag('“IT CAN’T FALL”',X0,210,104,t,3.1,C.K,C.Y);
 man(330,1330,1.35,{...FR,arm:[.1,1.2],bob:3*sin(t*4)});if(t>1.4)bag(560,1130,pop(t,1.4)*1.1)};
S.b=t=>{bg(SKY);bridge(820,t,{wv:4,top:420});waves(1060,t,SEA);if(t<3)tag('TACOMA NARROWS, 1940',X0,190,76,t,0,C.K,C.W);else if(t<5.8)pt('$6.4 MILLION',X0,230,160,t,3.1,C.R);else{at(X0,680,pop(t,5.8),-.04,()=>{rr(-300,-340,600,680,12,C.W,12);tx('INSURANCE',0,-230,120);rows(-230,-130,460,8,44);ci(150,240,60,C.R,8);tx('OK',150,244,54,C.W)})}};
S.c=(t,T,b)=>{if(t<b[1]){bg(C.Y);floor(1200,'#D99E0F');man(X0,1300,1.6,{...FR,arm:[.3,2.2],bob:3*sin(t*3)});pt('$800,000',X0,220,210,t,.6,C.R);if(t>3.6)tag('HALLETT FRENCH, AGENT',X0,400,68,t,3.7,C.K,C.W)}
 else{const d=t-b[1];bg('#2B4A52');floor(1180,'#1B3037');bld(560,1180,340,560,C.G,1,3,0);rr(660,980,140,200,4,C.D);tx('BANK',730,690,110,C.W);const X=L(180,440,E(d,.2,1.8));man(X,1240,1.3,{...FR,arm:[.1,1.4],bob:-5*abs(sin(d*7))*(d<2?1:0)});bag(X+150,960,.8);tag('HIS OWN ACCOUNT',X0,200,96,d,.8,C.K,C.Y);if(d>2.5)tag('HE TOLD NOBODY',X0,366,96,d,2.6,C.R,C.W)}};
S.d=t=>{bg(C.K);pt('WHO WOULD',X0,430,190,t,.1,C.W);pt('EVER KNOW?',X0,650,190,t,.35,C.Y);if(t>1.3)pt('ONLY IF…',X0,960,190,t,1.35,C.R)};
S.e=(t,T,b)=>{const g=t>b[1];const d=t-b[1];bg(g?'#A9BFBF':SKY);const k=IO(t,1,4.5);if(t>2.4)for(let i=0;i<7;i++){const q=(t*1.4+i*.29)%1;x.strokeStyle='#ffffffaa';x.lineWidth=9;x.beginPath();x.moveTo(q*1400-300,480+i*95);x.lineTo(q*1400-120,480+i*95);x.stroke()}
 bridge(800,t*1.15,{wv:8+30*k*(g?.5:1),tw:g?72:42*k,top:380,brk:g?cl((d-1)/1.6):0});waves(1060,t,'#17565E',22);if(g&&d>1.6)for(let i=0;i<8;i++)ci(X0-120+i*34,1050-90*sin(cl((d-1.6)/.8)*PI)*(.5+(i%3)*.4),16,C.W,0);
 if(!g){if(t>2.3)tag('7 NOVEMBER 1940',X0,200,92,t,2.4,C.K,C.W)}else pt('IT FELL',X0,210,230,d,1.1,C.R)};
S.f=(t,T,b)=>{if(t<b[1]){bg('#F0D9A0');floor(1100,'#7FA66A');pl([[60,1100],[300,640],[520,1100]],GR);pl([[420,1100],[700,560],[1000,1100]],HL);man(360,1300,1.45,{sh:C.R,hr:'#4A2F1C',arm:t>1.6?[2.4,2.4]:[.1,.1],bob:t>1.6?6*sin(t*20):0});tag('ON HOLIDAY',X0,200,110,t,.1,C.K,C.Y);if(t>1.5)pt('!',700,900,340,t,1.6,C.R)}
 else{const d=t-b[1];bg(C.T);man(300,1330,1.35,{sh:C.D,tie:C.Y,hr:C.G,arm:[.1,2.7],bob:3*sin(d*5)});at(395,800,.42,.2,()=>rr(-40,-130,80,260,30,C.Y));if(d>1.2)bubble(560,380,820,400,['“YOU PEOPLE ARE','ON THE BRIDGE','FOR $800,000”'],98,d,1.3,C.R,-1)}};
S.g=(t,T,b)=>{if(t<b[1]){bg(C.C);man(X0,1290,1.7,{sh:C.G,hr:'#4A2F1C'});for(let i=0;i<8;i++)rr(60+i*120,430,26,900,4,C.D,6);rr(40,420,920,36,4,C.D,6);if(t<2.9)pt('15 YEARS',X0,240,220,t,1.1,C.R);else pt('OUT IN 2',X0,240,220,t,2.9)}
 else{const d=t-b[1];bg(SKY);bridge(820,d,{wv:10,tw:14,top:470,brk:.9});waves(1060,d,SEA);tag('HE BET ON THE BRIDGE',X0,180,82,d,.1,C.K,C.W);if(d>2.1)tag('HE COULDN’T CLAIM',X0,326,92,d,2.2,C.R,C.W)}};
module.exports=S;
