# sound for one chapter: python3 snd.py long01a SECONDS -> build/long01a_mix.wav (48 kHz stereo, fixed level, no normalising)
import sys,re,json
EP,_D=sys.argv[1],sys.argv[2];sys.argv=['x',_D]
exec(open('soundlib.py').read())
_w=open(f'episodes/{EP}_words.js').read()
ST=json.loads(re.search(r'const ST=(\[.*?\]);',_w)[1]);EN=json.loads(re.search(r'const EN=(\[.*?\]);',_w)[1]);WD=json.loads(re.search(r'const WORDS=(\[\[.*?\]\]);',_w)[1])
nth=lambda n,w,k=0:[x[0] for x in WD if x[0]>=ST[n]-.01 and x[2]==w][k]
P2=6.28318
hz=lambda m:440*2**((m-69)/12)
def fit(x,a=.01,r=.03):
    n=len(x);i=int(a*sr);j=int(r*sr);x=x.copy();x[:i]*=np.linspace(0,1,i);x[-j:]*=np.linspace(1,0,j);return x
# --- instruments
def pn(m,d=2.2,v=1):  # soft felt piano
    f=hz(m);t=T(d);x=0
    for k,a in enumerate((1,.42,.2,.11,.05),1):x=x+a*np.sin(P2*f*k*(1+.0004*k*k)*t)*np.exp(-t*(1.1+.75*k)*(1+(m-60)*.012))
    x+=lp(nz(d)*np.exp(-t*70),900)*.10;return fit(x*np.minimum(1,t*260)*.42*v)
def mb(m,d=1.8):f=hz(m);t=T(d);return fit((np.sin(P2*f*t)+.35*np.sin(P2*2.76*f*t)*np.exp(-t*7)+.12*np.sin(P2*5.4*f*t)*np.exp(-t*16))*np.exp(-t*2.8)*.34)
def pz(m,d=.45):f=hz(m);t=T(d);return fit((np.sin(P2*f*t)+.5*np.sin(P2*2*f*t)*np.exp(-t*9)+.25*np.sin(P2*3*f*t)*np.exp(-t*16))*np.exp(-t*9)*np.minimum(1,t*500)*.55)
def ba(m,d=.6):f=hz(m);t=T(d);return fit((np.sin(P2*f*t)+.4*np.sin(P2*2*f*t)*np.exp(-t*5)+.15*np.sin(P2*3*f*t)*np.exp(-t*9))*np.exp(-t*3.6)*.75)
def st_(m,d,v=1):  # strings pad, one note
    f=hz(m);t=T(d);x=0
    for det in(-.0035,0,.004):
        ph=P2*f*(1+det)*t+.004*f*np.sin(P2*5.1*t+det*900)/5
        for k in range(1,7):x=x+np.sin(k*ph+det*400*k)/k**1.45
    e=np.minimum(1,t/.7)*np.minimum(1,(d-t)/.9);return lp(x*e*.085*v,2400)
def kick(g=1):t=T(.2);return np.sin(P2*(52*t+4*(1-np.exp(-t*38))))*np.exp(-t*16)*g
def shk(g=1):return bp(nz(.05),5200,11000)*np.exp(-T(.05)*95)*g
CH={'C':(48,55,60,64),'G':(43,50,59,62),'Am':(45,52,60,64),'F':(41,48,57,60),'Dm':(50,57,62,65),'Em':(40,47,55,59),'E':(40,47,56,59),'Bb':(46,53,58,62),'Fm':(41,48,56,60),'G7':(43,53,59,62),'C+':(48,55,64,67)}
# our own theme, 8 bars of 4 beats: (beat, note, length)
TH=[(0,67,1),(1,72,1),(2,76,2),(4,74,1.5),(5.5,71,.5),(6,67,2),(8,69,1),(9,72,1),(10,77,1),(11,76,1),(12,74,3.5),(16,67,1),(17,72,1),(18,79,2),(20,77,1),(21,76,1),(22,72,2),(24,69,1),(25,74,1),(26,72,1),(27,71,1),(28,72,4)]
TC_=['C','G','F','G','C','Am','Dm','C']
def theme(t0,bpm,inst=mb,g=.5,b0=0,b1=32,tr=0,ch=1,style='slow',oc=0,ped=0):
    b=60/bpm
    for q,m,l in TH:
        if b0<=q<b1:add(mu,inst(m+tr+oc) if inst in(pz,) else inst(m+tr+oc,max(.8,l*b+.9)),t0+(q-b0)*b,g,.12)
    if ch:
        for i,c in enumerate(TC_):
            if b0<=i*4<b1:bar(t0+(i*4-b0)*b,b,c,style,tr,g,min(4,b1-i*4))
    return t0+(b1-b0)*b
