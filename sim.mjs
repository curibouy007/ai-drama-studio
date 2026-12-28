// node sim.mjs RACE_NO "mod,mod,..." [tries] [lavaTime]  -> races/raceN.json
// The physics decides the winner. We only pick the most EXCITING run (close finish, lead changes), never by who wins.
import * as P from 'planck';import fs from 'fs';import {CAST,PAY} from './cast.mjs';
const V=P.Vec2,W=5.2,S=.5;
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
export function course(no,mods){const R=rng(no*7919+3),o=[],coins=[];let y=0;
 const bar=(x,y,w,h,a,k={})=>o.push({k:'bar',x,y,w,h,a,...k}),peg=(x,y,r,k={})=>o.push({k:'peg',x,y,r,...k}),coin=(x,y)=>coins.push({x,y});
 const M={
 pegs(){for(let r=0;r<5;r++){const n=r%2?3:4;for(let i=0;i<n;i++)peg((i-(n-1)/2)*2.6,y-1.6-r*2,.34)}coin(-3.2,y-4.6);coin(3.2,y-4.6);coin(0,y-8.4);return 11},
 bumpers(){for(const [x,d] of [[-2.7,2],[2.7,2],[0,4.6],[-3,7.2],[3,7.2]])peg(x,y-d,.85,{b:1});coin(0,y-1.8);coin(-1.6,y-6.6);coin(1.6,y-6.6);return 9.5},
 zigzag(){for(let r=0;r<3;r++){const s=r%2?1:-1;bar(s*1.5,y-2.4-r*3.5,7.3,.36,s*.42);coin(-s*3.9,y-4.4-r*3.5)}return 12.5},
 spinners(){o.push({k:'spin',x:-2.5,y:y-3,L:4.3,w:2.3},{k:'spin',x:2.5,y:y-3,L:4.3,w:-2.3},{k:'spin',x:0,y:y-7,L:5.6,w:1.8});coin(0,y-4.7);coin(-4,y-7);coin(4,y-7);return 10.5},
 funnel(){bar(-3.25,y-2.6,4.9,.36,-.62);bar(3.25,y-2.6,4.9,.36,.62);o.push({k:'spin',x:0,y:y-6.7,L:3,w:3.2,x4:1});peg(-3.4,y-7.4,.4);peg(3.4,y-7.4,.4);coin(-2.6,y-9);coin(2.6,y-9);return 10.5},
 crates(){bar(-4.35,y-6.2,1.9,.36,0);bar(4.35,y-6.2,1.9,.36,0);bar(0,y-6.2,3.6,.36,0);
   for(let r=0;r<4;r++)for(let i=0;i<9;i++)o.push({k:'crate',x:(i-4)*1.12,y:y-5.52-r*1.0+.02*0,s:.47,hue:(i+r)%3});coin(-2.55,y-7.6);coin(2.55,y-7.6);return 10},
 slides(){o.push({k:'move',x:0,y:y-2.4,w:3.3,h:.4,amp:3,sp:1.7,ph:0},{k:'move',x:0,y:y-5.2,w:3.3,h:.4,amp:3,sp:1.7,ph:3.14},{k:'move',x:0,y:y-8,w:3.3,h:.4,amp:3,sp:2.1,ph:1.5});coin(-4,y-4);coin(4,y-6.8);return 10.5}};
 y=-4.5;for(const m of mods)y-=M[m]();
 return{o,coins,finish:y-2.5}}
