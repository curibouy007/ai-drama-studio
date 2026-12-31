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
def rainfx(d):t=T(d);c=(rg.random(len(t))>.996)*rg.standard_normal(len(t))*2;return (bp(nz(d),800,6000)*.35+bp(c,1500,7000))*np.minimum(1,t*3)*np.minimum(1,(d-t)*3)
def thunder():t=T(1.4);return lp(nz(1.4),300)*np.exp(-t*2.2)*2.2
def poof():t=T(.5);return bp(nz(.5),400,2500)*np.exp(-t*7)*.9
for i,t_ in enumerate(S_[1:]):add(fx,whoosh(.22,500,2600),t_-.12,.16,.3*(-1)**i)
for i in range(3):add(fx,pop(520+90*i),.05+i*.09,.3)
add(fx,ding(880,.5),at(1,'NINETY'),.3)
r0=at(2,'RAIN')-.1;r1=at(6,'STOPPED')
add(fx,thunder(),r0-.2,.5);add(fx,rainfx(r1-r0),r0,.55)
for w in['EIGHT','FIVE']:add(fx,click(),at(3,w),.7);add(fx,down(.4),at(3,w),.3)
add(fx,up(.8),at(3,'FILLED'),.45)
add(fx,poof(),at(4,'DELETED')+.1,.6);add(fx,down(1.2),at(4,'DELETED')+.2,.4)
add(fx,ding(660,.6),at(6,'STOPPED'),.3)
for i,m_ in enumerate([67,64,60]):add(fx,pl(m_,.8),at(7,'EVERY')+i*.25,.35)
add(fx,up(1.0),at(8,'BACK')-.2,.5)
e0=at(8,'BACK')+.4;add(fx,rainfx(D-e0-.2),e0,.4)
for i,m_ in enumerate([72,76,79,84]):add(fx,pl(m_,.7),at(9,'MIND')+i*.08,.45)
add(fx,pop(760),_e+.1,.6)
seq(0,S_[2],108,[48,0,55,0,53,0,55,0],[72,0,76,0,79,0,76,0],.5)
seq(S_[2],S_[8],74,[45,0,0,0,41,0,0,0,43,0,0,0,40,0,0,0],[69,0,0,72,0,76,0,0,67,0,0,71,0,74,0,0],.45)
seq(S_[8],D-.1,100,[48,0,55,0,53,0,55,0],[72,0,76,0,79,0,84,0],.55)
