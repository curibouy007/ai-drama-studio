import json as _j,re as _r
_t=open('episodes/ep15_words.js').read();ST=_j.loads(_r.search(r'ST=(\[.*?\]);',_t).group(1));NE=float(_r.search(r'NEND=([\d.]+)',_t).group(1));WD=_j.loads(_r.search(r'WORDS=(\[\[.*?\]\]);',_t).group(1))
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
tOn=at(0,'TURNS')-.1;lights(.42);on(.62,-5,.35);on(tOn,0,1)
add(fx,pop(500),ST[1],.7);add(fx,squeak(.2,500,900),at(1,'BUT'),.4)
cA=ST[2];cB=nth(2,'TWO',0)-.1;cC=nth(2,'THEN',0)-.1
knock(ST[2]-.2,2,.5);add(fx,rub(),at(2,'READ')-.1,.6);add(fx,ding(70,.4),cB,.6);add(fx,rub(),cB+.4,.5)
for i in range(5):add(fx,pop(360+50*i),cC+i*.09,.45,.4*(-1)**i)
on(cC+.1,2,.4);add(fx,shim(1.4,880),ST[3]+.05,.6)
tP=at(4,'POWER')-.05
for i in range(8):add(fx,click(),tP+i*.05,.45,.5*(-1)**i)
add(fx,hum(1.0,60,90),tP,.7);cheer(ST[5],1.1,.7)
tG=nth(5,'EVERYBODY',1)-.1
for i in range(7):add(fx,step(),tG+i*.13,.5,.5*(-1)**i)
add(fx,slam()*.6,ed(5)+.02,.5)
for i in range(12):add(fx,pop(300+22*i),ST[6]+i*.1,.45,.4*(-1)**i)
for i in range(6):add(fx,bp(nz(.03),4000,5200)*np.exp(-T(.03)*60),at(6,'NOBODY')+.1+i*.3,.16)
down(at(7,'DARK')-.3);down(at(7,'HANDS')-.05);down(at(7,'BY')+.3);add(fx,ding(88,.8),at(7,'ONLY')+.05,.35)
bub(ST[8]-.05,.3)
for i in range(6):add(fx,step(),ST[9]+i*.19,.6)
tK=at(9,'KNOCKED')-.25
for i in range(3):knock(tK+i*.62+.0,2,.7);add(fx,squeak(.16,300,420),tK+i*.62+.27,.25)
add(fx,shim(.8,880),at(9,'ONE'),.5)
w1=at(11,'DARK')-.1;w2=nth(11,'NEXT',0);w3=nth(11,'ALL',0)
lights(w1,.9);lights(w2,.9)
for i in range(8):add(fx,click(),w3+i*.09,.7,.5*(-1)**i)
add(fx,hum(.9,110,35),w3+.1,.9)
add(fx,bp(nz(.3),2500,8000)*np.exp(-T(.3)*9),ST[12],.3);lights(at(12,'SWITCHED')+.12,1)
knock(ed(13)-.05,3,1.1)
bub(ST[14]-.05,.4);bub(at(14,'IS')-.05,.4)
add(fx,rise(.6),ST[15]-.7,.8);on(ST[15]-.1,2,1.3);cheer(ST[15]+.2,1.0,.5)
tM=at(15,'SEE')-.1;add(fx,whoosh(.5,200,1500),tM-.1,.7);on(tM+.2,7,.7)
cheer(ST[16],1.4,.5);lights(ST[16]+.25,.6)
add(fx,rub(),at(16,'POWER')+.3,.4);add(fx,ding(74,.4),at(16,'FOUR'),.5)
add(fx,pop(420),at(17,'GRANDMA'),.5);lights(ed(17)+.12,1.3)
pulse(tOn,ST[4]-.05,112,[C4,am,F4,g4],.8)
pulse(tP,ed(5),124,[F4,C4],.7)
chord(ST[6]+.9,(45,52,60),2.4,.6);soft(ST[6],ST[7],(64,60,57,60),.4,.35)
chord(ST[7],(41,48,57),3.2,.7);chord(ST[7]+3.1,(40,47,55),3.2,.7);soft(ST[7],ST[8]+1.7,(64,60,57,53,60,57,52,50),.42,.42)
pulse(ST[9]-.05,ST[10]-.1,120,[am,F4],.75)
chord(ST[10],(45,52,60),2.3,.7);soft(ST[10],w1,(64,60,57,60),.45,.35)
chord(w3+.4,(41,53,60),3.4,.7);soft(ST[12],ST[14]+2.3,(65,60,57,60,67,64,60,55),.4,.42)
chord(ST[15]-.1,(48,55,64,72),2.8,1.2);soft(ST[15]-.1,ST[16]-.1,(72,76,79,84,79,76),.24,.5)
pulse(ST[16]-.08,ed(17)+.1,120,[C4,F4,g4,C4],.85)
