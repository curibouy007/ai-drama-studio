const {granny:A,biscuit:B}=HR;const D=NEND;
window.draw=f=>{const t=f/30,cut=ST[1]-.12,br=Math.sin(t*2.2);
 if(t<cut){A.P.visible=false;const c=ss(1.0,1.9,t);B.pose({x:0,y:.02*br,ry:.22,hy:.12-.2*c,hx:.06+.05*Math.sin(t*3.1)-.05*c,hz:.05*Math.sin(t*1.9)+.06*c,g:[[.95+.05*br,2.9+.08*Math.sin(t*2.6),1.75],[-.95,3.05+.08*Math.cos(t*2.6),1.65]],f:speak('biscuit',t,{ba:mix(.35,-.3,c),by:mix(-.4,.8,c),lid:Math.max(.12-.2*c,lidAt(t,[.72])),wide:.8*c,px:.2,py:-.15})});look(.35-.12*t,4.75,8.6-.35*t,0,4.85,0,31);picture(f,{blur:13})}
 else{const q=t-cut;B.P.visible=false;A.P.visible=true;A.pose({x:.12,y:.015*Math.sin(t*5),ry:-.3,hy:.08+.08*Math.sin(t*1.7),hx:-.05+.06*Math.sin(t*3.3),hz:.09*Math.sin(t*2.3+.5),g:[[.6,1.62+.07*Math.sin(t*4),.95],[-.55,1.78+.07*Math.cos(t*4),.88]],f:speak('granny',t,{smile:.6,ba:.12,by:.1,low:.2,lid:Math.max(.05,lidAt(t,[ST[1]+.55,EN[1]+.22])),px:-.15,py:.12})});look(.1+.1*q,2.75,6.4-.3*q,.05,2.85,0,31);picture(f,{blur:12})}};
window.ready=1;
