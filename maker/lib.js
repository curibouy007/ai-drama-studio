const {createCanvas,GlobalFonts}=require('@napi-rs/canvas');
GlobalFonts.registerFromPath(__dirname+'/anton.ttf','A');GlobalFonts.registerFromPath(__dirname+'/barlow.ttf','B');
const C={Y:'#F4B81C',K:'#15130F',R:'#D6311F',C:'#F4EAD3',W:'#FFFDF6',G:'#8C8573',T:'#1F6F78',B:'#3E6FA8',S:'#E9B48C',S2:'#8A5A3C',S3:'#C98F63',D:'#25221C'};
const W=+process.env.VW||1920,H=+process.env.VH||1080;const cv=createCanvas(W,H),x=cv.getContext('2d');
const cl=v=>v<0?0:v>1?1:v,P=(t,s,d=.5)=>cl((t-s)/d),io=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2,o=p=>1-Math.pow(1-p,3);
const pop=(t,s,d=.45)=>{const p=P(t,s,d);if(p<=0)return 0;const c=1.6;return 1+(c+1)*Math.pow(p-1,3)+c*Math.pow(p-1,2)};
const E=(t,s,d)=>o(P(t,s,d)),IO=(t,s,d)=>io(P(t,s,d)),L=(a,b,p)=>a+(b-a)*p;
function at(X,Y,s,r,f){if(typeof s==='number'&&s<=.001)return;x.save();x.translate(X,Y);if(r)x.rotate(r);x.scale(s,s);f();x.restore()}
function rr(X,Y,w,h,r,fill,sw=8,st=C.K){x.beginPath();x.roundRect(X,Y,w,h,r);if(fill){x.fillStyle=fill;x.fill()}if(sw){x.lineWidth=sw;x.strokeStyle=st;x.stroke()}}
function ci(X,Y,r,fill,sw=8,st=C.K){x.beginPath();x.arc(X,Y,Math.max(0,r),0,7);if(fill){x.fillStyle=fill;x.fill()}if(sw){x.lineWidth=sw;x.strokeStyle=st;x.stroke()}}
function pl(pts,fill,sw=8,st=C.K,close=true){x.beginPath();pts.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));if(close)x.closePath();if(fill){x.fillStyle=fill;x.fill()}if(sw){x.lineWidth=sw;x.strokeStyle=st;x.lineJoin='round';x.lineCap='round';x.stroke()}}
function tx(s,X,Y,z,fill=C.K,{f='A',a='center',m=1.0}={}){x.font=`${z}px ${f}`;x.fillStyle=fill;x.textAlign=a;x.textBaseline='middle';x.fillText(s,X,Y)}
const wd=(s,z,f='A')=>{x.font=`${z}px ${f}`;return x.measureText(s).width};
function pt(s,X,Y,z,t,st,fill=C.K,k={}){const p=pop(t,st);if(p>0)at(X,Y,p,k.r||0,()=>tx(s,0,0,z,fill,k))}
function tag(s,X,Y,z,t,st,bg=C.K,fg=C.W,r=0){const p=pop(t,st);if(p>0)at(X,Y,p,r,()=>{const w=wd(s,z)+z*.9;rr(-w/2,-z*.78,w,z*1.56,10,bg,0);tx(s,0,z*.03,z,fg)})}
const bg=c=>{x.fillStyle=c;x.fillRect(0,0,W,H)};
const floor=(y,c)=>{x.fillStyle=c;x.fillRect(0,y,W,H-y)};
// person: origin at feet, ~420 tall
function man(X,Y,s,{sh=C.B,sk=C.S,hr=C.K,tie,arm=[0,0],bob=0,w=false,flip=1,shrug=0}={}){at(X,Y+bob,s,0,()=>{x.scale(flip,1);
 rr(-52,-150,44,150,8,C.D);rr(8,-150,44,150,8,C.D);
 const A=(sx,a,l=1)=>{x.save();x.translate(sx,-318);x.rotate(a);rr(-20,-8,40,150*l,20,sh);ci(0,148*l,21,sk);x.restore()};
 A(-66,.12+arm[0]);
 pl([[-78,-335],[78,-335],[62,-130],[-62,-130]],sh);if(tie)pl([[-10,-330],[10,-330],[14,-230],[0,-212],[-14,-230]],tie,5);
 A(66,-.12-arm[1]);rr(-18,-368,36,40,8,sk);ci(0,-412,58,sk);
 x.beginPath();if(w){x.arc(0,-420,62,Math.PI*.95,Math.PI*2.05);x.lineTo(74,-330);x.lineTo(44,-350);x.lineTo(40,-425);x.lineTo(-40,-425);x.lineTo(-44,-350);x.lineTo(-74,-330)}else{x.arc(0,-418,60,Math.PI*.98,Math.PI*2.02);x.quadraticCurveTo(20,-440,-20,-436)}x.closePath();x.fillStyle=hr;x.fill();x.lineWidth=6;x.strokeStyle=C.K;x.stroke()})}
