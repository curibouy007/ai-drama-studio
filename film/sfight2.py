# sound for fight2.py: every shot in the list brings its own sounds, so a new story needs no new sound file
import json,re,subprocess,os
EP=os.environ['EP'];_t=open(f'episodes/{EP}_words.js').read();ST=json.loads(re.search(r'const ST=(\[.*?\])',_t)[1]);EN=json.loads(re.search(r',EN=(\[.*?\])',_t)[1]);WD=json.loads(re.search(r'WORDS=(\[\[.*?\]\]);',_t)[1])
SH=json.loads(subprocess.run(['python3','fight2.py','list'],capture_output=True,text=True,check=True).stdout)['SH']
a,r=sf.read('nar.wav');x=resample_poly(a,2,1);x=sosfilt(butter(2,80,'high',fs=sr,output='sos'),x);add(vo,x/abs(x).max(),0,1.0)
_ad=add
def add(b,x,t,g=1,p=0):
    if t<D-.05:_ad(b,x,t,g,p)
STORY='STORY=1' in open(f'stories/{EP}.py').read();T1=0
RING=[(a[0],min(b[0],D)) for a,b in zip(SH,SH[1:]) if not a[3].get('bg')]
if STORY:
    for a0,b0 in RING:add(fx,crowd(max(.3,b0-a0),.10),a0,1)
    for a,b in zip(SH,SH[1:]):
        if a[3].get('bg')=='night':
            for j in range(int((min(b[0],D)-a[0])/1.3)+1):add(fx,cricket(),a[0]+j*1.3,.10,.5)
