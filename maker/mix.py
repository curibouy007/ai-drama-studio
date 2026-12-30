import numpy as np,soundfile as sf,json
import sys,os
os.chdir(sys.argv[1]);BPM=float(sys.argv[2]);TR=int(sys.argv[3]);dark=set(sys.argv[4].split(','))
SR=48000;tl=json.load(open('tl.json'));v,sr=sf.read('voice.wav');T=len(v)/sr;N=int(T*SR)+SR
vo=np.interp(np.arange(N)/SR,np.arange(len(v))/sr,v,right=0)
rng=np.random.default_rng(3);m=np.zeros(N);bt=60/BPM
def add(b,t,s,g):
    i=int(t*SR);
    if 0<=i<N: n=min(len(s),N-i);b[i:i+n]+=s[:n]*g
f=lambda n:440*2**((n+TR-69)/12)
def pluck(n,d=1.4):
    t=np.arange(int(d*SR))/SR;q=f(n);return (np.sin(2*np.pi*q*t)+.35*np.sin(4*np.pi*q*t)*np.exp(-6*t)+.12*np.sin(6*np.pi*q*t)*np.exp(-10*t))*np.exp(-4*t)*np.minimum(1,t/.004)
def bass(n,d=.9):
    t=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*f(n)*t)*np.exp(-3*t)*np.minimum(1,t/.01)
def pad(ns,d):
    t=np.arange(int(d*SR))/SR;e=np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.2);return sum(np.sin(2*np.pi*f(n)*t+i)+.5*np.sin(2*np.pi*f(n)*1.003*t) for i,n in enumerate(ns))*e/len(ns)
tick=rng.standard_normal(int(.03*SR))*np.exp(-np.arange(int(.03*SR))/SR*220)
CH={'a':[(45,[57,60,64]),(41,[57,60,65]),(48,[55,60,64]),(43,[55,59,62])],'b':[(45,[57,60,64]),(45,[57,60,65]),(38,[57,62,65]),(40,[56,59,64])]}
def sec(t):
    for s in tl:
        if s['start']<=t<s['start']+s['dur']: return s['id']
    return 'end'
bar=0;t=0.
P={}
while t<T-3:
    s=sec(t);k='b' if s in dark else 'a';r,c=CH[k][bar%4]
    add(m,t,pad(c,bt*4+1),.10);add(m,t,bass(r),.32);add(m,t+bt*2.5,bass(r),.2)
    seq=[0,2,1,2,0,2,1,2]
    for i,q in enumerate(seq):
        if (bar+i)%7!=3: add(m,t+i*bt/2,pluck(c[q]+(12 if k=='a' else 0)),.075 if i%2 else .1)
    for i in range(4): add(m,t+(i+.5)*bt,tick,.03)
    bar+=1;t+=bt*4
fx=np.zeros(N)
def wh(d=.45):
    n=int(d*SR);w=np.convolve(rng.standard_normal(n),np.ones(24)/24,'same');return w*np.sin(np.pi*np.arange(n)/n)**2
def hit():
    t=np.arange(int(1.2*SR))/SR;return np.sin(2*np.pi*(48*t+18*(1-np.exp(-18*t))))*np.exp(-4*t)
for s in tl[1:]: add(fx,s['start']-.05,wh(),.35)
for s in tl:
    if s['id']=='title': add(fx,s['start']+.1,hit(),.6);add(fx,s['start']+1.3,hit(),.4)
def tt(d): return np.arange(int(d*SR))/SR
def gulp(): t=tt(.22);return np.sin(2*np.pi*(420*t-900*t*t))*np.sin(np.pi*t/.22)
def gurg(d=1.3): t=tt(d);return np.sin(2*np.pi*(70*t)+6*np.sin(2*np.pi*7*t)+3*np.sin(2*np.pi*11.3*t))*np.sin(np.pi*t/d)*(.6+.4*np.sin(2*np.pi*9*t))
def popf(): t=tt(.12);return np.sin(2*np.pi*(300*t+2600*t*t))*np.exp(-22*t)
def beep(): t=tt(.13);return np.sin(2*np.pi*880*t)*np.sin(np.pi*t/.13)
G=dict(gulp=gulp,gurg=gurg,pop=popf,beep=beep,hit=hit,wh=wh)
if os.path.exists('fx.json'):
    D={s['id']:s for s in tl}
    for id,o,n,g in json.load(open('fx.json')): add(fx,D[id]['start']+o*D[id]['dur'],G[n](),g)
# duck music under voice
e=np.abs(vo);w=int(.25*SR);e=np.convolve(e,np.ones(w)/w,'same');g=1-.5*np.clip(e/.05,0,1)
env=np.ones(N);env[:SR]=np.linspace(0,1,SR);k=int(T*SR);env[k-3*SR:k]=np.linspace(1,0,3*SR);env[k:]=0
out=vo*.95+(m*g*.8+fx)*env
out=out[:k];L=out/np.abs(out).max()*.89;sf.write('mix.wav',L,SR)