export function run(C,seed,lavaT,rec){const R=rng(seed),w=new P.World({gravity:V(0,-15)});
 const wall=w.createBody();for(const s of[-1,1])wall.createFixture(new P.Box(.5,400,V(s*(W+.5),-100),0),{friction:.05,restitution:.35});
 wall.createFixture(new P.Box(W,.5,V(0,C.finish-9.5),0),{friction:.5});
 const movers=[],crates=[];
 for(const q of C.o){
  if(q.k=='bar')wall.createFixture(new P.Box(q.w/2,q.h/2,V(q.x,q.y),q.a),{friction:.12,restitution:.25});
  if(q.k=='peg')wall.createFixture(new P.Circle(V(q.x,q.y),q.r),{friction:.1,restitution:q.b?1.15:.45,userData:q.b?'bump':'peg'});
  if(q.k=='spin'){const b=w.createKinematicBody({position:V(q.x,q.y),angle:q.x*.3});b.createFixture(new P.Box(q.L/2,.17),{friction:.3,restitution:.3});if(q.x4)b.createFixture(new P.Box(.17,q.L/2),{friction:.3,restitution:.3});b.setAngularVelocity(q.w);movers.push([q,b])}
  if(q.k=='move'){const b=w.createKinematicBody({position:V(q.x+q.amp*Math.sin(q.ph),q.y)});b.createFixture(new P.Box(q.w/2,q.h/2),{friction:.35,restitution:.2});movers.push([q,b])}
  if(q.k=='crate'){const b=w.createDynamicBody({position:V(q.x,q.y)});b.createFixture(new P.Box(q.s,q.s),{density:.16,friction:.3,restitution:.1,userData:'crate'});crates.push(b)}}
 const gate=w.createBody();gate.createFixture(new P.Box(W,.15,V(0,-.65),0),{friction:.1});
 const ord=[0,1,2,3,4,5].map(i=>[R(),i]).sort((a,b)=>a[0]-b[0]).map(a=>a[1]);
 const B=CAST.map((c,i)=>{const b=w.createDynamicBody({position:V((ord.indexOf(i)-2.5)*1.6,.02),angularDamping:.3,bullet:true});b.createFixture(new P.Box(S*.96,S*.96),{density:1,friction:.22,restitution:.38});b.setUserData(i);return b});
 const hits=[];let t=0;w.on('post-solve',(c,im)=>{const a=c.getFixtureA(),b=c.getFixtureB(),i=a.getBody().getUserData()??b.getBody().getUserData(),j=b.getBody().getUserData();const p=im.normalImpulses[0]||0;if(i!=null&&p>1.5)hits.push([+t.toFixed(3),i,+Math.min(p,14).toFixed(1),(a.getUserData()||b.getUserData()||(j!=null&&i!=j?'box':'wall'))])});
 const st=B.map(()=>({done:0,out:0,stuck:0,bux:0,exp:0}));const got=C.coins.map(()=>-1),fr=[],cr=[],ev=[],order=[];let nOut=0,lead=-1,leadCh=0,leadT=0,lava=9;const GO=.4,dt=1/60;let endT=0;
 for(let n=0;n<60*60;n++){t=n*dt;if(n==Math.round(GO*60)){w.destroyBody(gate);ev.push({t,e:'go'})}
  for(const[q,b]of movers)if(q.k=='move')b.setLinearVelocity(V(q.amp*q.sp*Math.cos(q.sp*t+q.ph),0));
  lava=t<3?8.4-t*1.3:4.5+(C.finish-4.5)*Math.pow((t-3)/(lavaT-3),1.08);
  w.step(dt,8,4);
  B.forEach((b,i)=>{const s=st[i];if(s.done||s.out)return;const p=b.getPosition(),v=b.getLinearVelocity();
   if(t>GO+.4){s.stuck=v.length()<.7?s.stuck+dt:0;if(s.stuck>.3){b.setLinearVelocity(V((R()-.5)*8,4.5+R()*2.5));b.setAngularVelocity((R()-.5)*12);s.stuck=0;ev.push({t,e:'hop',i})}}
   C.coins.forEach((c,k)=>{if(got[k]<0&&Math.hypot(c.x-p.x,c.y-p.y)<.95){got[k]=+t.toFixed(3);s.bux++;ev.push({t,e:'coin',i,k})}});
   if(p.y<C.finish){s.done=t;order.push(i);ev.push({t,e:'finish',i,pl:order.length})}
   else if(p.y+S>lava&&t>3){s.out=t;nOut++;ev.push({t,e:'out',i,x:p.x,y:p.y});w.destroyBody(b)}});
  const alive=B.map((b,i)=>[b.getPosition().y,i]).filter(a=>!st[a[1]].out);
  if(!order.length&&t>GO+1.5){const l=alive.sort((a,b)=>a[0]-b[0])[0];if(l&&l[1]!=lead){if(t-leadT>.5&&(!alive[1]||alive[1][0]-l[0]>.35)){lead=l[1];leadT=t;leadCh++;ev.push({t,e:'lead',i:lead})}}}
  if(rec&&n%2==0){fr.push(B.map((b,i)=>st[i].out?0:[+b.getPosition().x.toFixed(3),+b.getPosition().y.toFixed(3),+b.getAngle().toFixed(3)]));cr.push(crates.map(b=>[+b.getPosition().x.toFixed(2),+b.getPosition().y.toFixed(2),+b.getAngle().toFixed(2)]));fr.at(-1).push(movers.map(([q,b])=>q.k=='spin'?+b.getAngle().toFixed(3):+b.getPosition().x.toFixed(3)),+lava.toFixed(3))}
  if(order.length+nOut==6&&!endT)endT=t;if(endT&&t>endT+.9)break}
 const outs=ev.filter(e=>e.e=='out').map(e=>e.i).reverse(),place=[...order,...outs];
 const f=ev.filter(e=>e.e=='finish').map(e=>e.t);
 return{place,ev,hits,fr,cr,got,endT,first:f[0]||99,gap:(f[1]||99)-(f[0]||0),gap2:(f[2]||99)-(f[1]||0),leadCh,nOut,bux:st.map(s=>s.bux)}}
if(process.argv[1].endsWith('sim.mjs')){const[,,no,ms,tries=300,LT=30]=process.argv,C=course(+no,ms.split(','));let best,bs=-1e9;const wins=[0,0,0,0,0,0];let stat=[];
 for(let k=0;k<+tries;k++){const r=run(C,+no*100000+k,+LT);if(r.place.length<6||r.nOut>3||r.gap<.06)continue;wins[r.place[0]]++;stat.push([r.first,r.endT,r.nOut,r.leadCh]);
  const s=-Math.abs(r.endT-(+process.env.LEN||17))*1.1-r.gap*7-Math.min(r.gap2,3)*1.5+Math.min(r.leadCh,8)*1.2-Math.abs(r.nOut-2)*4-Math.max(0,r.endT-r.first-1.8)*4;if(s>bs){bs=s;best=k}}
 const m=i=>stat.map(a=>a[i]).sort((a,b)=>a-b)[stat.length>>1];console.log('finish y',C.finish,'median first/end/out/leads',m(0),m(1),m(2),m(3),'wins',wins.join(' '));
 if(best===undefined){console.error('NO GOOD RACE: use other sections or a bigger lava time');process.exit(2)}
 const r=run(C,+no*100000+best,+LT,1);
 fs.writeFileSync(`races/race${no}.json`,JSON.stringify({no:+no,mods:ms.split(','),seed:best,C,...r,cast:CAST,pay:PAY}));
 if(r.endT>(+process.env.LEN||17)+5||r.endT<12||r.gap>2.5||r.nOut>3){console.error('WEAK RACE: end',r.endT,'gap',r.gap,'outs',r.nOut)}
 console.log('seed',best,'score',bs.toFixed(1),'end',r.endT.toFixed(1),'gap',r.gap.toFixed(2),'outs',r.nOut,'leads',r.leadCh,'place',r.place.map(i=>CAST[i].name).join('>'),'bux',r.bux.join())}
