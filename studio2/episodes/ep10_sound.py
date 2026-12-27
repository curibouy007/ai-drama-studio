import json as _j,re as _r
_t=open('episodes/ep10_words.js').read();ST=_j.loads(_r.search(r'ST=(\[.*?\]);',_t).group(1));NE=float(_r.search(r'NEND=([\d.]+)',_t).group(1));WD=_j.loads(_r.search(r'WORDS=(\[\[.*?\]\]);',_t).group(1))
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
def slp(t,k=1,up=0):# the slipper's own sound: two rubber flaps and a curious little rise
    for j,d in enumerate((0,.11)):
        q=T(.1);add(fx,(bp(nz(.1),500,2600)*np.exp(-q*45)*1.3+np.sin(6.283*(190+60*j)*q)*np.exp(-q*50)*.8),t+d,k,.2*(-1)**j)
    q=T(.22);f=520+420*(q/.22)+up;add(fx,np.sin(6.283*np.cumsum(f)/sr)*np.sin(np.pi*q/.22)*.35,t+.22,.7*k)
def stab(t,g=1):
    for n in(45,52,57,63):add(mu,pl(n,.9,1),t,.5*g)
slp(.12,.9);add(fx,boing(),at(0,'MISSING')+.05,.6);add(fx,step(),at(0,'SLIPPER')+.1,.8)
slp(at(0,'BEHIND')+.05,1.2);stab(at(0,'BEHIND')+.12);add(fx,squeak(.22,900,1500),at(0,'BEHIND')+.25,.4)
slp(ST[1]+.3,1.1,60);add(fx,squeak(.16,1000,1500),ST[1]+.55,.35)
for i in range(6):add(fx,pop(500+90*((i*7)%5)),ST[2]+.05+i*.13,.22,.5*(-1)**i)
add(fx,whoosh(.4,300,1400),ST[2]+.25,.8);slp(ST[2]+.42,1.1,120)
slp(ST[3]+.5,1.1,180);add(fx,ding(88,.6),ST[3]+.95,.4)
for i in range(4):add(fx,step(),ST[4]+.05+i*.16,.6)
add(fx,whoosh(.35),at(4,'IT')-.05,.6);slp(at(4,'ALREADY')-.1,1.2);stab(at(4,'ALREADY')-.05,.8)
add(fx,squeak(.2,700,500),ST[5]+.1,.3)
for i in range(5):add(fx,bp(nz(.09),400,2200)*np.exp(-T(.09)*30)*1.1,at(5,'ATE')+i*.2,.8,.3*(-1)**i)
slp(nth(6,'CLOSER',0),1.0);add(fx,boom(.7),nth(6,'CLOSER',0),.6);slp(nth(6,'CLOSER',1),1.2,80);add(fx,boom(.9),nth(6,'CLOSER',1),.9);add(fx,rise(1.0),ST[7]-.75,.5)
l=at(7,'LUNCH')-.1
add(fx,pop(420),l,1.0);add(fx,shim(1.5,784),l,1.0)
for i,n in enumerate((72,76,79,84)):add(fx,ding(n,.9),l+.05+i*.08,.45,.4*(-1)**i)
for i in range(3):add(fx,rub()*.6,ST[8]+.15+i*.35,.6)
add(fx,whoosh(.7,200,900),ST[9]+.3,.7);add(fx,boom(1.0),at(9,'WHAT')-.05,.9);stab(at(9,'WHAT')-.05,.7)
e=ed(9)+.12;slp(e,1.2);slp(e+.32,1.2,140);add(fx,squeak(.25,900,500),e+.55,.4)
dm2,ab=(62,65,69),(61,65,68)
def sneak(t0,t1,ns=(50,None,53,None,56,None,53,51),bpm=138):
    s=60/bpm/2;t=t0;i=0
    while t<t1-.05:
        n=ns[i%len(ns)]
        if n:add(mu,pl(n,.4,1),t,.75);add(mu,pl(n+12,.25),t,.22,.3)
        if i%2:add(mu,bp(nz(.03),5000,11000)*np.exp(-T(.03)*150),t,.16)
        if i%4==0:q=T(.14);add(mu,np.sin(6.283*(55*q+3*(1-np.exp(-q*40))))*np.exp(-q*20),t,.8)
        t+=s;i+=1
sneak(0,at(0,'BEHIND')+.1);sneak(ST[1],at(4,'ALREADY')-.1,(50,53,56,53,51,53,58,56),150);sneak(ST[5],at(5,'ATE')-.1,(45,None,48,None),110)
pulse(at(5,'ATE')-.1,ST[6]-.05,150,[C4,F4],.9);sneak(ST[6],ST[7]-.1,(45,None,46,None),100)
pulse(l,ST[9]+.1,132,[C4,F4,am,g4],.95);sneak(e,D-.05,(50,53,56,53),150)
