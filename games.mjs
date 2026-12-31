// node games.mjs N MODE [tries]  -> races/raceN.json    MODE: ring | tiles | dig | rain | split | smash   (the lava race is sim.mjs)
// Physics decides. The picker looks only at length, closeness and lead changes, NEVER at who wins.
import * as P from 'planck';import fs from 'fs';import {CAST,PAY} from './cast.mjs';
const V=P.Vec2,W=5.2,rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const PAL={R:'#ff3b57',W:'#ffd3dc',Y:'#ffcf24',K:'#4a2a1a',G:'#ffb300'};
export const SHAPES={HEART:['.RR...RR.','RWRR.RRRR','RWRRRRRRR','RRRRRRRRR','.RRRRRRR.','..RRRRR..','...RRR...','....R....'],
 SMILEY:['..YYYYY..','.YYYYYYY.','YYKYYYKYY','YYKYYYKYY','YYYYYYYYY','YKYYYYYKY','YYKKKKKYY','.YYYYYYY.','..YYYYY..'],
 STAR:['....G....','...GGG...','GGGGGGGGG','.GGGGGGG.','..GGGGG..','.GGG.GGG.','.GG...GG.']};
const NEXTSHAPE=process.env.NEXTSHAPE||'STAR';
const f3=x=>+x.toFixed(3);
export function game(mode,seed,layout=0){const R=rng(seed),w=new P.World({gravity:V(0,{ring:-10,tiles:-24,dig:-24,rain:-24,split:-13,smash:-20}[mode])}),spec=[],dyn=[],C={o:[],coins:[],finish:-16},ev=[],hits=[],fr=[],cr=[],score=[],rank=[];
 const wall=w.createBody(),sh=[0,1,2,3,4,5].map(i=>[R(),i]).sort((a,b)=>a[0]-b[0]).map(a=>a[1]);let t=0;const dt=1/60;
 if(mode!='ring')for(const s of[-1,1])wall.createFixture(new P.Box(.5,60,V(s*(W+.5),0),0),{friction:0,restitution:.6});
 const add=(sp,b)=>{spec.push(sp);dyn.push(b);return dyn.length-1};
 const mk=(i,x,y,o={})=>{const b=w.createDynamicBody({position:V(x,y),angularDamping:.4,bullet:true,...o.b});b.createFixture(new P.Box(.48,.48),{density:1,friction:.3,restitution:.3,...o.f});b.setUserData({i});return b};
 let lava=999;const lavaAt=t=>8.6-.35*t-C.lavaV*t*t;let dynPos,B,LEN=60,tick=()=>{},live=[0,1,2,3,4,5],out=[],over=0,win=-1,touched=[];const sc=[0,0,0,0,0,0],scT=[0,0,0,0,0,0];
 const kill=(i,x,y)=>{if(win>=0||live.length<2)return;live=live.filter(j=>j!=i);out.push(i);ev.push({t,e:'out',i,x,y});w.destroyBody(B[i])};
 w.on('begin-contact',c=>{const a=c.getFixtureA().getBody().getUserData(),b=c.getFixtureB().getBody().getUserData();for(const[p,q]of[[a,b],[b,a]])if(p&&p.i!=null&&q&&q.k!=null)touched.push([p.i,q.k])});
 w.on('post-solve',(c,im)=>{const a=c.getFixtureA().getBody().getUserData(),b=c.getFixtureB().getBody().getUserData(),i=a?.i??b?.i,p=im.normalImpulses[0]||0;if(i!=null&&p>1.5)hits.push([f3(t),i,+Math.min(p,14).toFixed(1),a?.bump||b?.bump?'bump':a?.i!=null&&b?.i!=null?'box':'wall'])});
 if(mode=='ring'){const n=40,Rr=4.75,cy=-1,seg=[],w0=(R()<.5?-1:1)*.75;const ring=w.createKinematicBody({position:V(0,cy)});
  for(let k=0;k<n;k++){const a=(k+.5)/n*2*Math.PI;const fx=ring.createFixture(new P.Box(.4,.16,V(Math.cos(a)*Rr,Math.sin(a)*Rr),a+Math.PI/2),{friction:.35,restitution:1.0});seg.push({fx,a});add({w:.8,h:.34,c:'spin'},null)}
  const g0=Math.floor(R()*n);let gone=0,next=0;const drop=()=>{const k=(g0+(gone%2?-1:1)*Math.ceil(gone/2)+n*4)%n;if(seg[k].fx){ring.destroyFixture(seg[k].fx);seg[k].fx=null;seg[k].t=t}gone++};
  for(let j=0;j<4;j++)drop();ring.setAngularVelocity(w0);
  B=sh.map((_,i)=>i);sh.forEach((i,p)=>{const a=p/6*2*Math.PI;B[i]=mk(i,Math.cos(a)*2.1,cy+Math.sin(a)*2.1,{f:{restitution:.95,friction:.2}});B[i].setLinearVelocity(V((R()-.5)*8,(R()-.5)*8))});
  next=3.2;tick=()=>{if(t>next){drop();next=t+.95}for(const i of[...live]){const p=B[i].getPosition(),v=B[i].getLinearVelocity();const s=v.length();if(s<5&&t>.3)B[i].setLinearVelocity(V(v.x*1.03+(R()-.5)*.8,v.y*1.03+.3));if(s>13)B[i].setLinearVelocity(V(v.x*12/s,v.y*12/s));if(p.y<-9.2)kill(i,p.x,-8.8)}
   dynPos=()=>{const A=ring.getAngle();return seg.map(s=>{const a=s.a+A;const u=s.fx?0:t-s.t;return u>1.2?0:[f3(Math.cos(a)*(Rr+u*2)),f3(cy+Math.sin(a)*(Rr+u*2)-6*u*u),f3(a+Math.PI/2+u*5)]})}};LEN=32}
 if(mode=='dig'&&layout==2)C.lavaV=+(process.env.LAVA||.018);
 dynPos=dynPos||(()=>dyn.map(b=>b&&!b.gone?(p=>[f3(p.x),f3(p.y),f3(b.getAngle())])(b.getPosition()):0));
 const hopper=(vy,vx,gap)=>{const nx=[0,1,2,3,4,5].map(()=>.5+R()*.4);return aim=>{for(const i of live){if(t<nx[i])continue;const v=B[i].getLinearVelocity();if(Math.abs(v.y)>1.2)continue;const d=aim?aim(i):(R()-.5)*2;B[i].setLinearVelocity(V(d*vx,vy*(.8+R()*.4)));B[i].setAngularVelocity(-d*4);ev.push({t,e:'hop',i});nx[i]=t+gap*(.7+R()*.6)}}};
 if(mode=='tiles'){const T=[];for(let l=0;l<3;l++)for(let k=0;k<9;k++){const b=w.createBody({position:V((k-4)*1.155,2.2-l*4)});b.createFixture(new P.Box(.55,.2),{friction:.6,restitution:.05});const id=add({w:1.08,h:.42,c:['spin','bump','peg'][l]},b);b.setUserData({k:id});T.push({b,id})}
  sh.forEach((i,p)=>{});B=[];sh.forEach((i,p)=>B[i]=mk(i,(p-2.5)*1.7,4));const hop=hopper(8.5,3.4,.55),due={};
  tick=()=>{hop();for(const[i,k]of touched)if(due[k]==null&&t>.25)due[k]=t+Math.max(.35,1.05-t*.035);for(const k in due)if(due[k]&&t>due[k]){const b=dyn[k];b.setDynamic();b.getFixtureList().setFilterMaskBits?.(0);b.getFixtureList().setSensor(true);b.setAngularVelocity((R()-.5)*6);b.setAwake(true);due[k]=0;b.d=t}
   dyn.forEach(b=>{if(b.d&&t-b.d>1.1)b.gone=1});for(const i of[...live]){const p=B[i].getPosition();if(p.y<-9.6)kill(i,p.x,-8.8)}};C.lavaB=-8.9;LEN=30}
 if(mode=='dig'){const rows=11,hp0=[1,1,1,1,2,2,2,2,2,3,3].slice(0,rows),br={};for(let k=1;k<6;k++)C.o.push({k:'bar',x:-W+k*W/3,y:-2.6,w:.12,h:15.5,a:0});for(let k=1;k<6;k++)wall.createFixture(new P.Box(.06,20,V(-W+k*W/3,0),0),{friction:0,restitution:.3});
  B=[];sh.forEach((i,p)=>{const x=-W+(p+.5)*W/3;B[i]=mk(i,x,4.7,{f:{restitution:0,friction:.05},b:{fixedRotation:false,angularDamping:2}});const h=hp0.map(v=>[R(),v]).sort((a,b)=>a[0]-b[0]).map(a=>a[1]);if(layout)h[rows-1]=layout==2?6:8;h.forEach((v,r)=>{const b=w.createBody({position:V(x,3.2-r*1.12)});b.createFixture(new P.Box(.72,.5),{friction:.1,restitution:0});const id=add({w:1.46,h:1.0,c:'hp',hp:v},b);b.setUserData({k:id});br[id]={hp:v,b}})});
  const cd=[0,0,0,0,0,0];spec.hpEv=1;tick=()=>{for(const[i,k]of touched){if(t<cd[i]||!br[k]||br[k].hp<1)continue;cd[i]=t+.16;br[k].hp--;ev.push({t,e:'hit',i,k,hp:br[k].hp});if(!br[k].hp){br[k].b.gone=1;w.destroyBody(br[k].b);const p=br[k].b.getPosition();ev.push({t,e:'smash',i,x:p.x,y:p.y});sc[i]++;scT[i]=t}B[i].hopNow=1}
   for(const i of live){const b=B[i];if(b.hopNow){b.setLinearVelocity(V((R()-.5)*1.5,6.2+R()*3.2));b.setAngularVelocity((R()-.5)*7);b.hopNow=0}if(sc[i]>=rows&&win<0){win=i;over=t+1.3;ev.push({t,e:'finish',i,pl:1})}}
   if(C.lavaV&&win<0){lava=lavaAt(t);for(const i of[...live])if(B[i].getPosition().y+.5>lava)kill(i,B[i].getPosition().x,B[i].getPosition().y)}
   const st=live.filter(i=>{const q=Math.abs(B[i].getLinearVelocity().y)<.1;B[i].still=q?(B[i].still||0)+1:0;return C.lavaV?B[i].still>2:q});for(const i of st)B[i].hopNow=1};LEN=34}
 if(mode=='rain'){wall.createFixture(new P.Box(W,.5,V(0,-7.9),0),{friction:.5});C.o.push({k:'bar',x:0,y:-7.9,w:10.4,h:1,a:0});for(const[x,y,l]of[[-3.4,-4.2,2.8],[3.4,-4.2,2.8],[0,-.8,3]]){C.o.push({k:'bar',x,y,w:l,h:.36,a:0});wall.createFixture(new P.Box(l/2,.18,V(x,y),0),{friction:.5,restitution:.1})}
  B=[];sh.forEach((i,p)=>B[i]=mk(i,(p-2.5)*1.7,-6.6));const N=54,co=[];for(let k=0;k<N;k++){const T0=.2+k*.265+R()*.1;add({coin:1},{gone:1});const v=3+R()*1.6,pre=T0<2.4;co.push({T0:pre?0:T0,x:(R()-.5)*9,y:pre?10-(2.4-T0)*4.5:10,v,k})}
  const hop=hopper(11.5,5.2,.42),pos={};dynPos=()=>co.map(c=>c.on?[f3(c.x),f3(c.y),0]:0);C.timer=15;
  tick=()=>{for(const c of co){if(!c.on&&!c.d&&t>=c.T0)c.on=1;if(c.on){c.y=Math.max(c.y-c.v*dt,-6.95);for(const i of live){const p=B[i].getPosition();if(t<15&&Math.hypot(p.x-c.x,p.y-c.y)<.95){c.on=0;c.d=1;sc[i]++;scT[i]=t;ev.push({t,e:'coin',i,x:c.x,y:c.y});break}}}}
   hop(i=>{const p=B[i].getPosition();const n=co.filter(c=>c.on).map(c=>[Math.abs(c.x-p.x)+Math.abs(c.y-p.y)*.5+R()*3,c]).sort((a,b)=>a[0]-b[0])[0];return n?Math.max(-1,Math.min(1,(n[1].x-p.x)/3+(R()-.5)*.7)):(R()-.5)*2});
   if(t>=15&&win<0){win=order()[0];over=t+1.3;ev.push({t,e:'finish',i:win,pl:1})}};LEN=18}
 // split: every touch of a magic bumper (or the magic cross) makes one more box of that colour; minis split too, once each. Most boxes after 14 s wins.
 if(mode=='split'){const top=4.5,flo=-7.9,CAP=170;wall.createFixture(new P.Box(W,.5,V(0,flo),0),{friction:.5});wall.createFixture(new P.Box(W,.3,V(0,top),0),{friction:0,restitution:.6});C.o.push({k:'bar',x:0,y:flo,w:10.4,h:1,a:0},{k:'bar',x:0,y:top,w:10.4,h:.5,a:0});
  let X;if(layout){X=w.createKinematicBody({position:V(0,-1.2)});X.setUserData({bump:1});for(const a of[0,Math.PI/2]){X.createFixture(new P.Box(3.1,.2,V(0,0),a),{friction:.3,restitution:.8});add({w:6.2,h:.4,c:'bump',a},X)}X.setAngularVelocity(R()<.5?-1.9:1.9)}
  else for(const[x,y,r]of[[-2.7,1.4,.75],[2.7,1.4,.75],[0,-.9,.9],[-3.1,-3.1,.7],[3.1,-3.1,.7]]){const b=w.createBody();b.createFixture(new P.Circle(V(x,y),r),{friction:.1,restitution:1.1});b.setUserData({bump:1});C.o.push({k:'peg',x,y,r,b:1})}
  B=[];sh.forEach((i,p)=>{B[i]=mk(i,(p-2.5)*1.6,3.2,{f:{restitution:.85}});B[i].setLinearVelocity(V((R()-.5)*7,-5));sc[i]=1});
  const q=[],cool={},mini=[];w.on('begin-contact',c=>{const a=c.getFixtureA().getBody(),b=c.getFixtureB().getBody();for(const[p,z]of[[a,b],[b,a]]){const u=p.getUserData();if(z.getUserData()?.bump&&u&&(u.i!=null||u.m!=null))q.push([p,u])}});
  tick=()=>{for(const[p,u]of q.splice(0)){if(win>=0||mini.length>=CAP||t>=14)continue;const id=u.i!=null?'b'+u.i:'m'+u.n;if(cool[id]>t)continue;cool[id]=u.i!=null?t+.22:1e9;const i=u.i??u.m,o=p.getPosition(),b=w.createDynamicBody({position:V(o.x,Math.min(3.6,o.y+.2)),angularDamping:.5});b.createFixture(new P.Box(.27,.27),{density:.35,friction:.35,restitution:.4});b.setUserData({m:i,n:mini.length});cool['m'+mini.length]=t+.5;b.setLinearVelocity(V((R()-.5)*9,3+R()*5));mini.push(b);add({mini:i,t:f3(t)},b);sc[i]++;scT[i]=t;ev.push({t,e:'split',i,x:o.x,y:o.y,n:mini.length})}
   for(const b of B){const v=b.getLinearVelocity(),s=v.length();if(s<5)b.setLinearVelocity(V(v.x*1.05+(R()-.5)*1.6,v.y+(b.getPosition().y<-1?.9:-.3)));if(s>13)b.setLinearVelocity(V(v.x*12/s,v.y*12/s))}
   if((t>=14||mini.length>=CAP)&&win<0){win=order()[0];over=t+1.3;ev.push({t,e:'finish',i:win,pl:1})}};
  dynPos=()=>dyn.map((b,k)=>{const p=b.getPosition();return[f3(p.x),f3(p.y),f3(b.getAngle()+(spec[k].a||0))]});C.timer=14;LEN=18}
 // smash: a wall of blocks in the shape of four digits; who breaks a block gets the point; ends when the last block is gone.
 if(mode=='smash'){const G={2:'111001111100111',0:'111101101101111',6:'111100111101111',7:'111001001001001'},cell=(s)=>[...s].flatMap((d,n)=>[...G[d]].map((v,j)=>v=='1'?[(j%3)+(n%2)*4,(j/3|0)+(n>>1)*6]:0).filter(Boolean)),pos=([c,r])=>[(c-3)*1.3,1.9-r*.86];
  const S=SHAPES[layout],art=n=>{const A=SHAPES[n],c=A[0].length,px=10/c;return A.flatMap((r,y)=>[...r].map((v,x)=>v=='.'?0:[(x-(c-1)/2)*px,1.9-y*.86,PAL[v],px]).filter(Boolean))};
  wall.createFixture(new P.Box(W,.5,V(0,-7.9),0),{friction:.5});wall.createFixture(new P.Box(W,.3,V(0,5.1),0),{friction:0});C.o.push({k:'bar',x:0,y:-7.9,w:10.4,h:1,a:0});C.reveal=S?art(NEXTSHAPE):cell('2027').map(pos);
  const br={};const wallB=S?art(layout):cell('2026').map(pos),P2=wallB.length>50?.1:.4;for(const[x,y,col,px=1.3]of wallB){const hp=R()<P2?2:1,b=w.createBody({position:V(x,y)});b.createFixture(new P.Box(px/2-.04,.39),{friction:.1,restitution:.5});const id=add({w:px-.06,h:.8,c:'hp',hp,col},b);b.setUserData({k:id});br[id]={hp,b,x,y}}
  B=[];sh.forEach((i,p)=>{B[i]=mk(i,(p-2.5)*1.6,3.5+(p%2)*.7);B[i].setLinearVelocity(V((R()-.5)*3,-6))});const cd=[0,0,0,0,0,0],nx=[0,0,0,0,0,0];
  tick=()=>{for(const[i,k]of touched){const q=br[k];if(t<cd[i]||!q||q.hp<1||win>=0)continue;cd[i]=t+.14;q.hp--;ev.push({t,e:'hit',i,k,hp:q.hp});if(!q.hp){q.b.gone=1;w.destroyBody(q.b);ev.push({t,e:'smash',i,x:q.x,y:q.y});sc[i]++;scT[i]=t}B[i].kick=1}
   const left=Object.values(br).filter(q=>q.hp>0);for(const i of live){const b=B[i],p=b.getPosition(),v=b.getLinearVelocity();if(b.kick){b.kick=0;b.setLinearVelocity(V(v.x+(R()-.5)*5,3+R()*4));b.setAngularVelocity((R()-.5)*8);nx[i]=t+.25;continue}
    if(t<nx[i]||Math.abs(v.y)>1.2)continue;nx[i]=t+.3+R()*.35;const q=left.map(q=>[Math.abs(q.x-p.x)+Math.abs(q.y-p.y)*.6+R()*3,q]).sort((a,b)=>a[0]-b[0])[0]?.[1];if(!q||win>=0){b.setLinearVelocity(V((R()-.5)*3,7));continue}
    const dy=Math.max(0,q.y-p.y),vy=Math.min(21,Math.sqrt(40*(dy+1.2))),T=vy/20;b.setLinearVelocity(V(Math.max(-9,Math.min(9,(q.x-p.x)/T+(R()-.5)*2)),vy));b.setAngularVelocity((R()-.5)*9)}
   if(!left.length&&win<0){win=order()[0];over=t+(S?2.7:2.1);ev.push({t,e:'finish',i:win,pl:1})}};LEN=32}
 const order=()=>mode=='ring'||mode=='tiles'?[...live].sort((a,b)=>mode=='tiles'?B[b].getPosition().y-B[a].getPosition().y||a-b:a-b).concat([...out].reverse()):[0,1,2,3,4,5].sort((a,b)=>out.indexOf(b)<0&&out.indexOf(a)>=0?1:out.indexOf(a)<0&&out.indexOf(b)>=0?-1:out.indexOf(a)>=0?out.indexOf(b)-out.indexOf(a):sc[b]-sc[a]||scT[a]-scT[b]||a-b);
 let lead=-1,lc=0,lt=0;for(let n=0;n<LEN*60;n++){t=n*dt;touched=[];w.step(dt,8,4);tick();
  if((mode=='ring'||mode=='tiles')&&live.length<=1&&win<0){win=live[0];over=t+1.4;B[win].setGravityScale(0);B[win].getFixtureList().setSensor(true);ev.push({t,e:'finish',i:win,pl:1})}
  if(win>=0&&(mode=='ring'||mode=='tiles')){const p=B[win].getPosition();B[win].setLinearVelocity(V(-p.x*4,(-.5-p.y)*4));B[win].setAngularVelocity(-B[win].getAngle()*4)}
  const o=order();if((mode=='dig'||mode=='rain'||mode=='split'||mode=='smash')&&t>1.5&&win<0&&o[0]!=lead&&t-lt>.6&&sc[o[0]]>(lead<0?0:sc[lead])){lead=o[0];lc++;lt=t;ev.push({t,e:'lead',i:lead})}
  if(n%2==0){fr.push([...B.map((b,i)=>out.includes(i)?0:(p=>[f3(p.x),f3(p.y),f3(b.getAngle())])(b.getPosition())),[],lava]);cr.push(dynPos());rank.push(o);score.push([...sc])}
  if(win>=0&&t>over)break}
 const place=win>=0?[win,...order().filter(i=>i!=win)]:[];const outs=ev.filter(e=>e.e=='out').map(e=>e.t),T1=ev.find(e=>e.e=='finish')?.t;
 return{place,ev,hits,fr,cr,spec,rank,score:mode=='rain'||mode=='split'||mode=='smash'?score:null,scoreEnd:sc,C,got:[],bux:[0,0,0,0,0,0],leadCh:lc,endT:T1||99,outN:outs.length,gap:mode=='ring'||mode=='tiles'?(outs.at(-1)-outs.at(-2)):0,win}}
