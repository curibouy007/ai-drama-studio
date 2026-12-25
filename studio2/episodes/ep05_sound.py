import json as _j,re as _r
_t=open('episodes/ep05_words.js').read();ST=_j.loads(_r.search(r'ST=(\[.*?\]);',_t).group(1));NE=float(_r.search(r'NEND=([\d.]+)',_t).group(1));WD=_j.loads(_r.search(r'WORDS=(\[\[.*?\]\]);',_t).group(1))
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
def lie(t,k=1):# the channel's own shrink sound: falling slide, pop, thud
    d=.34;q=T(d);f=900*np.exp(-q*5.5)+130;add(fx,np.sin(6.283*np.cumsum(f)/sr)*np.minimum(1,q*80)*np.exp(-q*4)*.7,t-.02,.95*k);add(fx,pop(240),t+.2,.9*k);add(fx,boom(.45),t+.06,.6*k)
def true(t,m=72):
    d=.4;q=T(d);f=200*np.exp(q*4);add(fx,np.sin(6.283*np.cumsum(f)/sr)*np.sin(np.pi*q/d)*.5,t-.05,.7)
    for i,n in enumerate((0,4,7,12)):add(fx,ding(m+n,.9),t+.05+i*.07,.5,.4*(-1)**i)
for x,k in((.42,.8),(.95,.9),(1.5,1.1)):lie(x,k)
add(fx,ding(88,.4),ST[1]+.02,.5);add(fx,ding(88,.4),ST[1]+.18,.5);add(fx,squeak(.22,500,800),at(1,'DID')+.5,.35)
lie(ed(2)+.06);add(fx,slam(),ST[3]+.1,.4)
for i in range(3):add(fx,rub(),ST[4]+.3+i*.45,.45)
lie(ed(5)+.06);add(fx,boing(),ST[6]+.1,.6)
for i in range(9):add(fx,rub(),at(6,'IT')+.05+i*.13,.6,.3*(-1)**i)
lie(ed(7)+.06)
q=ST[9]-ST[8];add(fx,hum(q,95,130),ST[8],1.0)
for i in range(int(q/.17)):add(fx,tick(),ST[8]+i*.17,.4,.3*(-1)**i)
add(fx,squeak(.16,1100,1500),at(8,'DRIVE')-.12,.7);add(fx,squeak(.16,1100,1500),at(8,'DRIVE')+.1,.7)
for i in range(6):
    if i%2==0:add(fx,squeak(.12,900,700),at(8,'DRIVE')+.35+i*.12,.35,-.5)
for i in range(3):add(fx,boing(),ST[9]+.02+i*.62,.5)
add(fx,rise(1.3),ST[10]+.5,.6);add(fx,shim(.8,523),ST[10]+1.1,.5)
add(fx,boom(1.1),ST[11]+.05,1.0);add(fx,shim(1.5,330),ST[11]+.1,.8);add(fx,whoosh(.8,150,900),ST[11],.8)
true(ST[12]+.55,67);add(fx,slam(),at(12,'BUT')+.02,.6);add(fx,shim(1.2,262),at(12,'BUT')+.05,.7)
true(ed(13)+.05,69);true(at(14,'ME')+.3,71)
for i in range(9):add(fx,squeak(.13,620+60*(i%3),900),ST[15]+.05+i*.2,.45)
add(fx,click(),ST[15]+1.3,1.0);add(fx,click(),ST[15]+1.42,.6)
add(fx,whoosh(.5,150,700),ST[16],.4);add(fx,shim(1.4,220),at(17,"I'M"),.5)
true(ST[18]+.15,74)
for i in range(3):add(fx,pop(300+60*i),ST[19]+.3+i*.4,.5)
for i in range(4):add(fx,step(),at(19,'AND')+.1+i*.42,.8*(1-.15*i),.2)
add(fx,whoosh(1.6,120,600),ST[20],.4)
for i in range(3):add(fx,ding((91,95,98)[i],.25),ST[21]+.1+i*.13,.25,.5)
for i in range(2):add(fx,step(),ST[21]+.2+i*.3,.8)
add(fx,rub(),ST[21]+1.1,.6)
lie(ed(23)+.12,1.25)
for i in range(2):add(fx,pop([523,784][i]),NE+.08+i*.35,.6,[-.4,.4][i])
add(fx,rise(1.2),D-1.3,.45);lie(D-.32,.8)
pulse(0,ST[4],138,[C4,am,F4,g4],1.0);pulse(ST[4],ST[8],138,[F4,g4,am,g4],.9);pulse(ST[8],ST[9],150,[C4,g4],1.1);pulse(ST[9],ST[11]-.05,144,[am,F4],.9)
pulse(ST[11],ST[13],120,[dm,a_],.8);pulse(ST[13],ST[16]-.1,138,[C4,F4,g4,C4],1.0)
for i,n in enumerate((69,72,71,69,64,65,69,67,64,60,62,64)):add(mu,pl(n,1.6),ST[16]+.1+i*.42,.4,.3*(-1)**i)
pulse(ST[18],ST[19],138,[C4],.8)
for i,n in enumerate((69,67,64,60,62,64,60,57,60,62,64)):add(mu,pl(n,1.8),ST[19]+.1+i*.47,.42,.3*(-1)**i)
pulse(ST[21],ed(23)+.05,112,[F4,C4,g4,C4],.6);pulse(ed(23)+.3,D-.1,138,[am,F4],.95)
