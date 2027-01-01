import json as _j,re as _re
_T=_j.load(open('build/times.json'));S_=_T['ST'];_e=_T['NEND'];a,r=sf.read('nar.wav');x=resample_poly(a,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x);add(vo,x/abs(x).max(),0,1.0)
_W=_j.loads(_re.search(r'const WORDS=(\[.*?\]);',open('build/lines.js').read()).group(1))
def at(n,w):
    b=S_[n+1] if n+1<len(S_) else _e
    for k in _W:
        if k[0]>=S_[n]-.01 and k[0]<b and _re.sub('[^A-Z]','',k[2])==w:return k[0]
    return S_[n]
def ding(f,d=.5):t=T(d);return (np.sin(6.283*f*t)+.4*np.sin(6.283*2.01*f*t)*np.exp(-t*6))*np.exp(-t*7)*np.minimum(1,t*800)
def beep(f=1800,d=.09):t=T(d);return np.sign(np.sin(6.283*f*t))*.18*np.minimum(1,(d-t)*80)
def scan(d=.9):t=T(d);f=600+900*np.abs(np.sin(6.283*1.2*t));return np.sin(6.283*np.cumsum(f)/sr)*np.sin(np.pi*t/d)*.25
def buzz(d=.45):t=T(d);return np.sign(np.sin(6.283*110*t))*.22*np.exp(-t*3)
def chime():o=np.zeros(int(.9*sr));[o.__setitem__(slice(int(i*.1*sr),int(i*.1*sr)+int(.6*sr)),o[int(i*.1*sr):int(i*.1*sr)+int(.6*sr)]+ding(f,.6)*.6) for i,f in enumerate([784,988,1319])];return o
def upd(d=.7):t=T(d);f=300*np.exp(t*2.2);return np.sin(6.283*np.cumsum(f)/sr)*np.minimum(1,t*5)*np.exp(-np.maximum(t-.5,0)*9)*.35
def rew(d=1.2):t=T(d);f=1400*np.exp(-t*1.8)+150;return np.sin(6.283*np.cumsum(f)/sr)*np.minimum(1,t*6)*.3
for i,t_ in enumerate(S_[1:]):add(fx,whoosh(.22,500,2600),t_-.12,.16,.3*(-1)**i)
for i in range(3):add(fx,pop(520+90*i),.05+i*.09,.3)
add(fx,ding(880,.5),at(1,'STILL'),.3)
add(fx,click(),at(2,'PRESSED'),.7);add(fx,upd(),at(2,'TWO')-.1,.5);add(fx,boing(),at(2,'ANTENNA'),.5)
add(fx,upd(),at(3,'NINE')-.1,.5)
add(fx,upd(),at(4,'EIGHTEEN')-.1,.5)
k=at(4,'BEEP')-.1
while k<S_[5]:add(fx,beep(1900),k,.5);k+=.36
for w in range(3):add(fx,scan(.8),S_[6]+.2+w*(S_[7]-S_[6])/3,.5)
for n in [6]:add(fx,buzz(),at(6,'UNKNOWN'),.45)
add(fx,scan(.6),S_[7],.5);add(fx,buzz(.6),at(7,'UNKNOWN'),.55)
add(fx,rew(),at(9,'ROLLED'),.5)
for w in['EIGHTEEN','NINE','ONE']:add(fx,click(),at(9,w),.7)
add(fx,chime(),at(10,'TINO'),.6)
for i,m_ in enumerate([72,76,79,84]):add(fx,pl(m_,.7),at(11,'HELD')+i*.08,.45)
add(fx,pop(760),_e+.1,.6)
seq(0,S_[5],108,[48,0,55,0,53,0,55,0],[72,0,76,0,79,0,76,0],.5)
seq(S_[5],S_[9],80,[45,0,0,0,41,0,0,0,43,0,0,0,40,0,0,0],[69,0,0,72,0,76,0,0,67,0,0,71,0,74,0,0],.45)
seq(S_[9],D-.1,104,[48,0,55,0,53,0,55,0],[72,0,76,0,79,0,84,0],.55)
