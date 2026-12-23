import json as _j,re as _r
_t=open('episodes/ep01r_words.js').read();ST=_j.loads(_r.search(r'ST=(\[.*?\]);',_t).group(1));NE=float(_r.search(r'NEND=([\d.]+)',_t).group(1));WD=_j.loads(_r.search(r'WORDS=(\[\[.*?\]\]);',_t).group(1))
at=lambda n,w:[x[0] for x in WD if x[0]>=ST[n]-.01 and x[2]==w][0]
a_,r_=sf.read('nar.wav');x_=resample_poly(a_,2,1);x_=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x_);add(vo,x_/abs(x_).max(),0,1.0)
def boom(d=.9):t=T(d);return np.sin(6.283*(58*t+30*(1-np.exp(-t*18))/18*3))*np.exp(-t*5)+lp(nz(d),900)*np.exp(-t*9)*1.1
def rise(d=1.2):t=T(d);return bp(nz(d),300,3000)*(t/d)**2.2*.8
def growl(d=.7):t=T(d);f=70+14*np.sin(6.283*9*t);return (np.sin(6.283*np.cumsum(f)/sr)+.5*np.sign(np.sin(6.283*np.cumsum(f*2)/sr))*.4)*np.sin(np.pi*t/d)+bp(nz(d),90,300)*np.sin(np.pi*t/d)*.6
def boing():t=T(.35);f=210+60*np.exp(-t*8)*np.cos(6.283*13*t);return np.sin(6.283*np.cumsum(f)/sr)*np.exp(-t*11)*.8
amb=lp(nz(D),500)*.03;amb[:int(ST[1]*sr)]*=.3;add(fx,amb,0,1)
for i,n in enumerate((.25,.7,1.15)):add(fx,growl(.6),ST[1]+n,.35,[-.4,.4,0][i])
for t0 in(ST[1]+.1,ST[4]+.5,ST[4]+1.0,ST[5]+.1):add(fx,cricket(),t0,.12,.4)
add(fx,slam(),ST[2],.9);add(fx,click(),ST[2]+.4,.8)
add(fx,pop(330),ST[3]+.27,.4);add(fx,whoosh(.8,200,1800),ST[4]+.02,.5);add(fx,boom(1.0),ST[4]+.75,.55)
for i in range(4):add(fx,step(110),ST[5]+.31*(i+1),.9,-.3)
add(fx,squeak(.2,700,1300),ST[5]+1.4-.28,.12,-.3)
s_=at(6,'AND')
for i in range(int((s_-ST[6])/.15)):add(fx,rub(),ST[6]+.05+i*.15,.4,-.3+.15*(i%2))
add(fx,whoosh(.35,400,1600),s_+.05,.35);add(fx,boing(),s_+.42,.6,-.2)
t_=T(.55);add(fx,(np.sin(6.283*np.cumsum(760+260*np.sin(np.pi*t_/.55)+25*np.sin(6.283*24*t_))/sr)+.4*np.sin(2*6.283*np.cumsum(760+260*np.sin(np.pi*t_/.55))/sr))*np.sin(np.pi*t_/.55)**.4*.35,ST[7],.5)
add(fx,whoosh(.4),at(7,'RUN'),.5)
b_=at(7,'AND')
for i in range(14):add(fx,pop([262,294,330,349,392,440,494,523,587,659,698,784,880,988][i]*.75),b_+(ST[8]-b_)*i/14,.5,[-.3,0,.3][i%3]);add(fx,step(120),b_+(ST[8]-b_)*i/14,.5)
for i in range(5):add(fx,rub(),ST[8]+.02+i*.12,.28,.3)
add(fx,squeak(.26,900,1600),ST[9]+.12,.3,-.3);c_=at(10,'LOCKED');add(fx,click(),c_,1.0,-.2);add(fx,boom(1.0),c_+.05,.45)
add(fx,growl(.8),ST[11]+.1,.5,.5);add(fx,growl(.8),ST[11]+.45,.5,-.5);add(fx,rise(1.3),D-1.35,.5);add(fx,slam(),D-.14,.7)
def pulse(t0,t1,bpm,ch,g=1):
    s=60/bpm/2;t=t0;i=0
    while t<t1-.05:
        c=ch[(i//8)%len(ch)];add(mu,pl(c[0]-12,.5,1),t,.55*g);add(mu,pl(c[[0,1,2,1][i%4]]+12,.3),t,.2*g,.3*(-1)**i)
        if i%4==0:q=T(.16);add(mu,np.sin(6.283*(55*q+3*(1-np.exp(-q*40))))*np.exp(-q*18),t,.9*g)
        if i%2:add(mu,bp(nz(.04),5000,11000)*np.exp(-T(.04)*120),t,.14*g)
        t+=s;i+=1
am,f_,c_h,g_,e_=(57,60,64),(53,57,60),(60,64,67),(55,59,62),(52,56,59)
pulse(0,ST[1],132,[c_h,g_],.85);pulse(ST[1],ST[2]+.4,140,[am,f_],.9);seq(at(2,'AND'),ST[4],100,[48,0,55,0,52,0,55,0],[72,76,79,0,76,0,72,74],.7)
seq(ST[5],ST[7],108,[45,0,52,0,45,0,51,50],[0,0,69,72,0,71,0,0],.8);pulse(ST[7]+.5,ST[8],170,[c_h,f_,g_,c_h],1.0);seq(ST[8],ST[9],120,[48,0,55,0],[72,76,79,84],.8)
for i,m in enumerate((57,56,55,54)):add(mu,pl(m-12,1.2,1),ST[9]+.2+i*.42,.6)
pulse(c_+.4,NE,150,[am,f_,e_],1.0);pulse(NE,D-.15,150,[am,e_],.8)
