// ---------- text and frame drawing
function txt(s,x,y,sz,c,sc=1,rot=0){o2.save();o2.translate(x,y);o2.rotate(rot);o2.scale(sc,sc);o2.font=`${sz}px Bungee`;o2.textAlign='center';o2.textBaseline='middle';o2.lineJoin='round';o2.lineWidth=sz*.26;o2.strokeStyle='#1b1436';o2.strokeText(s,0,0);o2.fillStyle=c;o2.fillText(s,0,0);o2.restore()}
window.draw=(f)=>{const t=f/FPS;setup(t);R.render(S,cam);o2.drawImage(R.domElement,0,0);
 const v=o2.createRadialGradient(W/2,H*.48,H*.32,W/2,H*.48,H*.72);v.addColorStop(0,'rgba(10,6,40,0)');v.addColorStop(1,'rgba(10,6,40,.5)');o2.fillStyle=v;o2.fillRect(0,0,W,H);
 if(typeof HOOK!='undefined'&&t<HOOK.until){const p=t<HOOK.until-.15?1:(HOOK.until-t)/.15;o2.globalAlpha=p;txt(HOOK.a,504,350,HOOK.sa||104,'#fff');if(HOOK.b)txt(HOOK.b,504,465,HOOK.sb||92,'#ffc22e');o2.globalAlpha=1}
 for(const[a,b,ls,c]of CAPS)if(t>=a&&t<b){const p=E.back(cl((t-a)/.16));ls.forEach((l,i)=>txt(l,504,(CAPY[ls[0]]||430)+(i-(ls.length-1)/2)*92,ls.length>1?74:92,c||'#fff',.6+.4*p,ls[0][0]=='*'?-.05:0))}
};
document.fonts.load('80px Bungee').then(()=>{window.ready=1});