function can(X,Y,s,r=0,lab=C.R){at(X,Y,s,r,()=>{pl([[48,-54],[150,-54],[150,54],[48,54]],'#6B4A2B',7);for(let i=0;i<4;i++){x.fillStyle=C.C;x.fillRect(64+i*22,-46,10,12);x.fillRect(64+i*22,34,10,12)}rr(-52,-74,104,148,12,C.Y);x.fillStyle=lab;x.fillRect(-48,-26,96,52);rr(-34,-92,68,20,6,C.K,0);rr(-34,72,68,20,6,C.K,0);tx('FILM',0,2,34,C.W)})}
function cam(X,Y,s,c=C.D,r=0){at(X,Y,s,r,()=>{rr(-60,-112,120,50,10,c);rr(-150,-72,300,170,22,c);x.fillStyle=C.G;x.fillRect(-146,-30,292,14);ci(0,16,66,C.C);ci(0,16,44,C.K,6);ci(-14,2,12,C.W,0);ci(112,-46,12,C.R,5)})}
function proto(X,Y,s,r=0){at(X,Y,s,r,()=>{rr(-190,-140,300,280,16,C.B);rr(110,-110,80,220,10,C.G);rr(122,-70,56,90,6,C.K,5);ci(136,-26,9,C.C,3);ci(164,-26,9,C.C,3);ci(-60,-10,78,C.D);ci(-60,-10,48,C.K,6,C.G);ci(-76,-26,12,C.W,0);rr(-170,-176,150,38,8,C.D);for(let i=0;i<5;i++)rr(20+0*i,-100+i*42,62,18,4,C.C,4)})}
function photo(X,Y,s,r,draw,c=C.T){at(X,Y,s,r,()=>{rr(-95,-105,190,220,6,C.W,7);x.fillStyle=c;x.fillRect(-78,-88,156,150);x.save();x.beginPath();x.rect(-78,-88,156,150);x.clip();draw&&draw();x.restore()})}
const faces=n=>()=>{for(let i=0;i<n;i++){const X=(i-(n-1)/2)*56;pl([[X-36,70],[X-26,22],[X+26,22],[X+36,70]],[C.R,C.Y,C.B][i%3],4);ci(X,0,24,[C.S,C.S2,C.S3][i%3],4)}};
function tv(X,Y,s,draw){at(X,Y,s,0,()=>{pl([[-60,-190],[-130,-290]],null,8,C.K,false);pl([[-20,-190],[60,-300]],null,8,C.K,false);rr(-260,-190,520,390,30,'#8B5E3C');rr(-225,-155,370,320,34,C.K);x.save();x.beginPath();x.roundRect(-212,-142,344,294,24);x.clip();draw();x.restore();ci(200,-90,26,C.C);ci(200,-10,26,C.C);for(let i=0;i<4;i++){x.fillStyle=C.K;x.fillRect(172,60+i*22,56,8)}})}
// 100-dot style portrait, blocky grey
function pix(X,Y,w,n,seed=0){const q=w/n;for(let j=0;j<n;j++)for(let i=0;i<n;i++){const u=(i+.5)/n-.5,v=(j+.5)/n-.5;let g=.58-v*.12;const h=Math.hypot(u*1.12,v+.09);if(h<.31||(Math.abs(u)<.27&&v>-.1&&v<.2))g=.13;if(v>.1&&v<.3&&Math.abs(u)<.09)g=.72;if(Math.hypot(u*1.3,v+.05)<.245)g=.86;if(v<-.17&&Math.hypot(u*1.12,v+.09)<.31&&v<-.17-u*.18)g=.13;if(v>.26&&Math.abs(u)<.2+(v-.26)*1.1)g=.34;if(Math.hypot((Math.abs(u)-.085),(v+.055)*.8)<.022)g=.15;if(Math.abs(v-.075+u*u*4)<.013&&Math.abs(u)<.08)g=.35;g+=(((i*7919+j*104729+seed*31)%97)/97-.5)*.16;const c=Math.round(cl(g)*255);x.fillStyle=`rgb(${c},${c},${c})`;x.fillRect(X+i*q,Y+j*q,q+.6,q+.6)}}
function phone(X,Y,s,r=0,on=1){at(X,Y,s,r,()=>{rr(-80,-160,160,320,26,C.K);rr(-66,-132,132,250,8,C.C,0);if(on)faces(2)();ci(0,138,11,C.G,0);ci(46,-146,7,C.B,0)})}
function note(X,Y,s,r=0){at(X,Y,s,r,()=>{rr(-80,-42,160,84,6,'#7FA66A',6);ci(0,0,25,C.W,5);tx('$',0,2,34)})}
function bld(X,Y,w,h,c,rows,cols,lit=1){rr(X,Y-h,w,h,4,c);const gx=w/(cols+1),gy=h/(rows+1.2);let k=0;for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){x.fillStyle=(k++/(rows*cols))<lit?C.Y:C.D;x.fillRect(X+gx*(i+1)-gx*.28,Y-h+gy*(j+.7),gx*.56,gy*.56)}}
function arrow(X1,Y1,X2,Y2,p,c=C.K,w=16){if(p<=0)return;const a=Math.atan2(Y2-Y1,X2-X1),X=L(X1,X2,p),Y=L(Y1,Y2,p);pl([[X1,Y1],[X,Y]],null,w,c,false);x.save();x.translate(X,Y);x.rotate(a);pl([[24,0],[-26,-32],[-26,32]],c,4,c);x.restore()}
function line(pts,p,c,w=20){let T=0,s=[];for(let i=1;i<pts.length;i++){const d=Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]);s.push(d);T+=d}let r=T*p,q=[pts[0]];for(let i=0;i<s.length&&r>0;i++){const k=Math.min(1,r/s[i]);q.push([L(pts[i][0],pts[i+1][0],k),L(pts[i][1],pts[i+1][1],k)]);r-=s[i]}if(q.length>1)pl(q,null,w,c,false);return q[q.length-1]}
function cross(X,Y,s,p,c=C.R){if(p<=0)return;pl([[X-s,Y-s],[X-s+2*s*cl(p*2),Y-s+2*s*cl(p*2)]],null,s*.3,c,false);if(p>.5)pl([[X+s,Y-s],[X+s-2*s*cl(p*2-1),Y-s+2*s*cl(p*2-1)]],null,s*.3,c,false)}
const num=n=>Math.round(n).toString().replace(/\B(?=(\d{3})+$)/g,',');
// ---- helpers added 29 Dec 2026 ----
// video cassette, centre origin, 260x150
function tape(X,Y,s=1,r=0,c=C.R,lab=''){at(X,Y,s,r,()=>{rr(-130,-75,260,150,10,C.D);rr(-100,-52,200,62,6,c,5);rr(-78,20,156,38,8,C.K,4,C.G);ci(-48,39,13,C.C,0);ci(48,39,13,C.C,0);if(lab)tx(lab,0,-20,40,C.W)})}
function disc(X,Y,s=1,a=0){at(X,Y,s,a,()=>{ci(0,0,90,'#C9D3D6');x.fillStyle='#ffffffaa';x.beginPath();x.moveTo(0,0);x.arc(0,0,84,-.5,.1);x.fill();x.beginPath();x.moveTo(0,0);x.arc(0,0,84,2.6,3.3);x.fill();ci(0,0,28,C.C,6);ci(0,0,10,C.K,0)})}
function envl(X,Y,s=1,r=0,c=C.R){at(X,Y,s,r,()=>{rr(-130,-85,260,170,8,c);pl([[-126,-80],[0,20],[126,-80]],null,8,C.K,false)})}
// generic video shop, origin bottom centre, 640 wide 430 tall
function shop(X,Y,s=1,{name='VIDEO',lit=1,c1=C.B,c2=C.Y,wall=C.W}={}){at(X,Y,s,0,()=>{rr(-320,-400,640,400,6,wall);rr(-330,-440,660,120,8,lit?c1:C.D);tx(name,0,-378,92,lit?c2:C.G);x.fillStyle=lit?'#FFE9A8':'#3a372f';x.fillRect(-285,-250,330,190);x.lineWidth=7;x.strokeStyle=C.K;x.strokeRect(-285,-250,330,190);if(lit)for(let j=0;j<2;j++)for(let i=0;i<8;i++){x.fillStyle=[C.R,C.T,C.K,C.B][(i*3+j)%4];x.fillRect(-270+i*39,-236+j*92,28,64)}rr(110,-260,150,260,4,lit?C.T:C.D);ci(136,-125,8,C.Y,0);for(let i=0;i<8;i++){x.fillStyle=i%2?C.W:(lit?c1:C.G);x.beginPath();x.roundRect(-320+i*80,-316,80,46,[0,0,20,20]);x.fill()}x.lineWidth=6;x.beginPath();x.moveTo(-320,-316);x.lineTo(320,-316);x.stroke()})}
function crowd(X,Y,n,w,s=1,t=0,k=0){for(let q=0;q<n;q++){const i=q+k;const px=X-w/2+(q+.5)*w/n,py=Y+5*Math.sin(t*3+i*1.9);at(px,py,s,0,()=>{pl([[-50,90],[-38,10],[38,10],[50,90]],[C.R,C.Y,C.B,C.T,C.W][(i*7)%5],6);ci(0,-26,36,[C.S,C.S2,C.S3][(i*5)%3],6);x.fillStyle=[C.K,'#4A2F1C',C.G,C.K][i%4];x.beginPath();x.arc(0,-32,37,Math.PI,0);x.fill()})}}
function bubble(X,Y,w,h,lines,z,t,st,c=C.K,tail=-1){const p=pop(t,st);if(p>0)at(X,Y,p,0,()=>{pl([[tail*w*.28-30,h/2-8],[tail*w*.28+34,h/2-8],[tail*w*.32,h/2+64]],C.W);rr(-w/2,-h/2,w,h,34,C.W);x.fillStyle=C.W;x.fillRect(tail*w*.28-22,h/2-22,48,20);lines.forEach((s,i)=>tx(s,0,(i-(lines.length-1)/2)*z*1.18+z*.05,z,c))})}
function sheet(X,Y,w,h,r=0,s=1,f){at(X,Y,s,r,()=>{rr(-w/2,-h/2,w,h,8,C.W,8);f&&f()})}
const rows=(X,Y,w,n,g=34)=>{for(let i=0;i<n;i++){x.fillStyle='#C9C2B0';x.fillRect(X,Y+i*g,w*(i%3==2?.65:1),12)}};
module.exports={W,H,tape,disc,envl,shop,crowd,bubble,sheet,rows,cv,x,C,cl,P,io,o,pop,E,IO,L,at,rr,ci,pl,tx,wd,pt,tag,bg,floor,man,can,cam,proto,photo,faces,tv,pix,phone,note,bld,arrow,line,cross,num};
