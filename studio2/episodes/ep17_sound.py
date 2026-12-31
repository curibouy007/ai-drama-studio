import json as _j,re as _r
_t=open('episodes/ep17_words.js').read();ST=_j.loads(_r.search(r'ST=(\[.*?\]);',_t).group(1));NE=float(_r.search(r'NEND=([\d.]+)',_t).group(1));WD=_j.loads(_r.search(r'WORDS=(\[\[.*?\]\]);',_t).group(1))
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
def on(t,k=1,g=1):# our glow sound: warm bell chord that opens upwards
    add(fx,rise(.35),t-.3,.35*g)
    for i,m in enumerate((64,71,76,83)):add(fx,ding(m+k,1.6),t+i*.05,.5*g,.3*(-1)**i)
    add(fx,shim(1.8,660),t,.8*g)
def lights(t,g=1):add(fx,click(),t,1.0*g);q=T(.5);add(fx,hum(.5,120,40),t,.8*g)
def knock(t,n=3,g=.9):
    for i in range(n):q=T(.12);add(fx,np.sin(6.283*210*q)*np.exp(-q*45)+bp(nz(.12),300,1400)*np.exp(-q*70)*1.4,t+i*.15,g)
def down(t,g=.6):q=T(.7);f=640*np.exp(-q*1.5);add(fx,np.sin(6.283*np.cumsum(f)/sr)*np.exp(-q*3.5)*.6,t,g)
def cheer(t,d=1.3,g=.5):
    for i in range(22):add(fx,bp(nz(.05),900,3200)*np.exp(-T(.05)*70),t+d*((i*.618)%1),g,.7*np.sin(i*2.1))

def whis(t,g=.5):q=T(.42);f=2300+140*np.sign(np.sin(6.283*24*q));add(fx,np.sin(6.283*np.cumsum(f)/sr)*np.minimum(1,np.minimum(q*40,(.42-q)*14))*.35,t,g)
def siren(t,d=.9,g=.25):q=T(d);f=760+260*np.sin(6.283*2.4*q);add(fx,lp(np.sin(6.283*np.cumsum(f)/sr)+.3*np.sin(12.566*np.cumsum(f)/sr),2600)*np.minimum(1,np.minimum(q*20,(d-q)*6))*.5,t,g)
def wave(t,g=.5):# our wave sound: two soft swishes
    for i in range(2):add(fx,bp(nz(.16),700,4200)*np.sin(np.pi*T(.16)/.16)**2*.9,t+i*.2,g,.3*(-1)**i)
def horn(t,g=.5):
    q=T(1.3);x=sum(np.sin(6.283*440*2**((m-69)/12)*q) for m in(61,65,68))*np.minimum(1,np.minimum(q*9,(1.3-q)*3))*.22;add(fx,x+bp(nz(1.3),1200,4000)*np.minimum(1,(1.3-q)*3)*.05,t,g)
def chug(t0,t1,g=.4,acc=0):
    t=t0;d=.3
    while t<t1:add(fx,bp(nz(.13),250,1700)*np.exp(-T(.13)*24)*1.3,t,g);t+=d;d=max(.14,d-acc)
