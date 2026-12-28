import json as _j,re as _r
_t=open('episodes/ep12_words.js').read();ST=_j.loads(_r.search(r'ST=(\[.*?\]);',_t).group(1));NE=float(_r.search(r'NEND=([\d.]+)',_t).group(1));WD=_j.loads(_r.search(r'WORDS=(\[\[.*?\]\]);',_t).group(1))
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

def soft_():pass
def chord(t,ch,d=2.4,g=.4):
    for i,n in enumerate(ch):
        q=T(d);f=440*2**((n-69)/12);x=sum(np.sin(6.283*f*m*q+i)*a for m,a in((1,1),(2,.25),(1.003,.7)))*np.minimum(1,q*2.5)*np.minimum(1,(d-q)*1.6)*.2;add(mu,x,t,g,.4*(-1)**i)
def soft(t0,t1,ns,s=.34,g=.42):
    t=t0;i=0
    while t<t1-.1:add(mu,pl(ns[i%len(ns)],1.5),t,g,.3*(-1)**i);t+=s;i+=1

def heart(t,k=0,g=1):# our heart counter: a soft double beat and a bell that rises with every hug
    for d,a in((0,1),(.13,.7)):q=T(.16);add(fx,np.sin(6.283*(62*q+6*(1-np.exp(-q*40))))*np.exp(-q*20),t+d,1.1*a*g)
    add(fx,ding(74+k,1.0),t+.02,.42*g,.2);add(fx,ding(81+k,.9),t+.08,.25*g,-.2)
def low(t):# a hug is gone
    q=T(1.6);f=300*2**(-1.3*q/1.6);add(fx,np.sin(6.283*np.cumsum(f)/sr)*np.minimum(1,q*20)*np.exp(-q*2.2)*.4,t,.9);add(fx,boom(1.2),t,.8)