if(process.argv[1].endsWith('games.mjs')){const[,,no,mode,tries=150,LY=0]=process.argv,layout=isNaN(+LY)?LY:+LY,lv=mode=='dig'&&layout==2;let best,bs=-1e9;const wins=[0,0,0,0,0,0],E=[];
 for(let k=0;k<+tries;k++){const r=game(mode,+no*100000+k,layout);if(r.win<0)continue;wins[r.win]++;E.push(r.endT);const s2=r.place.map(i=>r.scoreEnd[i]);
  const s=-Math.abs(r.endT-({rain:15,split:14,smash:13}[mode]||17))*1.0+Math.min(r.leadCh,7)*1.3-(mode=='dig'||mode=='rain'||mode=='split'||mode=='smash'?(s2[0]-s2[1])*3+(s2[0]-s2[2])*.8:Math.max(0,r.gap-4)*2)-(lv?Math.abs(r.outN-2)*4:0);if(s>bs){bs=s;best=k}}
 if(best===undefined){console.error('NO GOOD GAME');process.exit(2)}
 const r=game(mode,+no*100000+best,layout);fs.writeFileSync(`races/race${no}.json`,JSON.stringify({no:+no,mode,fmt:lv?'diglava':mode,notable:mode=='smash'&&!!layout,mods:[mode],seed:best,...r,cast:CAST,pay:PAY}));E.sort((a,b)=>a-b);
 console.log(mode,'finished',E.length,'of',tries,'median length',E[E.length>>1].toFixed(1),'wins',wins.join(' '),'| picked',best,'length',r.endT.toFixed(1),'leads',r.leadCh,'outs',r.outN,'place',r.place.map(i=>CAST[i].name).join('>'),'score',r.scoreEnd.join())}
