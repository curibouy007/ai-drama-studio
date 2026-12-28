# sound kit: effects, music plucks, voice placement. Episode sound files run after this in the same namespace
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
import sys
sr=48000;D=float(sys.argv[1]);N=int(D*sr);rg=np.random.default_rng(4)
fx=np.zeros((N,2));mu=np.zeros((N,2));vo=np.zeros((N,2))
def add(b,x,t,g=1,p=0):
    i=int(t*sr)
    if i<0: x=x[-i:];i=0
    x=x[:N-i];b[i:i+len(x),0]+=x*g*np.sqrt((1-p)/2)*1.41;b[i:i+len(x),1]+=x*g*np.sqrt((1+p)/2)*1.41
T=lambda d:np.arange(int(d*sr))/sr
def bp(x,l,h):return sosfilt(butter(2,[l,h],'band',fs=sr,output='sos'),x)
def lp(x,h):return sosfilt(butter(2,h,'low',fs=sr,output='sos'),x)
nz=lambda d:rg.standard_normal(int(d*sr))
def step(f=170):t=T(.09);return bp(nz(.09),120,900)*np.exp(-t*55)*1.2+np.sin(6.283*f*t)*np.exp(-t*60)*.4
def slam():t=T(.6);return np.sin(6.283*(70*t+25*(1-np.exp(-t*30))/30*4))*np.exp(-t*11)*.9+lp(nz(.6),1800)*np.exp(-t*32)*1.6+bp(nz(.6),300,900)*np.exp(-np.maximum(t-.07,0)*40)*(t>.07)*.5
def pop(f):t=T(.13);return np.sin(6.283*(f*t+f*.5*(1-np.exp(-t*60))/60))*np.exp(-t*38)*.8+np.sin(6.283*f*2.76*t)*np.exp(-t*70)*.3+bp(nz(.13),900,4000)*np.exp(-t*160)*.7
def squeak(d=.26,a=900,b=1700):
    t=T(d);p=t/d;f=a+(b-a)*np.sin(p*np.pi*.8)+40*np.sin(6.283*28*t);ph=6.283*np.cumsum(f)/sr;return (np.sin(ph)+.35*np.sin(2*ph)+.15*np.sin(3*ph))*np.sin(np.pi*p)**.6*.6
def cricket():
    o=np.zeros(int(.4*sr))
    for k in range(4):t=T(.045);x=np.sin(6.283*4300*t)*np.sin(np.pi*t/.045)**2*(.7+.3*np.sin(6.283*90*t));i=int(k*.062*sr);o[i:i+len(x)]+=x
    return o
def whoosh(d=.35,lo=400,hi=2600):t=T(d);return bp(nz(d),lo,hi)*np.sin(np.pi*t/d)**2*1.1
def click():t=T(.05);return bp(nz(.05),1500,6000)*np.exp(-t*260)*2+np.sin(6.283*420*t)*np.exp(-t*120)*.6
def rub():t=T(.14);return bp(nz(.14),700,3200)*np.sin(np.pi*t/.14)*.8
def boing():t=T(.35);f=210+60*np.exp(-t*8)*np.cos(6.283*13*t);return np.sin(6.283*np.cumsum(f)/sr)*np.exp(-t*11)*.8
def pl(m,d=.5,b=0):
    f=440*2**((m-69)/12);t=T(d);return (np.sin(6.283*f*t)+.35*np.sin(6.283*2*f*t)*np.exp(-t*8)+.22*np.sin(6.283*3.98*f*t)*np.exp(-t*22))*np.exp(-t*(7 if not b else 5))*np.minimum(1,t*600)
def seq(t0,t1,bpm,bass,mel,g=1):
    s=60/bpm/2;i=0;t=t0
    while t<t1-.05:
        b=bass[i%len(bass)];m=mel[i%len(mel)]
        if b:add(mu,pl(b,.6,1),t,.5*g)
        if m:add(mu,pl(m,.35),t,.3*g,.25*(-1)**i)
        if i%2:add(mu,bp(nz(.04),5000,11000)*np.exp(-T(.04)*120),t,.1*g)
        t+=s;i+=1
