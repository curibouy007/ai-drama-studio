import json as _j,re as _re
_T=_j.load(open('build/times.json'));S_=_T['ST'];_e=_T['NEND'];a,r=sf.read('nar.wav');x=resample_poly(a,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x);add(vo,x/abs(x).max(),0,1.0)
_W=_j.loads(_re.search(r'const WORDS=(\[.*?\]);',open('build/lines.js').read()).group(1))
def at(n,w):
    b=S_[n+1] if n+1<len(S_) else _e
    for k in _W:
        if k[0]>=S_[n]-.01 and k[0]<b and _re.sub('[^A-Z]','',k[2])==w:return k[0]
    return S_[n]
for i,t_ in enumerate(S_[1:]):add(fx,whoosh(.22,500,2600),t_-.12,.18,.3*(-1)**i)
def ding(f,d=.5):t=T(d);return (np.sin(6.283*f*t)+.4*np.sin(6.283*2.01*f*t)*np.exp(-t*6))*np.exp(-t*7)*np.minimum(1,t*800)
add(fx,pop(560),.05,.4);add(fx,pop(700),at(1,'MINE'),.55)
for i in range(3):add(fx,pop(420+60*i),.25+i*.12,.25)
add(fx,slam(),at(2,'FIGHT')-.05,.25)
for i in range(9):add(fx,click(),at(3,'TYPED')+i*.09,.45)
add(fx,pop(640),at(3,'SORRY'),.4);add(fx,whoosh(.3,1500,6000),at(3,'DELETED'),.35);add(fx,pop(700),at(3,'DELETED')+.35,.35)
for i in range(6):add(fx,step(150),S_[4]+.1+i*.3,.4)
add(fx,ding(330,.8),at(5,'FIFTY'),.45);add(fx,ding(311,.8),at(5,'FIFTY')+.12,.35)
add(fx,click(),at(7,'SEND'),.9);add(fx,whoosh(.35,800,5000),at(7,'SEND')+.05,.4)
for k,w in((0,'ZERO'),(1,'HIS')):
    t0=at(8,w)-.4
    for i in range(6):add(fx,pl(84-i*2,.12),t0+i*.07,.25,-.4+.8*k)
    add(fx,ding(784 if k==0 else 880,.9),at(8,w),.5)
for i,m_ in enumerate([72,76,79,84]):add(fx,pl(m_,.7),S_[9]+i*.08,.45)
add(fx,pop(760),_e+.1,.6)
# soft piano bed: sad until 'send', brighter after
seq(0,at(7,'SEND'),76,[45,0,0,0,41,0,0,0,36,0,0,0,43,0,0,0],[69,0,72,0,76,0,72,0,65,0,69,0,72,0,71,0],.5)
seq(at(8,'ZERO'),D-.1,96,[48,0,55,0,53,0,55,0],[72,0,76,0,79,0,76,0],.55)
ve=np.convolve(abs(vo[:,0]),np.ones(4800)/4800,'same');duck=1-.6*np.clip(ve*8,0,1)
m=vo+fx*.75+mu*.42*duck[:,None];m=np.tanh(m*1.1)/1.1
f=int(.01*sr);m[-f:]*=np.linspace(1,0,f)[:,None];sf.write('mix.wav',m/abs(m).max()*.89,sr)
