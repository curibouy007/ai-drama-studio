# THE FIGHT ENGINE (from fight 10): 3D rings with a camera that swings round, a referee, real combinations, slips, slow motion.
# The fight is written in stories/EP.py as punches and moves with times; talk in episodes/EP_talk.json. python3 brawl.py list | still 0.5,1.2 | sheet [every s] [from] [to] | film a b out
from engine import *
import engine,functools
from collections import OrderedDict
LAY.update({k:np.load(f'lay/ref/{k}.npy') for k in('R','R1','R2')})
_g={'np':np};exec(open('rigs/n04.py').read(),_g);F['R']=_g['F']['B'];CLOTH_['R']=_g['CLOTH_']['B']
def _prep(k):
    L=LAY[k]
    if 'lidp' in F[k]:_x,_y=F[k]['lidp'];_c=L[_y-3:_y+4,_x-5:_x+6,:3].reshape(-1,3).astype(float).mean(0);F[k]['lid']=tuple(_c*.93);F[k]['lid2']=tuple(np.minimum(255,_c*1.12))
    for g in(k+'1',k+'2'):_w=LAY[g][...,3]>128;_ys,_xs=np.where(_w);GC[g]=(float(_xs.min()+_xs.max())/2,float(_ys.min()+_ys.max())/2-15)
    _m=np.zeros(L.shape[:2],np.uint8)
    for _ex,_et,_eb in F[k]['eyes']:cv2.fillPoly(_m,[np.array(list(zip(_ex,_et))+list(zip(_ex,_eb))[::-1],np.int32)],255)
    _d=cv2.dilate(_m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)));_i=cv2.inpaint(L[...,:3],_d,9,cv2.INPAINT_TELEA);_i=cv2.GaussianBlur(np.maximum(_i,(np.array(F[k]['lid'])*.97).astype(np.uint8)),(0,0),6);_w=cv2.GaussianBlur(cv2.dilate(_m,np.ones((15,15))).astype(np.float32),(0,0),3.2)/255;SHUT[k]=np.dstack([_i,(_w*255).astype(np.uint8)])
