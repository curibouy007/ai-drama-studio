import json as _j,re as _r
_t=open('episodes/ep11_words.js').read();ST=_j.loads(_r.search(r'ST=(\[.*?\]);',_t).group(1));NE=float(_r.search(r'NEND=([\d.]+)',_t).group(1));WD=_j.loads(_r.search(r'WORDS=(\[\[.*?\]\]);',_t).group(1))
at=lambda n,w:[x[0] for x in WD if x[0]>=ST[n]-.01 and x[2]==w][0]
def nar(g):
    a,r=sf.read('nar.wav');x=resample_poly(a,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x);add(vo,x/abs(x).max(),0,g)
nar(1.0)
def boom(d=.9):t=T(d);return np.sin(6.283*(58*t+30*(1-np.exp(-t*18))/18*3))*np.exp(-t*5)+lp(nz(d),900)*np.exp(-t*9)*1.1
def shim(d=.9,b=880):t=T(d);return sum(np.sin(6.283*b*m*t+i)*np.exp(-t*(3+i)) for i,m in enumerate((1,1.5,2,2.52,3)))*np.minimum(1,t*30)*.16
def rise(d=1.2):t=T(d);return bp(nz(d),300,3000)*(t/d)**2.2*.8
def ding(m=81,d=1.0):t=T(d);f=440*2**((m-69)/12);return (np.sin(6.283*f*t)+.4*np.sin(6.283*2.76*f*t)*np.exp(-t*7))*np.exp(-t*4)*.5
def hum(d,a=70,b=130):t=T(d);f=a+(b-a)*t/d;return lp(np.sign(np.sin(6.283*np.cumsum(f)/sr)),500)*np.minimum(1,np.minimum(t*8,(d-t)*8))*.2
def tick():t=T(.03);return np.sin(6.283*1500*t)*np.exp(-t*160)*.6
def ticks(t0,t1,n):
    for i in range(n):add(fx,tick(),t0+(t1-t0)*i/n,.5)
def pulse(t0,t1,bpm,ch,g=1):
    s=60/bpm/2;t=t0;i=0
    while t<t1-.05:
        c=ch[(i//8)%len(ch)];add(mu,pl(c[0]-12,.5,1),t,.55*g);add(mu,pl(c[[0,1,2,1][i%4]]+12,.3),t,.2*g,.3*(-1)**i)
        if i%4==0:q=T(.16);add(mu,np.sin(6.283*(55*q+3*(1-np.exp(-q*40))))*np.exp(-q*18),t,.9*g)
        if i%2:add(mu,bp(nz(.04),5000,11000)*np.exp(-T(.04)*120),t,.14*g)
        t+=s;i+=1

ed=lambda n:[x[1] for x in WD if x[0]<(ST[n+1] if n+1<len(ST) else 999)-.01][-1]
C4,am,F4,g4,dm,bf,a_=(60,64,67),(57,60,64),(53,57,60),(55,59,62),(62,65,69),(58,62,65),(57,61,64)

def nth(n,w,k):return [x[0] for x in WD if x[0]>=ST[n]-.01 and x[2]==w][k]

def puff(t,g=1):q=T(.35);add(fx,bp(nz(.35),500,3500)*np.sin(np.pi*q/.35)**1.5*1.1,t,.9*g)
def younger(t,k):# our counter sound: two bells, higher every ten years
    add(fx,pop(330+60*k),t,.8);add(fx,ding(76+2*k,.8),t+.02,.55,-.2);add(fx,ding(83+2*k,1.0),t+.1,.5,.2);add(fx,shim(.9,660+60*k),t,.5)
def stab(t,g=1):
    for n in(48,55,60,64):add(mu,pl(n,.9,1),t,.5*g)
def soft(t0,t1,ns,s=.34,g=.42):
    t=t0;i=0
    while t<t1-.1:add(mu,pl(ns[i%len(ns)],1.5),t,g,.3*(-1)**i);t+=s;i+=1
def chord(t,ch,d=2.4,g=.4):
    for i,n in enumerate(ch):
        q=T(d);f=440*2**((n-69)/12);x=sum(np.sin(6.283*f*m*q+i)*a for m,a in((1,1),(2,.25),(1.003,.7)))*np.minimum(1,q*2.5)*np.minimum(1,(d-q)*1.6)*.2;add(mu,x,t,g,.4*(-1)**i)
t1=at(0,'YOUNGER')-.05;t2=at(1,'TEN')-.05;t3=ST[2]-.06;t4=ST[3]-.06;t5=ST[4]-.06
puff(t1-.4);younger(t1,0);puff(t2-.45);younger(t2,1);younger(t3,2)
add(fx,squeak(.2,700,1100),at(2,'STOPPED')-.1,.35);add(fx,shim(.9,784),at(2,'STOPPED'),.6)
younger(t4,3);f=at(3,'DID')-.05;add(fx,whoosh(.85,300,2400),f,1.2);add(fx,slam()*.7,f+.85,.7);add(fx,step(),f+.87,.9)
younger(t5+.1,5);add(fx,boing(),t5+.15,.9);add(fx,squeak(.2,900,1500),ST[5]+.2,.3)
for i in range(3):add(fx,boing()*.7,ST[6]+.15+i*.42,.6,.4*(-1)**i)
add(fx,shim(1.3,523),at(6,'SUN')-.2,.6)
add(fx,ding(84,.9),at(7,'TEA')-.2,.18);add(fx,click(),ST[7]+.35,.5)
import numpy as _n
e8=ed(8)
for i in range(7):
    q=ST[8]+.25+(e8-ST[8]-.35)*i/7;add(fx,bp(nz(.18),1500,7000)*np.exp(-T(.18)*18)*1.1,q,.5,.4*(-1)**i);add(fx,ding(72+[0,2,4,5,7,9,12][i],.9),q+.03,.42,.3*(-1)**i)
add(fx,shim(1.5,660),e8-.2,.8);add(fx,rub(),ST[9]+.2,.9);add(fx,shim(1.4,784),ST[9]+.25,.7)
add(fx,rise(.7),D-1.0,.5);puff(D-.38,.8)
pulse(0,ST[7]-.12,132,[C4,F4,am,g4],.95)
chord(ST[7]-.05,(45,52,60),2.9,.8);soft(ST[7],ST[8],(64,60,57,60,65,60,57,53),.36,.45)
soft(ST[8],ST[9]-.05,(60,64,67,72,65,69,72,77),.17,.42);chord(ST[8],(48,55,64),2.6,.6)
chord(ST[9],(53,60,69),2.1,.9);pulse(ST[9],D-.02,132,[F4,C4,g4,C4],.85)
