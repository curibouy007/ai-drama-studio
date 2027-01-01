# sound for brawl.py: made from the list of punches, cuts and effects
import json,re,subprocess,os
EP=os.environ['EP'];J_=json.loads(subprocess.run(['python3','brawl.py','list'],capture_output=True,text=True,check=True).stdout);EV,CUT,FXS=J_['EV'],J_['CUT'],J_['FXS']
_t=open(f'episodes/{EP}_words.js').read();ST=json.loads(re.search(r'const ST=(\[.*?\])',_t)[1]);EN=json.loads(re.search(r',EN=(\[.*?\])',_t)[1]);WD=json.loads(re.search(r'WORDS=(\[\[.*?\]\]);',_t)[1])
STORY=1 # the voice stays above the punches (soundend.py)
a,r=sf.read('nar.wav');x=resample_poly(a,2,1);x=sosfilt(butter(2,80,'high',fs=sr,output='sos'),x);add(vo,x/abs(x).max(),0,1.0)
_ad=add
def add(b,x,t,g=1,p=0):
    if t<D-.05:_ad(b,x,max(0,t),g,p)
fade=lambda x,d=.06:x*np.minimum(1,np.minimum(np.arange(len(x)),np.arange(len(x))[::-1])/(d*sr))
add(fx,crowd(D,.15),0,1)
for i,c in enumerate(CUT): # the air of every place
    e=CUT[i+1]['t'] if i+1<len(CUT) else D;d=e-c['t']+.05
    if c['ar']=='rooftop':add(fx,fade(bp(nz(d),1800,9000)),c['t'],.055)
    if c['ar']=='lava':add(fx,fade(lp(nz(d),160)),c['t'],.9);[add(fx,pop(120+90*rg.random()),c['t']+rg.random()*d,.35) for _ in range(int(d*5))]
    if c['ar']=='moon':t=T(d);add(fx,fade((np.sin(6.283*110*t)+np.sin(6.283*164.8*t)+.6*np.sin(6.283*220.6*t))*(.6+.4*np.sin(6.283*.7*t)),.1),c['t'],.05)
    if c['ar']=='ice':t=T(d);add(fx,fade(bp(nz(d),500,1500)*(.6+.4*np.sin(6.283*.5*t))),c['t'],.10)
    if c['ar']=='haunted':t=T(d);add(fx,fade(np.sin(6.283*np.cumsum(330+70*np.sin(6.283*.55*t))/sr)*(.5+.5*np.sin(6.283*.4*t))),c['t'],.05);add(fx,fade(lp(nz(d),300)),c['t'],.3)
    if c['ar']=='sea':add(fx,fade(lp(nz(d),240)),c['t'],.7);[add(fx,squeak(.09,300+300*rg.random(),700+500*rg.random()),c['t']+rg.random()*d,.16) for _ in range(int(d*5))]
    if c['ar']=='toys':[add(fx,ding(79+[0,4,7,12,7,4][j%6],.3),c['t']+j*.21,.05) for j in range(int(d/.21))]
    if c['whip']:add(fx,whoosh(.32,300,4200),c['t']-.16,1.5,-.5*c['whip'])
    if c['thru']:
        for k in(0,.17,.34):add(fx,bell(),c['t']+.03+k,.5)
        add(fx,whoosh(.6,200,1800),c['t'],1.3)
_a2=add
for i,e in enumerate(EV):
    k_=.42 if e.get('noh') else .55 if any(a_-.1<=e['t']<=b_ for a_,b_ in zip(ST,EN)) and not e.get('big') else 1. # the opening punches stay under the announcer
    add=lambda b,x,t,g=1,p=0,k_=k_:_a2(b,x,t,g*k_,p)
    t=e['t'];s=1 if e['who']=='A' else -1;K=e.get('slow',1);big=e.get('big',0)
    if K>1:add(fx,rise(.45*K**.5),t-.45*K**.5,1.1)
    if e['kind'] not in('laser','chick'):add(fx,whoosh(.17*K**.6,350,2800+300*(i%4)),t-.15*K**.6,1.2,-.5*s)
    if e['res']=='slip':add(fx,whoosh(.26,700,4200),t-.02,1.1,.5*s);add(fx,squeak(.13,900+90*(i%5),1500),t+.03,.16)
    elif e['res']=='block':add(fx,thump(.22,150),t,.9,.3*s);add(fx,pop(260),t,.5)
    else:
        f=[74,66,82,70][i%4];add(fx,thump(1.1 if big else .5,42 if big else f),t,2.3 if big else 1.35,.2*s);add(fx,slam(),t,1.2 if big else .5);add(fx,bp(nz(.09),1800,7500)*np.exp(-T(.09)*52),t,1.0)
        add(fx,crowd(1.7 if big else .7,.85 if big else .35),t+.03,1)
        if big:q=T(.9);add(fx,np.sin(6.283*np.cumsum(95*np.exp(-q*3.2)+28)/sr)*np.exp(-q*3.4),t,1.5);add(fx,boing(),t+.3*K**.5,.55)
