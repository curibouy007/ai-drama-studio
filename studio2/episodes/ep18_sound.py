import json as _j,re as _r
_t=open('episodes/ep18_words.js').read();ST=_j.loads(_r.search(r'ST=(\[.*?\]);',_t).group(1));NE=float(_r.search(r'NEND=([\d.]+)',_t).group(1));WD=_j.loads(_r.search(r'WORDS=(\[\[.*?\]\]);',_t).group(1))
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

def fire(t,d=.9,g=.5):q=T(d);add(fx,bp(nz(d),200,1800)*np.minimum(1,q*14)*np.exp(-q*2.2)*(1+.4*np.sin(6.283*13*q)),t,g)
def zap(t,g=.6):q=T(.35);add(fx,bp(np.sign(np.sin(6.283*np.cumsum(90+900*np.abs(rg.standard_normal(len(q))))/sr))+nz(.35)*.6,500,7000)*np.exp(-q*9)*.8,t,g)
def flip(t,g=.6):
    for i in range(3):add(fx,bp(nz(.09),900,6000)*np.sin(np.pi*T(.09)/.09)**2,t+i*.07,g,.3*(-1)**i)
def growl(t,d=1.6,g=.8):
    q=T(d);f=46+10*np.sin(6.283*3.1*q);x=np.tanh(3*np.sin(6.283*np.cumsum(f)/sr)+1.2*np.sin(6.283*np.cumsum(f*1.51)/sr))+bp(nz(d),80,500)*.9;add(fx,lp(x,700)*np.minimum(1,np.minimum(q*4,(d-q)*3))*.6,t,g)
def scan(t,d=.8,g=.25):q=T(d);f=300+700*q/d;add(fx,np.sign(np.sin(6.283*np.cumsum(f)/sr))*np.minimum(1,np.minimum(q*20,(d-q)*20))*.25,t,g)
def suck(t,d=.8,g=.7):q=T(d);add(fx,bp(nz(d),500,5000)*(q/d)**1.7*(1+.5*np.sin(6.283*(8+20*q)*q))*1.0,t,g)
def pen(t,d,g=.4):
    n=int(d/.11)
    for i in range(n):add(fx,bp(nz(.08),1800,6500)*np.sin(np.pi*T(.08)/.08),t+i*.11,g*(.7+.5*((i*.618)%1)))
def drum(t,g=1.0):q=T(.5);add(mu,np.sin(6.283*(48*q+22*(1-np.exp(-q*22))/22*3))*np.exp(-q*7)*1.5+lp(nz(.5),700)*np.exp(-q*22)*.8,t,g)
def drums(t0,t1,s,pat=(1,0,.5,.5),g=1.0):
    t=t0;i=0
    while t<t1-.05:
        if pat[i%len(pat)]:drum(t,g*pat[i%len(pat)])
        t+=s;i+=1
def riff(t0,t1,ns,s,g=.6):
    t=t0;i=0
    while t<t1-.05:
        q=T(s*.95);f=440*2**((ns[i%len(ns)]-69)/12);x=sum(np.sign(np.sin(6.283*f*m*q)) for m in(1,1.004,.5))/3;add(mu,lp(x,1500)*np.exp(-q*3.2)*np.minimum(1,q*200)*.7,t,g,.15*(-1)**i);t+=s;i+=1
