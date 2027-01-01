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
def glitch(d):
    o=np.zeros(int(d*sr));k=0
    while k<d-.08:
        L=.03+.05*rg.random();t=T(L);f=200+1800*rg.random();x=(np.sign(np.sin(6.283*f*t))*.25+bp(nz(L),1500,7000)*.6)*np.exp(-t*20);i=int(k*sr);o[i:i+len(x)]+=x[:len(o)-i];k+=L+.05+.15*rg.random()
    return o
def peel():t=T(.7);return bp(nz(.7),2000,9000)*np.minimum(1,t*8)*np.exp(-t*3)*(1+.6*np.sin(6.283*35*t))*.9
def ping():t=T(.6);return np.sin(6.283*1568*t)*np.exp(-t*6)*.5+np.sin(6.283*2093*t)*np.exp(-t*9)*.3
for i,t_ in enumerate(S_[1:]):add(fx,whoosh(.22,500,2600),t_-.12,.16,.3*(-1)**i)
for i in range(3):add(fx,pop(520+90*i),.05+i*.09,.3)
add(fx,ping(),.3,.5);add(fx,ding(440,.6),at(1,'FIVE'),.35)
add(fx,down(.6),at(2,'DOOR'),.3)
g0=at(3,'FLICKER')-.15;g1=at(8,'SHRANK')
add(fx,glitch(g1-g0),g0,.35)
add(fx,up(.9),at(6,'GAVE'),.45);add(fx,ping(),at(6,'GAVE')+.8,.5)
add(fx,down(.6),at(8,'SHRANK'),.3);add(fx,glitch(1.2),at(8,'GREW'),.3)
add(fx,whoosh(.4,300,1800),at(9,'TURNED'),.4)
for i,m_ in enumerate([64,60]):add(fx,pl(m_,.8),at(10,'HANDWRITING')+i*.25,.35)
add(fx,peel(),at(11,'PEELED'),.7)
add(fx,ping(),at(11,'THREE'),.6)
for i,m_ in enumerate([72,76,79,84]):add(fx,pl(m_,.7),at(11,'BOTH')+i*.08,.45)
add(fx,pop(760),_e+.1,.6)
seq(0,S_[3],108,[50,0,57,0,55,0,57,0],[74,0,78,0,81,0,78,0],.5)
seq(S_[3],S_[11],76,[45,0,0,0,41,0,0,0,43,0,0,0,40,0,0,0],[69,0,0,72,0,76,0,0,67,0,0,71,0,74,0,0],.45)
seq(S_[11],D-.1,104,[48,0,55,0,53,0,55,0],[72,0,76,0,79,0,84,0],.55)
