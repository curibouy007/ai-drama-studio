import json,re,subprocess,os
EP=os.environ.get('EP','n01')
_t=open(f'episodes/{EP}_words.js').read();ST=json.loads(re.search(r'const ST=(\[.*?\])',_t)[1]);EN=json.loads(re.search(r',EN=(\[.*?\])',_t)[1]);WD=json.loads(re.search(r'WORDS=(\[\[.*?\]\]);',_t)[1])
wt=lambda n,w:next(x[0] for x in WD if x[0]>=ST[n]-.01 and x[2].startswith(w))
SH=eval(subprocess.run(['python3','fight.py','list'],capture_output=True,text=True).stdout.rsplit(']',1)[0]+']');T_=lambda n,i=0:[a for a,b in SH if b==n][i]
a,r=sf.read('nar.wav');x=resample_poly(a,2,1);x=sosfilt(butter(2,80,'high',fs=sr,output='sos'),x);add(vo,x/abs(x).max(),0,1.0)
_ad=add
def add(b,x,t,g=1,p=0):
    if t<D-.05:_ad(b,x,t,g,p)
add(fx,crowd(D,.14),0,1)
for t0,d,k in((0,2.0,.7),(T_('round1')+.1,1.3,.6),(T_('hitB'),2.4,.55),(T_('hitB3'),1.4,.9),(T_('round3')+.1,1.2,.6),(T_('hitA'),2.2,1.0),(T_('win')-.1,3.2,1.1)):add(fx,crowd(min(d,D-t0),k),t0,1)
for s in(0.02,T_('nameB')):add(fx,whoosh(.25),s,.8);add(fx,thump(.4,60),s+.12,.8)
for s in(wt(3,'FIGHT')-.03,ST[5]+.55,ST[10]+.55):
    for k in(0,.2):add(fx,bell(),s+k,.7)
for j in('jabA','jabB'):
    for a0,b0 in SH:
        if b0==j:add(fx,rise(.4),a0,.8);add(fx,whoosh(.4,200,3200),a0+.12,1.7)
for n,g in(('hitB',1.5),('hitB2',1.5),('hitB3',2.1),('hitA',2.3)):
    h=T_(n)+.14;add(fx,bp(nz(.22),2500,9000)*np.exp(-T(.22)*18),h+.08,.5);add(fx,whoosh(.2,300,2400),h-.16,1.1,-.5);add(fx,thump(.8 if g<2 else 1.1,60 if g<2 else 44),h,g);add(fx,slam(),h,g*.5);add(fx,boing(),h+(.34 if g<2 else .54),.9)
for i in range(4):
    h=T_('flurry')+.3*i+.1
    if h<T_('dizzyB'):add(fx,whoosh(.16),h-.1,.8);add(fx,thump(.35,85+12*i),h,1.2)
for i in(0,1):h=T_('miss')+.62*i;add(fx,whoosh(.42,250,2600),h+.05,1.7);add(fx,squeak(.2,900,1500),h+.2,.3)
tweets(T_('dizzyB')+.05);tweets(T_('dizzyB',1)+.02);add(fx,ding(88,.6),EN[7]+.02,.3);add(fx,squeak(.35,900,2200),EN[12]-.1,.3)
add(fx,rise(.8),T_('windup'),1.3)
f0=T_('fall');t=T(.35);add(fx,np.sin(6.283*np.cumsum(900-1700*t)/sr)*np.minimum(1,t*30)*.3,f0,.8);add(fx,thump(1.0,40),f0+.76,2.2);add(fx,slam(),f0+.76,.9);add(fx,thump(.5,60),f0+1.0,.8);add(fx,boing(),f0+.05,.6)
for w in('ONE','TWO','THREE'):add(fx,thump(.25,120),wt(13,w),.7)
_add=add;winner(T_('win'));add(fx,whoosh(.25),T_('next')-.08,.9);add(fx,pop(520),T_('next')+.05,.9);add(fx,thump(.3,90),T_('next')+.07,.9)
A=(45,45,None,45,48,None,50,48);B=(45,None,None,45,48,None,43,None);C=(48,48,55,None,53,None,52,50)
drum(0,T_('talkA')-.03,150,A,1.0);drum(T_('talkA'),T_('round1')-.03,104,B,.55);drum(T_('round1'),T_('dizzyB')-.03,158,A,1.0);seq(T_('dizzyB'),T_('round2')-.03,96,[60,None,64,None],[72,None,76,79],.6);drum(T_('round2'),T_('hitB3')-.03,158,A,.95)
seq(T_('dizzyB',1),T_('round3')-.03,92,[57,None,60,None],[69,None,72,68],.6);drum(T_('round3'),T_('merge')-.03,150,A,.9);drum(T_('merge'),T_('jabB'),168,(45,46,47,48,49,50,51,52),.9);drum(T_('win'),D-.1,156,C,1.1)
