// ---- mouths follow the voice: loudness opens the jaw, the letters give the shape
const speak=(who,t,f={})=>{const i=ST.findIndex((s,i)=>t>=s-.03&&t<EN[i]+.06);if(i<0||WHO[i]!=who)return f;const env=q=>ENV[Math.max(0,Math.round(q*30))]||0,v=(env(t-.033)+2*env(t)+env(t+.033))/4;
 const sh=q=>{const w=WORDS.find(w=>q>=w[0]&&q<w[1]);if(!w)return[.5,.2,0];const c=w[2][Math.floor((q-w[0])/(w[1]-w[0])*w[2].length)]||'A';return'MBP'.includes(c)?[0,.1,0]:'OUWQ'.includes(c)?[.75,0,.8]:'EIYSZCX'.includes(c)?[.45,.75,0]:'FV'.includes(c)?[.12,.3,0]:'A'.includes(c)?[1.1,.3,0]:[.6,.3,.1]};
 let s=[0,0,0];[-.05,-.017,.017,.05].forEach(d=>sh(t+d).forEach((x,k)=>s[k]+=x/4));return{...f,open:cl(.06+s[0]*(.25+.8*v),0,.85),smile:mix(f.smile||0,s[1],.6),o:s[2],by:(f.by||0)+.45*v}};
const lidAt=(t,ts)=>{let k=0;for(const b of ts){const a=Math.abs(t-b)/.09;if(a<1)k=Math.max(k,1-a*a)}return k*1.0};
