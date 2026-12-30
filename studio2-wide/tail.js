// ---------- draw one frame (wide film): picture, edge smoothing, colour, vignette, small captions, fades
const FXS=new THREE.Scene(),FXC=new THREE.OrthographicCamera(-1,1,1,-1,0,1),FXT=new THREE.FramebufferTexture(W,H);FXT.minFilter=FXT.magFilter=THREE.LinearFilter;
const FXM=new THREE.ShaderMaterial({uniforms:{t:{value:FXT},p:{value:new THREE.Vector2(1/W,1/H)},s:{value:1.16},c:{value:1.05}},depthTest:false,depthWrite:false,toneMapped:false,
vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',
fragmentShader:`varying vec2 u;uniform sampler2D t;uniform vec2 p;uniform float s,c;
void main(){vec3 L=vec3(.299,.587,.114);vec3 m=texture2D(t,u).rgb;float a=dot(texture2D(t,u+vec2(-1.,-1.)*p).rgb,L),b=dot(texture2D(t,u+vec2(1.,-1.)*p).rgb,L),d=dot(texture2D(t,u+vec2(-1.,1.)*p).rgb,L),e=dot(texture2D(t,u+vec2(1.,1.)*p).rgb,L),k=dot(m,L);
float mn=min(k,min(min(a,b),min(d,e))),mx=max(k,max(max(a,b),max(d,e)));
if(mx-mn>.045){vec2 r=vec2(-((a+b)-(d+e)),((a+d)-(b+e)));float q=max((a+b+d+e)*.03125,.0078125);float i=1./(min(abs(r.x),abs(r.y))+q);r=clamp(r*i,-8.,8.)*p;vec3 A=.5*(texture2D(t,u+r*(1./3.-.5)).rgb+texture2D(t,u+r*(2./3.-.5)).rgb);vec3 B=A*.5+.25*(texture2D(t,u-r*.5).rgb+texture2D(t,u+r*.5).rgb);float l=dot(B,L);m=(l<mn||l>mx)?A:B;}
float g=dot(m,vec3(.2126,.7152,.0722));m=mix(vec3(g),m,s);m=(m-.5)*c+.5;gl_FragColor=vec4(m,1.);}`});
FXS.add(new THREE.Mesh(new THREE.PlaneGeometry(2,2),FXM));
function txt(s,x,y,sz,c='#fff',sc=1){o2.save();o2.translate(x,y);o2.scale(sc,sc);o2.font=`${sz}px Bungee`;o2.textAlign='center';o2.textBaseline='middle';o2.lineJoin='round';o2.lineWidth=sz*.24;o2.strokeStyle='#111';o2.strokeText(s,0,0);o2.fillStyle=c;o2.fillText(s,0,0);o2.restore()}
const SPC={N:'#ffffff',K:'#ffe27a',L:'#ffb3d6',M:'#ffc9a8',D:'#a8f0b8',G:'#d6c6ff',B:'#c9b0ff'};
const VIG=(()=>{const v=o2.createRadialGradient(W/2,H*.48,H*.55,W/2,H*.48,H*1.08);v.addColorStop(0,'rgba(0,0,20,0)');v.addColorStop(1,'rgba(0,0,20,.36)');return v})();
window.draw=f=>{const t=f/FPS;reset();G.TINT=null;G.BIG=[];G.FADE=0;G.WHITE=0;setup(t);R.autoClear=true;R.render(S,cam);R.copyFramebufferToTexture(FXT);const af=R.shadowMap.autoUpdate;R.shadowMap.autoUpdate=false;R.render(FXS,FXC);R.shadowMap.autoUpdate=af;o2.drawImage(R.domElement,0,0);
 if(G.TINT){o2.fillStyle=G.TINT;o2.fillRect(0,0,W,H)}o2.fillStyle=VIG;o2.fillRect(0,0,W,H);
 if(G.FADE>0){o2.fillStyle=`rgba(6,6,20,${G.FADE})`;o2.fillRect(0,0,W,H)}if(G.WHITE>0){o2.fillStyle=`rgba(255,244,214,${G.WHITE})`;o2.fillRect(0,0,W,H)}
 const w=CAPS.find(w=>t>=w[0]-.04&&t<w[1]);if(w&&!G.NOCAP){const k=.93+.07*E.out(cl((t-w[0]+.04)/.12));o2.save();o2.translate(W/2,H-86);o2.scale(k,k);o2.font='800 58px Baloo';o2.textAlign='center';o2.textBaseline='middle';o2.lineJoin='round';o2.lineWidth=15;o2.strokeStyle='rgba(14,10,30,.92)';o2.strokeText(w[2],0,0);o2.fillStyle=SPC[w[3]]||'#fff';o2.fillText(w[2],0,0);o2.restore()}
 (G.BIG||[]).forEach(b=>txt(...b))};
Promise.all([document.fonts.load('80px Bungee'),document.fonts.load('800 58px Baloo')]).then(()=>window.ready=1);
