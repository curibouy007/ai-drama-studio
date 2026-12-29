import json as _j,re as _r
_t=open('episodes/ep13_words.js').read();ST=_j.loads(_r.search(r'ST=(\[.*?\]);',_t).group(1));NE=float(_r.search(r'NEND=([\d.]+)',_t).group(1));WD=_j.loads(_r.search(r'WORDS=(\[\[.*?\]\]);',_t).group(1))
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
def pant(t0,t1):
    t=t0
    while t<t1:add(fx,bp(nz(.09),900,3500)*np.sin(np.pi*T(.09)/.09),t,.16);t+=.15
def tk(t,g=.5):q=T(.05);add(fx,(np.sin(6.283*1100*q)*np.exp(-q*120)+bp(nz(.05),1800,6000)*np.exp(-q*200))*.9,t,g)
def tok(t,g=.5):q=T(.06);add(fx,(np.sin(6.283*760*q)*np.exp(-q*95)+bp(nz(.06),900,3500)*np.exp(-q*160)*.7),t,g)
def freeze(t):# time stops: falling glass shimmer and a hush
    q=T(1.1);f=1500*np.exp(-q*1.6)+240;add(fx,np.sin(6.283*np.cumsum(f)/sr)*np.exp(-q*3.2)*.35,t,.9);add(fx,shim(1.6,1046),t,.9);add(fx,slam()*.8,t,.7)
def bell(t,g=1):
    q=T(2.6);add(fx,sum(np.sin(6.283*262*m*q)*a*np.exp(-q*d) for m,a,d in((1,.5,1.5),(2.0,.35,2),(2.76,.3,3),(5.4,.15,6),(.5,.4,1.2)))*np.minimum(1,q*400)*.55,t,g)
def cheer(t,d=1.6,g=.5):
    q=T(d);x=sum(bp(nz(d),a,b)*(.6+.4*np.sin(6.283*r*q+a)) for a,b,r in((500,900,5),(900,1600,7),(1600,2800,9)));add(fx,x*np.minimum(1,q*8)*np.minimum(1,(d-q)*1.6)*.5,t,g)
