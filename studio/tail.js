// ---------- draw one frame
let TINT_=null;
function txt(s,x,y,sz,c='#fff',sc=1){o2.save();o2.translate(x,y);o2.scale(sc,sc);o2.font=`${sz}px Bungee`;o2.textAlign='center';o2.textBaseline='middle';o2.lineJoin='round';o2.lineWidth=sz*.24;o2.strokeStyle='#111';o2.strokeText(s,0,0);o2.fillStyle=c;o2.fillText(s,0,0);o2.restore()}
window.draw=f=>{const t=f/FPS;reset();if(typeof G!='undefined'){G.TINT=G.BIG=G.POW=G.BARS=G.FLASH=G.LINES=null}setup(t);R.render(S,cam);o2.filter='saturate(1.18) contrast(1.05)';o2.drawImage(R.domElement,0,0);o2.filter='none';
 if(G.TINT){o2.fillStyle=G.TINT;o2.fillRect(0,0,W,H)}
 const v=o2.createRadialGradient(W/2,H*.45,H*.35,W/2,H*.45,H*.75);v.addColorStop(0,'rgba(0,0,20,0)');v.addColorStop(1,'rgba(0,0,20,.28)');o2.fillStyle=v;o2.fillRect(0,0,W,H);

 if(G.LINES){const k=G.LINES;o2.save();o2.translate(k[0],k[1]);for(let i=0;i<46;i++){const a=i*2.4+f*.7,r=k[2]+160*rnd(i+f);o2.fillStyle=`rgba(255,255,255,${.35+.4*rnd(i*3+f)})`;o2.beginPath();o2.moveTo(Math.cos(a)*r,Math.sin(a)*r);o2.lineTo(Math.cos(a-.012)*2200,Math.sin(a-.012)*2200);o2.lineTo(Math.cos(a+.012)*2200,Math.sin(a+.012)*2200);o2.fill()}o2.restore()}
 if(G.FLASH){o2.fillStyle=`rgba(255,255,255,${G.FLASH})`;o2.fillRect(0,0,W,H)}
 (G.POW||[]).forEach(([s,x,y,sz,c,a])=>{const k=E.back(cl(a/.2))*(1-.0*a),al=1-cl((a-.75)/.25);o2.save();o2.globalAlpha=al;o2.translate(x,y);o2.rotate(-.1);o2.scale(k,k);o2.beginPath();for(let i=0;i<24;i++){const q=i*Math.PI/12,r=(i%2?.95:1.5+.25*rnd(i))*sz*(.62+.19*s.length/2);o2[i?'lineTo':'moveTo'](Math.cos(q)*r,Math.sin(q)*r*.72)}o2.closePath();o2.fillStyle='#e8412f';o2.strokeStyle='#111';o2.lineWidth=20;o2.lineJoin='round';o2.stroke();o2.fill();txt(s,0,6,sz,c);o2.restore()});
 if(G.BARS)G.BARS.forEach(([n,v,c],i)=>{const x=i?560:60,w=460,y=190;o2.fillStyle='#111';o2.beginPath();o2.roundRect(x-8,y-8,w+16,58,22);o2.fill();o2.fillStyle='#4a4a62';o2.beginPath();o2.roundRect(x,y,w,42,16);o2.fill();if(v>.01){o2.fillStyle=c;const q=w*v;o2.beginPath();o2.roundRect(i?x+w-q:x,y,q,42,Math.min(16,q/2));o2.fill();o2.fillStyle='rgba(255,255,255,.3)';o2.fillRect((i?x+w-q:x)+8,y+7,Math.max(0,q-16),9)}txt(n,x+w/2,y-36,38,'#fff')});
 const w=WORDS.find(w=>t>=(w===WORDS[0]?0:w[0])&&t<w[1]);if(w){const c=(G.WCOL||{})[w[2]]||COL[w[3]]||'#fff';txt(w[2],W/2,1330,w[2].length>9?88:110,c,.8+.2*E.back(cl((t-w[0])/.09)))}
 (G.BIG||[]).forEach(b=>txt(...b))};
document.fonts.load('80px Bungee').then(()=>window.ready=1);