tI=at(0,'ILLEGAL')-.1;wave(.05,.8);whis(tI,.6);siren(tI+.15,1.3,.3);stab(tI,.8);add(fx,slam()*.6,tI+.14,.7)
add(fx,ding(86,.6),at(1,'TWO'),.5);tD=nth(1,'MY',0)-.06
for i in range(14):add(fx,rub(),tD+i*.13,.4,.6*(-1)**i)
for i in range(9):add(fx,ding(72+i*2,.3),at(1,'ELEVEN')-.45+i*.08,.35)
wave(ST[2]);tB=nth(2,'TO',0);add(fx,hum(.9,80,110),tB,.7);wave(tB+.1,.4);add(fx,ding(79,.7),nth(2,'TO',1),.5);add(fx,squeak(.3,800,1300),at(2,'CAT')-.1,.55)
add(fx,pop(300),at(3,'NOBODY'),.6)
for i in range(6):add(fx,step(),ST[4]+i*.3,.6)
wave(ST[4]+.5,.3);wave(at(4,'GRANDMA')-.7,.3)
whis(ST[5]-.12,.8);siren(ST[5],1.1,.3);stab(ST[5]-.05,.7)
for i in range(3):add(fx,slam()*.8,ST[6]-.02+i*.2,.6)
tb=nth(6,'SHE',0);add(fx,rub(),tb+.1,.8);add(fx,slam()*.6,tb+.45,.6);add(fx,rise(.7),ST[7]-.2,.4);tG=at(7,"GRANDMA'S")-.05;stab(tG,1);add(fx,shim(1.2,660),tG,.7)
horn(ST[8]-.1,.35);chug(nth(8,'HER',0),ST[9]+3.3,.3,.012);horn(ed(9)-.1,.3)
wave(at(9,'WAVED')-.1,.35);wave(nth(9,'THEN',0)+.9,.25)
add(fx,bp(nz(2.4),200,900)*np.sin(np.pi*T(2.4)/2.4)*.5,ST[10],.35)
for i in range(5):add(fx,step(),ST[11]+i*.2,.6)
add(fx,slam()*.7,at(11,'CLIMBED')+.25,.7)
add(fx,shim(1.6,880),at(12,'LOOKS')-.2,.5)
for i in range(8):add(fx,step(),ST[13]+i*.17,.7)
for i in range(4):add(fx,cricket(),ST[14]+i*.6,.08,.5*(-1)**i)
wave(ST[15],.7);add(fx,ding(79,.8),ST[15]+.02,.5);tw=at(15,'TWICE')-.08;wave(tw,.9);add(fx,ding(84,1.0),tw+.05,.6);add(fx,shim(1.6,660),tw+.1,.8);wave(ed(15)+.25,.6)
horn(ST[16]-.05,.35);chug(ST[16],nth(16,'HE',0),.25);add(fx,bp(nz(.9),900,5000)*np.exp(-T(.9)*4),nth(16,'HE',0),.35)
add(fx,shim(1.5,880),ed(17)+.05,.7)
add(fx,shim(1.2,660),ST[18],.6);tt=at(18,'WAVES')-.15
for i in range(3):add(fx,ding(76+4*i,.7),tt+.38*i,.6);add(fx,bp(nz(.16),700,4200)*np.sin(np.pi*T(.16)/.16)**2,tt+.38*i,.6)
whis(ed(19)-.02,.35)
pulse(tI,ST[3]-.05,116,[C4,F4,am,g4],.8);soft(ST[3],ST[4],(60,64,67,64),.3,.45);pulse(ST[4],nth(4,"DIDN'T",0)-.5,104,[am],.7)
chord(nth(4,"DIDN'T",0)-.4,(45,52,60),2.4,.6);pulse(ST[6],ST[7]-.1,92,[dm,am],.6);chord(tG,(41,53,60,64),2.0,.7)
soft(ST[8],ST[10],(72,67,64,60,69,65,60,57),.42,.5);chord(ST[8],(48,55,64),2.6,.6);chord(ST[9],(41,48,57,64),3.2,.7);chord(ST[10],(45,52,59,64),2.6,.8)
pulse(ST[11],ST[12]-.1,108,[F4,g4],.55);soft(ST[12],ST[13],(64,67,72,67,65,69,72,76),.4,.45);chord(ST[12],(48,55,64),2.6,.6);chord(at(12,'LOOKS')-.2,(53,60,69),2.2,.8)
pulse(ST[13]-.05,ST[14]-.05,132,[am],.8);chord(ST[14],(45,52,60),2.5,.7);soft(ST[14],ST[15],(64,60,57,60),.45,.35)
chord(ST[15]-.05,(48,55,64,72),2.0,.9);chord(tw+.02,(53,60,69,76),2.4,1.1);soft(tw,ST[16],(72,76,79,84),.26,.5)
soft(ST[16],ST[17]-.1,(65,69,72,69,67,71,74,71),.33,.45);chord(ST[17]-.1,(41,53,60,64),2.6,.8);chord(ed(17)+.05,(48,60,67,76),2.2,1.0)
pulse(ST[18]-.05,ed(19)+.1,116,[C4,F4,g4,C4],.85)
