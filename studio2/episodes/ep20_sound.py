import json as _j,re as _r
_t=open('episodes/ep20_words.js').read();ST=_j.loads(_r.search(r'ST=(\[.*?\]);',_t).group(1));NE=float(_r.search(r'NEND=([\d.]+)',_t).group(1));WD=_j.loads(_r.search(r'WORDS=(\[\[.*?\]\]);',_t).group(1))
del ST[2:5];del ST[20:23]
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
def meow(t,g=.5,p=0,k=1.0,d=.5):
    q=T(d);u=q/d;f=k*(520+330*np.sin(np.pi*u**.7)-120*u)+10*np.sin(6.283*22*q);ph=6.283*np.cumsum(f)/sr;x=sum(np.sin(m*ph)*a for m,a in((1,1),(2,.7),(3,.45),(4,.2)));add(fx,bp(x,450,3200)*np.sin(np.pi*u)**.6*.5,t,g,p)
def purr(t,d,g=.5):q=T(d);add(fx,lp(nz(d),420)*(.35+.65*np.maximum(0,np.sin(6.283*24*q))**2)*np.minimum(1,np.minimum(q*3,(d-q)*3))*1.6,t,g)
def wind(t,d,g=.4):q=T(d);add(fx,bp(nz(d),250,1100)*(.55+.45*np.sin(6.283*.45*q+1))*np.minimum(1,np.minimum(q*2,(d-q)*2))*.8,t,g)
def stomp(t,g=.9):add(fx,slam()*.9,t,g);drum(t,.8*g)
def dshut(t):add(fx,whoosh(.16,300,2000),t-.12,.7);add(fx,slam()*1.3,t,1.1);add(fx,click(),t+.05,.8)
def dopen(t,m):add(fx,squeak(.16,500,800),t,.25);add(fx,ding(m,1.0),t+.08,.6);add(fx,pop(520),t+.05,.5)
for i in range(5):stomp(.05+i*.46,.9)
for i in range(5):add(fx,squeak(.2,900,1500),.25+i*.31,.10,.7*(-1)**i)
for i in range(4):stomp(ST[1]+i*.39,1.0)
for w in('ONE','TWO','THREE'):dshut(A(1,w)+.29)
for i in range(7):add(fx,step(260),ST[2]+.1+i*.15,.6)
yip(ST[2]+.15,.4);yip(ST[2]+1.0,.35)
for i in range(6):add(fx,cricket(),ST[3]+.1+i*.55,.10,.5*(-1)**i)
for i in range(4):add(fx,step(140),ST[3]+.3+i*.5,.35)
tb=A(3,'WITH');add(fx,boom(1.0),tb,.7);add(fx,rub(),tb+.3,.5);add(fx,rub(),tb+.7,.5)
add(fx,ding(88,.7),A(4,'THIEF')-.3,.6);add(fx,ding(93,.7),A(4,'THIEF')-.15,.6)
q=T(1.5);f=300+330*np.minimum(1,q*3)-90*np.maximum(0,q-1);tw=A(4,'MY')+.45;add(fx,(np.sin(6.283*np.cumsum(f)/sr)+.3*np.sin(12.566*np.cumsum(f)/sr))*np.minimum(1,np.minimum(q*5,(1.5-q)*3))*.35,tw,.55)
for i in range(5):add(fx,step(150),ST[5]+i*.3,.5)
wind(ST[6],4.1,.3);ti=A(6,'INTO');add(fx,boom(1.5),ti,.8);meow(ti+1.4,.10,-.6,1.3);meow(ti+2.1,.10,.6,1.5)
add(fx,slam(),ST[7]+.28,.9);add(fx,rub(),ST[7]+.3,.6);add(fx,whoosh(.2,600,3000),A(7,'HE',1),.6);add(fx,whoosh(.2,600,3000),A(7,'HE',2),.6)
add(fx,shim(1.3,880),ST[8]-.05,.8)
t9=ST[9]-.05
for i in range(41):add(fx,pop(380+14*i),t9+i*.0207,.32,.7*np.sin(i*2.1))
for i in range(9):meow(t9+.1+i*.13,.34,.8*np.sin(i*2.4),[1,1.4,.8,1.6,1.2,.9,1.5,1.1,1.3][i])
spt=ed(9);tk=A(9,'AND')
for i in range(3):add(fx,pop(560+120*i),tk+i*.45,.7);meow(tk+.12+i*.45,.28,[-.4,.4,0][i],[1.2,.9,1.5][i],.35)
purr(ST[11]-.1,ST[12]-ST[11],.45)
for i in range(4):stomp(ST[12]+i*.5,.5)
purr(A(12,'TO'),ST[13]-A(12,'TO'),.6)
wind(ST[13]-.1,ST[19]-ST[13],.55);add(fx,boom(1.4),ST[13],.6)
for k in range(3):knock(ST[14]+k*.42,2,1.0)
for i in range(4):add(fx,tick(),A(13,'AND')+.2+i*.45,.5)
for i in range(30):add(fx,step(300),ST[15]+.2+i*.065,.3,.8*np.sin(i*1.7))
for i in range(5):meow(ST[15]+.3+i*.4,.25,.7*np.sin(i*2),[1.1,1.4,.9,1.5,1.2][i],.4)
for i in range(7):add(fx,lp(nz(.12),2200)*np.exp(-T(.12)*30),ST[16]+i*.26,.6)
add(fx,shim(1.6,660),A(16,'AND'),.7);purr(A(16,'AND')+.2,ST[18]-A(16,'AND')-.2,.8);meow(ed(17)+.02,.45,0,1.4)
for i in range(5):add(fx,lp(nz(.12),2000)*np.exp(-T(.12)*30),ST[18]+i*.2,.4)
flash_=ST[19];add(fx,shim(1.2,880),flash_,.6);meow(ST[19]+.3,.3,.3,1.3)
for i,w in enumerate(('ONE','TWO','THREE')):dopen(A(19,w),[76,79,84][i]);meow(A(19,w)+.3,.3,.4,[1.1,1.4,1.6][i],.35)
growl(ST[20]+.3,1.1,.8);cheer(A(20,'IT')+.3,1.6,.4);meow(ed(20)-.0,.5,0,1.45);add(fx,shim(1.2,880),A(20,'IT')+.1,.6)
# music: heavy comic march, sneaky night, warm release, snow alone, rescue, sunny march
mar=lambda t0,t1,ns,s,g:riff(t0,t1,ns,s,g)
drums(0,A(1,'ONE'),.46,(1,.5),.8);mar(0,A(1,'ONE'),(38,38,41,38,44,43,41,38),.23,.5)
chord(A(1,'ONE')+.29,(38,50,57),.6,.9);chord(A(1,'TWO')+.29,(39,51,58),.6,.9);chord(A(1,'THREE')+.29,(40,52,59),.8,1.0)
pulse(ST[2]-.05,ST[3]-.1,132,[dm],.7)
sn=(50,53,57,56,50,53,58,57)
soft(ST[3],ST[7]-.1,sn,.24,.45);pulse(ST[3],ST[5],104,[dm],.45);pulse(ST[5],ST[7]-.1,112,[dm,(58,62,65)],.55);chord(A(6,'INTO'),(38,50,56),3.2,.9)
drums(ST[7],ST[8]-.3,.5,(1,0,.5,.5),.5)
chord(t9,(41,53,60,65,69),2.4,1.7);pulse(t9,ST[10]-.1,126,[F4,bf,C4],1.0)
soft(ST[10],ST[13]-.1,(65,69,72,76,74,72,69,67),.32,.45);chord(ST[11],(41,53,57,60),3.0,.8);chord(ST[11]+2.2,(46,53,58,62),2.4,.7);chord(ST[12],(45,52,57,60),2.4,.8);chord(A(12,'TO'),(41,53,60,65),2.4,.9)
chord(ST[13],(38,50,57,62),3.2,.9);soft(ST[13]+.3,ST[15]-.1,(74,69,72,65),.5,.4);chord(ST[14],(46,53,58,62),2.6,.7)
drums(ST[15],A(16,'AND')-.1,.24,(1,0,.5,.4),.7);riff(ST[15],A(16,'AND')-.1,(50,57,62,57,53,60,65,60),.12,.4);chord(ST[15],(46,53,58,65),2.4,1.0);chord(ST[16],(48,55,60,67),2.0,1.0)
chord(A(16,'AND'),(41,53,60,65,69),3.2,1.3);soft(A(16,'AND')+.1,ST[19]-.1,(77,76,72,69,74,72,69,65),.34,.45);chord(ST[18],(46,53,58,62,65),2.2,.9)
pulse(ST[19]-.05,A(20,'IT'),120,[F4,bf,C4,F4],.95);soft(ST[19],ST[20],(72,77,81,77),.25,.3);chord(A(20,'IT'),(41,53,60,65,69),2.2,1.3);pulse(A(20,'IT'),ed(20)+.1,120,[F4],.9);chord(ed(20),(41,53,65,69,77),1.0,1.1)