def fwk(t,p=0,g=.6):add(fx,lp(nz(.8),500)*np.exp(-T(.8)*7)*2,t,g,p);add(fx,bp(nz(1.0),3000,9000)*np.exp(-T(1.0)*4)*(rg.random(int(1.0*sr))>.6)*.5,t+.12,g*.6,p)
tS=at(0,'STOPS')-.02;tT=ST[19]-.03
pulse(0,tS,150,[C4,F4],1.0);cheer(0,max(.4,tS-.02),.35);freeze(tS)
tk(at(0,'BEFORE')+.02,.35)
add(fx,squeak(.2,700,1000),ST[1]+.45,.35)
for i in range(4):add(fx,whoosh(.16,700,2600),ST[1]+.5+i*.24,.35)
add(fx,pop(520),at(2,'ME')-.1,.9);add(fx,shim(.9,784),at(2,'ME')-.05,.6)
tk(at(3,'FIX'),.5);add(fx,ding(79,.8),at(3,'CLOCK'),.35)
add(fx,boing(),at(4,'AIR'),.6)
for i in range(4):add(fx,pop(600+90*i),at(4,'POPCORN')+i*.07,.45,.4*(-1)**i)
add(fx,whoosh(.35,400,2200),at(5,'SLIPPER')-.65,.8);add(fx,boing(),at(5,'SLIPPER')-.27,.9);add(fx,squeak(.16,800,1200),at(5,'SLIPPER')-.2,.4)
for i in range(5):add(fx,step(),ST[6]+.1+i*.36,.55)
add(fx,ding(88,.6),at(6,'WINDOW'),.3)
for i in range(4):add(fx,step(120),ST[7]+.1+i*.45,.4)
add(fx,shim(1.2,440),ST[7],.4)
for n in(8,9,10):add(fx,whoosh(.4,200,900),ST[n]-.1,.35)
add(fx,ding(76,1.0),at(11,'NAME')-.05,.5);add(fx,ding(71,1.2),at(12,'FORGOT')-.05,.5);add(fx,boom(1.0),at(12,'FORGOT')-.05,.45)
add(fx,slam()*.5,ST[13]+.12,.6)
for i in range(6):add(fx,step(),ST[13]+.4+i*.13,.6)
for i in range(4):add(fx,step(90),ST[14]+.1+i*.45,.85)
add(fx,squeak(.3,420,260),at(14,'ALL')+.1,.35)
for i in range(5):add(fx,step(100),ST[15]+.05+i*.35,.75)
q=T(1.7);add(fx,bp(nz(1.7),180,1100)*(.5+.5*np.sin(6.283*3.2*q))*np.sin(np.pi*q/1.7)**.5*.9,ST[16]+.05,.7)
for i in range(3):add(fx,squeak(.22,500,420),ST[16]+.3+i*.55,.2)
for i in range(3):add(fx,bp(nz(.4),600,2200)*np.sin(np.pi*T(.4)/.4)**2*.5,ST[17]+.15+i*.6,.35)
add(fx,rub(),at(17,'COUNTING')-.5,.6);add(fx,pop(480),at(17,'WHEN')+.45,.6)
i=0;t=at(18,'PUSHED')-.05
while t<tT-.1:tk(t,.5);tok(t+.09,.4);t+=.18
add(fx,rise(1.0),tT-1.0,.9)
bell(tT,1.0);bell(tT+1.0,.5);cheer(tT+.05,2.1,.75);add(fx,slam(),tT+.24,.9);add(fx,boing(),tT+.27,.6)
for i,(d,pn) in enumerate(((.05,-.6),(.35,.5),(.7,0),(1.0,-.4))):fwk(tT+d,pn,.6)
add(fx,squeak(.2,700,1200),ST[20]-.02,.3);add(fx,pop(480),at(20,'HAT')-.3,.7)
add(fx,shim(1.4,523),nth(21,'LAST',0)-.1,.8);add(fx,squeak(.2,900,1500),ST[22]+.1,.3)
add(fx,whoosh(.4,300,1500),ST[23]+.05,.5);add(fx,ding(79,1.0),at(23,'BACK')-.05,.5)
for i in range(2):add(fx,rub(),at(23,'HOLDING')+i*.22,.5)
add(fx,ding(88,.8),ed(24)-.1,.6);add(fx,shim(1.4,784),ed(24)-.1,.8)
# music: a stopped world (slow single notes), sadder, then brave, then the party
soft(tS+.6,ST[3],(76,71,67,71),.42,.3);chord(tS+.3,(48,55,64),4.0,.4)
pulse(ST[3],ST[6]-.05,112,[C4,am,F4,g4],.65)
pulse(ST[6],ST[7]-.05,112,[am,F4],.6);chord(ST[7],(45,52,60),4.2,.6);soft(ST[7],ST[8],(69,64,60,64),.42,.36)
for t,c in((ST[8],(41,53,60)),(ST[9],(43,55,62)),(ST[10],(45,57,64)),(ST[10]+2.0,(41,53,60)),(ST[11],(48,55,64)),(ST[12],(45,52,60))):chord(t,c,2.6,.75);soft(t,t+1.9,(c[2]+12,c[1]+12,c[2]+7,c[1]+12),.42,.38)
pulse(ST[13],ST[17]-.05,126,[am,F4,C4,g4],.85)
chord(ST[17],(41,53,60),2.9,.7);soft(ST[17],ST[18],(65,69,72,77),.36,.42)
pulse(tT,ST[21]-.05,138,[C4,F4,g4,C4],1.0)
chord(nth(21,'LAST',0)-.05,(45,57,64),3.0,.75);soft(ST[21],ST[22],(64,69,72,69),.36,.42);chord(ST[22],(41,53,65),2.6,.7);soft(ST[22],ST[23]-.05,(69,72,77,72,71,74),.32,.42)
chord(ST[23],(48,55,64),2.6,.9);soft(ST[23],ST[24],(72,76,79,84),.32,.42);chord(ST[24],(41,53,65),1.6,.8);soft(ST[24],ed(24),(72,77,81,79),.26,.42)
pulse(ed(24)-.05,D-.05,132,[C4],.9);chord(D-1.1,(48,55,64,72),1.1,.8)