def shut(t):q=T(.12);add(fx,bp(nz(.12),900,6000)*np.exp(-q*50)*1.4,t,.8);add(fx,click(),t+.07,.7)
for i in range(4):heart(.02+i*.11,i*2,.6)
heart(at(0,'HUGS'),5,.8);add(fx,boing(),at(0,'HUGS')-.1,.5);low(at(1,'ONE')-.1)
add(fx,whoosh(.4,300,1500),ST[2]+.1,.7);heart(ST[3],3,.7);add(fx,squeak(.2,700,1000),nth(3,'HE',0),.35)
for i in range(3):add(fx,step(),nth(3,'HE',0)+.1+i*.16,.5)
heart(ST[4],1,.7)
for i in range(3):add(fx,rub(),nth(4,'SHE',0)+.1+i*.22,.45)
heart(at(5,'NINE')-.05,8,1);add(fx,shim(1.4,784),at(5,'NINE')-.05,.9)
for i in range(2):add(fx,rub(),at(6,'HAT')-.4+i*.3,.7)
for i in range(3):add(fx,squeak(.22,850,600),ST[7]+.5+i*.9,.13,.3)
add(fx,whoosh(.5,200,900),ST[8]-.05,.5);add(fx,step(90),at(8,'MOVED'),.9)
for i in range(3):add(fx,step(110),ST[9]+.05+i*.33,.8)
add(fx,whoosh(.4,400,2000),ST[10]-.1,.8);add(fx,rub(),nth(11,'AND',0)+.1,.9)
low(ST[12]-.1)
add(fx,bp(nz(.7),200,1400)*np.sin(np.pi*T(.7)/.7)*.8,ST[13]+.35,.7);add(fx,whoosh(.35,800,3000),nth(13,'IT',0),.6);add(fx,rub(),nth(13,'IT',0)+.15,.6)
for t in(ST[14],nth(14,'THE',1)-.06,nth(14,'THE',2)-.06,ST[15],at(15,'AND')-.05):shut(t)
add(fx,lp(nz(1.4),240)*np.exp(-T(1.4)*2.6)*3,nth(14,'THE',2)+.75,1.0);add(fx,bp(nz(1.3),1500,6000)*np.sin(np.pi*T(1.3)/1.3)*.15,nth(14,'THE',2),1)
a,b=ST[15]+.3,at(15,'AND')-.15
for i in range(14):add(fx,ding(88-i*2,.4),a+(b-a)*i/14,.22,.3*(-1)**i)
a=at(15,'AND');b=a+1.2
for i in range(14):add(fx,ding(66+i*2,.4),a+(b-a)*i/14,.25,.3*(-1)**i)
heart(nth(16,'SHE',1),0,.8);add(fx,boom(1.1),nth(16,'SHE',1)-.05,.5)
for i in range(7):add(fx,step(150),ST[17]+i*.145,.7,.3*(-1)**i)
add(fx,rub(),ST[18]+.25,1.0)
for i,w in enumerate(('ONE','TWO','TEN','HUNDRED')):heart(at(18,w)-.05,i*4,1.0)
add(fx,shim(1.6,784),at(18,'HUNDRED'),.9)
for t in(ST[19],at(19,'MOM')-.05,at(19,'LITTLE')-.1,at(19,'EVEN')+.2):add(fx,whoosh(.3,500,2200),t,.45);add(fx,rub(),t+.3,.8);heart(t+.35,6,.45)
for i in range(6):add(fx,step(),ST[20]+.05+i*.12,.5,.5*(-1)**i)
for i in range(6):add(fx,ding((76,83)[i%2],.7),at(20,'WHEN')+.3+i*.34,.3,.6*(-1)**i)
for k in(ST[21],nth(21,'AT',1),at(21,'FOR')):add(fx,rub(),k+.1,.8);heart(k,7,.45)
for i in(0,.16):q=T(.13);add(fx,(np.sign(np.sin(6.283*np.cumsum(420-500*q)/sr))*.4+nz(.13)*.5)*np.exp(-q*22),at(21,'REASON')+.35+i,.35)
heart(ST[22],3,.7);add(fx,squeak(.16,700,1000),at(22,'HE')+.3,.3);add(fx,shim(1.2,880),ed(22)-.5,.5)
# music: light, then worried, then alone, then warm
pulse(0,ST[1]-.05,124,[C4,F4,am,g4],.85);chord(ST[1]-.05,(45,52,60),1.6,.6)
pulse(ST[2],ST[6]-.05,124,[am,F4,C4,g4],.7)
soft(ST[6],ST[7],(65,69,72,69,64,67,72,67),.3,.42);chord(ST[6],(41,53,60),3.6,.5)
chord(ST[7]-.05,(45,52,57),3.5,.6);soft(ST[7],ST[9]-.1,(64,60,57,60,62,57,53,57),.38,.4);chord(ST[8],(38,50,57),3.0,.6)
chord(ST[9],(41,53,60),1.5,.7);add(fx,rise(1.0),ST[10]-.9,.35);chord(ST[10],(43,50,59),1.9,.7)
chord(ST[11],(45,57,64),2.3,.7);soft(ST[11],ST[12]-.3,(69,72,76,72),.3,.4)
soft(ST[13],ST[14],(57,60,64,69),.34,.4);chord(ST[13],(45,52,60),3.6,.4)
for i,(t,c) in enumerate(((ST[14],(53,60,69)),(nth(14,'THE',1),(48,60,67)),(nth(14,'THE',2),(45,57,64)),(ST[15],(43,55,62)),(ST[16],(41,53,65)))):chord(t,c,3.0 if i>2 else 1.9,.7);soft(t,([nth(14,'THE',1),nth(14,'THE',2),ST[15],ST[16],ST[17]])[i],(c[0]+24,c[1]+12,c[2]+12,c[1]+12),.25,.42)
add(fx,rise(1.3),ST[18]-1.2,.5);pulse(ST[17],ST[18],150,[am],.7)
for i,(t,c) in enumerate(((ST[18],(41,53,65)),(ST[18]+1.3,(43,55,62)),(ST[19],(48,60,67)),(ST[19]+2,(45,57,64)),(ST[20],(53,60,69)),(ST[20]+2.2,(43,59,67)))):chord(t,c,2.8,.85)
soft(ST[18],ST[21],(72,76,79,84,79,76),.2,.36);pulse(ST[19],ST[21],116,[C4,am,F4,g4],.8)
pulse(ST[21],D-.35,124,[C4,F4,am,g4],.9);chord(D-1.3,(48,55,64,72),1.3,.8)
