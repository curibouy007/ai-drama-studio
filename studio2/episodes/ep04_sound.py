import json as _j,re as _r
_t=open('episodes/ep04_words.js').read();ST=_j.loads(_r.search(r'ST=(\[.*?\]);',_t).group(1));NE=float(_r.search(r'NEND=([\d.]+)',_t).group(1));WD=_j.loads(_r.search(r'WORDS=(\[\[.*?\]\]);',_t).group(1))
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
add(fx,hum(2.6,60,190),0,1);ticks(0,2.6,30)
for x in(.62,1.18,1.74):add(fx,whoosh(.3),x-.12,.5);add(fx,boom(.5),x,.5);add(fx,pop(330),x,.4)
add(fx,shim(1.6,784),ST[1],1.0);add(fx,ding(88),ST[1]+.1,.6)
for i in range(9):add(fx,ding(93+(i*5)%12,.3),ST[1]+.4+i*.22,.18,.5*(-1)**i)
add(fx,click(),ST[2]+.42,1.2);add(fx,ding(76),ST[2]+.46,.6)
for n in(3,4,5):add(fx,whoosh(.3),ST[n]-.08,.5);add(fx,boom(.5),ST[n]+.04,.6);ticks(ST[n],ST[n]+.5,9);add(fx,hum(1.3,90+20*n,130+20*n),ST[n],.7)
add(fx,squeak(.2,500,800),ST[3]+.35,.4);add(fx,rub(),ST[4]+.5,.6);add(fx,rub(),ST[4]+.75,.6)
t_=T(.5);add(fx,bp(np.sign(np.sin(6.283*np.cumsum(120+30*np.sin(6.283*4*t_))/sr)),250,1400)*np.sin(np.pi*t_/.5)*.35,ST[5]+.45,.8)
add(fx,ding(84,1.4),ST[6]-.02,.9);add(fx,whoosh(.7,200,1400),ST[6]+.08,.7);add(fx,pop(440),ST[7]+.25,.4);add(fx,boom(.8),at(7,'AND')+.62,.35)
add(fx,boom(1.0),ST[8]+.1,.8);add(fx,shim(1.2,440),ST[8]+.12,.7)
add(fx,hum(1.9,170,70),ST[9],1);ticks(ST[9],ST[9]+1.8,16)
for i in range(3):add(fx,pop([784,659,523][i]),ST[9]+.62+i*.42,.8,[-.4,.4,0][i]);add(fx,shim(.6,[784,659,523][i]),ST[9]+.62+i*.42,.6)
add(fx,whoosh(.9,200,1400),ST[10],.8);add(fx,slam(),ST[10]+.9,.5)
add(fx,whoosh(.5,200,1400),ST[11]-.02,.8);add(fx,boom(.5),ST[11]+.55,.6);add(fx,rub(),ST[11]+.85,.6);add(fx,shim(1.5,784),NE-.45,1.1);add(fx,ding(88,1.4),NE-.35,.6)
def pulse(t0,t1,bpm,ch,g=1):
    s=60/bpm/2;t=t0;i=0
    while t<t1-.05:
        c=ch[(i//8)%len(ch)];add(mu,pl(c[0]-12,.5,1),t,.55*g);add(mu,pl(c[[0,1,2,1][i%4]]+12,.3),t,.2*g,.3*(-1)**i)
        if i%4==0:q=T(.16);add(mu,np.sin(6.283*(55*q+3*(1-np.exp(-q*40))))*np.exp(-q*18),t,.9*g)
        if i%2:add(mu,bp(nz(.04),5000,11000)*np.exp(-T(.04)*120),t,.14*g)
        t+=s;i+=1
dm,bf,f_,c_,a_=(62,65,69),(58,62,65),(53,57,60),(60,64,67),(57,61,64)
pulse(0,ST[1],150,[dm,bf],.95);pulse(ST[1],ST[2],150,[f_,c_],1.0);pulse(ST[2],ST[6],150,[dm,bf,f_,c_],.9)
for i,n in enumerate((77,76,74,69,70,69,65,64,62,65,69)):add(mu,pl(n,1.4),ST[6]+.2+i*.37,.36,.3*(-1)**i)
pulse(ST[8],ST[9],130,[dm,a_],.8);pulse(ST[9],ST[11],156,[dm,bf,f_,a_],1.0);pulse(ST[11],D-.1,120,[f_,c_,bf,f_],.85)