_prep('R')
exec(open('fxlib.py').read())
_s=np.zeros((160,200,3),np.float32);_s[:]=238;_s[:,(np.arange(200)//25)%2==0]=34;TX['R']=cv2.GaussianBlur(_s,(0,0),1.2)
s_=lambda n:ST[n];e_=lambda n:EN[n]
def wt(n,w):return next(x[0] for x in WORDS if x[0]>=ST[n]-.01 and x[2].startswith(w))
SG={'A':1,'B':-1,'R':-1};OP={'A':'B','B':'A'};FC={k:F[k]['face'][:2] for k in F}
SHOU={'A2':(GC['A2'][0]+3,GC['A2'][1]+85),'A1':(GC['A1'][0]-72,GC['A1'][1]+88),'B1':(GC['B1'][0]-22,GC['B1'][1]+85),'B2':(GC['B2'][0]+75,GC['B2'][1]+82),'R1':(GC['R1'][0]-10,GC['R1'][1]+120),'R2':(GC['R2'][0]+95,GC['R2'][1]+60)};SHOU.update(globals().get('SHO',{}));STR=globals().get('STR',{})
D=EN[-1]+.4;EV=[];MV={'A':{},'B':{},'R':{}};FACE={'A':[],'B':[],'R':[]};CUT=[];TXT=[];FXS=[];RF=[]
# --- words for the story file
def P_(t,who,kind='jab',res='hit',**o):EV.append(dict(t=t,who=who,kind=kind,res=res,**o)) # t = the moment of contact; kind jab cross hook upper body; res hit block slip; big=1 slow=4 dmg=.1 word='BAM!'
def mv(who,ch,*kv):MV[who].setdefault(ch,[]).extend(kv) # channels x y rr s z lean knee: (time,value) pairs, smooth between them
def face(who,t0,t1,m):FACE[who].append((t0,t1,m)) # mad afraid glee dizzy out bored smug pain wide
def cut(t,ar,cam,yaw=(0,0),roll=(0,0),**o):CUT.append(dict(t=t,ar=ar,cam=cam,yaw=yaw,roll=roll,**o)) # cam = (x,y,zoom) at start and end; who=['R','B','A'] drawn from back to front; ease, thru=1 (dive through the ropes), whip=1/-1 (whip pan in)
def txt(t0,t1,s,y,sz,col='#ffd23e'):TXT.append((t0,t1,s,y,sz,col))
def fx(kind,t0,t1,**o):FXS.append((kind,t0,t1,o)) # flames, leaf, trail
def ref(t,x,z=-1.1):RF.append((t,x,z)) # where the referee stands: x in metres from the middle, z behind the fighters
exec(open(f'stories/{EP}.py').read())
CUT.sort(key=lambda c:c['t']);EV.sort(key=lambda e:e['t'])
for i,c in enumerate(CUT):c['end']=CUT[i+1]['t'] if i+1<len(CUT) else D
if __name__=='__main__' and sys.argv[1]=='list':print(json.dumps(dict(D=D,EV=EV,CUT=[dict(t=c['t'],ar=c['ar'],whip=c.get('whip',0),thru=c.get('thru',0),slow=c.get('slow',0)) for c in CUT],FXS=[(a,b,c) for a,b,c,_ in FXS],TXT=[x[:3] for x in TXT],BELL=globals().get('BELL',[]),SFX=globals().get('SFX',[]),TIMER=globals().get('TIMER'))));sys.exit()
def kf(l,t,d=0.):
    if not l:return d
    if t<=l[0][0]:return l[0][1]
    for (a,u),(b,v) in zip(l,l[1:]):
        if t<b:return mix(u,v,float(ss(a,b,t)))
    return l[-1][1]
for w in MV:
    for ch in MV[w]:MV[w][ch].sort(key=lambda q:q[0])
AR={}
CACHE=OrderedDict()
def plate(ar,yaw):
    u=float(np.clip((yaw+30)*4,0,240));i=int(round(u));k=(ar,i)
    if k not in CACHE:
        CACHE[k]=cv2.imread(f'lay/arena/{ar}/{i:03d}.jpg')
        if len(CACHE)>40:CACHE.popitem(last=False)
    return CACHE[k],(u-i)/4
FRONT={}
def front(ar):
    if ar not in FRONT:q=cv2.imread(f'lay/arena/{ar}/front.png',-1).astype(np.float32);q=cv2.GaussianBlur(q,(0,0),3);FRONT[ar]=q
    return FRONT[ar]
TINT={'rooftop':(1.05,.95,1.0),'lava':(.84,.95,1.07),'moon':(1.10,1.02,.95),'ice':(1.09,1.02,.95),'candy':(1.03,1.0,1.03),'haunted':(1.08,1.0,.93),'sea':(1.12,1.03,.88),'toys':(1.03,.98,1.02)};RIM={'rooftop':((190,80,255),(255,215,60)),'lava':((40,130,255),(40,150,255)),'moon':((255,240,110),(255,110,160)),'ice':((200,255,110),(255,190,120)),'candy':((210,130,255),(255,215,120)),'haunted':((150,255,80),(60,150,255)),'sea':((255,240,120),(190,150,255)),'toys':((90,190,255),(255,150,130))}
tint=lambda a:TINT.get(a,(1,1,1));rim=lambda a:RIM.get(a,((255,220,160),(255,200,200)))
def reach(k,w,gn,kind,x,y): # how far the glove travels to the other one's face (or belly)
    v=OP[k];sg=SG[k];gx,gy=GC[gn];t=_T[0];gr=lambda q:kf(MV[q].get('grow'),t,1.);ga,gv=gr(k),gr(v);fa,fv=F[k]['foot'][0],F[v]['foot'][0]
    xw=fv+(FC[v][0]-fv)*gv+X_(v)*800;yw=1862-(1862-FC[v][1]-30-(330 if kind=='body' else 95 if kind=='upper' else 0))*gv-kf(MV[v].get('y'),t)*800 # the target in the ring
    return fa+(xw-fa-X_(k)*800)/ga-sg*96-gx,1862-(1862-yw-kf(MV[k].get('y'),t)*800)/ga-gy
_T=[0.]
def X_(k):return kf(MV[k].get('x'),_T[0])
FRESH=[-9.]
exec(open('fxmore.py').read())
def gsize(k,t): # how big the gloves are now (they pop a little over and back)
    v=1.
    for a,n in GROW[k]:
        if t>=a:q=cl((t-a)/.20);v=v+(n-v)*float(back(q))
    return v
def pose(k,t,arms):
    _T[0]=t;i='ABR'.index(k);s=SG[k];b=t*7.4+i*1.9
    p=dict(t=t,br=.0065*S(t*3.4+i),sh=.014*S(t*2.1+i*2),rot=.03*S(t*2.6+.6+i),hy=3*S(t*3.4+i),lag=S(t*2.2+i),mouth=talk(k,t),lid=lid(t,BL.get(k,[])),brow=.15*S(t*2.3+i),ang=.5 if k!='R' else .1,knee=(16 if k!='R' else 5)*abs(S(b)),hip=(13 if k!='R' else 5)*s*S(b),turn=.35*S(b*.5) if k!='R' else 0)
    if k in WING:p['wing']=(.9 if kf(MV[k].get('y'),t)>.03 else .35)*S(t*(46 if kf(MV[k].get('y'),t)>.03 else 9));p['wingc']=WING[k]
    r1=S(t*8.3+i);g={k+'1':dict(x=6*S(t*8.1+i),y=9*r1,r=.05*S(t*7+i)),k+'2':dict(x=6*S(t*7.7+2+i),y=9*S(t*8.3+3+i),r=.05*S(t*7.3+2+i))}
    dx=0.;dy=0.;rr=kf(MV[k].get('rr'),t);p['sh']+=kf(MV[k].get('lean'),t);p['knee']+=kf(MV[k].get('knee'),t)
    if p['mouth'][0]>.05:p['brow']+=.4*env(t);p['rot']+=.04*S(t*6)*env(t)
    if k in STR and k!='R':g[k+'2']['x']+=STR[k][0];g[k+'2']['y']+=STR[k][1]
    fl=0.
    for e in EV:
        K_=e.get('slow',1);a=(t-e['t'])/K_
        if not -.34<a<.95 or e['t']<FRESH[0]:continue
        kd=e['kind'];big=e.get('big',0)
        if e['who']==k and kd=='chick':pass
        elif e['who']==k and kd=='laser':
            p['ang']=1.;p['brow']=-.5;p['lid']=0;w_=ss(-.3,-.05,a)*(1-ss(.1,.4,a));p['rot']+=.10*s*w_-.05*s*S(t*60)*w_;p['sh']-=.04*s*w_;p['mouth']=(.7*w_,-.6) if p['mouth'][0]<.1 else p['mouth']
        elif e['who']==k:
            gn=k+('2' if (kd in('jab','upper') if k=='A' else kd in('cross','hook')) else '1') if 'g' not in e else k+e['g']
            an=ss(-.30,-.10,a)*(1-ss(-.10,-.03,a));w=ss(-.105,0,a)**1.4*(1-ss(.07,.27,a));tx,ty=reach(k,w,gn,kd,0,0)
            if e['res']=='slip':w*=1.0;tx-=30*s
            u=float(w);arc=S(np.pi*cl(u))*0
            hx,hy={'hook':(0,-70),'upper':(-40*s,170),'body':(0,40)}.get(kd,(0,0));q=4*u*(1-u)
            base=g[gn];g[gn]=dict(x=mix(base['x'],tx,u)+hx*q-an*s*60*(1+big),y=mix(base['y'],ty,u)+hy*q+an*(150 if kd=='upper' else 24)*(1+.4*big),r=s*({'hook':.9,'upper':-.55}.get(kd,.45 if gn[1]=='2' else .3))*u-an*.25*s,s=1+.16*u+(.12 if big else 0)*u,bl=1. if -.09<a<-.005 or .1<a<.2 else 0.)
            if u>.03:arms.append((gn,u))
            p['sh']+=s*(.12*u-.07*an);p['rot']+=s*(.07*u-.06*an);p['hip']+=s*52*u-26*s*an;p['turn']+=.9*u;p['knee']+=34*an+(20*u if kd!='upper' else -10*u);dx+=s*(.05*u-.03*an)*(1.5 if big else 1);dy+=.05*u*(kd=='upper');p['ang']=1.;p['brow']=-.4
            if p['mouth'][0]<.05:p['mouth']=(.55*max(u,an*.6),-.6)
        elif e['res']=='hit':
            c_=ss(-.012,.03,a)*(1-ss(.16,.42,a));lg=ss(0,.16,a)*(1-ss(.3,.9,a));m=1.9 if big else 1.;wob=np.exp(-max(a-.1,0)*6)*S(max(a-.1,0)*34)*(a>.1);d=-s
            px=FC[k][0]+96*s;py=FC[k][1]+(30 if kd!='body' else 330)
            if kd=='body':p['br']-=.05*c_;p['hip']+=d*70*c_;p['hy']+=26*lg;p['sq']=(.6*c_,px,py,d)
            elif kd=='upper':p['rot']+=d*.30*m*lg*.7;p['hy']-=62*m*.7*lg;dy+=.05*m*lg;p['sq']=(c_+wob*.25,px-20*s,py+70,d)
            else:p['rot']+=d*(.17*m*lg+.06*wob);p['hx']=p.get('hx',0)+d*48*m*.8*lg;p['sq']=(c_+wob*.3,px,py,d)
            p['lag']-=3.4*d*c_*1.2;p['sh']+=d*.09*m*lg;dx+=d*.05*m*lg;p['hurt']=max(p.get('hurt',0),float(cl(c_+lg)));p['brow']=1.;p['ang']=-.9;p['knee']+=22*lg
            if a>-.012 and a<.42+.2*big:p['shut']=1.;p['lid']=0
            if a>-.02 and p['mouth'][0]<.4:p['mouth']=(.6*float(max(c_,lg*.8)),.5)
        elif e['res']=='block':
            c_=ss(-.16,-.02,a)*(1-ss(.14,.35,a));n_=ss(-.01,.02,a)*(1-ss(.05,.25,a))
            for m_,o in g.items():o['y']-=(105+(20 if m_[1]=='1' else -10))*c_;o['x']+=s*(18 if m_[1]=='1' else 34)*c_*(1 if k=='A' else 1)-s*22*n_
            p['shut']=1. if n_>.3 else p.get('shut',0);p['hurt']=.6*c_;p['sh']-=s*.05*n_;dx-=s*.03*n_
        elif e['res']=='slip':
            c_=ss(-.24,-.04,a)*(1-ss(.12,.36,a));vr=e.get('v',0)
            if vr==0:p['sh']-=s*.17*c_;p['rot']-=s*.10*c_;p['knee']+=26*c_
            elif vr==1:p['br']-=.20*c_;p['rot']+=.06*c_*s;p['knee']+=40*c_
            else:p['sh']+=s*.05*c_;dx-=s*.17*c_;p['rot']-=s*.06*c_
            p['lid']=max(p['lid'],.3*c_);p['brow']=-.1;fl=max(fl,float(c_))
    m=next((m for a,b_,m in FACE[k] if a<=t<b_),'')
    if m=='mad':p.update(ang=1.,brow=-.5)
    if m=='afraid':p.update(ang=-1.2,brow=1.3,hurt=max(.85,p.get('hurt',0)),lid=0);p['hx']=p.get('hx',0)+4*S(t*38)
    if m in('smug','glee') and 'smile' in F[k]:p['hurt']=-F[k]['smile']
    if m=='smug':p.update(ang=.6,lid=max(p['lid'],.26),brow=.5)
    if m=='glee':p.update(brow=1.,lid=0,ang=.1)
    if m=='wide':p.update(brow=1.25,lid=0,ang=-.5)
    if m=='bored':p.update(lid=.45,brow=.4)
    if m=='dizzy':p.update(rot=p['rot']+.13*S(t*3.4),hx=12*S(t*3.4),lid=tuple(cl(.45+.18*S(t*4+1.5*i)) for i in range(3)),brow=.7,ang=-.6,hurt=.7);[o.update(y=o['y']+40) for o in g.values()]
    if m=='pain':p.update(brow=1.1,ang=-1.1,hurt=1.,shut=1.)
    if m=='out':p.update(shut=1.,sleep=1,brow=.6,ang=-.5,lid=0,hurt=.3,knee=0,hip=0);p['mouth']=p['mouth'] if p['mouth'][0]>.05 else (.25,.3)
    up=kf(MV[k].get('arm'),t) # an arm goes up (referee: count, chop; winner)
    if up:
        for gn,hx_,hy_ in(((k+'2',175,-540),) if k=='R' else ((k+'2',10*s,-380),(k+'1',-60*s,-430))):
            if gn=='A2' and 'A' in STR:hy_=-350
            if k in globals().get('ARMUP',{}):hx_,hy_=ARMUP[k][gn[1]]
            g[gn].update(x=g[gn]['x']+hx_*up,y=g[gn]['y']+hy_*up,r=g[gn]['r']+(.5 if k=='R' else .3*s)*up);arms.append((gn,abs(up)))
    gw=kf(MV[k].get('grow'),t,1.)
    if k in globals().get('GROW',{}):
        gs=gsize(k,t)
        for m in g:
            u_=next((u for a,u in arms if a==m),0.);h_=(gs-1)*(1-u_);one=m[1]=='1';h_=min(h_,2.9);sm=1+(gs-1)*(.62 if one and gs<4 else 1) # one glove high in front, the other low: never side by side
            g[m]['s']=g[m].get('s',1)*sm;g[m]['x']+=s*(118 if one else -46)*h_;g[m]['y']+=(-74 if one else 168)*h_+(7*S(t*9+2*one)*h_ if gs>2 else 0);g[m]['r']=g[m].get('r',0)+s*(.16 if one else -.05)*h_*(-1)
    gw=kf(MV[k].get('grow'),t,1.)
    return p,g,dx*gw+X_(k),dy+kf(MV[k].get('y'),t)+1.0475*(gw-1),rr,kf(MV[k].get('s'),t,1.)*gw,kf(MV[k].get('z'),t),fl
def cam(t):
    c=CUT[max(i for i,c in enumerate(CUT) if t>=c['t'])] if t>=CUT[0]['t'] else CUT[0];u=float(cl((t-c['t'])/max(.05,c['end']-c['t'])));E=c.get('ease','io');v={'io':float(ss(0,1,u)),'out':1-(1-u)**3,'in':u**2.4,'lin':u}[E];a,b=c['cam'];return c,u,v,[mix(x,y,v) for x,y in zip(a,b)],mix(*c['yaw'],v if E!='io' else u),mix(*c['roll'],v)
def rp(k,t):
    if k!='R' or not RF:return 0.,0.
    return kf([(a,b) for a,b,_ in RF],t),kf([(a,c) for a,_,c in RF],t)
def proj(x,z,yaw):a=np.radians(yaw);xc=x*C(a)-z*S(a);d=max(.7,3.5-(x*S(a)+z*C(a)));return 576+800*3.5*xc/d,3.5/d
_CH=[]
for i_,(a_,b_,who) in enumerate(zip(ST,EN,WHO)): # short phrases as subtitles
    if who=='ann':continue
    ws=[list(w) for w in WORDS if a_-.01<=w[0]<b_];raw=json.load(open(f'episodes/{EP}_talk.json'))['lines'][i_][1].split();cur=[]
    for w,r_ in zip(ws,raw):
        cur.append(w)
        if r_[-1] in '!?.':
            ln=lambda q:sum(len(x[2])+1 for x in q)-1
            if cur[0][2]!='ROUND':
                if ln(cur)>23:k=min(range(1,len(cur)),key=lambda k:abs(ln(cur[:k])-ln(cur)/2));_CH+=[cur[:k],cur[k:]]
                else:_CH.append(cur)
            cur=[]
def phrase(o,t):
    c_=next((c_ for c_ in _CH if c_[0][0]-.02<=t<c_[-1][1]+.08),None)
    if not c_:return o
    s=' '.join(x[2] for x in c_);sz=100
    while sz>50 and ImageFont.truetype('bungee.ttf',sz).getlength(s)>960:sz-=4
    sz=int(sz*(.86+.14*float(back(cl((t-c_[0][0]+.02)/.1)))));f=FT.setdefault(sz,ImageFont.truetype('bungee.ttf',sz));im=Image.fromarray(o.clip(0,255).astype(np.uint8)[...,::-1]);d=ImageDraw.Draw(im);x=540-f.getlength(s)/2
    for w in c_:d.text((x,1470),w[2],font=f,fill=CAP[w[3]] if t>=w[0]-.02 else '#ffffff',anchor='lm',stroke_width=int(sz*.13),stroke_fill='#110c18');x+=f.getlength(w[2]+' ')
    return np.asarray(im)[...,::-1].astype(np.float32)
CAP.setdefault('R','#ff6a5a')
def hp(t):
    h={'A':1.,'B':1.}
    for e in EV:
        if e['res']=='hit' and 'noh' not in e:v=OP[e['who']];h[v]=h[v]-e.get('dmg',.05)*float(ss(0,.18,t-e['t']))
    for tt,k,v in globals().get('HEAL',[]):h[k]+=v*float(ss(0,.4,t-tt))
    return max(0,h['A']),max(0,h['B'])
def bars(o,t):
    q=o.clip(0,255).astype(np.uint8).copy();h=hp(t);y=196
    for i,(v,col) in enumerate(((h[0],CA),(h[1],CB))):
        x0=48 if i==0 else 560;w=472;cv2.rectangle(q,(x0-7,y-7),(x0+w+7,y+41),(20,12,18),-1,cv2.LINE_AA);cv2.rectangle(q,(x0,y),(x0+w,y+34),(74,58,66),-1)
        if v>.01:k=int(w*v);xa=x0+w-k if i else x0;cc=col if v>.3 else (60,60+int(140*abs(S(t*7))),255);cv2.rectangle(q,(xa,y),(xa+k,y+34),cc,-1);cv2.rectangle(q,(xa+5,y+5),(xa+max(6,k-5),y+11),tuple(int(min(255,z*.6+110)) for z in cc),-1)
    return text(text(q.astype(np.float32),NA,284,160,40,'#ffffff'),NB,796,160,40,'#ffffff')
hh=(np.arange(H//2,dtype=np.float32)*2+1);hu,hv=np.meshgrid(np.arange(W//2,dtype=np.float32)*2+1,hh)
def weather(o,ar,t,z,yaw):
    q=np.zeros((H//2,W//2,3),np.float32)
    if ar=='rooftop': # rain: slanted streaks at three depths
        for i in range(150):
            d=.5+rnd(i*3)*1.1;x=((rnd(i)*1500+t*170*d+yaw*20*d)%1500)/2-60;y=((rnd(i*7)*2300+t*2500*d)%2300)/2-100;L=26*d;cv2.line(q,(int(x),int(y)),(int(x+L*.10),int(y+L)),(120*d,96*d,84*d),1 if d<1.2 else 2,cv2.LINE_AA)
    elif ar=='lava':
        for i in range(80):
            d=.4+rnd(i*3)*1.2;x=((rnd(i)*1400+60*S(t*1.7+i)-yaw*16*d)%1400)/2-60;y=(2100-(rnd(i*7)*2200+t*(150+260*d))%2200)/2;r=.8+3.*rnd(i*5)**2*d;b=.6+.4*S(t*9+i*3);cv2.circle(q,(int(x),int(y)),max(1,int(r)),(30*b,130*b,255*b),-1,cv2.LINE_AA)
        q+=cv2.GaussianBlur(q,(0,0),5)*1.6
    elif ar=='moon':
        for i in range(46):
            d=.4+rnd(i*3);x=((rnd(i)*1300+30*S(t*.5+i)-yaw*18*d)%1300)/2-40;y=((rnd(i*7)*2100-t*26*d)%2100)/2;cv2.circle(q,(int(x),int(y)),1+int(3*rnd(i*5)**2),(190,180,170),-1,cv2.LINE_AA)
        q=cv2.GaussianBlur(q,(0,0),1.1)
    elif ar=='ice': # snow
        for i in range(120):
            d=.4+rnd(i*3)*1.3;x=((rnd(i)*1400+90*S(t*.9+i)+yaw*18*d)%1400)/2-60;y=((rnd(i*7)*2100+t*260*d)%2100)/2-20;cv2.circle(q,(int(x),int(y)),max(1,int(3.2*d*(.4+rnd(i*5)))),(200*d,195*d,185*d),-1,cv2.LINE_AA)
        q=cv2.GaussianBlur(q,(0,0),1.2)
    elif ar=='candy': # sugar glitter
        for i in range(60):
            d=.4+rnd(i*3);x=((rnd(i)*1300+40*S(t*1.1+i)-yaw*16*d)%1300)/2-40;y=((rnd(i*7)*2100+t*70*d)%2100)/2;b=max(0,S(t*5+i*2));c_=[(160,120,255),(255,210,120),(120,230,255)][i%3];cv2.circle(q,(int(x),int(y)),1+int(3*rnd(i*5)),tuple(v*b for v in c_),-1,cv2.LINE_AA)
        q=cv2.GaussianBlur(q,(0,0),1.)
    elif ar=='haunted': # green mist on the floor and fireflies
        for i in range(34):
            x=((rnd(i)*1300+80*S(t*.8+i)-yaw*16)%1300)/2-40;y=(500+1100*rnd(i*7)+60*S(t*1.1+i*2))/2;b=max(0,S(t*2.2+i*3));cv2.circle(q,(int(x),int(y)),2,(90*b,255*b,170*b),-1,cv2.LINE_AA)
        q=q+cv2.GaussianBlur(q,(0,0),7)*3;m_=np.exp(-((hv-1700)/230)**2)*(.5+.5*S(hu*.006+t*.8)*S(hu*.0023-t*.5));q+=m_[...,None]*np.array([70,110,60.])
    elif ar=='sea': # bubbles go up, light moves
        for i in range(70):
            d=.4+rnd(i*3)*1.2;x=((rnd(i)*1400+50*S(t*2+i)-yaw*16*d)%1400)/2-60;y=(2100-(rnd(i*7)*2200+t*(190+280*d))%2200)/2;r=int(1+9*rnd(i*5)**2*d);cv2.circle(q,(int(x),int(y)),r,(170,150,110),1,cv2.LINE_AA);cv2.circle(q,(int(x-r*.35),int(y-r*.35)),max(1,r//4),(255,255,240),-1,cv2.LINE_AA)
        q+=(np.exp(-hv/900)*(.5+.5*S(hu*.013+hv*.004+t*.7)*S(hu*.021-t*.5)))[...,None]*np.array([70,62,30.])
    elif ar=='toys': # little stars drift in lamp light
        for i in range(46):
            d=.4+rnd(i*3);x=((rnd(i)*1300+40*S(t*.7+i)-yaw*16*d)%1300)/2-40;y=((rnd(i*7)*2100+t*46*d)%2100)/2;b=max(0,S(t*3+i*2));cv2.circle(q,(int(x),int(y)),1+int(3*rnd(i*5)),(110*b,190*b,235*b),-1,cv2.LINE_AA)
        q=cv2.GaussianBlur(q,(0,0),1.)
    else:return o
    return o+cv2.resize(q,(W,H))
def leaf(o,x,y,sz,an): # the leaf of Lil Twig
    u=o.clip(0,255).astype(np.uint8).copy();n=22;tt=np.linspace(0,np.pi,n);L=np.stack([-C(tt),-.42*S(tt)**.8],1);L2=np.stack([C(tt),.42*S(tt)**.8],1);R_=np.array([[C(an),-S(an)],[S(an),C(an)]]);f=lambda q:((q@R_.T*sz+[x,y])*16).astype(np.int32)
    cv2.fillPoly(u,[f(np.vstack([L,L2]))],(58,170,92),cv2.LINE_AA,4);cv2.fillPoly(u,[f(np.vstack([L,[[1,0],[-1,0]]]))],(80,205,130),cv2.LINE_AA,4);cv2.polylines(u,[f(np.vstack([L,L2]))],True,(26,84,40),max(2,int(sz*.05)),cv2.LINE_AA,4);cv2.polylines(u,[f(np.array([[-1.35,.04],[.8,0]]))],False,(30,96,52),max(2,int(sz*.07)),cv2.LINE_AA,4)
    for a in(-.5,-.1,.3):
        for s in(-1,1):cv2.polylines(u,[f(np.array([[a,0],[a+.24,.24*s]]))],False,(40,120,64),max(1,int(sz*.035)),cv2.LINE_AA,4)
    return u.astype(np.float32)
def flame(o,x,y,sz,t,dr=1):
    q=np.zeros((H//4,W//4,3),np.float32)
    for i in range(26):
        u=(t*2.6+rnd(i))%1;r=sz*(1-u)*(.5+.5*rnd(i*3));xx=x+(rnd(i*7)-.5)*sz*1.1+18*S(t*20+i);yy=y+u*sz*4.2*dr;cv2.circle(q,(int(xx/4),int(yy/4)),max(1,int(r/4)),(20+150*(1-u)**4,60+190*(1-u),255),-1,cv2.LINE_AA)
    q=cv2.GaussianBlur(q,(0,0),max(1.5,sz/40));return 255-(255-o.clip(0,255))*(1-(cv2.resize(q,(W,H))/255*1.15).clip(0,1))
def laser(o,x0,y0,x1,y1,w,fi,col,z): # w = 0..1 charging, then 1..2 firing
    r=np.hypot(uu-x0,vv-y0);c_=np.array(col,np.float32)
    if w<1:return o+(np.exp(-(r/(26*z*(.3+w)))**2)*300+np.exp(-(r/(95*z*w+1))**2)*150*w)[...,None]*(c_/255*.7+.3)
    k=float(cl((w-1)/.08))*(1-float(ss(.75,1,w-1)));dx,dy=x1-x0,y1-y0;L=np.hypot(dx,dy)+1;u=((uu-x0)*dx+(vv-y0)*dy)/L;v=np.abs(-(uu-x0)*dy+(vv-y0)*dx)/L;m=ss(-4,10,u);wb=(17+5*S(fi*2.7)+4*S(u*.05-fi*1.9))*z*k+.5
    return o+((np.exp(-(v/wb)**4)*330)[...,None]+(np.exp(-(v/(wb*3.4))**2)*230)[...,None]*c_/255+(np.exp(-(v/(wb*9))**2)*70)[...,None]*c_/255)*(m*k)[...,None]+(np.exp(-(r/(70*z))**2)*260*k)[...,None]*(c_/255*.6+.4)
def spark(o,a,x,y,sz,col,n=1): # the flash where the glove lands: a star, a ring, flying sparks
    if not 0<=a<.4:return o
    dx,dy=uu-x,vv-y;r=np.hypot(dx,dy);th=np.arctan2(dy,dx);k=cl(1-a/.13);R0=sz*(.5+1.2*ss(0,.1,a));st=cl((R0*(.45+.55*np.abs(S(th*4.5+n))**3)-r)/10)*k;ring_=np.exp(-((r-sz*(.5+7*a))/(13+30*a))**2)*cl(1-a/.32);o=mix(o,np.array([235.,252,255]),st[...,None]);o=o+(ring_*190)[...,None]*np.array(col)/255.;u=np.zeros((H//2,W//2,3),np.float32)
    for i in range(18):an=rnd(i*3+n)*6.283;v=sz*(3.+6*rnd(i*7+n));q0=(1-np.exp(-a*7))/7;q1=(1-np.exp(-max(0,a-.03)*7))/7;cv2.line(u,(int((x+C(an)*v*q1)/2),int((y+S(an)*v*q1)/2)),(int((x+C(an)*v*q0)/2),int((y+S(an)*v*q0)/2)),tuple(float(c*(1-a/.4)) for c in col),3,cv2.LINE_AA)
    return o+cv2.resize(u,(W,H))*1.3
def warp(o,a,x,y,pw): # a big hit bends the whole picture outwards like a drop in water
    if not 0<=a<.42:return o
    dx,dy=uu-x,vv-y;r=np.hypot(dx,dy)+1;d=pw*np.exp(-((r-a*3600)/130)**2)*(1-a/.42);return cv2.remap(o.astype(np.float32),(uu-.5-dx/r*d).astype(np.float32),(vv-.5-dy/r*d).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def figure(o,k,t,X,Y,c,yaw,z,ar,info):
    arms=[];p,g,wx,wy,rr,sc,wz,fl=pose(k,t,arms);rx_,rz=rp(k,t);wx+=rx_;wz+=rz
    WY=wy;f=F[k];fx0,fy0=f['foot'];root=(576 if k=='R' else fx0);root=870 if k=='R' else fx0;px,s=proj((0 if k=='R' else (fx0-576)/800)+wx,wz,yaw);s*=sc
    if 'only' in c:pass
    lx=(X-px)/s;ly=(Y-1024)/s+1024/1.+wy*800;piv=1150 if (kf(MV[k].get('piv'),t)) else fy0
    if sc!=1:ly=(Y-1024+wy*800*s/sc)/s+1024
    if rr:lx,ly=rot(lx,ly,0,piv,rr)
    X_l=lx+root;q,rx,ry=body(o,k,X_l,ly,p);q=paint(q,k,t,0,rx,ry);tn=np.array(tint(ar),np.float32);zz=z*s;G=[]
    for m in g:
        gq=paint(glove(o,m,rx,ry,g[m]),k,t,1,rx,ry)
        if g[m].get('bl'):gq=cv2.blur(gq,(int(38*zz)|1,int(9*zz)|1))
        G.append((m,gq))
    am={a:u for a,u in arms}
    for m,gq in G: # soft shadow of the glove on the clothes
        if m in am:continue
        sd=cv2.GaussianBlur(cv2.resize(gq[...,3],(W//4,H//4)),(0,0),max(1.,5*zz/1.7));sd=cv2.warpAffine(cv2.resize(sd,(W,H)),np.float32([[1,0,6*zz],[0,1,15*zz]]),(W,H));q[...,:3]*=(1-.40*sd/255)[...,None]
    al=cv2.resize(q[...,3],(W//2,H//2));e=max(1.5,3.2*zz);col=rim(ar)
    for sg,cc in((1,col[0]),(-1,col[1])): # coloured light of the place on both edges
        sh=cv2.warpAffine(al,np.float32([[1,0,sg*e],[0,1,e*.5]]),(W//2,H//2));r_=cv2.GaussianBlur(np.maximum(0,al-sh),(0,0),max(.8,e*.42));q[...,:3]+=cv2.resize(r_,(W,H))[...,None]/255*np.array(cc,np.float32)*.62*(q[...,3:]/255)
    q[...,:3]*=tn
    if fl>.15: # she already moved: pictures of her stay behind
        for j,(ofs,aa) in enumerate(((70,.34),(140,.18))):
            gh=cv2.warpAffine(q,np.float32([[1,0,SG[k]*ofs*zz*fl],[0,1,0]]),(W,H));gh[...,:3]=(gh[...,:3]*.45+np.array([255,120,190])*.55*(gh[...,3:]/255))*aa*fl;gh[...,3]*=aa*fl;o=over(o,gh)
    if k=='R' and wz<-.5:q[...,:3]=cv2.GaussianBlur(q[...,:3],(0,0),1.2)
    # shadow on the floor
    gw=kf(MV[k].get('grow'),t,1.)
    if abs(sc-gw)<1e-6:
        wy=wy-1.0475*(gw-1);gy=1024+(1862-1024)*(3.5/(3.5-wz*C(np.radians(yaw))));w=(1-.6*min(1,max(0,wy)/.6));lie=min(1,abs(rr)/1.3);mx=px-SG[k]*560*lie*s if k!='R' else px;o*=(1-.55*w*np.exp(-((X-mx)/((210+420*lie)*s))**2-((Y-gy+8)/(30*s))**2))[...,None]
    o=over(o,q)
    for m,gq in G:
        if m in am and am[m]>.03:
            u=am[m];x0,y0=SHOU[m];x1=GC[m][0]+g[m]['x'];y1=GC[m][1]+g[m]['y'];up=kf(MV[k].get('arm'),t)>.05;ex,ey=(0,95) if up else (-34*SG[k]*u,mix(95,30,u));o=sleeve(o,rx,ry,(x0,y0),(x1+ex,y1+ey),68,50,k,(26 if not up else 12*SG[k]))
    for m,gq in G:gq[...,:3]*=tn;o=over(o,gq)
    info[k]=(px,s,root,rr,piv,WY,sc);return o
def frame(fi):
    t=fi/30;c,u,v,(cx,cy,z),yaw,roll=cam(t);ar=c['ar'];q=t-c['t'];sh=0.;zk=1;tw=0;neg=0;act=None
    for e in EV: # every punch shakes the camera and kicks the zoom
        a=(t-e['t'])/e.get('slow',1)
        if e['res']!='slip' and 0<=a<.5:
            m=(1.8 if e.get('big') else 1)*(1 if e['res']=='hit' else .5);sh+=15*m*np.exp(-a*11);zk*=1+.035*m*np.exp(-a*9)
            if e.get('big') and t-e['t']<.034:neg=1
            elif e.get('big') and t-e['t']<.067:tw=.75
        if e['res']=='hit' and -.12<a<.3:act=e
    FRESH[0]=c['t'] if c.get('fresh') else -9.
    if c.get('auto',1) and z<1.4 and 'only' not in c and ('who' not in c or {'A','B'}<=set(c['who'])): # both fighters stay in the picture
        q_=[]
        for k in 'AB':pp,_,wx,_,rr_,sc_,wz_,_=pose(k,t,[]);fo=F[k]['foot'][0];h_,s_s=proj((fo-576)/800+wx,wz_,yaw);q_.append((h_+s_s*(FC[k][0]-fo+pp['sh']*(1860-FC[k][1])+.8*pp.get('hx',0)),rr_,sc_))
        if all(abs(r_)<.5 and s_c==1 for _,r_,s_c in q_):
            l_,r_=sorted(a_ for a_,_,_ in q_);m_=c.get('room',215);z=min(z,1080/(r_-l_+2*m_));lo,hi=r_+m_-540/z,l_-m_+540/z;cx=float(np.clip(mix(cx,(l_+r_)/2,.6),min(lo,hi),max(lo,hi)))
    sh+=c.get('shake',0)*(1-.5*u);z*=zk;ro=np.radians(roll)+sh*.0006*S(t*71);ox,oy=sh*S(t*97),sh*S(t*121+1);wh=c.get('whip',0);bl=0
    if wh and q<.17:ox+=wh*1500*(1-q/.17)**2;bl=int(260*(1-q/.17)**1.3)|1
    nx=next((d for d in CUT if d['t']==c['end']),None)
    if nx and nx.get('whip') and c['end']-t<.10:k_=1-(c['end']-t)/.10;ox-=nx['whip']*900*k_**2;bl=max(bl,int(220*k_)|1)
    x_,y_=uu-540+ox,vv-960+oy
    if abs(ro)>1e-5:x_,y_=x_*C(ro)+y_*S(ro),-x_*S(ro)+y_*C(ro)
    X=x_/z+cx;Y=y_/z+cy;pl,ry_=plate(ar,yaw);zb=.9375*(z/.9375)**.8;kb=zb/z;bx=576+(cx-576)*kb*.96;by=1024+(cy-1024)*kb;bX=x_/zb+bx;bY=y_/zb+by;bX=bX+ry_*30*cl((1500-bY)/300)
    dof=1.0+8*cl((z-1.02)/.8)+c.get('blur',0);sm=dof>2.5
    if sm:o=cv2.remap(pl,bX[::2,::2].astype(np.float32),bY[::2,::2].astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT);o=cv2.resize(cv2.GaussianBlur(o,(0,0),dof/2),(W,H)).astype(np.float32)
    else:o=cv2.GaussianBlur(cv2.remap(pl,bX.astype(np.float32),bY.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT),(0,0),dof).astype(np.float32)
    for i in range(6): # phones flash in the crowd
        w=(t*1.4+rnd(i*13))%1;j=int(t*1.4+rnd(i*13))*17+i
        if w<.2:x,y=rnd(j)*1080,(1180+200*rnd(j*3)-by)*zb+960;r=np.hypot(uu-x,vv-y);o=o+(np.exp(-(r/8)**2)*200+np.exp(-(r/40)**2)*55)[...,None]*(1-w/.2)
    if act and act['res']=='hit' and z>1.0:o=lines(o,fi,540,930,.42 if act.get('big') else .22,470)
    if c.get('dark'):o*=1-c['dark']*.6
    scr=lambda x,y:((lambda a,b:(a*C(ro)-b*S(ro)+540-ox,a*S(ro)+b*C(ro)+960-oy))((x-cx)*z,(y-cy)*z));info={};who=c.get('who',['R','B','A'])
    if 'who' not in c and act:who=['R',OP[act['who']],act['who']]
    for kd,a,b,O in FXS:
        if kd=='flames' and a<=t<b:
            k=O['k'];_T[0]=t;px,s=proj((F[k]['foot'][0]-576)/800+X_(k),0,yaw);x,y=scr(px,1024+(1240-1024)*s-kf(MV[k].get('y'),t)*800) if 'x' not in O else scr(O['x'],O['y']);o=flame(o,x,y,O.get('sz',120)*z,t,O.get('dr',1))
    o=under(o,t,scr,yaw,z)
    for k in who:o=figure(o,k,t,X,Y,c,yaw,z,ar,info)
    def at(k,x,y): # from a point on a fighter to the screen
        px,s,root,rr,piv,wy,sc=info[k];a,b=x-root,y
        if rr:a,b=a*C(rr)-(b-piv)*S(rr),piv+a*S(rr)+(b-piv)*C(rr)
        return scr(px+a*s,1024+(b-1024)*s-wy*800*(s/sc))
    if ar in('rooftop','lava','moon','ice','candy','haunted','sea','toys'):o=weather(o,ar,t,z,yaw)
    for kd,a,b,O in FXS:
        if not a<=t<b or O.get('k','A') not in info:continue
        w=(t-a)/(b-a)
        if kd=='leaf': # flies from his hair to her third eye, and stays
            ey=min(F['B']['eyes'],key=lambda E:np.mean(E[1]));xe,ye=np.mean(ey[0]),np.mean(ey[1]+ey[2]);l=O.get('land',1.);w=cl((t-a)/l);sz=62*z*mix(.8,1.12,w)
            if 'B' in info:
                x1,y1=at('B',xe,ye);x0,y0=at('A',330,300) if 'A' in info else (-100,300);k_=float(ss(0,1,w));x=mix(x0,x1,k_)+70*S(w*13)*(1-w)*z;y=mix(y0,y1,k_)-230*z*np.sin(np.pi*k_)**1.;o=leaf(o,x,y,sz,(1-w)*5+.25+.05*S(t*5))
        elif kd=='laser': # from the third eye to a point (to) or to his face
            ey=min(F[O['k']]['eyes'],key=lambda E:np.mean(E[1]));x0,y0=at(O['k'],np.mean(ey[0]),np.mean(ey[1]+ey[2]));ch=O.get('charge',.3);q_=t-a;v_=OP[O['k']]
            if 'to' in O:x1,y1=scr(*[mix(p_,r_,float(cl((q_-ch)/(b-a-ch)))) for p_,r_ in zip(O['to'],O.get('to2',O['to']))])
            elif v_ in info:x1,y1=at(v_,FC[v_][0]+50*SG[v_],FC[v_][1]+20)
            else:x1,y1=-600,y0
            o=laser(o,x0,y0,x1,y1,q_/ch if q_<ch else 1+(q_-ch)/(b-a-ch),fi,O.get('col',(255,70,220)),z*info[O['k']][1])
        elif kd=='stars':x,y=at(O['k'],FC[O['k']][0],FC[O['k']][1]-300);o=stars(o,t,x,y,160*z*info[O['k']][1],34*z,max(.6,z*info[O['k']][1]),6)
        elif kd=='twinkle':
            x,y=scr(O['x'],O['y']);k_=np.sin(np.pi*w);d=np.abs(uu-x)*np.abs(vv-y);r=np.hypot(uu-x,vv-y);o=o+((np.exp(-d/(80*k_+1))*np.exp(-r/(170*k_+1))+np.exp(-(r/(30*k_+1))**2))*330*k_)[...,None]*np.array([.9,.96,1.])
        elif kd=='confetti':o=confetti(o,t-a+.25)
        elif kd in MORE:o=MORE[kd](o,t,a,b,O,at,scr,z,info,fi)
        elif kd=='sweat':x,y=at(O['k'],FC[O['k']][0],FC[O['k']][1]);o=sweat(o,t-a,x,y,-SG[O['k']],z,24)
        elif kd=='dust':x,y=scr(O['x'],1855);o=ringdust(o,t-a,x,y,z)
    big=None
    for n_,e in enumerate(EV):
        a=(t-e['t'])
        if e['res']=='slip' or not 0<=a<.62 or e['who'] not in info or OP[e['who']] not in info:continue
        v=OP[e['who']];fx1,fy1=FC[v][0]+62*SG[v],FC[v][1]+(30 if e['kind']!='body' else 330)+(80 if e['kind']=='upper' else 0);x,y=at(v,fx1,fy1);B_=e.get('big',0);hit=e['res']=='hit'
        o=spark(o,a,x,y,(150 if B_ else 88 if hit else 60)*z,(60,215,255) if hit else (255,225,170),n_)
        if hit:o=sweat(o,a,x,y,SG[e['who']],z,30 if B_ else 12)
        if B_:o=warp(o,a/e.get('slow',1)**.5,x,y,52)
        if e.get('word'):zs=(104 if B_ else 80)*min(1,9/len(e['word']));hw=(24*len(e['word'])+22)*zs/92*1.95;o=pow_(o,a,e['word'],float(np.clip(x+e.get('wx',150)*SG[e['who']],min(hw,540),max(1080-hw,540))),float(np.clip(y-e.get('wy',330)*z,470 if globals().get('TIMER') else 350,1250)),zs,(40,60,235) if e['who']=='A' else (190,60,150))
    th=c.get('thru',0)
    if th and q<th: # the camera dives through the ropes
        w=q/th;k_=1.02+3.4*w**1.7;fr=front(ar);M=np.float32([[k_*.9375,0,540-576*k_*.9375],[0,k_*.9375,960-1024*k_*.9375]]);g=cv2.warpAffine(fr,M,(W,H));g=cv2.GaussianBlur(g,(0,0),1+9*w);g[...,3]*=1-ss(.75,1,w);o=over(o,g)
    if bl>3:o=cv2.blur(o,(bl,1))
    sm=cv2.resize(o.clip(0,255).astype(np.uint8),(W//4,H//4),interpolation=cv2.INTER_AREA).astype(np.float32);gl=cv2.GaussianBlur(np.maximum(sm-168,0)*1.5,(0,0),11);o=255-(255-o)*(1-cv2.resize(gl,(W,H))/255*.5)
    if z>1.35:o=o+(o-cv2.GaussianBlur(o,(0,0),2.2))*.38
    o*=VIG[...,None]
    if neg: # one single picture in two colours at the moment of the big hit
        g=o.mean(-1,keepdims=True);o=np.where(g>105,np.array([20,10,24.]),np.array([70,225,255.]))
    if t>=globals().get('TITLE',0) and not c.get('nobars'):o=bars(o,t)
    o=timer(o,t)
    for a,b,l_ in globals().get('COUNT',[]):
        if a<=t<b:
            n_,t_=[(n,q) for q,n in l_ if t>=q][-1] if t>=l_[0][0] else (None,0)
            if n_:o=text(o,n_,540,318,int(104+min(40,2*len(l_))),'#8dff7a',1+.55*max(0.,1-(t-t_)/.16))
    for a,b,s,y,sz,col in TXT:
        if a<=t<b:o=text(o,s,540,y,sz,col,max(.3,float(back(cl((t-a)/.14+(.3 if a==0 else 0))))))
    o=phrase(o,t);o=mix(o,255.,tw);ix,iy=int(rnd(fi)*63),int(rnd(fi*3)*63);o=o+GR[iy:iy+H,ix:ix+W][...,None]*3.4;return o.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    cv2.setNumThreads(1)
    if sys.argv[1]=='still':
        for t in sys.argv[2].split(','):cv2.imwrite(f'build/s_{t}.jpg',cv2.resize(frame(int(round(float(t)*30))),(432,768),interpolation=cv2.INTER_AREA))
    elif sys.argv[1]=='sheet':
        st=float(sys.argv[2]) if len(sys.argv)>2 else .5;a=float(sys.argv[3]) if len(sys.argv)>3 else 0;b=float(sys.argv[4]) if len(sys.argv)>4 else D;ims=[]
        for t in np.arange(a,min(b,D)-.02,st):g=cv2.resize(frame(int(round(t*30))),(216,384),interpolation=cv2.INTER_AREA);cv2.putText(g,f'{t:.2f}',(5,14),0,.42,(255,255,255),1);ims.append(g)
        n=int(sys.argv[5]) if len(sys.argv)>5 else 9
        while len(ims)%n:ims.append(ims[0]*0)
        cv2.imwrite(sys.argv[6] if len(sys.argv)>6 else 'build/bsheet.jpg',np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)]))
    else:
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1',out+'.tmp.mp4'],stdin=subprocess.PIPE)
        for f in range(a,b):p.stdin.write(frame(f).tobytes())
        p.stdin.close();r=p.wait();os.rename(out+'.tmp.mp4',out) if r==0 else 0;sys.exit(r)
