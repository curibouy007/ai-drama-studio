# python3 sound.py LENGTH_FRAMES -> build/mix.wav. Everything is synthesised here, no samples: free to use anywhere.
import numpy as np,json,sys,wave
SR=48000;D=json.load(open('race.json'));N=int(int(sys.argv[1])/30*SR);n=len(D['fr'])/30;rs=np.random.RandomState(D['no'])
mus=np.zeros((N+SR*2,2));fx=np.zeros((N+SR*2,2))
def put(b,t,x,g=1,p=0):
    i=int(t*SR)
    if i<0 or i>=N:return
    x=x[:len(b)-i];b[i:i+len(x),0]+=x*g*(1-max(0,p)*.7);b[i:i+len(x),1]+=x*g*(1+min(0,p)*.7)
T=lambda d:np.arange(int(d*SR))/SR
hz=lambda m:440*2**((m-69)/12)
def marimba(m,d=.4):t=T(d);f=hz(m);return (np.sin(2*np.pi*f*t)*np.exp(-t*9)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*26)+.12*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*50))*np.minimum(1,t*900)
def pluck(m,d=.22):t=T(d);f=hz(m);return sum(np.sin(2*np.pi*f*k*t)/k for k in(1,2,3,4,5))*np.exp(-t*16)*np.minimum(1,t*500)*.6
def bass(m,d=.24):t=T(d);f=hz(m);return np.tanh(2.2*(np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t)))*np.exp(-t*6)*np.minimum(1,t*300)
def kick():t=T(.24);return np.sin(2*np.pi*(48*t+14*(1-np.exp(-t*32))/3.2))*np.exp(-t*15)
def noise(d,k):t=T(d);x=rs.randn(len(t));x=np.diff(x,prepend=0);return x*np.exp(-t*k)*.5
def boom(d=.8):t=T(d);x=np.cumsum(rs.randn(len(t)));x-=np.convolve(x,np.ones(400)/400,'same');x/=abs(x).max();return x*np.exp(-t*6)+np.sin(2*np.pi*(70*t-22*t*t))*np.exp(-t*7)*.8
def whoosh(d=.5):t=T(d);x=rs.randn(len(t));x=np.convolve(x,np.ones(24)/24,'same');return x*np.sin(np.pi*t/d)**2*2
# music: gets faster and fuller towards the finish
KEY=[0,2,-3,5][D['no']%4];CH=[[48,55,60,64],[45,52,57,60],[41,48,53,57],[43,50,55,59]];lead=[[72,76,79,76],[72,76,81,76],[72,77,81,77],[71,74,79,74]]
bpm=132;b=60/bpm;t0=.4;beat=0;t=t0
while t<n+.2:
    pr=(t-t0)/(n-t0);bar=int(beat//4)%4;c=CH[bar];stp=b/4
    put(mus,t,kick(),.85);
    if beat%2==1:put(mus,t,noise(.16,24),.55)
    put(mus,t+b/2,noise(.05,70),.35)
    for q in range(4):
        if pr>.5:put(mus,t+q*stp,noise(.03,110),.16)
        put(mus,t+q*stp,pluck(lead[bar][q]+KEY+(12 if pr>.7 and q%2 else 0)),.13+.05*pr,.5*(-1)**q)
    put(mus,t,bass(c[0]+KEY-12),.34);put(mus,t+b*.5,bass(c[0]+KEY),.22);put(mus,t+b*.75,bass(c[0]+KEY-12),.26)
    t+=b;beat+=1;b=60/(bpm+26*max(0,pr-.35))
# ending chords under the table
for i,c in enumerate([[60,64,67,72],[65,69,72,77],[67,71,74,79],[72,76,79,84]]):
    for m in c:put(mus,n+.05+i*.42,marimba(m+KEY,.9),.17)
    put(mus,n+.05+i*.42,kick(),.6);put(mus,n+.05+i*.42,bass(c[0]+KEY-24,.4),.3)
# hits: every racer has its own note
note=[60,64,67,72,76,79];last={}
for tt,i,p,k in D['hits']:
    if tt-last.get(i,-9)<.075 or tt>n:continue
    last[i]=tt;g=min(1,(p/9)**.8);x=D['fr'][min(len(D['fr'])-1,int(tt*30))][i];pan=x[0]/6 if x else 0
    put(fx,tt,marimba(note[i]+KEY+(12 if k=='bump' else 0)),.1+.26*g,pan)
    if k=='bump':
        q=T(.22);put(fx,tt,np.sin(2*np.pi*(260*q+900*q*q))*np.exp(-q*13),.3,pan)
    if k in('crate','box','wall'):put(fx,tt,noise(.05,80),.18*g,pan);q=T(.07);put(fx,tt,np.sin(2*np.pi*170*q)*np.exp(-q*55),.34*g,pan)
cn=0
for e in D['ev']:
    if e['e']=='coin':
        for j,m in enumerate((88,93)):put(fx,e['t']+j*.065,marimba(m,.35),.3)
    if e['e']=='out':put(fx,e['t'],boom(),.85);[put(fx,e['t']+.1+j*.09,pluck(67-j*3,.2),.3) for j in range(4)]
    if e['e']=='smash':put(fx,e['t'],noise(.16,22),.42);q=T(.12);put(fx,e['t'],np.sin(2*np.pi*(230*q-500*q*q))*np.exp(-q*24),.4)
    if e['e']=='split':  # original rising scale: every new box is one step higher
        P=[0,2,4,7,9];k=(e['n']-1)//2%25;put(fx,e['t'],marimba(55+KEY+12*(k//5)+P[k%5],.35),.3,max(-1,min(1,e['x']/6)))
    if e['e']=='go':put(fx,e['t'],whoosh(),.6)
    if e['e']=='hop':q=T(.13);put(fx,e['t'],np.sin(2*np.pi*(330*q+1300*q*q))*np.exp(-q*10),.13)
    if e['e']=='finish':
        if e['pl']==1:
            for j,m in enumerate((72,76,79,84)):put(fx,e['t']+j*.08,marimba(m+KEY,.7),.42)
            put(fx,e['t'],noise(1.1,3.5),.3)
        else:put(fx,e['t'],marimba(84-e['pl']*2,.4),.35)
put(fx,.02,marimba(67,.25),.4);put(fx,.4,marimba(79,.5),.5)
for p in range(6):put(fx,n+.0+p*.07,whoosh(.16),.12);put(fx,n+.35+p*.07,marimba(84+p,.2),.12)
env=np.ones(N+SR*2)
for e in D['ev']:
    if e['e'] in('out',):i=int(e['t']*SR);env[i:i+SR//2]*=np.linspace(.35,1,SR//2)
m=(mus*env[:,None]*.62+fx)[:N];f=int(.35*SR);m[-f:]*=np.linspace(1,0,f)[:,None];m=np.tanh(m*.85);m/=abs(m).max()/.89
w=wave.open('build/mix.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32767).astype('<i2').tobytes());w.close()
