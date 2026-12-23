// EPISODE 1: The one-block house. Contract: CUT (shot times, last = length), HOOK, CAPS, CAPY, setup(t)
const HOOK={a:'HE FORGOT',b:'ONE THING...',until:2.9};const CAPY={'AAAAAH!!':1290};
const CAPS=[[3.75,5.35,['“SAFEST HOUSE','IN THE WORLD.”']],[13.9,14.5,['*SQUEAK*'],'#c9a9ff'],[15.45,16.35,['AAAAAH!!'],'#ffc22e'],[20.95,21.7,['“EASY.”']],[21.92,22.75,['*SQUEAK*'],'#c9a9ff'],[23.78,24.35,['*CLICK*'],'#ffc22e']];
const CUT=[0,3,5.6,9.6,13.6,16.4,20.3,24.4,26.4,27.2];window.CUT=CUT;
function frontCam(t){look(-1.0+.12*t,2.05,11.2,-.75+.12*t,1.75,3,50)}
function setup(t){
 di=0;dust.forEach(d=>d.visible=false);C.G.visible=N.G.visible=false;mobs.forEach(m=>m.G.visible=false);
 const s=CUT.findIndex((c,i)=>t>=c&&t<(CUT[i+1]??99));
 frontW.visible=true;door.rotation.y=0;bw.forEach(b=>b.visible=false);
 let on=1;warm.intensity=20;hemi.intensity=1.5;sun.intensity=1.7;key.intensity=0;sun.position.set(-7,13,12);sun.target.position.set(0,0,0);
 if(s==0||s==8){ // front of the house, loop shot
  const lt=s==8?t-27.2:t;hemi.intensity=1.9;sun.intensity=2.4;warm.intensity=5;key.intensity=9;key.position.set(-2.2,3,9.5);frontCam(lt);
  const P=K(lt,[[-.8,[-3.3,8.2]],[0,[-1.4,7.2],'lin'],[1.05,[0,4.3],'lin'],[1.45,[0,2.4],'lin']]);
  const r=run(lt+28,1);if(lt<1.5)pose({...r,x:P[0],z:P[1],ry:K(lt,[[-1.6,1.9],[-.3,2.0],[.4,2.75],[1.05,3.14]]),hy:K(lt,[[-1.6,-.9],[-.9,-.9],[0,-1.75],[.55,-2.2],[.9,0]]),f:{oL:1.1,oR:1.1,bL:-.5,bR:-.5,px:-.6,tiny:1,m:'wob',sweat:((lt+28)*1.5)%1||.01}});
  const op=K(lt,[[.75,0],[1.0,-1.9,'out'],[1.55,-1.9],[1.75,0,'in']]);door.rotation.y=-op*1;
  puff(lt,1.75,0,.1,3.7,14,1.5);shake(lt,1.75,.45,.09);
  if(s==0){const m=(i,t0,x0,x1,z,r0)=>{const p=cl((t-t0)/.9);mob(i,x0+(x1-x0)*E.out(p),z,r0+ .9*E.io(cl((t-2.35-i*.08)/.35))*(x1<0?1:-1),t<t0?0:blink(t,[2.2+i*.13]),hop(t,t0,t0+.9,3,.18))};m(0,.35,-4.5,-2.15,5.2,.2);m(1,1.5,-5,-1.25,6.1,.2);m(2,1.2,3.5,1.35,4.9,-.2);mobs[2].G.visible=t>1.2}
 }
 if(s==1){ // proud by the door
  look(.35-.05*(t-3),1.62,-1.75+.12*(t-3),0,1.3,3,48);key.intensity=7;key.position.set(.8,2.4,-.6);warm.intensity=15;
  const br=Math.sin((t-3)*14)*.035*(t<3.7?1:.15);const pr=E.io(cl((t-3.55)/.3));const tk=talkAt(t,3.75,5.25);
  pose({x:0,z:2.25,ry:Math.PI+.1,sq:br+K(t,[[3.5,0],[3.6,.12],[3.78,-.06],[3.95,0]]),aL:[-.5*pr,.1+.95*pr],aR:[t>4.6?K(t,[[4.6,-.5],[4.85,-1.5,'back']]):-.5*pr,-.1-.95*pr],hx:K(t,[[3.3,.2],[3.7,-.1]]),hz:Math.sin(t*5)*.05*pr,f:t<3.55?{oL:1,oR:1,tiny:1,bL:-.3,bR:-.3,m:'wob',px:0,sweat:t%1}:{px:0,oL:.7*blink(t,[4.4]),oR:.95*blink(t,[4.4]),m:tk?'talk':'smirk',talk:tk}});
  puff(t,3,0,1.6,2.6,8,.8);shake(t,3,.3,.05)}
 if(s==2||s==3||s==4){
  frontW.visible=false;door.visible=false;warm.intensity=17;
  const hum=Math.sin(t*4.4);let cp={x:.5,z:-.3,y:.13+hum*.008,ry:0,lL:[-1.5+Math.sin(t*6)*.16,.05],lR:[-1.5-Math.sin(t*6)*.16,-.05],aL:[-.9,.25],aR:[-.9,-.25]};
  key.position.set(.3,2.2,2.4);key.intensity=5;
  if(s==2){const p=E.io(cl((t-7)/1.5));const a=K(p,[[0,-1.0],[1,0]],'lin'),rr=K(p,[[0,2.05],[1,4.6]],'lin');look(.52*(1-p)+Math.sin(a)*rr,1.5+.75*p,-.25+Math.cos(a)*rr,.52*(1-p)+.03*p,1.28-.03*p,-.3-1.0*p,50);
   pose({...cp,hy:K(t,[[7,-.85],[8.4,0]]),hz:hum*.06,hx:-.08,f:{oL:0,oR:0,m:'smile',bL:.3,bR:.3}});mob(3,.95,-9,0,t>8.7?blink(t,[9.2]):0);mob(4,-1.15,-11,0,t>8.95?blink(t,[9.3]):0)}
  if(s==3){const q=(t-9.6)/4;look(0,2.25-.15*q,4.35-.35*q,.03,1.25,-1.3,50);
   const land=12.85;pose({...cp,y:cp.y+hop(t,land,land+.3,1,.12),hz:hum*.06,hx:-.08,f:{oL:0,oR:0,m:'smile',bL:.3,bR:.3}});
   const z=K(t,[[9.6,-8.5],[11,-3.5,'lin']]);let n={x:K(t,[[9.6,-.95],[11,-.6]]),z,y:.08+hop(t,9.6,11,5,.32),ry:0,f:{px:0,o:blink(t,[11.95])}};const w=t>11.05&&t<11.95;if(w){const k=Math.sin((t-11.05)*21);n.f0=k*.16;n.f1=-k*.16;n.tilt=k*.1;n.ry=k*.15}
   if(t>=12.2){const p=cl((t-12.25)/.6);n.x=-.6+.08*p;n.z=-3.5+3.25*p;n.y=.08+.46*p+Math.sin(p*Math.PI)*1.25;n.sq=t<12.25?.15:p>=1?Math.max(0,.22*(1-(t-land)/.25)):-.12*Math.sin(p*Math.PI);if(p>=1){n.f0=n.f1=.16}}
   nib(n);bed.scale.y=1-(t>land?.12*Math.exp(-(t-land)*9)*Math.cos((t-land)*22):0);mob(3,.95,-9,0,blink(t,[10.6,12]));mob(4,-1.15,-11,0,0)}
  if(s==4){const pu=E.in(cl((t-15.35)/.3));look(.0+.32*pu,1.52+.05*pu,3.45-1.2*pu,.0+.5*pu,1.36+.06*pu,-.3,50);key.intensity=6;
   const sc=t>15.45;const sh=sc?Math.sin(t*75)*.05:0;
   pose({...cp,y:cp.y+(sc?.05+Math.abs(Math.sin(t*22))*.06:0),x:.52+sh,sq:K(t,[[15.25,0],[15.42,.16],[15.52,-.1],[16.4,-.06]]),aL:sc?[-2.7+Math.sin(t*50)*.2,.35]:cp.aL,aR:sc?[-2.7+Math.cos(t*47)*.2,-.35]:cp.aR,hy:K(t,[[14.15,0],[14.4,-1.0,'out'],[14.95,-1.0],[15.15,0]]),hz:t<14?hum*.06:0,
    f:sc?{oL:1.25,oR:1.25,tiny:1,px:0,bL:-1.2,bR:-1.2,m:'scream'}:t<14.05?{oL:0,oR:0,m:'smile',bL:.3,bR:.3}:t<14.95?{oL:.8,oR:.9,px:-.6,m:'smile',bL:.1,bR:0}:{oL:1.05,oR:1.05,px:0,m:'flat',tiny:t>15.2,bL:-.4,bR:-.4}});
   const s1=cl(1-Math.abs(t-13.98)/.16);nib({x:-.52,z:-.25,y:.54,f0:.16,f1:.16,ry:K(t,[[14.3,.1],[14.55,.7],[15.4,.7],[15.6,.9]]),sq:-.1*s1,f:{px:t>14.2?.6:0,sq:s1,o:blink(t,[14.75])*(sc?1.12:1)}});shake(t,15.45,1.2,.05)}
 }else door.visible=true;
 mat.visible=s<5;
 if(s!=3)bed.scale.y=1;
 if(s>=5&&s<=7){
  sun.position.set(6,12,-13);key.intensity=7;key.position.set(-.8,3,-7.6);
  bw.forEach((b,i)=>{const p=cl((t-(T0+i*DT))/.16);b.visible=p>0;const q=E.back(p);b.scale.setScalar(Math.max(.01,q));b.position.z=-3-(1-E.out(p))*.8});
  const lit=t<23.75;warm.intensity=lit?20:0;lampM.color.set(lit?'#ffd879':'#3a3560');lampG.material.opacity=lit?.6:0;
 }else{lampM.color.set('#ffd879');lampG.material.opacity=.6}
 if(s==5){look(.15,2.35,-12.1+.5*(t-16.4)/4,0,1.95,-3,50);
  const n=(t-T0)/DT,i=cl(Math.floor(n),0,11);const px=j=>{const y=Math.floor(j/3),x=j%3-1;return y%2?-x:x};const a=px(cl(i,0,11)),b=px(cl(i+1,0,11)),fr=E.io(cl((n-i)*1.6-.3));const x=n<0?K(t,[[16.4,-4.4],[T0,-1,'out']]):a+(b-a)*fr;const row=Math.floor(i/3);const r=run(t*1.6,1);const place=n>0&&(n-i)<.45;const doneT=T0+12*DT;
  pose({...r,lean:.05,x:x*1.05,z:-4.35,y:t<doneT?r.y+Math.max(0,row-1)*.62*cl((n-3)/1):0,ry:n<0?1.57:(b-a)*.9*fr,aL:[place?-2.2:-1.2,.1],aR:[place?-2.2:-1.2,-.1],f:{m:'smirk'}});
  for(let j=0;j<12;j++)puff(t,T0+j*DT+.08,px(j),Math.floor(j/3)+.4,-3.65,5,.7,j%2?'#ffd9a8':'#fff6e0');
  nib({x:-.52,z:-.6,y:.54,ry:Math.PI,f:{o:blink(t,[17.3,18.4])}})}
 if(s==6){look(-.5,1.72,-9.3+.1*(t-20.3),-.5,1.5,-3,50);
  const tk=talkAt(t,20.95,21.45);const turn=K(t,[[22.25,0],[22.6,1,'out']]);const cl1=t<20.9?Math.sin((t-20.3)*28):0;
  pose({x:-1.03,z:-4.75,ry:Math.PI-.05,sq:K(t,[[20.85,0],[20.95,.08],[21.1,-.04],[21.25,0]]),aL:t<20.9?[-1.25+cl1*.35,-.35]:[-.5,1.0],aR:t<20.9?[-1.25-cl1*.35,.35]:[-.5,-1.0],hy:-turn*1.15,hx:t<22?-.08:0,f:t<21.9?{m:tk?'talk':'smirk',talk:tk,px:0}:t<22.3?{px:-.9,m:'flat',oL:1,oR:1,bL:0}:{m:'flat',oL:1,oR:1,px:-.5}});
  const up=K(t,[[21.5,0],[21.75,1,'back']]);const wv=t>21.95&&t<23.4?Math.sin((t-21.95)*17)*.4:0;const s1=cl(1-Math.abs(t-21.98)/.16);
  if(t<23.78){nib({x:.0,z:-2.35,y:-.05+up*1.02,ry:Math.PI,r1:.2+2.5*K(t,[[21.85,0],[22,1],[23.35,1],[23.5,.1]])+wv,f:{sq:s1,px:-.3,o:blink(t,[22.9])}});N.G.visible=t>21.45}
  if(t>=23.75){hemi.intensity=1.15;key.intensity=5}}
 if(s==7){look(-1.03,1.7,-9.0+.3*E.io((t-24.4)/1.6),-1.03,1.4,-4.6,46);key.intensity=5.5;key.position.set(-1,2.6,-7.4);hemi.intensity=1.15;
  const go=E.in(cl((t-26.12)/.28));const r=go?run(t*1.4,1):{};const jp=hop(t,25.85,26.1,1,.35);
  pose({...r,x:-1.03-go*4.5,z:-4.9,y:(r.y||0)+jp,ry:go?-1.6:Math.PI-.05,sq:K(t,[[25.6,0],[25.82,.14],[25.95,-.12],[26.1,0]]),hy:K(t,[[24.4,-1.15],[24.95,.0],[25.15,.0],[25.3,.5],[25.5,-.5],[25.7,0]]),aL:jp?[-2.6,.4]:r.aL||[0,.1],aR:jp?[-2.6,-.4]:r.aR||[0,-.1],f:t<25.1?{m:'flat',oL:.95,oR:.95,px:0,bL:.1,bR:.1}:{m:t>25.8?'scream':'wob',tiny:1,oL:1.2,oR:1.2,bL:-.9,bR:-.9,px:t<25.28?0:t<25.5?.7:-.7,sweat:(t*1.6)%1||.01}});
  const M=(i,t0,x0,x1,z,ry,y=0)=>{const p=E.out(cl((t-t0)/.35));mob(i,x0+(x1-x0)*p,z,ry,t>t0?blink(t,[t0+.75]):0,y)};M(1,25.0,1.2,-.2,-4.05,3.0);M(2,25.2,-3.2,-1.86,-4.05,-3.0);M(0,25.45,1.4,-.2,-4.05,2.95,1.18);puff(t,26.14,-1.03,.1,-4.9,14,1.2)}
}