else:add(fx,crowd(D,.13),0,1);add(fx,crowd(1.6,.8),0,1)
def peep(d=.16):t=T(d);f=2300+900*np.sin(np.pi*t/d);return np.sin(6.283*np.cumsum(f)/sr)*np.sin(np.pi*t/d)**.7*.45
def scream(d):t=T(d);f=2100+500*np.minimum(1,t*6)+130*np.sin(6.283*17*t);ph=6.283*np.cumsum(f)/sr;return np.tanh((np.sin(ph)+.4*np.sin(ph*.5)+.25*np.sin(2*ph))*1.4)*np.minimum(1,t*30)*np.minimum(1,(d-t)*12)*.42
for a_ in globals().get('_none',[]):pass
for t_ in json.loads(open(f'episodes/{EP}_talk.json').read()).get('peeps',[]):add(fx,peep(),t_ if t_>=0 else 0,.8)
drums=[];moods=[]
for i,(t0,n,k,O) in enumerate(SH):
    if n=='end':break
    L=min(SH[i+1][0],D)-t0;s=1 if k=='A' else -1;react=O.get('react',1)
    if n=='hit' and O.get('slow'):
        if react:h=t0+(.14-O.get('pre',0))/.22;add(fx,rise(max(.2,h-t0)),t0,.9);add(fx,thump(1.1,44),h,2.2);add(fx,slam(),h,1.);add(fx,crowd(1.6,.7),h,1)
        else:add(fx,pop(520),t0+.62,1.0)
    elif n=='fall' and O.get('drop'):t=T(.4);add(fx,np.sin(6.283*np.cumsum(1900-3200*t)/sr)*np.minimum(1,t*30)*.3,t0-.05,.9);add(fx,thump(1.2,38),t0+.36,2.6);add(fx,slam(),t0+.36,1.1);add(fx,crowd(1.8,1.0),t0+.35,1)
    elif n=='hit':
        big=O.get('big',0);h=t0+.14-O.get('pre',0);g=(2.2 if big else 1.5)*(1 if react else .6)
        if h>.1:add(fx,whoosh(.2,300,2400),h-.16,1.1,-.4*s)
        add(fx,thump(1.1 if big else .8,44 if big else 60),h,g);add(fx,crowd(2.0 if big else 1.3,.8 if big else .5),h,1)
        if react:add(fx,slam(),h,g*.5);add(fx,bp(nz(.22),2500,9000)*np.exp(-T(.22)*18),h+.08,.5);add(fx,boing(),h+(.54 if big else .34),.8)
        else:add(fx,squeak(.2,500,800),h+.1,.4)
    elif n=='swing':
        md=O.get('md','hit');Q=O.get('P',.3 if md in('hit','bored') else .6)
        for j in range(int(L/Q+.3)):
            h=t0+Q*j+.1
            if md in('hit','bored'):add(fx,whoosh(.16),h-.1,.8);add(fx,thump(.35,85+12*(j%4)),h,1.2 if md=='hit' else .7)
            else:add(fx,whoosh(.42,250,2600),h+.05,1.7);add(fx,squeak(.2,900,1500),h+.2,.3)
        if md=='fly':
            for j in range(int(L/.07)):add(fx,bp(nz(.05),500,1800)*np.sin(np.pi*T(.05)/.05),t0+j*.07,.35)
            add(fx,squeak(.35,700,1800),t0+.03,.35)
        if O.get('yawn'):add(fx,squeak(.5,420,260),t0+L*.35,.35)
    elif n=='jab':add(fx,rise(L),t0,.8);add(fx,whoosh(.4,200,3200),t0+max(0,L-.3),1.6)
    elif n=='windup':add(fx,rise(L+.1),t0,1.3)
    elif n=='stare':
        for j in range(int(L/.27)):add(fx,click(),t0+j*.27,.8)
        if O.get('blink'):add(fx,pop(330),t0+O['blink']-.02,.9);add(fx,ding(84,.5),t0+O['blink']+.02,.25)
        elif O.get('v')=='strain':add(fx,squeak(min(L,.6),500,900),t0,.25)
    elif n=='round':
        h=EN[O['line']]-.02
        for kk in(0,.16):add(fx,bell(),h+kk,.6)
    elif n=='fall':
        t=T(.35);add(fx,np.sin(6.283*np.cumsum(900-1700*t)/sr)*np.minimum(1,t*30)*.3,t0,.8);add(fx,thump(1.0,40),t0+.72,2.2);add(fx,slam(),t0+.72,.9);add(fx,thump(.5,60),t0+.96,.8);add(fx,crowd(1.8,1.0),t0+.7,1)
    elif n=='lie':
        if O.get('bird'):[add(fx,peep(.2),next(q[0] for q in WD if q[0]>=ST[O['line']]-.01 and q[2].startswith(w))+.1,1.) for w in('ONE','TWO','THREE')]
        tweets(t0+.03)
        if O.get('line') is not None:
            for w in('ONE','TWO','THREE'):add(fx,thump(.25,120),next(q[0] for q in WD if q[0]>=ST[O['line']]-.01 and q[2].startswith(w)),.7)
    elif n=='freeze':add(fx,rise(L),t0,.8);[add(fx,thump(.3,50),t0+j*.42,1.1) for j in range(int(L/.42)+1)]
    elif n=='launch':
        add(fx,thump(1.5,36),t0+.02,3.);add(fx,slam(),t0+.02,1.6);add(fx,crowd(2.4,1.2),t0,1);t=T(L*.62);add(fx,np.sin(6.283*np.cumsum(420+1900*(t/t[-1])**1.3)/sr)*(1-t/t[-1])**.7*.3,t0+.08,.9);add(fx,ding(96,1.),t0+L*.62+.05,.9);add(fx,ding(103,1.),t0+L*.62+.13,.6)
    elif n=='bump':add(fx,thump(.25,140),t0+.42,.9);add(fx,ding(79,.8),t0+.44,.5);add(fx,ding(84,.9),t0+.56,.45);add(fx,crowd(min(2.2,D-t0),.6),t0+.3,.8)
    elif n=='peek':[add(fx,peep(),t0+a,.9) for a in O.get('at',[.3])];[add(fx,rub(),t0+j*.3,.5) for j in range(int(L/.3))]
    elif n=='scream':add(fx,scream(L),t0,1.5);add(fx,rise(.4),t0,.6);add(fx,crowd(1.2,.6),t0+.2,1)
    elif n=='win':winner(t0);add(fx,crowd(min(3.,D-t0),1.1),t0-.1,1)
    elif n=='dizzy':tweets(t0+.05)
    if n in('talk','lie','dizzy','bump') and L>.5 and not O.get('tense'):moods.append((t0,t0+L))
if STORY: # warm music under the voice; drums only while they fight
    for a,b,bpm,bass,mel,g in globals().get('MUSIC') or json.load(open(f'episodes/{EP}_talk.json'))['music']:
        a,b=[ST[x] if isinstance(x,int) else D if x=='end' else x for x in(a,b)]
        if bpm:seq(a,b-.05,bpm,bass,mel,g)
        else:drum(a,b-.05,150,bass,g)
    for a,b in zip(SH,SH[1:]):
        if a[1]=='slip':[add(fx,squeak(.18,700,1200),a[0]+a[3].get('P',.95)*(j+.5),.5) for j in range(int((b[0]-a[0])/a[3].get('P',.95)))]
        if a[1]=='bump' and a[3].get('bg'):pass
else:
    A=(45,45,None,45,48,None,50,48);B=(45,None,None,45,48,None,43,None);C=(48,48,55,None,53,None,52,50);t=0
    W=next(s[0] for s in SH if s[1]=='win')
    for a0,b0 in moods+[(D,D)]:
        if a0-t>.25:drum(t,min(a0,D)-.02,156,C if t<=W<a0 else A,1.0)
        if b0>a0:drum(a0,b0-.02,104,B,.55)
        t=b0
