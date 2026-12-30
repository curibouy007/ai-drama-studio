const {cv,x,C,at,rr,ci,pl,tx,line}=require('./lib');const {createCanvas}=require('@napi-rs/canvas');
x.fillStyle=C.Y;x.fillRect(0,0,1920,1080);x.save();x.translate(1330,640);for(let i=0;i<18;i++){x.rotate(Math.PI/9);x.fillStyle='#E0A40F';x.beginPath();x.moveTo(0,0);x.lineTo(1700,-130);x.lineTo(1700,130);x.fill()}x.restore();
x.fillStyle='#D98E4A';x.fillRect(0,900,1920,180);x.fillStyle=C.K;x.fillRect(0,894,1920,12);
at(720,960,2.15,0,()=>{rr(-200,-90,400,100,50,C.D,9);for(let i=0;i<6;i++)ci(-145+i*58,-40,25,C.G,5);pl([[-190,-90],[-160,-170],[150,-170],[200,-90]],'#6B7040',9);rr(60,-230,190,30,6,'#6B7040',7);pl([[-90,-170],[-70,-266],[60,-266],[86,-170]],'#7d8450',9)});
at(1560,760,2.35,-.25,()=>{x.beginPath();x.moveTo(-100,0);x.bezierCurveTo(-110,-74,-30,-74,0,-40);x.bezierCurveTo(30,-74,120,-74,106,4);x.bezierCurveTo(110,74,30,74,0,42);x.bezierCurveTo(-30,74,-110,70,-100,0);x.fillStyle='#E0B26A';x.fill();x.lineWidth=9;x.strokeStyle=C.K;x.stroke();for(const [a,b] of[[-66,30],[-20,20],[66,30],[30,34],[-80,8],[84,6]])rr(a-9,b-4,18,8,4,'#7A5A3C',0);
 pl([[-62,-34],[-24,-18]],null,9,C.K,false);pl([[62,-34],[24,-18]],null,9,C.K,false);ci(-40,-4,9,C.K,0);ci(40,-4,9,C.K,0)});
tx('TANK VS',110,190,265,C.K,{a:'left'});tx('PEANUT',1000,190,265,C.R,{a:'left'});
const c=createCanvas(1280,720),g=c.getContext('2d');g.drawImage(cv,0,0,1280,720);require('fs').writeFileSync(__dirname+'/../thumb.jpg',c.toBuffer('image/jpeg',90));