def bar(t,b,c,style,tr=0,g=.5,n=4):
    c=[x+tr for x in CH[c]]
    if style=='slow':
        add(mu,pn(c[0],2.6),t,g*.9,-.2)
        for i in range(int(n)):add(mu,pn(c[1+[0,1,2,1][i%4]],1.8),t+i*b+(.0 if i else b*.0),g*.45,.2*(-1)**i)
    if style in('pad','full'):
        for i,x in enumerate(c):add(mu,st_(x,n*b+.9,1),t,g*.62,.5*(-1)**i)
    if style in('walk','full'):
        for i in range(int(n)):
            add(mu,ba(c[0]-(0 if i%2==0 else (-7 if c[0]<44 else 5))-0,.5),t+i*b,g*.75)
            add(mu,pz(c[2]+0),t+(i+.5)*b,g*.42,-.35);add(mu,pz(c[3]),t+(i+.5)*b,g*.42,.35)
            add(mu,shk(),t+(i+.5)*b,g*.35,.3)
            if style=='full' or i%2==0:add(mu,kick(),t+i*b,g*.7)
def sneak(t0,t1,bpm,ch,g=.5):  # tiptoe music
    b=60/bpm;t=t0;i=0
    while t<t1-.1:
        c=CH[ch[(i//8)%len(ch)]];k=i%8
        if k in(0,3,4,6):add(mu,ba(c[0]-(0 if k!=6 else -2),.4),t,g*.8)
        if k in(1,2,5):add(mu,pz(c[1+k%3]+12),t,g*.5,.3*(-1)**k)
        if k==7:add(mu,pz(c[3]+11),t,g*.4,.3)
        if i%2:add(mu,shk(),t,g*.28,-.3)
        t+=b/2;i+=1
def pad(t,ch,d,g=.5,tr=0):
    for i,x in enumerate(CH[ch]):add(mu,st_(x+tr,d),t,g*.75,.5*(-1)**i)
def notes(t,ns,s,inst=pn,g=.5):
    for i,n in enumerate(ns):
        if n:add(mu,inst(n),t+i*s,g,.25*(-1)**i)
# --- effects
def thud(g=1):t=T(.55);return (np.sin(P2*(44*t+3.2*(1-np.exp(-t*30))))*np.exp(-t*9)*1.1+lp(nz(.55),420)*np.exp(-t*16)*1.5+bp(nz(.55),300,1500)*np.exp(-t*45)*.35)*g
def creak(d=.5,a=150,b=230,s=1):
    t=T(d);p=t/d;f=a+(b-a)*np.sin(np.pi*p)+18*np.sin(P2*7*t+s);ph=np.cumsum(f)/sr;x=((ph%1)*2-1)*(.55+.45*np.sin(P2*(23+9*np.sin(P2*3*t))*t));return bp(x,260,2100)*np.sin(np.pi*p)**.7*.5
def steps(t0,t1,a,v,g=.8,cr=1,p=0):
    k=int(np.ceil(a/np.pi));n=0
    while True:
        t=t0+(k*np.pi-a)/v
        if t>t1-.02:break
        if t>=t0-.01:
            add(fx,thud(),t,g,p)
            if cr and n%2==0:add(fx,creak(.42,140+20*(n%3),220,n),t+.12,.35*g,p)
            n+=1
        k+=1
def crash(g=1):
    t=T(1.1);x=lp(nz(1.1),2600)*np.exp(-t*13)*1.5+np.sin(P2*70*t)*np.exp(-t*12)
    for i in range(9):
        k=int((.03+.07*i+.02*rnd_(i))*sr);y=pop(180+70*(i%5))*(.9-.07*i);x[k:k+len(y)]+=y[:len(x)-k]
    return x*g
rnd_=lambda i:(np.sin(i*127.1+311.7)*43758.5453)%1
def gulp(t,g=1):
    g*=.72;add(fx,whoosh(.5,300,1500),t-.75,.7*g);q=T(.38);f=150+420*np.exp(-q*7);add(fx,np.sin(P2*np.cumsum(f)/sr)*np.sin(np.pi*np.minimum(1,q/.38))**.6*.9,t-.12,g);q=T(.3);f=130+90*np.sin(np.pi*q/.3);add(fx,np.sin(P2*np.cumsum(f)/sr)*np.sin(np.pi*q/.3)*.9,t+.2,g);add(fx,thud(),t+.22,.35*g)
def slurp(t,d,g=.5):q=T(d);f=260+520*(q/d)**2;add(fx,bp(np.sign(np.sin(P2*np.cumsum(f)/sr))*(.5+.5*np.sin(P2*34*q))+nz(d)*.6,300,2400)*np.sin(np.pi*q/d)*.4,t,g)
def snore(t,g=.5,p=0):
    q=T(.95);add(fx,bp(nz(.95),110,620)*(.45+.55*np.sin(P2*27*q))*np.sin(np.pi*q/.95)**1.3*1.6,t,g,p);q=T(.7);add(fx,bp(nz(.7),1400,3300)*np.sin(np.pi*q/.7)**2*.25,t+1.05,g,p)
def rainbed(t0,t1,g=.5,fi=.8,fo=1.0):
    d=t1-t0;q=T(d);e=np.minimum(1,q/fi)*np.minimum(1,(d-q)/fo)
    for p in(-.8,.8):add(fx,(bp(nz(d),900,7500)*.13+lp(nz(d),500)*.12)*e,t0,g,p)
    for i in range(int(d*9)):add(fx,bp(nz(.03),1500+2500*rnd_(i),6500)*np.exp(-T(.03)*170),t0+d*rnd_(i+.4),.18*g,1.6*rnd_(i+3)-.8)
def seabed(t0,t1,g=.5,fi=1.2,fo=1.0):
    d=t1-t0;q=T(d);e=np.minimum(1,q/fi)*np.minimum(1,(d-q)/fo)
    for p,o in((-.7,0),(.7,1.7)):add(fx,lp(nz(d),1500)*(.35+.65*np.sin(P2*q/5.4+o)**2)*e*.3,t0,g,p)
def crick(t0,t1,g=.09):
    t=t0+.3;i=0
    while t<t1-.5:add(fx,cricket(),t,g,(-1)**i*.7);t+=.95+.5*rnd_(i);i+=1
def birds(t0,t1,g=.1):
    t=t0+.2;i=0
    while t<t1-.4:
        for k in range(2+i%3):q=T(.09);f=2600+900*rnd_(i+k)+900*np.sin(np.pi*q/.09);add(fx,np.sin(P2*np.cumsum(f)/sr)*np.sin(np.pi*q/.09),t+k*.13,g,(-1)**i*.6)
        t+=1.1+1.2*rnd_(i+5);i+=1
def blinkS(t,on=1,g=.8):add(fx,click(),t,.8*g);add(fx,mb(84 if on else 79,1.0),t+.01,.75*g)
def bell(t,g=.8):add(fx,mb(88,1.2),t,g);add(fx,mb(84,1.6),t+.28,g)
def rise(d=1.2):t=T(d);return bp(nz(d),300,3000)*(t/d)**2.2*.8
def shim(d=1.2,b=880):t=T(d);return sum(np.sin(P2*b*m*t+i)*np.exp(-t*(2.4+i)) for i,m in enumerate((1,1.5,2,2.52,3)))*np.minimum(1,t*30)*.15
def rumble(d=1.5):t=T(d);return lp(nz(d),130)*np.sin(np.pi*t/d)**.7*3.2
def hum_(d,a=60,b=80):t=T(d);f=a+(b-a)*t/d;return lp(np.sign(np.sin(P2*np.cumsum(f)/sr))+.5*np.sign(np.sin(P2*1.5*np.cumsum(f)/sr)),420)*np.minimum(1,np.minimum(t*4,(d-t)*4))*.28
def fsteps(t0,t1,dt=.2,g=.35):
    t=t0
    while t<t1:add(fx,step(),t,g,.3);t+=dt
def ticks(t0,t1,dt=.5,g=.2):
    t=t0;i=0
    while t<t1:add(fx,np.sin(P2*(1500 if i%2 else 1250)*T(.03))*np.exp(-T(.03)*160),t,g);t+=dt;i+=1
def pups(t0,n,dt=.09,g=.4,f=360):
    for i in range(n):add(fx,pop(f+45*i),t0+i*dt,g,.4*(-1)**i)
def swell(t,d=2,g=.6):add(fx,rise(d),t-d,g)
a,_r=sf.read(f'build/{EP}_nar.wav');x=resample_poly(a,2,1);x=sosfilt(butter(2,85,'high',fs=sr,output='sos'),x);add(vo,x,0,1.75)
exec(open(f'episodes/{EP}_snd.py').read())
ve=np.convolve(abs(vo[:,0]),np.ones(7200)/7200,'same');duck=1-.5*np.clip(ve*7,0,1)
m=vo+fx*.62*(1-.18*np.clip(ve*7,0,1))[:,None]+mu*.60*duck[:,None];m=np.tanh(m*.95)/.95
f=int(.02*sr);m[-f:]*=np.linspace(1,0,f)[:,None];sf.write(f'build/{EP}_mix.wav',m*.62,sr)
def rms(b):return round(20*np.log10(np.sqrt(np.mean(b**2))+1e-9),1)
print(EP,'len',len(m)/sr,'voice',rms(vo),'fx',rms(fx*.62),'music',rms(mu*.6),'peak',round(abs(m).max(),2))
