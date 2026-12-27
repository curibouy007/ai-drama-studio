import json as _j,re as _r
_t=open('episodes/ep09_words.js').read();ST=_j.loads(_r.search(r'ST=(\[.*?\]);',_t).group(1));NE=float(_r.search(r'NEND=([\d.]+)',_t).group(1));WD=_j.loads(_r.search(r'WORDS=(\[\[.*?\]\]);',_t).group(1))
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
def lift(t,k=1,d=.9):# floating: a soft glide upwards with small bells
    q=T(d);f=300*2**(1.1*(q/d)**.8)+7*np.sin(6.283*6*q);add(fx,np.sin(6.283*np.cumsum(f)/sr)*np.minimum(1,q*12)*np.minimum(1,(d-q)*6)*.3,t,.75*k)
    for i,n in enumerate((79,84,88)):add(fx,ding(n,.8),t+d*.35+i*.1,.28*k,.4*(-1)**i)
def flop(t):add(fx,boing()*.6,t,.7);add(fx,step(120),t+.12,.9)
def chord(t,ch,d=2.4,g=.4):
    for i,n in enumerate(ch):
        q=T(d);f=440*2**((n-69)/12);x=sum(np.sin(6.283*f*m*q+i)*a for m,a in((1,1),(2,.25),(1.003,.7)))*np.minimum(1,q*2.5)*np.minimum(1,(d-q)*1.6)*.2;add(mu,x,t,g,.4*(-1)**i)
def soft(t0,t1,ns,s=.34,g=.42):
    t=t0;i=0
    while t<t1-.1:add(mu,pl(ns[i%len(ns)],1.5),t,g,.3*(-1)**i);t+=s;i+=1
lift(.05,1.1,1.1);add(fx,pop(260),1.38,.5)
lift(ST[1]+.2,.7);lift(nth(1,'THE',1)-.05,1,1.0);add(fx,whoosh(.8,400,1800),nth(1,'THE',1),.4)
for i in range(3):add(fx,squeak(.09,700,900),ST[2]+.15+i*.28,.3)
add(fx,click(),at(2,'BULBS')-.05,1.1);add(fx,shim(1.2,880),at(2,'BULBS'),.8)
lift(ST[3]+.3,.35,.7);flop(at(3,'NOTHING')-.05)
flop(nth(4,'TRIED',0)+.1);flop(nth(4,'TRIED',1)+.1);add(fx,step(90),at(4,'NOTHING'),1.0)
for k,w in((.1,ST[7]),(0,[x[0] for x in WD if x[0]>ST[7]+.05 and x[2]=='WHEN'][0]),(0,[x[0] for x in WD if x[0]>ST[7] and x[2].startswith('WHEN')][-1])):lift(w+k,.5,.7)
add(fx,whoosh(.35),ST[9]+.02,.6);add(fx,rub(),ST[9]+.33,.9)
for t in(ST[10],nth(10,'DAD',0),ST[11]+.05,ST[12],nth(12,'THEN',1),nth(12,'THEN',2)):add(fx,whoosh(.3,500,2200),t,.45);add(fx,rub(),t+.3,.8)
for i in range(6):add(fx,step(),nth(12,'THEN',2)+.1+i*.13,.55,.5*(-1)**i)
L_=at(13,'LEFT')-.1
add(fx,rise(1.2),L_-1.2,.35);lift(L_,1.2,1.5);add(fx,shim(1.8,660),L_+.1,1.0);add(fx,shim(1.6,990),L_+1.05,.8)
add(fx,whoosh(1.2,250,1500),ST[15]-.1,.8);add(fx,whoosh(1.3,250,1700),ST[16]-.1,.8,.3)
for i,n in enumerate((76,79,83,88,91)):add(fx,ding(n,1.0),ST[17]+.25+i*.09,.4,.4*(-1)**i)
add(fx,shim(1.2,784),ST[18]+.05,.9);add(fx,pop(330),ST[18]+.05,.6)
ticks(ST[19]+.1,ST[20]-.2,18);lift(ST[19]+1.1,.8,1.1)
add(fx,shim(1.8,523),ST[20]-.05,.6);add(fx,whoosh(1.6,300,1200),ST[20]+1.2,.5);add(fx,boing(),ST[20]+2.0,.5)
Cm,Gm,Fm,Am=(60,64,67),(59,62,67),(60,65,69),(57,60,64)
pulse(0,ST[3],126,[C4,F4,am,g4],.85)
soft(ST[3],ST[5],(67,64,60,64,65,60,57,60),.34,.4)
soft(ST[5],ST[7],(64,60,57,60,62,57,53,57),.5,.42);chord(ST[5],(45,52,57),3.6,.5);chord(ST[6]-.2,(41,48,57),1.6,.5)
soft(ST[7],ST[8],(65,69,72,69,67,71,74,71),.3,.4);chord(ST[8],(45,52,60),3.0,.6);soft(ST[8]+.2,ST[9],(64,60,57),.7,.4)
seqn=[(ST[9],(48,55,64)),(ST[10],(45,52,60)),(ST[11],(41,53,60)),(ST[12],(43,55,62)),(ST[13],(41,53,65))]
for i,(t,c) in enumerate(seqn):chord(t,c,(seqn[i+1][0] if i<4 else L_)-t+.5,.55+.08*i);soft(t,(seqn[i+1][0] if i<4 else L_-.05),(c[0]+12,c[1]+12,c[2]+12,c[1]+12),.3-.02*i,.36+.03*i)
chord(L_,(48,60,67,76),3.2,1.0);soft(L_,ST[14],(72,76,79,84),.17,.36)
pulse(ST[14],ST[18]-.05,120,[F4,C4,g4,am],.85)
for i,(a,c) in enumerate(((ST[14],(53,60,69)),(ST[15],(48,60,67)),(ST[16],(55,62,71)),(ST[17],(48,64,72)))):chord(a,c,2.8,.7)
pulse(ST[18],ST[20]-.1,126,[C4,F4],.9);chord(ST[20]-.05,(48,55,64,71),D-ST[20]+.1,.8);soft(ST[20],D-.2,(79,76,72,71),.4,.34)
