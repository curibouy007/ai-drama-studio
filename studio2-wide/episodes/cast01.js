const D=60;const SH=[
t=>{street(t,'day');look(2,9,34,0,4.2,0,36);at0(SGN,-6,0,4.6);at0(BEN,11.5,0,5);at0(BUS,13.4,0,5)},
t=>{street(t,'night',{skip:[2]});HO.pose(t,{x:0,z:1,...wk(1.0),lamp:1,px:.2});look(0,6,24,0,5,0,36);puff(t,1.5,11.4,0)},
t=>{mood('rain',0,2,0,14);HL.visible=true;HO.pose(t,{h:.1,legs:1,y:hy(0,4),z:4,ry:.25,fl:[0,2.9,-.9],fr:[0,2.7,-.9],open:.5,lit:.35,tilt:-.25,rz:.06});rainy(t);look(3,5,24,0,3.6,2,36);sz(MS);act(KY,{x:4,y:hy(4,7),z:7,ry:-.6,f:SAD})},
t=>{mood('sea',0,2,0,16);sea(t);sunDisc(-22,4,-120,5);HO.pose(t,{x:0,ry:.2,open:.1,lit:1});at0(MB,5,0,5);at0(TREE,-4.5,0,3);at0(LMP,3.9,0,3.5);at0(BEN,-1,0,5.5);look(3,5.5,26,0,3.6,0,36);puff(t,1.5,8,0)},
t=>{liv('in');at0(SHF,0,7.4,-3.1);at0(SHP,0,7.4,-3.1);at0(KNI,-3,3.0,1);look(0,5.4,17,0,4.6,0,36);sitOn(GM,-3,2.0,.2,{aL:[-.8,-.1,0,-.9],aR:[-.8,-.1,0,-.9],f:SMI});act(KY,{x:2,z:1,f:SMI});act(L,{x:4.3,z:1.4,f:SMI});},
t=>{mood('night',0,3,0,16);HO.pose(t,{s:BG_,z:-6.5,lamp:1,open:.7});STG.visible=true;STG.scale.setScalar(BG_);STG.position.z=-6.5;act(KY,{x:-1.7,z:2,ry:.4,f:talkF(t,{px:.5})});act(L,{x:1.6,z:2.2,ry:-.3,f:AWE});look(0,4.4,13,0,3.9,0,36)},
t=>{mood('night',0,2,0,12);WOU.visible=true;lamp.intensity=30;lamp.position.set(0,3,3);act(KY,{x:-1.3,y:-3.9,z:-1.6,ry:.1,f:AWE});act(L,{x:1.4,y:-2.7,z:-1.4,f:{...HAP}});look(0,.4,12.5,0,-.1,0,36);roll(.05)},
t=>{HL.visible=true;mood('dawn',0,3,0,18);const p=t*5;HO.pose(t,{x:0,y:hy(0,2),z:2,ry:.7,...wk(2.2),socks:1,open:1,px:.1});HN.pose(t,{x:-10,y:hy(-10,0),ry:.6,...wk(.3),socks:1});look(2,5,25,-3,5,0,36);sunDisc(20,8,-120,5)},
t=>{mood('in',0,2,0,12);Q.living.visible=true;at0(SOC,-3,3,1);at0(SOC2,1,3,1,1,.4);at0(FLA,4.5,4,2,1.2,-.7);FLA.on(1);at0(MAT,0,0,4);look(0,4,15,0,3,0,36)},
t=>{street(t,'day',{skip:[2]});at0(TRK,1,0,8.6);at0(NOTE,0,0,3.2,1.2);at0(MAC,-9,0,9);look(0,6,22,-1,2.6,3,36)},
];function setup(t){begin(t);G.NOCAP=1;SH[Math.floor(t/2)%SH.length](t)}
