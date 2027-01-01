const {cv,x,C,at,rr,ci,pl,tx}=require('./r/lib');const {createCanvas}=require('@napi-rs/canvas');
x.fillStyle=C.R;x.fillRect(0,0,1920,1080);x.save();x.translate(1400,600);for(let i=0;i<16;i++){x.rotate(Math.PI/8);x.fillStyle='#BB2415';x.beginPath();x.moveTo(0,0);x.lineTo(1900,-160);x.lineTo(1900,160);x.fill()}x.restore();
at(1400,1040,2.25,.05,()=>{const P=[[-125,-430],[125,-430],[95,0],[-95,0]];x.save();x.beginPath();P.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.closePath();x.fillStyle='#FFF6DC';x.fill();x.clip();x.fillStyle='#E8A020';x.fillRect(-130,-345,260,350);x.restore();
for(let i=0;i<6;i++)ci(-105+i*42,-425,32,'#FFF6DC',0);pl(P,null,14);
[[-70,-290,.3],[60,-310,1],[-20,-250,2],[75,-210,.5],[-80,-180,1.4],[-55,-70,2.2],[55,-60,.2],[0,-35,1.1],[-75,-120,.7],[80,-130,2.6]].forEach(([a,b,r])=>at(a,b,1.9,r,()=>pl([[-9,-5],[2,-10],[10,-2],[5,9],[-7,7]],C.W,3)));
ci(-34,-170,20,C.W,6);ci(34,-170,20,C.W,6);ci(-30,-162,8,C.K,0);ci(38,-162,8,C.K,0);x.lineWidth=11;x.strokeStyle=C.K;x.lineCap='round';x.beginPath();x.arc(0,-82,26,Math.PI+.3,-.3);x.stroke()});
const T=(s,y,z,c)=>{x.font=z+'px A';x.textAlign='left';x.textBaseline='middle';x.lineJoin='round';x.lineWidth=30;x.strokeStyle=C.K;x.strokeText(s,80,y);x.fillStyle=c;x.fillText(s,80,y)};
T('WHAT’S',270,330,C.W);T('IN THE',560,250,C.W);T('BEER?',850,370,C.Y);
const c=createCanvas(1280,720);c.getContext('2d').drawImage(cv,0,0,1280,720);require('fs').writeFileSync(__dirname+'/thumb.jpg',c.toBuffer('image/jpeg',90));
