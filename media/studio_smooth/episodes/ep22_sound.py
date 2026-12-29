import json as _j,re as _re
_T=_j.load(open('build/times.json'));S_=_T['ST'];_e=_T['NEND'];a,r=sf.read('nar.wav');x=resample_poly(a,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x);add(vo,x/abs(x).max(),0,1.0)
_W=_j.loads(_re.search(r'const WORDS=(\[.*?\]);',open('build/lines.js').read()).group(1))
def at(n,w):
    b=S_[n+1] if n+1<len(S_) else _e
    for k in _W:
        if k[0]>=S_[n]-.01 and k[0]<b and _re.sub('[^A-Z]','',k[2])==w:return k[0]
    return S_[n]
def ding(f,d=.5):t=T(d);return (np.sin(6.283*f*t)+.4*np.sin(6.283*2.01*f*t)*np.exp(-t*6))*np.exp(-t*7)*np.minimum(1,t*800)
def buzz(d=.5):t=T(d);return np.sign(np.sin(6.283*170*t))*.25*(np.sin(6.283*9*t)>0)*np.exp(-t*2)
def err():t=T(.25);return np.sin(6.283*220*t)*np.exp(-t*10)*.6+np.sin(6.283*180*t)*np.exp(-np.maximum(t-.12,0)*10)*(t>.12)*.6
for i,t_ in enumerate(S_[1:]):add(fx,whoosh(.22,500,2600),t_-.12,.16,.3*(-1)**i)
add(fx,err(),.15,.35);add(fx,err(),at(1,'ZERO'),.45);add(fx,err(),at(2,'NOTHING'),.4)
for i in range(4):add(fx,ding(880+110*i,.3),S_[1]+.2+i*.08,.12)
for i in range(10):add(fx,step(160),S_[3]+.1+i*.22,.35)
add(fx,cricket(),S_[4]+.3,.15);add(fx,cricket(),S_[4]+1.1,.12)
add(fx,buzz(.6),at(5,'BUZZED'),.6)
for w,f in(('ONE',660),('THREE',784),('FIVE',988)):add(fx,ding(f,.6),at(5,w),.45)
add(fx,whoosh(.4,300,1500),S_[6]+.1,.4)
add(fx,cricket(),S_[7]+.5,.12)
for i,m_ in enumerate([72,76,79,84]):add(fx,pl(m_,.7),S_[9]+.1+i*.08,.45)
add(fx,pop(760),_e+.1,.6)
seq(0,at(5,'BUZZED'),84,[45,0,0,0,41,0,0,0,43,0,0,0,40,0,0,0],[69,0,0,72,0,76,0,0,67,0,0,71,0,74,0,0],.5)
seq(S_[7],D-.1,92,[48,0,55,0,53,0,55,0],[72,0,76,0,79,0,76,0],.5)
ve=np.convolve(abs(vo[:,0]),np.ones(4800)/4800,'same');duck=1-.6*np.clip(ve*8,0,1)
m=vo+fx*.75+mu*.42*duck[:,None];m=np.tanh(m*1.1)/1.1
f=int(.01*sr);m[-f:]*=np.linspace(1,0,f)[:,None];sf.write('mix.wav',m/abs(m).max()*.89,sr)
