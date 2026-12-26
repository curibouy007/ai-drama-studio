import json as _j,re as _r
_t=open('episodes/ep08_words.js').read();ST=_j.loads(_r.search(r'ST=(\[.*?\]);',_t).group(1));NE=float(_r.search(r'NEND=([\d.]+)',_t).group(1));WD=_j.loads(_r.search(r'WORDS=(\[\[.*?\]\]);',_t).group(1))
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
def beard(t,k=1,d=.42):# the growing sound: a rubbery rising slide, a rustle and a thud
    q=T(d);f=140*np.exp(q*4.2)+18*np.sin(6.283*17*q);add(fx,(np.sin(6.283*np.cumsum(f)/sr)+.3*np.sin(12.566*np.cumsum(f)/sr))*np.minimum(1,q*60)*np.sin(np.pi*np.minimum(1,q/d))**.5*.6,t,.9*k);add(fx,bp(nz(d),1200,5000)*np.sin(np.pi*q/d)*.5,t,.7*k);add(fx,boom(.5),t+d*.75,.7*k)
def sc(n):return [x[0] for x in WD if x[0]>=ST[n]-.01 and x[2].startswith('SCARED')][0]
beard(0,.8);beard(sc(0)-.05,.6);beard(at(0,'BEARD')-.05,1)
add(fx,squeak(.16,1300,1700),ST[1]+.1,.4);add(fx,squeak(.12,1500,1900),ST[1]+.35,.35)
beard(sc(1),1.1);add(fx,click(),ST[2]+.02,1.0);add(fx,hum(1.3,60,90),ST[2],.7);beard(sc(2),1.2,.55)
t=T(1.1);add(fx,np.sin(6.283*np.cumsum(2300+500*np.sin(6.283*1.1*t))/sr)*np.minimum(1,np.minimum(t*8,(1.1-t)*8))*.12,ST[3],.9);beard(sc(3),1.25,.55)
for i in range(4):add(fx,rub(),ST[4]+.1+i*.35,.7);add(fx,squeak(.18,500,380),ST[4]+.2+i*.35,.25,-.4)
add(fx,slam(),ST[4]+1.9,.6)
add(fx,pop(520),ST[5]+.08,1.0);add(fx,ding(84,.8),ST[5]+.2,.6);add(fx,ding(88,.8),ST[5]+.32,.6)
for i in range(5):add(fx,step(),ST[6]+.1+i*.22,.7,.3)
add(fx,shim(1.4,330),ST[7]+.1,.4)
l=ed(8)+.12
add(fx,rise(.5),l-.5,.5);add(fx,pop(180),l,1.3);add(fx,boom(.9),l,1.0);add(fx,shim(1.3,784),l+.08,.8)
for i,n in enumerate((72,76,79,84)):add(fx,ding(n,.9),ST[9]+.1+i*.09,.45,.4*(-1)**i)
add(fx,whoosh(.7,900,3000),ST[10]+.1,.4);add(fx,boing(),ST[10]+.72,.9);add(fx,squeak(.14,1300,1700),ST[10]+.95,.4)
beard(sc(11)+.1,1.4,.4);add(fx,slam(),sc(11)+.5,.7)
pulse(0,ST[2],144,[C4,F4],1.0);pulse(ST[2],ST[3]-.05,132,[dm,a_],.9);pulse(ST[3],ST[4]-.05,144,[F4,g4],.95);pulse(ST[4],ST[6]-.1,144,[C4,am,F4,g4],1.0)
for i,n in enumerate((67,64,60,64,69,65,60,65,67,64,60,59)):add(mu,pl(n,1.6),ST[6]+.1+i*.38,.42,.3*(-1)**i)
pulse(ST[9]-.05,ST[11]-.05,138,[C4,F4],.95);pulse(sc(11)+.5,D-.1,144,[C4,F4],1.0)