# voice: pitched up for a cartoon kid
def v(n,t,g,up=1.17,vib=0):
    a,r=sf.read(n+'.wav');x=np.interp(np.arange(0,len(a)/r/up,1/sr)*r*up,np.arange(len(a)),a)
    if vib:x=np.interp(np.arange(len(x))+vib*np.sin(6.283*11*np.arange(len(x))/sr),np.arange(len(x)),x)
    x=sosfilt(butter(2,110,'high',fs=sr,output='sos'),x);x/=abs(x).max();add(vo,x,t,g);print(n,len(x)/sr)

# fight sounds
def thump(d=.5,f=62):t=T(d);return np.sin(6.283*(f*t+34*(1-np.exp(-t*24))/24*3))*np.exp(-t*8)*1.3+lp(nz(d),1500)*np.exp(-t*34)*1.8+bp(nz(d),900,3200)*np.exp(-t*60)*.7
def bell(d=1.6):t=T(d);return sum(np.sin(6.283*f*t)*np.exp(-t*k)*v for f,k,v in((820,3,.5),(1233,4,.35),(1640,5,.3),(2210,7,.2),(3105,9,.12)))+bp(nz(d),2000,8000)*np.exp(-t*90)*.5
def crowd(d,g=1):t=T(d);e=np.minimum(1,np.minimum(t*5,(d-t)*2.2));w=1+.25*np.sin(6.283*3.1*t)+.15*np.sin(6.283*5.3*t+1);return (bp(nz(d),380,1300)+.5*bp(nz(d),1300,2600))*e*w*g
def rise(d):t=T(d);return bp(nz(d),300,3200)*(t/d)**2.2
def ding(m,d=.8):t=T(d);f=440*2**((m-69)/12);return (np.sin(6.283*f*t)+.4*np.sin(6.283*2.76*f*t)*np.exp(-t*7))*np.exp(-t*4)*.5
def drum(t0,t1,bpm,ns,k=1):
    s=60/bpm/2;t=t0;i=0
    while t<t1-.05:
        n=ns[i%len(ns)]
        if n:add(mu,pl(n,.4,1),t,.8*k);add(mu,pl(n+12,.3),t,.3*k,.3)
        if i%4==0:q=T(.18);add(mu,np.sin(6.283*(52*q+3*(1-np.exp(-q*40))))*np.exp(-q*16),t,1.0*k)
        if i%4==2:add(mu,bp(nz(.12),800,5000)*np.exp(-T(.12)*32),t,.45*k)
        if i%2:add(mu,bp(nz(.03),6000,11000)*np.exp(-T(.03)*150),t,.18*k)
        t+=s;i+=1
def words(E):
    import json as _j,re as _r;_t=open(f'episodes/{E}_words.js').read()
    ST=_j.loads(_r.search(r'const ST=(\[.*?\])',_t)[1]);EN=_j.loads(_r.search(r',EN=(\[.*?\])',_t)[1]);WD=_j.loads(_r.search(r'WORDS=(\[\[.*?\]\]);',_t)[1])
    a,r=sf.read('nar.wav');x=resample_poly(a,2,1);x=sosfilt(butter(2,80,'high',fs=sr,output='sos'),x);add(vo,x/abs(x).max(),0,1.0)
    return ST,EN,lambda n,w:[q[0] for q in WD if q[0]>=ST[n]-.01 and q[2].startswith(w)][0]
def winner(t):
    for k in(0,.18,.36):add(fx,bell(1.2),t+k,.6)
    for i,n in enumerate((72,76,79,84,88)):add(fx,ding(n,.9),t+i*.07,.4,.4*(-1)**i)
def tweets(t):
    for i in range(6):add(fx,ding(84+[0,4,7,12,7,4][i],.35),t+i*.28,.18,.5*(-1)**i)
