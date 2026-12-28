const {granny:A,biscuit:B}=HR;
window.draw=f=>{const s=Math.round(f/30);A.P.visible=B.P.visible=true;
 if(s==0){B.pose({x:-1.0,z:-.6,ry:.5,hy:.0,hx:.2,hz:-.04,f:{ba:.3,by:-.3,lid:.16,la:.12,px:.5,py:-.45,open:.1,smile:-.2}});A.pose({x:.95,z:2.0,ry:-.35,hy:-.2,hx:-.2,g:[[.5,1.6,.9],[-.5,1.72,.85]],f:{open:.42,smile:.9,ba:.3,by:.1,px:-.35,py:.45,low:.25,lid:.12}});look(.1,1.9,12.6,-.02,3.0,0,32);picture(f)}
 if(s>=1&&s<=6){B.P.visible=false;const e=[{open:0,smile:.8},{open:.7,smile:.3},{open:.4,o:.75},{open:.28,smile:1,low:.4},{open:.85,smile:.4,wide:1,by:1},{open:.05,lid:.55,ba:.5,by:-.5}][s-1];A.pose({x:0,ry:-.15,hy:.05,hz:.05,f:{ba:.1,py:.05,...e}});look(0,3.1,6.0,0,2.95,0,30);picture(f,{blur:16})}
 if(s>=7){A.P.visible=false;B.pose({x:0,ry:.15,hy:.05,f:[{open:.05,ba:.45,by:-.6,lid:.25,la:.2},{open:.8,smile:.3,by:.6},{open:.9,wide:1,by:1,ba:-.35,o:.3}][s-7]});look(0,4.8,7.6,0,4.6,0,31);picture(f,{blur:14})}};
window.ready=1;
