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
def erase():t=T(.8);return bp(nz(.8),1500,8000)*np.exp(-t*4)*.7+down(.8)*.6
def rainfx(d):t=T(d);c=(rg.random(len(t))>.996)*rg.standard_normal(len(t))*2;return (bp(nz(d),800,6000)*.3+bp(c,1500,7000))*np.minimum(1,t*3)*np.minimum(1,(d-t)*3)
def chime():o=np.zeros(int(.9*sr));[o.__setitem__(slice(int(i*.1*sr),int(i*.1*sr)+int(.6*sr)),o[int(i*.1*sr):int(i*.1*sr)+int(.6*sr)]+ding(f,.6)*.6) for i,f in enumerate([784,988,1319])];return o
for i,t_ in enumerate(S_[1:]):add(fx,whoosh(.22,500,2600),t_-.12,.14,.3*(-1)**i)
for i in range(3):add(fx,pop(520+90*i),.05+i*.09,.3)
add(fx,ding(440,.8),at(0,'FULL'),.35)
for n in [2,3,4]:add(fx,erase(),at(n,'GONE'),.55)
add(fx,squeak(),at(2,'WAVE'),.3)
add(fx,click(),at(6,'DELETE'),.5)
add(fx,whoosh(.3),at(7,'SHOOK'),.3);add(fx,whoosh(.3),at(7,'SHOOK')+.3,.3)
r0=at(9,'RAIN')-.3;add(fx,rainfx(S_[10]-r0),r0,.35)
add(fx,ding(330,.9),at(10,'MORE'),.35)
add(fx,click(),at(11,'DELETE'),.7);add(fx,erase(),at(11,'DELETE')+.2,.5);add(fx,erase(),at(11,'PHOTO'),.4)
add(fx,chime(),at(12,'STAYED'),.5);add(fx,down(.8),at(12,'DROPPED'),.3)
for i,m_ in enumerate([72,76,79,84]):add(fx,pl(m_,.7),at(14,'WAVED')+i*.08,.45)
add(fx,pop(760),_e+.1,.6)
seq(0,S_[2],100,[45,0,52,0,50,0,52,0],[69,0,72,0,76,0,72,0],.45)
seq(S_[2],S_[14],70,[45,0,0,0,41,0,0,0,43,0,0,0,40,0,0,0],[69,0,0,72,0,76,0,0,67,0,0,71,0,74,0,0],.45)
seq(S_[14],D-.1,100,[48,0,55,0,53,0,55,0],[72,0,76,0,79,0,84,0],.55)
