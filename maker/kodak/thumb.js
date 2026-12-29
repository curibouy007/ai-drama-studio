const {cv,x,C,at,rr,pl,tx,proto,ci}=require('./lib');const {createCanvas}=require('@napi-rs/canvas');
x.fillStyle=C.Y;x.fillRect(0,0,1920,1080);
x.save();x.translate(1390,560);for(let i=0;i<18;i++){x.rotate(Math.PI/9);x.fillStyle='#E0A40F';x.beginPath();x.moveTo(0,0);x.lineTo(1500,-120);x.lineTo(1500,120);x.fill()}x.restore();
// film box split open
const zig=[[0,-330],[46,-210],[-36,-90],[40,30],[-30,150],[34,260],[0,330]];
const half=(dx,r,sgn)=>at(1420+dx,560,1.0,r,()=>{const e=sgn*270;pl([[e,-330],...zig,[e,330]],C.W,16);x.save();x.beginPath();x.moveTo(e,-330);zig.forEach(p=>x.lineTo(...p));x.lineTo(e,330);x.clip();x.fillStyle=C.R;x.fillRect(-280,-120,560,240);tx('FILM',0,4,230,C.W);x.restore();pl([[e,-330],...zig,[e,330]],null,16)});
half(-190,-.13,-1);half(190,.13,1);proto(1455,580,1.0,-.05);
tx('THEY',70,345,370,C.K,{a:'left'});tx('KNEW',70,755,370,C.R,{a:'left'});
const c=createCanvas(1280,720),g=c.getContext('2d');g.drawImage(cv,0,0,1280,720);require('fs').writeFileSync('thumb.jpg',c.toBuffer('image/jpeg',92));
