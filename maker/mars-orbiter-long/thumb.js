const {cv,x,C,at,rr,ci,pl,tx,line}=require('./lib');const {createCanvas}=require('@napi-rs/canvas');
x.fillStyle='#141A2E';x.fillRect(0,0,1920,1080);for(let i=0;i<150;i++){x.fillStyle=i%6?'#fff9':C.Y;x.fillRect((i*733)%1920,(i*397)%1080,5,5)}
ci(1560,1010,620,'#C8552E',18);[[-.4,-.45,.14],[.2,-.6,.09],[-.05,-.15,.16],[-.68,-.15,.1]].forEach(([a,b,q])=>ci(1560+a*620,1010+b*620,q*620,'#A9431F',0));
at(1500,330,1.35,.42,()=>{for(let i=0;i<9;i++)pl([[-40-i*20,-100],[60,-90],[70,-260-i*26],[-20-i*20,-200-i*20]],[C.R,C.Y,'#F0A36B'][i%3]+'99',0);rr(-150,-12,90,24,4,C.G,7);for(let i=0;i<3;i++)rr(-150-(i+1)*118,-78,112,156,4,'#4A83D0',10);rr(-70,-100,140,200,10,'#E4ECEE',12);rr(-70,-30,140,44,0,C.Y,7);pl([[-26,100],[26,100],[42,140],[-42,140]],C.G,8);x.beginPath();x.arc(100,40,66,-1.2,1.2);x.closePath();x.fillStyle=C.W;x.fill();x.lineWidth=10;x.strokeStyle=C.K;x.stroke()});
tx('WARNING',60,560,265,C.W,{a:'left'});tx('LOST',60,870,370,C.Y,{a:'left'});rr(60,90,560,190,16,C.R,0);tx('5 MONTHS',340,190,140,C.W);
const c=createCanvas(1280,720),g=c.getContext('2d');g.drawImage(cv,0,0,1280,720);require('fs').writeFileSync(__dirname+'/../thumb.jpg',c.toBuffer('image/jpeg',90));
