const {cv,x,C,at,rr,ci,pl,tx}=require('./r/lib');const {createCanvas}=require('@napi-rs/canvas');
x.fillStyle='#1D2B45';x.fillRect(0,0,1920,1080);x.save();x.translate(1380,560);for(let i=0;i<16;i++){x.rotate(Math.PI/8);x.fillStyle='#26385A';x.beginPath();x.moveTo(0,0);x.lineTo(1800,-150);x.lineTo(1800,150);x.fill()}x.restore();
x.fillStyle=C.K;x.fillRect(0,930,1920,150);x.fillStyle='#8FA0AD';x.fillRect(0,936,1920,24);
at(1430,935,2.1,0,()=>{rr(-120,-34,240,34,8,'#5C6A75',10);ci(-76,4,20,C.D,8);ci(76,4,20,C.D,8);rr(-14,-60,28,30,3,C.G,7);pl([[-130,-120],[-104,-62],[104,-62],[130,-120],[112,-120],[90,-80],[-90,-80],[-112,-120]],'#AEBBC4',9)});
at(1400,480,2.9,-.16,()=>{for(let i=0;i<5;i++)at(-60+i*34,-50-18*(i%3),1,-.5+i*.25,()=>rr(-22,-44,44,80,14,[C.W,C.Y,C.B,'#E99BB0','#4F8F5B'][i],7));pl([[-34,-72],[-34,-108],[34,-108],[34,-72]],null,14,C.K,false);rr(-100,-72,200,144,18,C.R,11);pl([[-100,-60],[-50,-30],[0,-64],[50,-28],[100,-60]],null,9,C.K,false);ci(-30,2,18,C.W,6);ci(30,2,18,C.W,6);ci(-28,4,7,C.K,0);ci(32,4,7,C.K,0);ci(0,42,14,C.K,0)});
[[1040,250,.5,C.W],[1800,330,-.4,C.Y],[1090,640,.8,'#E99BB0'],[1800,660,.3,C.B]].forEach(([a,b,r,c])=>at(a,b,1.3,r,()=>rr(-38,-52,76,96,18,c,9)));
tx('IT ATE',90,250,330,C.W,{a:'left'});tx('AN',90,560,290,C.W,{a:'left'});tx('AIRPORT',90,820,290,C.Y,{a:'left'});
const c=createCanvas(1280,720);c.getContext('2d').drawImage(cv,0,0,1280,720);require('fs').writeFileSync(__dirname+'/thumb.jpg',c.toBuffer('image/jpeg',90));
