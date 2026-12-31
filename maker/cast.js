const {W,H,x,C,cl,P,pop,E,IO,L,at,rr,ci,pl,tx,wd,pt,tag,bg,line,cross}=require('./lib.js');
const {sin,cos,PI,abs,min,max}=Math;const X0=505;
const GR='#7DBB4A',GD='#3F7A2B',PK='#F2A0A0',PD='#C9585B',BR='#9A6B3A';
const cam=(z,X,Y,f)=>{x.save();x.translate(540,760);x.scale(z,z);x.translate(-X,-Y);f();x.restore()};
const shake=(t,a)=>[a*sin(t*47),a*cos(t*39)];
function grad(a,b,y0=0,y1=H){const g=x.createLinearGradient(0,y0,0,y1);g.addColorStop(0,a);g.addColorStop(1,b);x.fillStyle=g;x.fillRect(-900,y0-(y0?0:900),W+1800,y1-y0+(y0?900:1800))}
function glow(X,Y,r,c){const g=x.createRadialGradient(X,Y,0,X,Y,r);g.addColorStop(0,c);g.addColorStop(1,c.slice(0,7)+'00');x.fillStyle=g;x.fillRect(X-r,Y-r,2*r,2*r)}
const limb=(a,b,c,col,w=30)=>{for(const [k,q] of [[w+14,C.K],[w,col]]){x.lineWidth=k;x.strokeStyle=q;x.lineCap='round';x.lineJoin='round';x.beginPath();x.moveTo(...a);x.quadraticCurveTo(...b,...c);x.stroke()}};
// our own cast: tall pebble heads, big brows, small bodies. origin at the feet, about 560 tall
function dude(X,Y,s,o={}){const {sk=C.S,top=C.W,hair='curl',hc='#5B3A22',mood='calm',look=[0,0],la=[-120,-150],ra=[120,-150],tilt=0,coat=0,tie,belly=0,bob=0,flip=1,legs=1,specs=0,front}=o;
 at(X,Y+bob,s,0,()=>{x.scale(flip,1);
 if(legs){limb([-34,-110],[-36,-60],[-36,-14],C.D,34);limb([34,-110],[36,-60],[36,-14],C.D,34);rr(-74,-22,56,26,12,C.K,0);rr(18,-22,56,26,12,C.K,0)}
 limb([-66,-262],[(-66+la[0])/2-26,(-262+la[1])/2+20],la,top);
 x.beginPath();x.moveTo(-72,-285);x.quadraticCurveTo(-92-belly*.8,-180,-74-belly*.3,-96);x.lineTo(74+belly*.3,-96);x.quadraticCurveTo(92+belly,-180,72,-285);x.closePath();x.fillStyle=top;x.fill();x.lineWidth=11;x.strokeStyle=C.K;x.stroke();
 if(coat){pl([[-26,-285],[0,-215],[26,-285]],coat,7);x.lineWidth=7;x.beginPath();x.moveTo(0,-215);x.lineTo(0,-100);x.stroke();rr(28,-190,34,30,4,C.W,5)}
 if(tie)pl([[-11,-272],[11,-272],[15,-205],[0,-186],[-15,-205]],tie,5);
 x.save();x.translate(0,-292);x.rotate(tilt);
 x.beginPath();x.moveTo(-88,-20);x.bezierCurveTo(-128,-110,-108,-236,0,-240);x.bezierCurveTo(108,-236,128,-110,88,-20);x.quadraticCurveTo(0,26,-88,-20);x.closePath();x.fillStyle=mood==='sick'?'#B9CC82':sk;x.fill();x.lineWidth=12;x.strokeStyle=C.K;x.stroke();
 x.fillStyle=hc;x.lineWidth=9;if(hair==='curl'){for(const [a,b,r] of [[-92,-168,30],[-66,-218,36],[-14,-244,40],[44,-234,38],[88,-184,30]])ci(a,b,r,hc,9);x.fillStyle=hc;x.beginPath();x.ellipse(0,-212,76,24,0,0,7);x.fill()}
 else if(hair==='bald'){ci(-106,-112,24,hc,8);ci(106,-112,24,hc,8)}
 else if(hair==='side'){x.beginPath();x.moveTo(-112,-130);x.quadraticCurveTo(-100,-262,20,-258);x.quadraticCurveTo(116,-240,112,-140);x.quadraticCurveTo(60,-206,-50,-196);x.quadraticCurveTo(-96,-180,-112,-130);x.fill();x.stroke()}
 else if(hair==='cap'){x.beginPath();x.moveTo(-116,-150);x.quadraticCurveTo(-104,-268,0,-268);x.quadraticCurveTo(104,-268,116,-150);x.closePath();x.fill();x.stroke();rr(20,-172,150,30,14,hc,9);ci(0,-268,12,hc,7)}
 else if(hair==='helmet'){x.beginPath();x.moveTo(-118,-158);x.quadraticCurveTo(-112,-282,0,-282);x.quadraticCurveTo(112,-282,118,-158);x.closePath();x.fill();x.stroke();rr(-140,-176,280,32,16,hc,9);rr(-20,-290,40,120,16,hc,8)}
 else if(hair==='crop'){x.beginPath();x.moveTo(-110,-140);x.lineTo(-104,-262);x.lineTo(104,-262);x.lineTo(110,-140);x.lineTo(78,-196);x.lineTo(-78,-196);x.closePath();x.fill();x.stroke()}
 else if(hair==='spike'){pl([[-112,-140],[-128,-230],[-76,-214],[-58,-290],[-8,-232],[34,-296],[58,-222],[122,-240],[112,-140],[60,-196],[-50,-196]],hc,9)}
 else if(hair==='long'){x.beginPath();x.moveTo(-122,-10);x.quadraticCurveTo(-150,-264,0,-266);x.quadraticCurveTo(150,-264,122,-10);x.lineTo(86,-20);x.quadraticCurveTo(108,-140,60,-186);x.quadraticCurveTo(-30,-170,-86,-150);x.quadraticCurveTo(-106,-90,-86,-20);x.closePath();x.fill();x.stroke()}
 const [u,v]=look,ey=-116+v,ex=38;const br=(a,b)=>{pl([[-62+u,-160+v+a],[-18+u,-160+v+b]],null,11,C.K,false);pl([[62+u,-160+v+a],[18+u,-160+v+b]],null,11,C.K,false)};
 if(mood==='laugh'||mood==='gulp'){for(const q of [-1,1])pl([[q*ex-20+u,ey+6],[q*ex+u,ey-12],[q*ex+20+u,ey+6]],null,10,C.K,false)}
 else if(mood==='shock'){for(const q of [-1,1]){ci(q*ex+u,ey,26,C.W,8);ci(q*ex+u*1.3,ey,8,C.K,0)}}
 else for(const q of [-1,1]){x.fillStyle=C.K;x.beginPath();x.ellipse(q*ex+u,ey,12,mood==='smug'||mood==='sick'?9:18,0,0,7);x.fill();ci(q*ex+u+4,ey-6,4,C.W,0)}
 if(specs)for(const q of [-1,1])ci(q*ex+u,ey,32,null,7);if(specs)pl([[-8+u,ey],[8+u,ey]],null,7,C.K,false);
 ({calm:()=>br(0,0),smile:()=>br(0,-8),smug:()=>br(8,14),angry:()=>br(-14,16),worry:()=>br(12,-14),shock:()=>br(-16,-24),laugh:()=>br(-6,-10),sick:()=>br(12,-10),gulp:()=>br(-8,-12)})[mood]();
 x.lineWidth=10;x.strokeStyle=C.K;x.beginPath();const my=-58+v;
 if(mood==='smile')x.arc(u,my-24,34,.35,PI-.35);else if(mood==='smug'){x.moveTo(u-26,my);x.quadraticCurveTo(u+8,my+14,u+34,my-14)}else if(mood==='worry'||mood==='angry')x.arc(u,my+22,28,PI+.4,-.4);else if(mood==='sick'){x.moveTo(u-34,my);for(let i=1;i<7;i++)x.lineTo(u-34+i*11,my+(i%2?-9:9))}else if(mood==='calm'){x.moveTo(u-22,my);x.lineTo(u+22,my)}
 x.stroke();if(mood==='laugh'){x.beginPath();x.arc(u,my-20,40,0,PI);x.closePath();x.fillStyle='#7A1F1A';x.fill();x.stroke();x.fillStyle=C.W;x.fillRect(u-32,my-16,64,10)}if(mood==='shock')ci(u,my,17,'#7A1F1A',8);if(mood==='gulp')ci(u,my-4,14,'#7A1F1A',8);
 x.restore();front&&front();
 limb([66,-262],[(66+ra[0])/2+26,(-262+ra[1])/2+20],ra,top);ci(la[0],la[1],21,sk,8);ci(ra[0],ra[1],21,sk,8)})}
module.exports={X0,cam,shake,grad,glow,limb,dude};
