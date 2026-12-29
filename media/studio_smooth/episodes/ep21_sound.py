import json as _j,re as _re
_T=_j.load(open('build/times.json'));S_=_T['ST'];_e=_T['NEND'];a,r=sf.read('nar.wav');x=resample_poly(a,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x);add(vo,x/abs(x).max(),0,1.0)
_W=_j.loads(_re.search(r'const WORDS=(\[.*?\]);',open('build/lines.js').read()).group(1))
def at(n,w):
    b=S_[n+1] if n+1<len(S_) else _e
    for k in _W:
        if k[0]>=S_[n]-.01 and k[0]<b and _re.sub('[^A-Z]','',k[2])==w:return k[0]
    return S_[n]
def ding(f,d=.5):t=T(d);return (np.sin(6.283*f*t)+.4*np.sin(6.283*2.01*f*t)*np.exp(-t*6))*np.exp(-t*7)*np.minimum(1,t*800)
def grind(d=.6):t=T(d);return lp(nz(d),400)*np.sin(np.pi*t/d)*1.4+np.sin(6.283*np.cumsum(55+20*t)/sr)*np.sin(np.pi*t/d)*.5
for i,t_ in enumerate(S_[1:]):add(fx,whoosh(.22,500,2600),t_-.12,.16,.3*(-1)**i)
for i in range(6):add(fx,click(),.4+i*.35,.25)
add(fx,grind(.5),at(0,'SMALLER')-.05,.5)
for n,w,f in((1,'ONE',600),(2,'FIVE',700),(3,'NINE',820)):add(fx,pop(f),at(n,w),.5);add(fx,grind(.6),at(n,w)+.05,.7)
add(fx,slam(),at(2,'TOUCH')+.15,.3);add(fx,squeak(.3,700,400),at(3,'SQUEEZED')+.1,.35)
t=T(.6);add(fx,np.sin(6.283*np.cumsum(500*np.exp(-t*5)+60)/sr)*np.exp(-t*3),at(4,'PULLED')+.1,.4);add(fx,pop(300),at(4,'PULLED'),.6)
add(fx,whoosh(.8,200,1800),at(6,'WALLS'),.6);add(fx,ding(660,.9),at(6,'WALLS')+.3,.4)
add(fx,squeak(.5,300,520),at(7,'OPENED'),.35)
for i in range(5):add(fx,step(160),S_[8]+.2+i*.28,.35)
t=T(.15)
for i in range(4):add(fx,lp(nz(.15),900)*np.exp(-t*30)*1.5,S_[8]+.5+i*.7,.4)
for i,m_ in enumerate([72,76,79,84]):add(fx,pl(m_,.7),at(8,'SAVED')+i*.08,.45)
add(fx,pop(760),_e+.1,.6)
seq(0,at(4,'PULLED'),88,[45,0,0,0,44,0,0,0,43,0,0,0,42,0,0,0],[69,0,0,72,0,0,71,0,68,0,0,71,0,0,69,0],.5)
seq(at(6,'WALLS'),D-.1,108,[48,0,55,0,53,0,55,0],[72,0,76,0,79,0,76,0],.55)
ve=np.convolve(abs(vo[:,0]),np.ones(4800)/4800,'same');duck=1-.6*np.clip(ve*8,0,1)
m=vo+fx*.75+mu*.42*duck[:,None];m=np.tanh(m*1.1)/1.1
f=int(.01*sr);m[-f:]*=np.linspace(1,0,f)[:,None];sf.write('mix.wav',m/abs(m).max()*.89,sr)
