import json as _j,re as _r
_t=open('episodes/f01_words.js').read();g=lambda n:_j.loads(_r.search(n+r'=(\[.*?\])[;,](?:[A-Z]|const|\n)',_t+'\n').group(1)) if n!='WORDS' else _j.loads(_r.search(r'WORDS=(\[\[.*?\]\]);',_t).group(1))
ST=g('ST');EN=g('EN');WD=g('WORDS');at=lambda n,w:[x[0] for x in WD if x[0]>=ST[n]-.01 and x[2].startswith(w)][0]
a_,r_=sf.read('nar.wav');x=resample_poly(a_,2,1);x=sosfilt(butter(2,80,'high',fs=sr,output='sos'),x);add(vo,x/abs(x).max(),0,1.0)
S1=ST[3]+.25;S2=EN[3]+.3;HIT=at(5,'YOU');BACK=ST[7]-.1;PUNCH=EN[7]+.12;FALL=EN[8]+.05;FLOOR=FALL+.45;WIN=at(9,'GRANNY')
def thump(d=.5,f=62):t=T(d);return np.sin(6.283*(f*t+34*(1-np.exp(-t*24))/24*3))*np.exp(-t*8)*1.3+lp(nz(d),1500)*np.exp(-t*34)*1.8+bp(nz(d),900,3200)*np.exp(-t*60)*.7
def bell(d=1.6):t=T(d);return sum(np.sin(6.283*f*t)*np.exp(-t*k)*v for f,k,v in((820,3,.5),(1233,4,.35),(1640,5,.3),(2210,7,.2),(3105,9,.12)))+bp(nz(d),2000,8000)*np.exp(-t*90)*.5
def crowd(d,g=1):t=T(d);e=np.minimum(1,np.minimum(t*5,(d-t)*2.2));w=1+.25*np.sin(6.283*3.1*t)+.15*np.sin(6.283*5.3*t+1);return (bp(nz(d),380,1300)+.5*bp(nz(d),1300,2600))*e*w*g
def rise(d):t=T(d);return bp(nz(d),300,3200)*(t/d)**2.2
def ding(m,d=.8):t=T(d);f=440*2**((m-69)/12);return (np.sin(6.283*f*t)+.4*np.sin(6.283*2.76*f*t)*np.exp(-t*7))*np.exp(-t*4)*.5
add(fx,crowd(D,.12),0,1);
for t0,d,k in((ST[2]+.4,1.6,.5),(HIT,1.2,.45),(PUNCH,2.0,.9),(FLOOR,1.2,.5),(WIN-.1,D-WIN,.9)):add(fx,crowd(min(d,D-t0),k),t0,1)
for k in(0,.22):add(fx,bell(),at(2,'FIGHT')-.12+k,.8)
for s in(S1,S2):add(fx,whoosh(.32,300,2400),s-.17,1.3)
add(fx,squeak(.2,900,1500),S2-.1,.35)
add(fx,whoosh(.2),HIT-.16,1.1);add(fx,thump(),HIT,1.3);add(fx,whoosh(.5,300,1600),HIT+.05,1.0,.5)
add(fx,boing(),HIT+.42,1.3,.6)
for i in range(3):add(fx,boing()*.4,HIT+.8+i*.35,.8-.2*i,.6)
add(fx,boing(),BACK+.05,1.5,.4);add(fx,whoosh(.7,300,3000),BACK+.1,1.5);add(fx,rise(.95),PUNCH-.95,1.0)
add(fx,thump(.9,50),PUNCH,1.9);add(fx,slam(),PUNCH,1.0);add(fx,squeak(.3,1500,600),PUNCH+.12,.4)
for i in range(6):add(fx,ding(84+[0,4,7,12,7,4][i],.35),EN[7]+.95+i*.28,.18,.5*(-1)**i)
t=T(.5);add(fx,np.sin(6.283*np.cumsum(900-1300*t)/sr)*np.minimum(1,t*30)*.3,FALL,.9);add(fx,thump(.9,44),FLOOR,1.8)
for w in('ONE','TWO','THREE'):add(fx,thump(.25,120),at(9,w),.7)
for k in(0,.18,.36):add(fx,bell(1.2),WIN+k,.6)
for i,n in enumerate((72,76,79,84,88)):add(fx,ding(n,.9),WIN+i*.07,.4,.4*(-1)**i)
add(fx,whoosh(.25),ST[10]-.05,.8);add(fx,pop(520),EN[10]+.04,.9);add(fx,thump(.3,90),EN[10]+.06,.8)
# music: marching drums and brassy low notes
def drum(t0,t1,bpm,ns,k=1):
    s=60/bpm/2;t=t0;i=0
    while t<t1-.05:
        n=ns[i%len(ns)]
        if n:add(mu,pl(n,.4,1),t,.8*k);add(mu,pl(n+12,.3),t,.3*k,.3)
        if i%4==0:q=T(.18);add(mu,np.sin(6.283*(52*q+3*(1-np.exp(-q*40))))*np.exp(-q*16),t,1.0*k)
        if i%4==2:add(mu,bp(nz(.12),800,5000)*np.exp(-T(.12)*32),t,.45*k)
        if i%2:add(mu,bp(nz(.03),6000,11000)*np.exp(-T(.03)*150),t,.18*k)
        t+=s;i+=1
drum(0,ST[2]-.05,112,(45,None,None,45,48,None,43,None),.7);drum(ST[2],HIT,156,(45,45,None,45,48,None,50,48));drum(HIT+.5,BACK,90,(38,None,None,None),.7)
drum(PUNCH+.95,FALL,100,(50,None,53,None),.6);drum(WIN-.05,D-.05,156,(48,48,55,None,53,None,52,50),1.1)
