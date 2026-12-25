import json as _j,re as _r
_t=open('episodes/ep03b_words.js').read();ST=_j.loads(_r.search(r'ST=(\[.*?\]);',_t).group(1));NE=float(_r.search(r'NEND=([\d.]+)',_t).group(1));WD=_j.loads(_r.search(r'WORDS=(\[\[.*?\]\]);',_t).group(1))
at=lambda n,w:[x[0] for x in WD if x[0]>=ST[n]-.01 and x[2]==w][0]
tBIG=at(3,'AND');tH=at(6,'AND')
def nar(g):
    a,r=sf.read('nar.wav');x=resample_poly(a,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x);add(vo,x/abs(x).max(),0,g)
nar(1.0)
def boom(d=.9):t=T(d);return np.sin(6.283*(58*t+30*(1-np.exp(-t*18))/18*3))*np.exp(-t*5)+lp(nz(d),900)*np.exp(-t*9)*1.1
def shim(d=.9,b=880):t=T(d);return sum(np.sin(6.283*b*m*t+i)*np.exp(-t*(3+i)) for i,m in enumerate((1,1.5,2,2.52,3)))*np.minimum(1,t*30)*.16
def rise(d=1.2):t=T(d);return bp(nz(d),300,3000)*(t/d)**2.2*.8
def growl(d=.6):t=T(d);return lp(np.sign(np.sin(6.283*(62*t+9*np.sin(6.283*3*t)/6)))*(.6+.4*np.sin(6.283*19*t)),420)*np.sin(np.pi*t/d)*.6
def bell(m,d=1.1):t=T(d);f=440*2**((m-69)/12);return (np.sin(6.283*f*t)+.5*np.sin(6.283*2.76*f*t)*np.exp(-t*6)+.25*np.sin(6.283*5.4*f*t)*np.exp(-t*12))*np.exp(-t*3.6)*.5
def jingle():t=T(.12);return bp(nz(.12),6000,14000)*np.exp(-t*38)*.7
for k in range(3):add(fx,rub(),.62+k*.09,.5)
add(fx,whoosh(.25),at(0,'SAYS')-.15,.4);add(fx,boom(.5),at(0,'SAYS')-.08,.45)
for k in range(6):add(fx,rub(),ST[1]+.05+k*.2,.8,.4);add(fx,step(120+20*(k%2)),ST[1]+.12+k*.2,.5,.4)
add(fx,growl(.9),ST[1]+.3,.7,.3);add(fx,whoosh(.3),ST[2],.35);add(fx,pop(520),ST[2]+.6,.5)
add(fx,boom(.6),ST[3]+.4,.6);add(fx,pop(260),ST[3]+.42,.7,.3);add(fx,rise(.3),tBIG,.4);add(fx,slam(),tBIG+.33,.8,.3);add(fx,boing(),tBIG+.4,.5,.3)
for k in(.12,.6):add(fx,rub(),ST[4]+k,1.1);add(fx,step(140),ST[4]+k+.1,.7)
add(fx,boom(1.1),ST[5]+.12,1.0);add(fx,slam(),ST[5]+.15,.7);add(fx,growl(.8),ST[5]+.3,.7)
add(fx,slam(),ST[6]+.02,.9);add(fx,click(),ST[6]+.35,.8);add(fx,rise(.35),tH-.25,.6);add(fx,boom(1.3),tH+.08,1.1);add(fx,growl(1.0),tH+.3,.8)
add(fx,boom(1.0),ST[7]+.08,.7);add(fx,shim(1.2,440),ST[7]+.1,.7)
for k in(.35,1.25):add(fx,slam(),ST[8]+k,.7);add(fx,rub(),ST[8]+k,.8)
add(fx,growl(.7),ST[8]+.6,.5);add(fx,rise(1.2),ST[9]+.2,.9);add(fx,whoosh(1.0,300,2400),ST[9]+.5,.8);add(fx,squeak(.4,700,1900),ST[9]+.95,.5);add(fx,boom(.9),ST[9]+1.4,.9)
for k in range(4):add(fx,step(),ST[10]+.05+k*.2,.5,.2)
add(fx,shim(1.0,880),ST[10]+1.0,.7);add(fx,whoosh(.4),ST[11]-.05,.7);[add(fx,step(),ST[11]+.05+k*.2,.8,.3*(-1)**k) for k in range(8)];add(fx,boom(.8),ST[12]+.12,.8);add(fx,shim(1.4,440),ST[12]+.15,.8);add(fx,rub(),ST[12]+.5,.6);add(fx,growl(.7),ST[12]+1.3,.5)
# music: own minor bell tune over a driving pulse, sleigh jingle on the off beats
def pulse(t0,t1,bpm,ch,g=1,j=1):
    s=60/bpm/2;t=t0;i=0
    while t<t1-.05:
        c=ch[(i//8)%len(ch)];add(mu,pl(c[0]-12,.5,1),t,.55*g);add(mu,bell(c[[0,2,1,2][i%4]]+24,.5),t,.16*g,.3*(-1)**i)
        if i%4==0:q=T(.16);add(mu,np.sin(6.283*(55*q+3*(1-np.exp(-q*40))))*np.exp(-q*18),t,.9*g)
        if j and i%2:add(mu,jingle(),t,.22*g)
        t+=s;i+=1
am,f_,c_,g_,e_=(57,60,64),(53,57,60),(60,64,67),(55,59,62),(52,56,59)
for i,n in enumerate((81,84,88,84,81,80)):add(mu,bell(n),.05+i*.36,.35,.3*(-1)**i)
pulse(ST[1],ST[2],150,[am,e_],.8);pulse(ST[2],ST[3]+.4,150,[c_,g_],.7);pulse(ST[3]+.4,ST[7],150,[am,f_,am,e_],1.0)
pulse(ST[7]+.1,ST[9],120,[am,f_],.6,0);pulse(ST[9],ST[12],160,[am,f_,g_,e_],1.0)
for i,n in enumerate((81,84,88,84,81,80)):add(mu,bell(n),ST[12]+.2+i*.36,.35,.3*(-1)**i)
