import json as _j,re as _r
_t=open('episodes/ep02b_words.js').read();ST=_j.loads(_r.search(r'ST=(\[.*?\]);',_t).group(1));NE=float(_r.search(r'NEND=([\d.]+)',_t).group(1))
def nar(g):
    a,r=sf.read('nar.wav');x=resample_poly(a,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x);add(vo,x/abs(x).max(),0,g)
nar(1.0)
def boom(d=.9):t=T(d);return np.sin(6.283*(58*t+30*(1-np.exp(-t*18))/18*3))*np.exp(-t*5)+lp(nz(d),900)*np.exp(-t*9)*1.1
def snap():t=T(.18);return bp(nz(.18),1200,7000)*np.exp(-t*55)*1.6+np.sin(6.283*260*t)*np.exp(-t*40)*.5
def creak(d=.5):t=T(d);f=130+25*np.sin(6.283*5*t);return bp(np.sign(np.sin(6.283*np.cumsum(f)/sr))*(.6+.4*np.sin(6.283*23*t)),250,1400)*np.sin(np.pi*t/d)*.35
def shim(d=.9,b=880):t=T(d);return sum(np.sin(6.283*b*m*t+i)*np.exp(-t*(3+i)) for i,m in enumerate((1,1.5,2,2.52,3)))*np.minimum(1,t*30)*.16
def rise(d=1.2):t=T(d);return bp(nz(d),300,3000)*(t/d)**2.2*.8
wind=lp(nz(D),700)*.05;add(fx,wind*(.6+.4*np.sin(np.arange(len(wind))/sr*1.7)),0,1)
for a in(.35,1.0,3.7,ST[8]+.05):add(fx,creak(),a,.8)
add(fx,slam(),2.32,.6);add(fx,boom(.6),2.3,.4)
add(fx,snap(),ST[1]+.6,.9);add(fx,boom(.6),ST[1]+.6,.35)
add(fx,whoosh(.3),ST[2],.35);add(fx,boom(1.1),ST[3]+.12,.8);add(fx,shim(1.2,440),ST[3]+.15,.6)
for i in range(3):add(fx,shim(.7,[523,659,784][i]),ST[4]+.27+i*.16,.6,[-.4,0,.4][i])
add(fx,whoosh(.35,200,1500),ST[5]+.2,.5);add(fx,slam(),ST[5]+.62,.5)
add(fx,slam(),ST[5]+.6,.3);_b=ST[5]+2.85;add(fx,rise(.7),_b-.7,.5);add(fx,boom(1.2),_b,1.0);add(fx,lp(nz(.7),3000)*np.exp(-T(.7)*6),_b,.4)
add(fx,whoosh(1.3,300,2600),ST[6],.6);t_=T(.7);add(fx,np.sin(6.283*np.cumsum(1300*np.exp(-t_*1.6))/sr)*np.exp(-t_*1.2)*.3,ST[6]+1.95,.6)
add(fx,shim(1.6,392),ST[7],.8)
for i in range(4):add(fx,click(),ST[7]+.1+i*.28,.3)
add(fx,pop(330),ST[7]+2.0,.6,.2);add(fx,rise(.9),ST[8]-.9,.35);add(fx,snap(),ST[8]+.25,.8)
add(fx,shim(1.5,523),ST[10],.9);add(fx,pop(392),ST[10]+.05,.7);add(fx,rub(),NE-.6,.5)
# music: driving minor pulse, bright lift for blue, hush for gold
def pulse(t0,t1,bpm,ch,g=1):
    s=60/bpm/2;t=t0;i=0
    while t<t1-.05:
        c=ch[(i//8)%len(ch)];add(mu,pl(c[0]-12,.5,1),t,.55*g);add(mu,pl(c[[0,1,2,1][i%4]]+12,.3),t,.2*g,.3*(-1)**i)
        if i%4==0:t__=T(.16);add(mu,np.sin(6.283*(55*t__+3*(1-np.exp(-t__*40))))*np.exp(-t__*18),t,.9*g)
        if i%2:add(mu,bp(nz(.04),5000,11000)*np.exp(-T(.04)*120),t,.14*g)
        t+=s;i+=1
am,f_,c_,g_,e_=(57,60,64),(53,57,60),(60,64,67),(55,59,62),(52,56,59)
pulse(0,ST[3],150,[am,f_,am,e_],.9);pulse(ST[4],ST[5],150,[am,f_],.6);pulse(ST[5],ST[6],150,[am,g_,f_,e_],.95);pulse(ST[6],ST[7],150,[f_,c_,g_,c_],.95)
for i,n in enumerate((69,72,76,81,76,72,69,64)):add(mu,pl(n,1.2),ST[7]+i*.36,.3,.3*(-1)**i)
pulse(ST[8],ST[10],160,[am,f_,g_,e_],1.0)
for i,n in enumerate((65,69,72,77,64,67,72,76,65,69,72,77,79,76)):
    if ST[10]+i*.36<D-.5:add(mu,pl(n,1.4),ST[10]+i*.36,.34,.3*(-1)**i)
for i,(t,c) in enumerate(((ST[10],(41,53)),(ST[11],(48,55)),(ST[11]+1.5,(41,53)))):
    for n in c:add(mu,pl(n,1.6,1),t,.5)
