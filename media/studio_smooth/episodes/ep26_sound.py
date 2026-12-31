import json as _j,re as _re
_T=_j.load(open('build/times.json'));S_=_T['ST'];_e=_T['NEND'];a,r=sf.read('nar.wav');x=resample_poly(a,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x);add(vo,x/abs(x).max(),0,1.0)
_W=_j.loads(_re.search(r'const WORDS=(\[.*?\]);',open('build/lines.js').read()).group(1))
def at(n,w):
    b=S_[n+1] if n+1<len(S_) else _e
    for k in _W:
        if k[0]>=S_[n]-.01 and k[0]<b and _re.sub('[^A-Z]','',k[2])==w:return k[0]
    return S_[n]
def ding(f,d=.5):t=T(d);return (np.sin(6.283*f*t)+.4*np.sin(6.283*2.01*f*t)*np.exp(-t*6))*np.exp(-t*7)*np.minimum(1,t*800)
def hiss(d=1.2):t=T(d);return bp(nz(d),2500,9000)*np.minimum(1,t*6)*np.exp(-t*1.5)*.5
def sizzle(d=1.6):t=T(d);c=(rg.random(len(t))>.997)*rg.standard_normal(len(t))*3;return (bp(nz(d),3000,10000)*.35+bp(c,2000,8000))*np.sin(np.pi*t/d)
def fan(d):t=T(d);return (bp(nz(d),150,900)*.6+np.sin(6.283*95*t)*.15)*np.minimum(1,t*3)*np.minimum(1,(d-t)*4)
def down(d=1.0):t=T(d);f=900*np.exp(-t*1.6)+120;return np.sin(6.283*np.cumsum(f)/sr)*np.exp(-t*1.2)*.35
def up(d=.9):t=T(d);f=160*np.exp(t*2.4);return np.sin(6.283*np.cumsum(f)/sr)*np.minimum(1,t*4)*np.exp(-np.maximum(t-.6,0)*8)*.4
for i,t_ in enumerate(S_[1:]):add(fx,whoosh(.22,500,2600),t_-.12,.16,.3*(-1)**i)
for i in range(3):add(fx,pop(520+90*i),.05+i*.09,.3)
add(fx,hiss(1.4),at(0,'HOT')-.1,.5)
add(fx,ding(660,.5),at(1,'FORTY'),.35)
add(fx,down(.8),at(2,'MELTED'),.4);add(fx,squeak(.3,700,300),at(2,'MELTED')+.2,.25)
add(fx,sizzle(2.2),at(3,'ROAD'),.6)
for i in range(6):add(fx,step(160),S_[3]+.1+i*.3,.3)
add(fx,slam(),at(4,'SAT')+.4,.35);add(fx,up(1.0),at(4,'GLOWED'),.4)
add(fx,click(),at(5,'OPENED'),.8);add(fx,squeak(.25,500,1100),at(5,'OPENED')+.05,.3)
add(fx,fan(S_[8]-at(5,'TURNED')+.6),at(5,'TURNED'),.55)
n=12
for i in range(n):add(fx,pl(74-i,.25),S_[7]+.3+i*(S_[8]-S_[7]-.5)/n,.25,-.3);add(fx,pl(60+i,.25),S_[7]+.35+i*(S_[8]-S_[7]-.5)/n,.18,.3)
t=T(.7);add(fx,np.sin(6.283*np.cumsum(420*np.exp(-t*4)+40)/sr)*np.exp(-t*2.5),at(8,'OUT'),.5);add(fx,slam(),at(8,'OUT')+.38,.4)
def beep(f,d=.1):t=T(d);return np.sin(6.283*f*t)*np.exp(-t*14)*np.minimum(1,t*400)
add(fx,beep(880),at(9,'DOWNLOADING'),.3);add(fx,beep(1175),at(9,'HIM'),.4)
add(fx,click(),S_[10],.7)
for i,m_ in enumerate([72,76,79,84]):add(fx,pl(m_,.7),at(10,'BOTH')+i*.08,.45)
add(fx,pop(760),_e+.1,.6)
seq(0,S_[4],112,[45,0,52,0,45,0,52,0,41,0,48,0,43,0,50,0],[69,0,72,0,76,0,72,0,69,0,72,0,74,0,71,0],.55)
seq(S_[4],S_[9],76,[45,0,0,0,41,0,0,0,43,0,0,0,40,0,0,0],[69,0,0,72,0,76,0,0,67,0,0,71,0,74,0,0],.5)
seq(S_[10],D-.1,100,[48,0,55,0,53,0,55,0],[72,0,76,0,79,0,84,0],.55)
