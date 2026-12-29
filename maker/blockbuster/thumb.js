const {cv,x,C,at,rr,ci,pl,tx,shop,envl}=require('./lib');const {createCanvas}=require('@napi-rs/canvas');
x.fillStyle=C.Y;x.fillRect(0,0,1920,1080);x.save();x.translate(1400,560);for(let i=0;i<18;i++){x.rotate(Math.PI/9);x.fillStyle='#E0A40F';x.beginPath();x.moveTo(0,0);x.lineTo(1500,-120);x.lineTo(1500,120);x.fill()}x.restore();
const Z=[[1540,-20],[1460,380],[1530,560],[1450,760],[1510,1100]];
const S=(o,e)=>{x.save();x.beginPath();x.moveTo(e,-20);Z.forEach(p=>x.lineTo(...p));x.lineTo(e,1100);x.closePath();x.clip();if(o.lit===0){x.fillStyle=C.K;x.fillRect(0,0,1920,1080)}shop(1480,950,1.27,o);x.restore()};
S({c1:'#2C4F9E'},0);S({c1:'#2C4F9E',lit:0,wall:C.G},1920);pl(Z,null,24,C.R,false);
tx('IT WAS',60,330,330,C.K,{a:'left'});tx('WINNING',50,700,300,C.R,{a:'left'});
const c=createCanvas(1280,720),g=c.getContext('2d');g.drawImage(cv,0,0,1280,720);require('fs').writeFileSync(__dirname+'/../thumb.jpg',c.toBuffer('image/jpeg',90));