add=lambda b,x,t,g=1,p=0:_a2(b,x,t,g*(.45 if t<ST[1]-.05 else 1.),p)
for k,a_,b_ in FXS:
    d=b_-a_
    if k=='flames':add(fx,fade(bp(nz(d),200,2600))*(.7+.3*np.sin(6.283*13*T(d))),a_,.8);add(fx,squeak(min(d,.8),500,1500),a_,.4)
    if k=='leaf' and d>1:[add(fx,ding(84+[0,4,7,11,7][j%5],.4),a_+j*.17,.14) for j in range(7)]
    if k=='stars':[add(fx,ding(86+3*(j%3),.3),a_+j*.16,.12) for j in range(int(d/.16))]
    if k=='twinkle':add(fx,ding(96,1.1),a_+.1,.7);add(fx,ding(103,1.),a_+.17,.5)
    if k=='laser':q=T(d);f_=np.where(q<.3,300+2200*(q/.3)**2,1500*np.exp(-(q-.3)*2.2)+240)+40*np.sin(6.283*47*q);p_=6.283*np.cumsum(f_)/sr;add(fx,fade(np.sign(np.sin(p_))*.35+np.sin(p_*.5)*.6,.02)*np.where(q<.3,.25+q,1.),a_,.62)
    if k=='vine' and d>.5:add(fx,squeak(.3,260,1300),a_,.6);add(fx,rub(),a_,1.);add(fx,rub(),a_+.12,1.)
    if k=='sugar':[add(fx,ding(91+[0,3,7,10,12][j%5],.25),a_+j*.075,.10) for j in range(int(d/.075))]
    if k=='sneeze':add(fx,bp(nz(.5),700,7000)*np.exp(-T(.5)*8),a_,2.2);add(fx,whoosh(.45,300,2600),a_,1.6);add(fx,thump(.4,80),a_,1.)
    if k=='sprout' and d<1.2:add(fx,pop(520),a_,.8);add(fx,squeak(.22,600,1500),a_+.03,.4)
    if k=='fuse':add(fx,fade(bp(nz(d),3500,11000))*(.6+.4*(rg.random(int(d*40)+2).repeat(1201)[:int(d*sr)])),a_,.22)
    if k=='boom':q=T(2.0);add(fx,lp(nz(2.0),900)*np.exp(-q*2.6),a_,4.2);add(fx,np.sin(6.283*np.cumsum(90*np.exp(-q*2.2)+24)/sr)*np.exp(-q*1.8),a_,3.);add(fx,bp(nz(.4),1500,9000)*np.exp(-T(.4)*12),a_,1.6);add(fx,crowd(2.,1.),a_+.4,1)
    if k=='chick':[add(fx,squeak(.10,2300,3300),a_+j*.17,.34) for j in range(max(1,min(6,int(d/.17))))]
    if k=='dust':add(fx,thump(.9,40),a_,2.);add(fx,slam(),a_,.8)
    if k=='confetti':add(fx,crowd(min(2.4,d),1.),a_,1);[add(fx,pop(420+130*j),a_+j*.09,.6) for j in range(4)]
for w in WD:
    if w[3]=='R' and w[2].strip('!') in('ONE','TWO','THREE') and w[0]>5 and not any(0<=w[0]-q[1]<.4 and q[2]=='ROUND' for q in WD):add(fx,thump(.35,105),w[0],1.1);add(fx,bell(.5),w[0],.22)
for a_,k in J_['SFX']:
    if k=='grow':q=T(1.0);add(fx,(np.sin(6.283*np.cumsum(55+190*q**1.6)/sr)+.5*bp(nz(1.0),90,500))*np.minimum(1,q*6)*(1-q)**.3,a_,1.7);add(fx,squeak(.9,260,900),a_,.4)
    if k=='pump':q=T(.24);f_=260+900*(q/.24)**1.4;add(fx,(np.sin(6.283*np.cumsum(f_)/sr)+.3*bp(nz(.24),600,3000))*np.minimum(1,q*40)*(1-q/.24)**.4,a_,.42)
    if k=='stomp':add(fx,thump(1.2,34),a_,2.6);add(fx,slam(),a_,1.)
    if k=='fly':q=T(1.1);add(fx,np.sin(6.283*np.cumsum(520+1500*(q/1.1)**1.5+60*np.sin(6.283*9*q))/sr)*np.minimum(1,q*14)*(1-q/1.1)**.8,a_,.32)
if J_.get('TIMER'):
    a_,z_,n_,_=J_['TIMER'][:4];s_=(z_-a_)/n_
    for j in range(int(n_)+1):add(fx,click(),a_+j*s_,1.2 if j<n_-3 else 2.);add(fx,ding(88 if j<n_-3 else 95,.12),a_+j*s_,.16 if j<n_-3 else .4)
# music: a drum line for every round, a little faster and higher each time
RD=[c['t'] for c in CUT if c['thru']]+[D]
drum(0,RD[0],168,[45,0,45,45,48,0,43,0],.8)
for i,(p,q) in enumerate(zip(RD,RD[1:])):drum(p+.5,q-.05,[148,158,140][i%3],[[45,0,45,0,48,45,0,43],[40,40,0,40,43,0,46,45],[50,0,57,0,53,0,57,55]][i%3],.62)
