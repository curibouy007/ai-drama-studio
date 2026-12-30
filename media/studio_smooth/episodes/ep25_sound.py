import json as _j,re as _re
_T=_j.load(open('build/times.json'));S_=_T['ST'];_e=_T['NEND'];a,r=sf.read('nar.wav');x=resample_poly(a,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x);add(vo,x/abs(x).max(),0,1.0)
_W=_j.loads(_re.search(r'const WORDS=(\[.*?\]);',open('build/lines.js').read()).group(1))
def at(n,w):
    b=S_[n+1] if n+1<len(S_) else _e
    for k in _W:
        if k[0]>=S_[n]-.01 and k[0]<b and _re.sub('[^A-Z]','',k[2])==w:return k[0]
    return S_[n]
def ding(f,d=.5):t=T(d);return (np.sin(6.283*f*t)+.4*np.sin(6.283*2.01*f*t)*np.exp(-t*6))*np.exp(-t*7)*np.minimum(1,t*800)
def buzz(d=.35):t=T(d);return np.sign(np.sin(6.283*170*t))*.25*(np.sin(6.283*9*t)>0)*np.exp(-t*2)
def bpop():t=T(.18);return bp(nz(.18),600,5000)*np.exp(-t*45)*1.6+np.sin(6.283*180*t)*np.exp(-t*40)*.5
def rise(d=1.2):t=T(d);f=300+500*t/d;return np.sin(6.283*np.cumsum(f)/sr)*np.sin(np.pi*t/d)*.25
def fall(d=.9):t=T(d);f=1400*np.exp(-t*2.5)+150;return np.sin(6.283*np.cumsum(f)/sr)*.3
for i,t_ in enumerate(S_[1:]):add(fx,whoosh(.22,500,2600),t_-.12,.16,.3*(-1)**i)
add(fx,buzz(),at(0,'IGNORE')-.3,.5);add(fx,pop(600),at(0,'IGNORE'),.4)
for w,f in(('ONE',620),('NINE',700),('NINETY',800)):add(fx,buzz(.25),at(1,w),.4);add(fx,pop(f),at(1,w)+.05,.4)
add(fx,rise(1.4),at(2,'FEET'),.5)
add(fx,whoosh(.8,300,1500),S_[3]+.1,.4);add(fx,cricket(),S_[3]+1.0,.06)
add(fx,buzz(.4),at(4,'BUZZ'),.6)
for i in range(10):add(fx,click(),S_[6]+.2+i*.12,.35,(-1)**i*.3)
k=(S_[8]-S_[7])
for p_ in (at(7,'POP'),S_[7]+k*.38,S_[7]+k*.7):add(fx,bpop(),p_,.9);add(fx,bpop(),p_+.06,.5)
add(fx,fall(.9),S_[7]+k*.7+.05,.5);add(fx,slam(),S_[8]+.15,.6);add(fx,boing(),S_[8]+.2,.5)
for i,m_ in enumerate([72,76,79]):add(fx,pl(m_,.5),S_[9]+.2+i*.45,.35)
add(fx,buzz(.3),S_[10]+.15,.45);add(fx,click(),at(10,'READ')+.05,.7)
for i,m_ in enumerate([72,76,79,84]):add(fx,pl(m_,.7),at(10,'READ')+.1+i*.08,.45)
add(fx,pop(760),_e+.1,.6)
seq(0,S_[4],112,[48,0,55,0,52,0,55,0],[72,0,76,0,79,0,76,0,74,0,77,0,81,0,77,0],.5)
seq(S_[4],S_[7],84,[45,0,0,0,41,0,0,0],[69,0,0,72,0,76,0,0],.5)
seq(S_[9],D-.1,96,[48,0,55,0,53,0,55,0],[72,0,76,0,79,0,84,0],.55)
