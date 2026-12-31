// ---------- draw one frame
let TINT_=null;
function txt(s,x,y,sz,c='#fff',sc=1){o2.save();o2.translate(x,y);o2.scale(sc,sc);o2.font=`${sz}px Bungee`;o2.textAlign='center';o2.textBaseline='middle';o2.lineJoin='round';o2.lineWidth=sz*.24;o2.strokeStyle='#111';o2.strokeText(s,0,0);o2.fillStyle=c;o2.fillText(s,0,0);o2.restore()}
window.draw=f=>{const t=f/FPS;reset();if(typeof G!='undefined'){G.TINT=G.BIG=G.POST=null}setup(t);R.render(S,cam);o2.filter='saturate(1.18) contrast(1.05)';o2.drawImage(R.domElement,0,0);o2.filter='none';
 if(G.TINT){o2.fillStyle=G.TINT;o2.fillRect(0,0,W,H)}
 const v=o2.createRadialGradient(W/2,H*.45,H*.35,W/2,H*.45,H*.75);v.addColorStop(0,'rgba(0,0,20,0)');v.addColorStop(1,'rgba(0,0,20,.28)');o2.fillStyle=v;o2.fillRect(0,0,W,H);
 if(typeof G!='undefined')(G.POST||[]).forEach(f=>{o2.save();f(o2);o2.restore()});
 const w=WORDS.find(w=>t>=(w===WORDS[0]?0:w[0])&&t<w[1]);if(w){const c=(G.WCOL||{})[w[2]]||'#fff';txt(w[2],504,1290,w[2].length>9?88:110,c,.8+.2*E.back(cl((t-w[0])/.09)))}
 (G.BIG||[]).forEach(b=>txt(...b))};
document.fonts.load('80px Bungee').then(()=>window.ready=1);
