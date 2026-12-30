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
def err():t=T(.25);return np.sin(6.283*220*t)*np.exp(-t*10)*.6+np.sin(6.283*180*t)*np.exp(-np.maximum(t-.12,0)*10)*(t>.12)*.6
def ice():t=T(.6);return bp(nz(.6),3000,9000)*np.exp(-t*6)*.8+np.sin(6.283*2600*t)*np.exp(-t*9)*.2
for i,t_ in enumerate(S_[1:]):add(fx,whoosh(.22,500,2600),t_-.12,.16,.3*(-1)**i)
for i in range(4):add(fx,whoosh(.3,600,3000),.3+i*1.1,.25,(-1)**i*.6)
for i in range(14):add(fx,step(200),S_[1]+i*.12,.4)
add(fx,down(1.0),at(2,'DROPPED'),.5)
for i in range(5):add(fx,step(160),at(2,'DROPPED')+.3+i*.4,.35)
for i in range(2):add(fx,step(120),S_[3]+.4+i*1.0,.4)
add(fx,err(),at(4,'SERVICE'),.5);add(fx,ice(),at(4,'SERVICE')+.05,.5);add(fx,whoosh(.4,500,2500),S_[4]+1.2,.3)
for i,f in enumerate([660,784,988,1175]):add(fx,ding(f,.5),at(5,'HOTSPOT')+i*.07,.38)
for i in range(10):add(fx,step(200),at(7,'RAN')+i*.12,.4)
add(fx,ice(),at(7,'FROZE'),.5)
for i in range(4):add(fx,step(160),S_[8]+i*.25,.35)
for i,m_ in enumerate([72,76,79,84]):add(fx,pl(m_,.7),at(9,'THREE')+i*.08,.45)
for i in range(10):add(fx,step(150),S_[10]+i*.42,.25)
add(fx,pop(760),_e+.1,.6)
seq(0,at(2,'DROPPED'),132,[45,0,52,0,45,0,52,0,41,0,48,0,43,0,50,0],[69,0,72,0,76,0,72,0,69,0,72,0,74,0,71,0],.55)
seq(S_[3],S_[7],74,[45,0,0,0,41,0,0,0,43,0,0,0,40,0,0,0],[69,0,0,72,0,76,0,0,67,0,0,71,0,74,0,0],.5)
seq(S_[9],D-.1,96,[48,0,55,0,53,0,55,0],[72,0,76,0,79,0,76,0],.55)
