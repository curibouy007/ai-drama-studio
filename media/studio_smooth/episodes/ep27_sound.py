import json as _j,re as _re
_T=_j.load(open('build/times.json'));S_=_T['ST'];_e=_T['NEND'];a,r=sf.read('nar.wav');x=resample_poly(a,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x);add(vo,x/abs(x).max(),0,1.0)
_W=_j.loads(_re.search(r'const WORDS=(\[.*?\]);',open('build/lines.js').read()).group(1))
def at(n,w):
    b=S_[n+1] if n+1<len(S_) else _e
    for k in _W:
        if k[0]>=S_[n]-.01 and k[0]<b and _re.sub('[^A-Z]','',k[2])==w:return k[0]
    return S_[n]
def ding(f,d=.5):t=T(d);return (np.sin(6.283*f*t)+.4*np.sin(6.283*2.01*f*t)*np.exp(-t*6))*np.exp(-t*7)*np.minimum(1,t*800)
def down(d=1.0):t=T(d);f=900*np.exp(-t*1.6)+120;return np.sin(6.283*np.cumsum(f)/sr)*np.exp(-t*1.2)*.35
def up(d=.9):t=T(d);f=160*np.exp(t*2.4);return np.sin(6.283*np.cumsum(f)/sr)*np.minimum(1,t*4)*np.exp(-np.maximum(t-.6,0)*8)*.4
def tick(f=1500):t=T(.06);return np.sin(6.283*f*t)*np.exp(-t*60)*.6
def murmur(d=1.6):t=T(d);return bp(nz(d),250,1200)*(.6+.4*np.sin(6.283*3*t))*np.sin(np.pi*t/d)*.35
def startup():
    o=np.zeros(int(.6*sr))
    for i,m in enumerate([72,79,84]):x=pl(m,.45);j=int(i*.11*sr);o[j:j+len(x)]+=x[:len(o)-j]
    return o
for i,t_ in enumerate(S_[1:]):add(fx,whoosh(.22,500,2600),t_-.12,.16,.3*(-1)**i)
for i in range(3):add(fx,pop(520+90*i),.05+i*.09,.3)
add(fx,ding(880,.5),at(1,'FOURTEEN'),.3)
add(fx,murmur(1.8),S_[2],.6);add(fx,rub(),at(2,'HID'),.6)
for w in['FIFTEEN','SIXTEEN','SEVENTEEN']:add(fx,tick(),at(3,w),.6);add(fx,whoosh(.2,600,3000),at(3,w)-.08,.2)
for i in range(6):add(fx,step(160),S_[3]+.1+i*.3,.3)
add(fx,click(),at(4,'SWITCHED')+.1,.8);add(fx,down(1.0),at(4,'SWITCHED')+.15,.5)
for w in['NINE','FIVE','TWO']:add(fx,tick(900),at(5,w),.5)
add(fx,ding(523,.7),at(5,'NORMAL'),.3)
add(fx,cricket(),S_[6]+.2,.1);add(fx,cricket(),S_[6]+1.1,.08)
add(fx,click(),at(7,'ON'),.8);add(fx,startup(),at(7,'ON')+.05,.5)
for i,m_ in enumerate([76,79,84]):add(fx,pl(m_,.6),at(9,'HIM')+i*.07,.4)
for i,m_ in enumerate([72,76,79,84]):add(fx,pl(m_,.7),at(10,'BEST')+i*.08,.45)
add(fx,pop(760),_e+.1,.6)
seq(0,S_[4],108,[48,0,55,0,53,0,55,0],[72,0,76,0,79,0,76,0],.5)
seq(S_[4],S_[7],72,[45,0,0,0,41,0,0,0,43,0,0,0,40,0,0,0],[69,0,0,72,0,76,0,0,67,0,0,71,0,74,0,0],.45)
seq(S_[9],D-.1,100,[48,0,55,0,53,0,55,0],[72,0,76,0,79,0,84,0],.55)
