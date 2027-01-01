import json as _j,re as _r
_t=open('episodes/ep19_words.js').read();ST=_j.loads(_r.search(r'ST=(\[.*?\]);',_t).group(1));NE=float(_r.search(r'NEND=([\d.]+)',_t).group(1));WD=_j.loads(_r.search(r'WORDS=(\[\[.*?\]\]);',_t).group(1))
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

A=lambda n,w,k=0:nth(n,w,k)-.05
# inside the book: breathy paper wind
def air(t,d,g=.35):q=T(d);add(fx,bp(nz(d),250,900)*np.minimum(1,np.minimum(q*2,(d-q)*2))*(.6+.4*np.sin(6.283*.5*q))*.5,t,g)
def claps(t0,d,n,g=.5):
    for i in range(n):add(fx,bp(nz(.05),900,3200)*np.exp(-T(.05)*70),t0+d*((i*.618)%1),g,.7*np.sin(i*2.1))
add(fx,slam(),.02,.9);growl(.05,1.5,.8);flip(.3,.5);pen(A(0,'AND')+.1,1.25,.7);growl(ST[1]-.05,1.0,.5);drum(ST[1]-.05,1.1)
fire(ST[2],1.0,.7);fire(A(2,'THE',1),1.0,.7);cheer(A(2,'THE',1),1.3,.4);down(A(2,'MY'),.25);add(fx,ding(76,1.0),at(2,'ASK')-.05,.5)
pen(ST[3],1.1,.6);tg=A(3,'AND');add(fx,slam(),tg+.15,1.1);growl(tg,1.3,.9);suck(ST[4]-.6,.9,1.0)
add(fx,whoosh(1.1,300,4200),ST[4],1.2);add(fx,boom(.9),A(4,'INTO'),.8);air(ST[4]+.4,15.0);on(A(4,'INTO')+.1,-5,.7)
add(fx,boom(1.6),ST[5],1.3);growl(ST[5],1.7,1.0);scan(ST[5]+.3,.9,.2);add(fx,pop(260),A(5,'NO')+.1,.6)
tD=A(5,'I',1);down(tD+.1,.6)
for k in range(3):add(fx,ding(88-3*k,.25),tD+.9+k*.13,.35-.08*k)
growl(ST[6],.7,.3);add(fx,ding(81,1.2),A(6,'AND')+.1,.6)
tB=A(7,'BEHIND');flip(at(7,'SOMEBODY')-.15,.8);suck(at(7,'SOMEBODY')-.2,.6,.4)
for k in range(5):add(fx,pop(720+60*(k%2)),tB+.3*k,.22)
smo=ST[8]-.1;add(fx,whoosh(.9,200,1200),smo,.7);flip(A(8,'HIS'),.5)
for i in range(26):add(fx,pop(260+190*((i*.618)%1)),A(8,'AND')+i*.055,.22,.7*np.sin(i*2.1))
add(fx,bp(nz(1.4),200,900)*np.sin(np.pi*T(1.4)/1.4)*.4,ST[9],.4)
for k in range(5):add(fx,pop(430-20*k),ST[10]+.45+k*.11,.5)
suck(A(10,'THEN'),.7,.7);growl(A(10,'THEN',1),1.0,1.0);suck(A(10,'THEN',1),1.0,.9);add(fx,boom(1.3),A(10,'THEN',1),1.0);air(A(10,'AND'),7.5,.3)
pen(ST[12]+.3,1.15,.8);on(ST[12]+1.5,0,.8);add(fx,shim(1.6,660),ST[13],.9)
t4=ST[14]-.08;add(fx,boom(1.8),t4,1.3);add(fx,slam(),t4,.8);add(fx,whoosh(1.6,300,5000),t4,1.1);on(t4,5,1.0);flip(t4+.5,.6);flip(t4+1.1,.6)
on(ST[15],3,.6)
for i,m in enumerate((72,76,79,84)):add(fx,ding(m,.9),A(15,'THE',1)+i*.13,.45)
flip(A(15,'THE',2),.6);add(fx,whoosh(.9,300,3200),A(15,'MY'),1.0);add(fx,shim(1.2,880),A(15,'MY'),.6)
for i in range(4):add(fx,cricket(),ST[16]+.5+i*.9,.10,.5*(-1)**i)
tc=ST[17]-.15
for i in range(5):add(fx,bp(nz(.05),900,3200)*np.exp(-T(.05)*70),tc+i*.285,1.0)
ta=ed(17)+.12;claps(ta,1.15,60,.55);add(fx,shim(1.3,880),ta,.8)
pen(A(18,'AND'),1.15,.5);add(fx,pop(640),ed(18)+.05,.5);add(fx,ding(84,1.2),ed(18)+.1,.5)
# music
chord(0,(33,45,52,58),2.2,1.2);drums(.0,ST[1]-.1,.5,(1,.4),.7);riff(.05,ST[1]-.2,(45,45,52,51),.25,.35);chord(ST[1]-.05,(32,44,51,56),1.2,1.2)
drums(ST[2],A(2,'MY')-.1,.21,(1,0,.5,1,0,.6,.8,0),.8);riff(ST[2],A(2,'MY')-.1,(38,38,45,38,44,38,41,43),.105,.45);soft(A(2,'MY'),ST[3]-.1,(69,72,76,72),.22,.5)
pulse(ST[3]-.05,tg-.05,120,[am],.6);drums(tg,ST[4],.16,(1,.5,.8,.5),.9)
chord(A(4,'INTO'),(48,55,62,67),2.4,1.1);soft(A(4,'INTO')+.1,ST[5]-.1,(74,79,83,86,83,79),.2,.45)
chord(ST[5]-.05,(33,45,51,57),3.2,1.3);drums(ST[5],ST[6]-.3,.42,(1,.4,.6,.4),.8);riff(A(5,'I'),ST[6]-.3,(45,45,51,45),.14,.35)
soft(ST[6],ST[7]-.1,(64,67,71,74),.3,.5);chord(ST[6],(52,59,64),2.4,.7)
chord(ST[7],(45,52,57,60),3.0,.8);soft(tB,ST[8]-.1,(69,72,76,72),.34,.45)
chord(ST[8],(41,53,57,60),2.2,.9);soft(ST[8]+.1,A(8,'AND')-.1,(65,69,72,69),.34,.42);chord(ST[9],(45,52,57),1.6,.6)
drums(ST[10],A(10,'AND')-.1,.3,(1,.3,.6,.3),.75);riff(ST[10],A(10,'AND')-.1,(33,33,40,39),.15,.45);chord(A(10,'AND'),(45,52,57,60),1.8,.7)
soft(ST[11],ST[12],(69,72,76,72,67,71,74,71),.3,.45);chord(ST[11],(41,53,60),2.2,.7)
soft(ST[12]+.1,ST[13]-.1,(65,69,72,77,76,79),.28,.5);chord(ST[12],(43,55,62,67),2.0,.8);chord(ST[13]-.05,(48,55,60,64,67),1.6,1.0)
chord(t4,(41,53,60,65,69),2.4,1.8);drums(t4,ST[16]-.2,.22,(1,0,.5,.3,1,0,.6,.4),.7);riff(t4,ST[16]-.2,(65,69,72,77,76,72,69,67),.11,.45);chord(ST[15],(43,55,62,67,71),2.4,1.2);chord(A(15,'THE',2),(45,57,60,64),2.0,1.1);chord(A(15,'MY'),(41,53,60,69),2.6,1.3)
chord(ST[16]+.1,(45,52,59),2.6,.5)
chord(ta,(48,60,64,67,72),2.0,1.5);pulse(ta,ST[18]-.1,124,[C4],.9)
pulse(ST[18]-.05,ed(18),112,[C4,am,F4,g4],.6);soft(ST[18],ed(18),(72,76,79,76),.27,.35);chord(ed(18),(48,55,60,64,72),1.6,1.1)
