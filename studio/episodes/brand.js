const WORDS=[];
function setup(t){hideF();light();const s=Math.round(t*30),{granny:A,biscuit:B,rex:R_,monday:M}=F;const HAPPY={...FIERCE,mouth:'happy'},SLEEP={open:.6,brow:-4,tilt:-14,mouth:'flat'};
 if(s==0){look(-.1,4.1,5.4,0,3.78,0,36);act(A,{ry:.1,hz:-.06,...GUARD(2),f:HAPPY})}
 if(s==1||s==2){const y=s==1?0:.0;look(0,4.0,17,0,3.8+y,0,s==1?33:32);act(B,{x:-3.75,z:-1.2,y:-.45,ry:.3,...GUARD(0),f:FIERCE});act(A,{x:-5.15,z:.9,y:.75,ry:.35,...GUARD(2),f:HAPPY});act(M,{x:3.75,z:-1.2,ry:-.3,y:.25,...GUARD(1),f:SLEEP});act(R_,{x:5.05,z:.9,y:1.0,ry:-.35,...GUARD(3),f:{mouth:'happy',tilt:24}});
  const k=H/1440;G.BIG=[['THUMP',W/2,H/2-100*k,176*k,'#ffc928',1],['TOWN',W/2,H/2+56*k,176*k,'#ffffff',1],['BOXING TOURNAMENT',W/2,H/2+166*k,42*k,'#ff6a5a',1]]}
}
