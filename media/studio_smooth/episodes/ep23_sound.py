import json as _j,re as _re
_T=_j.load(open('build/times.json'));S_=_T['ST'];_e=_T['NEND'];a,r=sf.read('nar.wav');x=resample_poly(a,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x);add(vo,x/abs(x).max(),0,1.0)
_W=_j.loads(_re.search(r'const WORDS=(\[.*?\]);',open('build/lines.js').read()).group(1))
def at(n,w):
    b=S_[n+1] if n+1<len(S_) else _e
    for k in _W:
        if k[0]>=S_[n]-.01 and k[0]<b and _re.sub('[^A-Z]','',k[2])==w:return k[0]
    return S_[n]
def ding(f,d=.5):t=T(d);return (np.sin(6.283*f*t)+.4*np.sin(6.283*2.01*f*t)*np.exp(-t*6))*np.exp(-t*7)*np.minimum(1,t*800)
def down(d=1.2):t=T(d);f=900*np.exp(-t*1.6)+120;return np.sin(6.283*np.cumsum(f)/sr)*np.exp(-t*1.2)*.35
def up(d=.9):t=T(d);f=160*np.exp(t*2.4);return np.sin(6.283*np.cumsum(f)/sr)*np.minimum(1,t*4)*np.exp(-np.maximum(t-.6,0)*8)*.4
def bonk():t=T(.4);return np.sin(6.283*(520*t))*np.exp(-t*9)*.7+np.sin(6.283*1310*t)*np.exp(-t*14)*.3
for i,t_ in enumerate(S_[1:]):add(fx,whoosh(.22,500,2600),t_-.12,.16,.3*(-1)**i)
for i in range(3):add(fx,pop(520+90*i),.05+i*.09,.3)
add(fx,click(),at(1,'SAVE'),.7);add(fx,down(1.4),at(1,'SAVE')+.05,.6)
for i in range(6):add(fx,step(160),S_[2]+.1+i*.3,.35)
add(fx,bonk(),at(2,'POLE'),.8);add(fx,slam(),at(2,'POLE'),.35)
add(fx,cricket(),S_[3]+.3,.12);add(fx,cricket(),S_[3]+1.2,.1)
add(fx,click(),at(4,'SCREEN'),.6);add(fx,up(1.0),at(4,'SCREEN')+.05,.6)
for i,f in enumerate([660,784,988]):add(fx,ding(f,.6),at(4,'UP')+i*.07,.4)
for i in range(8):add(fx,step(150),S_[6]+.1+i*.3,.3)
add(fx,down(1.0),at(7,'ZERO'),.5);add(fx,slam(),at(7,'DARK')+.38,.4)
add(fx,click(),at(8,'BACK')-.1,.8);add(fx,up(1.0),at(8,'BACK'),.7)
for i,m_ in enumerate([72,76,79,84]):add(fx,pl(m_,.7),at(8,'HUNDRED')+.1+i*.08,.45)
for i,m_ in enumerate([76,79,84]):add(fx,pl(m_,.6),at(9,'TWO')+i*.07,.4)
add(fx,pop(760),_e+.1,.6)
seq(0,at(1,'SAVE'),110,[48,0,55,0,53,0,55,0],[72,0,76,0,79,0,76,0],.55)
seq(S_[3],S_[7],80,[45,0,0,0,41,0,0,0,43,0,0,0,40,0,0,0],[69,0,0,72,0,76,0,0,67,0,0,71,0,74,0,0],.5)
seq(S_[8],D-.1,100,[48,0,55,0,53,0,55,0],[72,0,76,0,79,0,84,0],.55)
