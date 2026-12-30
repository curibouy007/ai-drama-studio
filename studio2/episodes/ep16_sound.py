import json as _j,re as _r
_t=open('episodes/ep16_words.js').read();ST=_j.loads(_r.search(r'ST=(\[.*?\]);',_t).group(1));NE=float(_r.search(r'NEND=([\d.]+)',_t).group(1));WD=_j.loads(_r.search(r'WORDS=(\[\[.*?\]\]);',_t).group(1))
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
def yip(t,g=.6,p=0):
    q=T(.11);f=620+520*np.sin(np.pi*q/.11);add(fx,(np.sin(6.283*np.cumsum(f)/sr)+.4*np.sin(12.566*np.cumsum(f)/sr))*np.sin(np.pi*q/.11)**.7*.55,t,g,p)
def bub(t,g=.8):add(fx,pop(520),t-.03,g);add(fx,ding(79,.6),t,.25*g)
def stretch(d=.5,a=180,b=620):# ears growing: rubber stretch that slides up, our sound for this episode
    t=T(d);f=a+(b-a)*(t/d)**.6+25*np.sin(6.283*17*t);ph=6.283*np.cumsum(f)/sr;return (np.sin(ph)+.45*np.sin(2*ph)+.2*np.sin(3*ph))*np.minimum(1,np.minimum(t*30,(d-t)*14))*.55
def psst(t,g=.5,p=0):
    for d,o in((.05,0),(.2,.07)):q=T(d);add(fx,bp(nz(d),3500,11000)*np.sin(np.pi*q/d)**.8,t+o,g,p)
def ear(t,k):add(fx,stretch(.34+.07*k,190-22*k,560+120*k),t-.05,.8);add(fx,boing(),t+.2,.6);add(fx,pop(420-60*k),t+.02,.7)
def jing(t):
    for i in range(3):add(fx,ding(88+i*3,.4),t+i*.07,.22,.3*(-1)**i)
psst(.02,.6,-.4);psst(.55,.5,.4);ear(.32,0);g0=at(0,'GROW')-.12;ear(g0,2);jing(g0+.3)
add(fx,slam()*.5,ST[1]-.02,.5)
for i in range(7):add(fx,ding(90+(i*5)%9,.3),ST[1]+i*.045,.35,.5*(-1)**i)
e2,e4,e6=ed(2)-.02,ed(4)-.02,ed(6)-.02
psst(ST[2]-.12,.4);bub(ST[2]-.05,.5);ear(e2,1);jing(e2+.3)
add(fx,click(),ST[3]+.35,.9)
for i in range(4):add(fx,step(),ST[3]+i*.11,.5)
psst(ST[4]-.12,.4);bub(ST[4]-.05,.5);ear(e4,2);add(fx,whoosh(.3),e4-.05,.7);yip(e4+.3,.5,.4)
psst(ST[6]-.12,.4);bub(ST[6]-.05,.5);add(fx,rise(.5),e6-.45,.5);ear(e6,4);add(fx,boom(.9),e6,.7);jing(e6+.4)
add(fx,squeak(.2,700,400),ST[7]+.15,.35);ear(ST[7]+.1,0)
u7,e8=at(7,'UNTIL')-.08,ed(8)+.08
for i in range(8):add(fx,bp(nz(.03),4000,5200)*np.exp(-T(.03)*60),u7+.1+i*.33,.12)
bub(ST[8]-.05,.3);add(fx,whoosh(.6,250,1400),e8,.8);add(fx,rub(),e8+.45,.6);add(fx,shim(1.6,660),e8+.4,.7);bub(ST[9]-.05,.35)
add(fx,click(),ST[10]-.08,.8);bub(ST[10]-.08,.5);add(fx,boing(),ed(10)-.1,.7);add(fx,squeak(.22,500,1500),ed(10)-.05,.4)
pulse(0,u7-.1,132,[C4,F4,am,g4],.9)
chord(u7,(45,52,60),2.4,.7);soft(u7,ST[8],(64,60,57,60,62,57),.36,.4)
chord(ST[8],(41,53,60),1.7,.7);chord(e8+.4,(48,55,64,72),2.0,1.0);soft(e8+.4,ST[10]-.1,(72,76,79,76,72,67),.27,.45)
pulse(ST[10]-.08,D-.02,132,[C4],.8)
