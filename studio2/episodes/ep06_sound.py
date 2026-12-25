import json as _j,re as _r
_t=open('episodes/ep06_words.js').read();ST=_j.loads(_r.search(r'ST=(\[.*?\]);',_t).group(1));NE=float(_r.search(r'NEND=([\d.]+)',_t).group(1));WD=_j.loads(_r.search(r'WORDS=(\[\[.*?\]\]);',_t).group(1))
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

dm,bf,gm,a_=(62,65,69),(58,62,65),(55,58,62),(57,61,64)
def eerie(t0,d,n=74):t=T(d);f=440*2**((n-69)/12)*(1+.012*np.sin(6.283*5*t));add(fx,np.sin(6.283*np.cumsum(f)/sr)*np.minimum(1,np.minimum(t*4,(d-t)*4))*.22,t0,1)
# late shadow: every move is heard twice, the second one dull and to the left
add(fx,whoosh(.25),0,.7);add(fx,pop(520),.12,.6,.5);add(fx,whoosh(.35,150,900),.95,1.0,-.6);add(fx,pop(200),1.15,.8,-.6);add(fx,shim(.6,392),1.62,1.0,-.5);add(fx,boom(.5),1.62,.6)
add(fx,boing(),ST[1]+.12,.8,.4);add(fx,step(),ST[1]+.67,1,.4);add(fx,boing()*.8,ST[1]+1.0,.6,-.6);add(fx,slam(),ST[1]+1.55,.6,-.5)
for i in range(4):add(fx,ding(90+i%2*3,.25),ST[2]+.15+i*.33,.35,.4*(-1)**i)
eerie(ST[3],1.9,69);add(fx,boom(.8),ST[3]+.55,.9);add(fx,pop(260),ST[3]+.56,.8,-.4)
for i in range(3):add(fx,ding(72,.7),ST[3]+i*.5,.25)
eerie(ST[4],1.4,74);[add(fx,whoosh(.2,200,1200),ST[4]+.1+i*.26,.6,-.4) for i in range(5)]
add(fx,rise(.6),ST[5],.6);add(fx,squeak(.3,400,900),ST[5]+.15,.6);add(fx,boom(.6),ST[5]+.7,.7)
for i in range(6):add(fx,step(),ST[6]+i*.383*.5,.9,.3*(-1)**i);
add(fx,whoosh(.6,200,1400),ST[7]+.3,.7);add(fx,rise(1.6),ST[7]+.2,.6);add(fx,click(),ST[8]+.5,.6);add(fx,boom(.5),ST[8]+.72,.7)
add(fx,click(),ST[9]+.2,1.4);add(fx,click(),ST[9]+.4,1.4);add(fx,boom(1.1),ST[9]+.42,1.1);add(fx,shim(1.4,330),ST[9]+.44,1.0)
for i in range(2):add(fx,pop([523,784][i]),NE+.08+i*.35,.6,[-.4,.4][i])
add(fx,rise(1.2),D-1.3,.5);add(fx,click(),D-.12,1.2)
pulse(0,ST[3],150,[dm,bf],.95);pulse(ST[4],ST[6],132,[dm,gm],.8);pulse(ST[6],ST[7]-.05,157,[dm,a_],1.25);pulse(ST[7],ST[9],140,[gm,a_],.8);pulse(ST[9]+.45,D-.1,150,[dm,bf,gm,a_],1.0)