tEx=nth(0,'EVERYONE',1)-.05;fire(.02,1.0,.5);add(fx,shim(1.6,660),.02,.7);add(fx,rise(.5),.0,.3);down(tEx,.7);add(fx,pop(240),tEx+.1,.6)
fire(at(1,'STOVE')-.35,.9,.6);add(fx,whoosh(.8,300,3200),nth(1,'MY',1)-.05,1.0);add(fx,shim(1.0,880),nth(1,'MY',1),.5)
for i in range(6):add(fx,step(),nth(1,'I',0)+i*.2,.6)
add(fx,shim(1.8,660),ST[2],.8)
for i in range(6):flip(ST[2]+i*.36,.4)
fire(ST[3]-.05,.5,.9);add(fx,whoosh(.4,600,4200),at(3,'WIND')-.08,1.1);tt=nth(3,'AND',0)-.06;zap(tt+.05,.9);zap(tt+.7,.7);boom_=boom();add(fx,boom_,tt+.05,.8)
add(fx,whoosh(.4,300,1400),ST[4]-.05,.6);add(fx,slam()*.8,ST[4]+.5,.8);flip(nth(4,'I',0),.7);add(fx,bp(nz(.9),200,900)*np.sin(np.pi*T(.9)/.9)*.5,at(4,'EVERY')-.05,.4);down(at(4,'EMPTY'),.6)
for i in range(26):add(fx,pop(260+190*((i*.618)%1)),ST[5]+i*.05,.22,.7*np.sin(i*2.1))
tc=at(5,'ONLY')-.08
for i in range(7):add(fx,bp(nz(.05),900,3200)*np.exp(-T(.05)*70),tc+i*.285,.8)
for i in range(3):add(fx,slam()*.7,ST[6]+.05+i*.48,.7)
for t in(ST[6],at(6,'EVERY')-.06,at(6,'SINGLE')-.02):add(fx,ding(74,.5),t,.5);drum(t,.9)
tf=at(6,'FAILED')-.06;add(fx,slam()*1.2,tf+.05,1.0);drum(tf+.05,1.2);down(tf+.1,.6)
growl(ST[7]-.1,2.3,1.0);add(fx,boom(1.4),ST[7],1.0);scan(ST[7]+.4,.9,.2);suck(nth(7,'THAT',1),1.0,.6)
zap(ST[8]-.02,.6);suck(at(8,'READ')-.1,.9,.8);scan(at(8,'READ'),.6,.2);tg=nth(8,'THE',0)-.08
for i in range(3):suck(tg+.1+i*.3,.28,.5);add(fx,slam()*.8,tg+.43+i*.3,.8)
flip(nth(8,'THEIR',0),.8);growl(ST[9]-.05,1.6,.7);scan(ST[9]+.1,1.1,.22);suck(ST[9]+.2,1.2,.9);tw=at(9,'WHILE')-.08
for i in range(5):add(fx,click(),tw+i*.2,.5)
ts=at(9,'SKY')+.12;add(fx,whoosh(.9,300,3000),tw+.85,1.0);add(fx,rise(.6),ST[10]-.65,.9);add(fx,slam(),ST[10],1.0);add(fx,boom(1.0),ST[10],.8);add(fx,shim(1.4,660),ST[10]+.15,.6)
growl(ST[12]-.05,1.3,.8);scan(nth(12,'AND',0),.45,.3);add(fx,pop(300),nth(12,'STOPPED',0)+.15,.7);add(fx,ding(66,.6),nth(12,'STOPPED',0)+.18,.6)
tp=at(13,'PENCIL')-.35;add(fx,whoosh(.25,900,4000),tp,.8);add(fx,ding(84,1.0),tp+.2,.6);pen(nth(13,'AND',0)-.05,nth(13,'ONE',0)+.65-nth(13,'AND',0),.5);add(fx,rise(1.0),ST[14]-1.1,1.2)
tE=ST[14]-.05;add(fx,boom(1.8),tE,1.5);add(fx,slam(),tE,1.0);zap(tE,1.0);zap(tE+.3,.7);add(fx,shim(2.2,440),tE,1.4);on(tE,0,1.0)
tb=ed(14)-.3;suck(tb,1.3,1.2);growl(tb,1.2,.7);add(fx,slam()*1.5,ST[15]+.27,1.2);add(fx,boom(1.2),ST[15]+.27,1.0)
for i in range(4):add(fx,cricket(),nth(15,'AND',0)+.3+i*.6,.07,.5*(-1)**i)
add(fx,slam()*.4,nth(15,'AND',0)+.5,.5);add(fx,shim(1.6,880),nth(15,'AND',0)+.3,.5)
pen(at(16,'APPEARED')-.55,1.3,.6);tz=ed(16)+.08;add(fx,boom(1.4),tz,1.2);growl(tz,.95,.5)
# music: calm wonder, then drums and a low riff, silence before the word, big release
soft(0,tEx,(64,67,71,74),.22,.5);chord(0,(52,59,64,67),2.8,.7);chord(tEx,(45,52,60),1.4,.7);pulse(ST[1]-.05,ST[2]-.1,116,[C4,am],.75)
soft(ST[2],ST[4]-.1,(69,72,76,79,77,74,72,69),.17,.5);chord(ST[2],(41,53,60,65),2.4,.9);chord(ST[3]-.05,(43,55,62,67),2.3,1.0);chord(ST[4],(45,57,60,64),1.5,.8);chord(at(4,'EVERY'),(40,52,55,59),2.2,.7)
pulse(ST[5],tc,128,[am],.55);soft(tc,ST[6]-.1,(64,67,72,76),.3,.45)
drums(ST[6],tf-.1,.25,(1,0,.4,.6),.6);riff(ST[6],tf-.1,(45,45,52,45,48,45,52,50),.125,.42);chord(tf+.05,(38,50,57),2.4,.9)
chord(ST[7]-.05,(33,45,51,57),3.0,1.3);drums(ST[7],ST[8],.5,(1,.4),.8)
drums(ST[8]-.05,ts,.21,(1,0,.5,1,0,.6,.8,0),.8);riff(ST[8]-.05,ts,(38,38,45,38,44,38,41,43),.105,.5);riff(ts,ST[10]-.05,(50,53,57,62),.07,.5)
chord(ST[10],(41,53,60,69),2.4,1.1);soft(ST[10]+.2,ST[12]-.1,(72,69,65,60,71,67,64,60),.36,.5);chord(ST[11],(43,55,62,67),2.8,.7)
drums(ST[12]-.05,nth(12,'STOPPED',0)+.1,.21,(1,0,.5,1),.8);riff(ST[12]-.05,nth(12,'STOPPED',0)+.1,(38,38,45,38),.105,.5);soft(nth(12,'THERE',0)-.05,ST[13],(62,65,69),.4,.4)
drums(ST[13]-.05,ST[14]-.5,.24,(.6,0,.4,.4),.7);riff(ST[13]-.05,ST[14]-.45,(50,50,57,50,53,50,57,55),.12,.42)
chord(tE,(38,50,57,62,66),3.0,1.8);drums(tE,ST[15]+.2,.2,(1,.5,.7,.5),1.0);riff(tE,ST[15]+.2,(62,66,69,74,73,69,66,64),.1,.55)
chord(nth(15,'AND',0)-.05,(50,57,62,66),3.0,1.0);soft(nth(15,'AND',0),ST[16]-.2,(74,78,81,78),.35,.5)
chord(ST[16],(33,45,52,58),3.6,1.0);drums(ST[16]+.2,tz-.1,.62,(.7,.35),.7);chord(tz,(32,44,51,56),1.0,1.4)
