# any fight, both sides: the story (shots) is in stories/EP.py, the talk in episodes/EP_talk.json. python3 fight2.py list | still 0.5,1.2 | film a b out
from engine import *
import engine
exec(open('fxlib.py').read())
c=lambda n,d=.12:ST[n]-d
wt=lambda n,w:next(x[0] for x in WORDS if x[0]>=ST[n]-.01 and x[2].startswith(w))
D=EN[-1]+.5;NO=int(EP[1:]);exec(open(f'stories/{EP}.py').read())
SH=[(float(s[0]),s[1],s[2] if len(s)>2 else '',s[3] if len(s)>3 else {}) for s in SH];assert all(a[0]<b[0] for a,b in zip(SH,SH[1:])),[ (round(a[0],2),a[1]) for a in SH];SH.append((D+9,'end','',{}))
if __name__=='__main__' and sys.argv[1]=='list':print(json.dumps(dict(SH=[(round(s[0],3),s[1],s[2],{k:v for k,v in s[3].items()}) for s in SH],D=D)));sys.exit()
HIT=.14;OP={'A':'B','B':'A'};SG={'A':1,'B':-1};FC={k:F[k]['face'][:2] for k in F}
SHOU={'A2':(GC['A2'][0]+3,GC['A2'][1]+85),'A1':(GC['A1'][0]-72,GC['A1'][1]+88),'B1':(GC['B1'][0]-22,GC['B1'][1]+85),'B2':(GC['B2'][0]+75,GC['B2'][1]+82)};SHOU.update(globals().get('SHO',{}))
STR=globals().get('STR',{'A':(-120,30)} if EP=='n04' else {});FIST=globals().get('FIST',{});HOOK=globals().get('HOOK',[]);CHICK=cv2.imread('chick.png',-1).astype(np.float32) if globals().get('BIRD') else None
if CHICK is not None:CHICK[...,:3]*=CHICK[...,3:]/255
def hp(t):
    h={'A':1.,'B':1.}
    for s in SH[:-1]:
        if 'hp' in s[3]:k=s[3].get('hpk',s[2]);h[k]=mix(h[k],s[3]['hp'],ss(HIT,.4,t-s[0]))
    return h['A'],h['B']
def bars(o,t):
    q=o.clip(0,255).astype(np.uint8).copy();h=hp(t);y=196
    for i,(v,col) in enumerate(((h[0],CA),(h[1],CB))):
        x0=48 if i==0 else 560;w=472;cv2.rectangle(q,(x0-7,y-7),(x0+w+7,y+41),(20,12,18),-1,cv2.LINE_AA);cv2.rectangle(q,(x0,y),(x0+w,y+34),(74,58,66),-1)
        if v>.01:k=int(w*v);xa=x0+w-k if i else x0;cc=col if v>.3 else (60,205,255);cv2.rectangle(q,(xa,y),(xa+k,y+34),cc,-1);cv2.rectangle(q,(xa+5,y+5),(xa+max(6,k-5),y+11),tuple(int(min(255,z*.6+110)) for z in cc),-1)
    q=text(q.astype(np.float32),NA,284,160,40,'#ffffff');return text(q,NB,796,160,40,'#ffffff')
def fist(o,X,Y,k,gx,gy,blur=0):
    s=SG[k];g,ra=FIST.get(k,('A1',.72) if k=='A' else ('B2',-.62));o=sleeve(o,X,Y,(gx-s*760,gy+150),(gx-s*96,gy+9),96,60,k,46);px,py=rot((X-gx)*.93,(Y-gy)*.93,0,0,ra);q=samp(LAY[g],px+GC[g][0],py+GC[g][1])
    if blur:q=cv2.blur(q,(blur,1))
    return over(o,q)
def flashes(o,t,k): # the crowd: phone flashes, more of them after a big hit
    for i in range(7):
        u=(t*1.3+rnd(i*13))%1;j=int(t*1.3+rnd(i*13))*17+i
        if u<.16*k:x,y=rnd(j)*1080,520+430*rnd(j*3);r=np.hypot(uu-x,vv-y);o=o+(np.exp(-(r/9)**2)*220+np.exp(-(r/46)**2)*60)[...,None]*(1-u/(.16*k))
    return o
STORY=globals().get('STORY',0);TOWN={};CASTS={};_NOW=['']
TINT={'street':(.90,.97,1.06),'night':(1.02,.80,.74),'home':(.84,.93,1.04)}
def place(o):
    if o not in TOWN:
        b=cv2.imread(f'lay/town/{o}.png');b=cv2.copyMakeBorder(b,0,0,0,0,cv2.BORDER_REFLECT);TOWN[o]=[b,cv2.GaussianBlur(b,(0,0),7),cv2.GaussianBlur(b,(0,0),12)]
    return TOWN[o]
def cast(e): # another pair of fighters for one shot: all tables are changed in place
    if e==_NOW[0]:return
    if '' not in CASTS:CASTS['']=dict(LAY=dict(LAY),F=dict(F),SHUT=dict(SHUT),GC=dict(GC),FC=dict(FC),SHOU=dict(SHOU),LX=dict(LAY_X),TX=dict(TX),STR=dict(STR))
    if e not in CASTS:
        import subprocess as sp_,pickle
        f_=f'build/cast_{e}.pkl';env_=dict(os.environ,EP=EP,CASTOF=e);os.path.exists(f_) or sp_.run([sys.executable,'castof.py',e,f_],check=True,env=env_);CASTS[e]=pickle.load(open(f_,'rb'))
    q=CASTS[e];[a.clear() or a.update(q[n_]) for a,n_ in((LAY,'LAY'),(F,'F'),(SHUT,'SHUT'),(GC,'GC'),(FC,'FC'),(SHOU,'SHOU'),(LAY_X,'LX'),(TX,'TX'),(STR,'STR'))];_NOW[0]=e
def shot(t):i=max(i for i,s in enumerate(SH) if t>=s[0]);return i
BIRD_G='B1';BIRDY=globals().get('BIRDY',lambda t,n,q,K:None)
LAY_X={k:(lambda c:(float(c.min()),float(c.max())))(np.where((LAY[k][...,3]>128).any(0))[0]) for k in('A1','A2','B1','B2')}
def chick(X,Y,cx,cy,s,sq,op): # cx,cy = its feet; s = width in picture pixels; sq = stretch; op = beak open
    im=CHICK if op<.5 else CHICK_O;h,w=im.shape[:2];k=w/s;return samp(im,(X-cx)*k*(1+sq*.5)+w/2,(Y-cy)*k/(1+sq)+h*.94)
if CHICK is not None:CHICK_O=cv2.imread('chick_o.png',-1).astype(np.float32);CHICK_O[...,:3]*=CHICK_O[...,3:]/255
def drop(o,x,y,k):
    u=o.clip(0,255).astype(np.uint8).copy();r=max(1,int(9*k));cv2.circle(u,(int(x),int(y)),r,(255,236,214),-1,cv2.LINE_AA);cv2.fillConvexPoly(u,np.array([[x-r*.9,y-r*.3],[x+r*.9,y-r*.3],[x,y-r*2.4]],np.int32),(255,236,214),cv2.LINE_AA);cv2.circle(u,(int(x-r*.3),int(y)),max(1,r//3),(255,255,255),-1,cv2.LINE_AA);return mix(o,u.astype(np.float32),.9)
def twinkle(o,a,x,y):
    if not 0<a<.5:return o
    k=np.sin(np.pi*a/.5);d=np.abs(uu-x)*np.abs(vv-y);r=np.hypot(uu-x,vv-y);return o+((np.exp(-d/(60*k+1))*np.exp(-r/(130*k+1))+np.exp(-(r/(26*k+1))**2))*320*k)[...,None]*np.array([.85,.95,1.])
def burst(o,a,x,y):
    an=np.arctan2(vv-y,uu-x);r=np.hypot(uu-x,vv-y);R0=70+150*a;return o+(cl(S(an*9)*1.5)*np.exp(-((r-R0)/(38))**2)*150*(1-a))[...,None]*np.array([.55,.85,1.])
def rings(o,q,x,y):
    r=np.hypot(uu-x,vv-y);w=sum(np.exp(-((r-(q*1500+j*190)%1330)/16)**2) for j in range(7));return o+(w*cl(1-r/1400)*150*cl(q*8))[...,None]*np.array([.7,.95,1.])
_CH=[]
def _chunks(): # whole short phrases (about 17 letters, cut in even parts) instead of single words: readable without sound
    for i_,(a_,b_,who) in enumerate(zip(ST,EN,WHO)):
        if who=='ann':continue
        ws=[list(w) for w in WORDS if a_-.01<=w[0]<b_];raw=json.load(open(f'episodes/{EP}_talk.json'))['lines'][i_][1].split();se=[];cur=[]
        for w,r_ in zip(ws,raw):
            cur.append(w)
            if r_[-1] in '!?.':se.append(cur);cur=[]
        if cur:se.append(cur)
        for q_ in se:
            ln=lambda q:sum(len(x[2])+1 for x in q)-1
            n=max(1,int(np.ceil(ln(q_)/18)));T_=ln(q_)/n
            while q_:
                k=len(q_) if n==1 else min(range(1,len(q_)+1),key=lambda k:abs(ln(q_[:k])-T_));_CH.append(q_[:k]);q_=q_[k:];n=max(1,n-1)
_chunks()
def phrase(o,t):
    c_=next((c_ for c_ in _CH if c_[0][0]-.02<=t<c_[-1][1]+.10),None)
    if not c_:return o
    s_=' '.join(x[2] for x in c_);sz=96
    while sz>50 and ImageFont.truetype('bungee.ttf',sz).getlength(s_)>960:sz-=4
    sz=int(sz*(.86+.14*float(back(cl((t-c_[0][0]+.02)/.1)))));f=FT.setdefault(sz,ImageFont.truetype('bungee.ttf',sz));im=Image.fromarray(o.clip(0,255).astype(np.uint8)[...,::-1]);d=ImageDraw.Draw(im);x=540-f.getlength(s_)/2
    for w in c_:on=t>=w[0]-.02;d.text((x,1480),w[2],font=f,fill=CAP[w[3]] if on else '#ffffff',anchor='lm',stroke_width=int(sz*.13),stroke_fill='#110c18');x+=f.getlength(w[2]+' ')
    return np.asarray(im)[...,::-1].astype(np.float32)
def frame(fi):
    t=fi/30;si=shot(t);t0,n,k,O=SH[si];cast(O.get('cast',''));bg_=O.get('bg','');BGs=place(bg_) if bg_ else engine.BGs;q=t-t0;L=SH[si+1][0]-t0 if n!='lie' or SH[si+1][1]!='end' else D-t0;K=cl(q/L);sh=0;dof=1;pre=[];post=[];tw=0;order=[k] if k else ['A','B'];wide=0;lying=0;rp=0.;fl=.6;e=env(t)
    P={x:dict(t=t,br=.0065*S(t*3.4+i),sh=.012*S(t*2.1+i*2),rot=.037*S(t*2.2+.6+i),hy=3*S(t*3.4+i),lag=S(t*2.2+i),mouth=talk(x,t),lid=lid(t,BL[x]),brow=.22*S(t*2.3+i),ang=.1) for i,x in enumerate('AB')}
    GL={x:{x+'1':dict(x=5*S(t*4.3+i),y=9*S(t*4.3+1+i),r=.05*S(t*4.3+i)),x+'2':dict(x=5*S(t*4.3+2+i),y=9*S(t*4.3+3+i),r=.05*S(t*4.3+2+i))} for i,x in enumerate('AB')}
    if EP=='n05':P['B']['wing']=.25*S(t*9)
    p=P.get(k,{});g=GL.get(k,{});s=SG.get(k,1);fx_,fy_=FC.get(k,(576,900));cx,cy,z=576,1000,1.;m_=O.get('mood','')
    scr=lambda x,y:((x-cx)*z+540,(y-cy)*z+960)
    if n=='talk':
        cx,cy,z=fx_-45*s,mix(fy_+88,fy_+58,K),mix(1.62,1.86,K);p['hy']-=7*e;p['brow']+=.8*e;p['rot']+=.05*S(t*5)*e*s
        if m_=='glee':p.update(brow=1.,lid=0,hy=p['hy']-10*abs(S(q*9)))
        if m_ in('smug','glee','happy') and 'smile' in F[k]:p['hurt']=-F[k]['smile']
        if m_=='smug':p.update(ang=.6,lid=max(p['lid'],.24))
        if m_=='mad':p.update(ang=1.,brow=-.5+.4*e,hurt=.75);[v.update(y=v['y']-25*S(np.pi*K)) for v in g.values()]
        if m_=='afraid':p.update(ang=-1.2,brow=1.3,hurt=.95,lid=0,hx=5*S(t*36));dof=2
        if m_=='bored':p.update(lid=.42,brow=.3,rot=p['rot']+.08*s)
        if m_=='ow':p.update(ang=-1.,brow=1.1,hurt=.9,lid=.3+.2*S(t*4),rot=p['rot']-.1*s);xs,ys=scr(fx_+10*s,fy_-300);post.append(lambda o:stars(o,t,xs,ys,165*z,34*z,z,5))
        if m_=='happy':p.update(brow=1.,lid=0);post.append((lambda o:confetti(o,q+1.3)) if O.get('conf',1) else (lambda o:o))
    elif n=='stare':
        ey=F[k]['eyes'];ex_=np.mean([np.mean(a[0]) for a in ey]);ey_=np.mean([np.mean(a[1]+a[2]) for a in ey]);cx,cy,z=ex_,ey_+12,mix(O.get('z',2.7),O.get('z',2.7)*1.16,K);dof=2;p.update(rot=0,hy=0,lag=0);b=O.get('blink');v=O.get('v','')
        if v=='wide':p.update(lid=0,brow=1.2,ang=-.4)
        if v=='narrow':p.update(lid=.38,ang=1.,brow=-.6)
        if v=='strain':p.update(lid=.05+.08*abs(S(t*27)),brow=1.1,ang=-1.,hx=4*S(t*46),hy=4*S(t*39),hurt=.7);a=(q%.5);post.append(lambda o:sweat(o,a,540+300*s,560,s,1.5,7))
        if b:u=q-b;p['lid']=max(p['lid'] if u<0 else 0,ss(-.09,0,u)*(1-ss(.16,.27,u)));p.update(shut=1.,sleep=1,lid=0) if p['lid']>.7 else None
        pre.append(lambda o:lines(o,fi,540,960,.3,560))
    elif n=='round':
        wide=1;cy=mix(1010,950,K);z=mix(.985,1.08,K);dof=0
        for i,x in enumerate('AB'):P[x].update(knee=26*abs(S(q*8.5+i)),hip=20*SG[x]*S(q*8.5+i),turn=.5*S(q*8.5+i),ang=.7)
        i=O['line'];s_='ROUND '+O['n'];tq=t-ST[i]
        if tq>=0:post.append(lambda o:text(o,s_,540,1190,132,'#ffd23e',max(.3,float(back(cl(tq/.16))))))
        if STORY and q<.05:pass
        for x in O.get('dizzy',''):P[x].update(lid=.35+.1*S(t*4),sh=P[x]['sh']+.02*S(t*3))
    elif n=='jab':
        gn='A2' if k=='A' else 'B1';cx,cy,z=mix(fx_-20*s,fx_+30*s,K),mix(fy_+110,fy_+170,K),mix(1.5,1.62,K);p.update(ang=.9,mouth=(.75*ss(0,.4,K),-.5),rot=p['rot']+.08*K*s);w=ss(0,.3,K)*(1-ss(.3,.42,K));S_=1+12*cl((K-.36)/.64)**2.6
        g[gn]=dict(x=s*(30*K-60*w),y=-40*w-10+30*cl((K-.4)/.6),s=S_*(1-.12*w),r=-s*.25*w);sh=5*K;dof=2;pre.append(lambda o:lines(o,fi,540+80*s,900) if K>.25 else o);tw=cl((q-L+.05)/.05)*.8
    elif n=='hit':
        if O.get('slow'):q=q*.22
        big=O.get('big',0);re=O.get('react',1);d=-s;q0=q;q=q+O.get('pre',0);q=q if q<HIT+.02 else max(HIT+.02,q-.10);a=q-HIT;hold=.5 if big else .3
        con=ss(-.02,.05,a)*(1-ss(hold,hold+.2,a));wob=np.exp(-max(a-hold-.05,0)*5)*S(max(a-hold-.05,0)*38)*.35*(a>hold+.05)
        cx,cy,z=mix(fx_+40*s,fx_+26*s,K),fy_+36,mix(1.85,2.0 if big else 1.93,K)*(1+(.10 if big else .07)*np.exp(-max(a,0)*7)*(a>-.01));px,py=fx_+O.get('px',108)*s,fy_+12+O.get('py',0)
        if re:p.update(hurt=1.*ss(-.03,.06,a),ang=-.9,mouth=(.62*ss(-.05,.1,a)*(1-.35*ss(hold,.9,a)),.5),rot=d*(.18 if big else .13)*ss(0,.12,a)*(1-.5*ss(hold,.9,a))+wob*.12,hx=d*(62 if big else 46)*ss(0,.12,a)*(1-ss(hold+.1,.95,a)),brow=1.1,shut=1. if -.02<a<hold+.25 else 0.,lid=.5 if a>=hold+.25 else 0.,lag=-3*d*con)
        else:p.update(lid=.4,rot=.03*S(t*3)+d*.02*con,brow=.4,ang=0,hx=d*7*con,lag=-1.2*d*con)
        p['sq']=(con*(1 if re else .75)+wob,px,py,d)
        if not O.get('ghost'):
            X0=px-d*(76+540*(1-ss(0,1,cl(q/HIT))))+d*18*ss(0,.12,a)-d*560*ss(hold+.05,hold+.32,a)**1.3;bl=61 if (q<HIT+.01 or a>hold+.2) else 0;pre.append(lambda o:fist(o,X,Y,OP[k],X0,py+12+8*S(q*20),bl))
        sx,sy=scr(px+d*30,py-10)
        if re:pre.append(lambda o:sweat(o,a,sx,sy,d,z,34 if big else 22));fl=2.5
        if -.04<a<.4:pre.append(lambda o:lines(o,fi,540+160*s,900,.55 if re else .3))
        sh=(34 if big else 22)*np.exp(-max(a,0)*8)*(a>0)*(1 if re else .3);dof=2;w_=O.get('word','THUMP!');post.append(lambda o:pow_(o,a,w_,540+O.get('wx',200)*s,O.get('wy',500),92 if len(w_)<8 else 78,O.get('col',(40,60,235) if k=='B' else (190,60,30)),O.get('tc','#ffd23e')))
        tw=.95*(1-cl(q0/.10)) if O.get('flash',1) and not O.get('pre') else 0
        if 0<=a<(.04 if not O.get('slow') else .009) and re:tw=max(tw,.55)
    elif n=='swing': # wide: k throws punches; md = hit, miss, bored, fly
        v=OP[k];p2=P[v];vx,vy=FC[v];wide=1;order=[v,k];md=O.get('md','hit');dof=0;Q=O.get('P',.3 if md in('hit','bored') else .6);j=int(q/Q);u=(q%Q)/Q;w=ss(.05,.35,u)*(1-ss(.5,.95,u));cx,cy,z=mix(576,576+14*s,K),mix(910,870,K),mix(1.1,1.2,K)
        gn=('A2','A1') if k=='A' else ('B1','B2');gn=gn[j%2];near=gn in('A2','B1');gx,gy=GC[gn];tx,ty=(vx-O.get('px',100)*s-gx,vy+25-gy)
        if not near:tx-=58*s
        if md=='fly':ty-=20;tx-=60*s
        if md=='miss':tx-=20*s
        g[gn]=dict(x=tx*w,y=ty*w,r=s*(.75 if near else .35)*w);p.update(sh=p['sh']+.10*w*s,knee=30*w,hip=44*w*s,turn=1.*w,dx=26*w*s,ang=.85,mouth=p['mouth'] if p['mouth'][0]>.03 else (.5*w,-.5));a0=SHOU[gn];pre.append(('arm',k,a0,(gx+tx*w-30*w*s,gy+ty*w+95-60*w),w))
        if k in STR and gn=='A2':g[gn]['x']=tx*w+STR[k][0]*(1-w);g[gn]['y']=ty*w+STR[k][1]*(1-w)
        if md in('hit','bored'):
            f=1. if md=='hit' else 0.
            if f:p2.update(hip=-30*w*SG[v],knee=22*w,hurt=.9*w,ang=-.7,shut=1. if w>.35 else 0.,rot=s*(.05+.12*w),hx=22*w*s,sh=.05*w*s,brow=1.,mouth=(.5*w,.4));xs,ys=scr(vx-75*s,vy+20);post.append(lambda o:sweat(o,(q%Q)-.09,xs,ys,s,z*1.3,14));fl=1.5
            else:p2.update(lid=.45,brow=.35,rot=.05*S(t*2.2)+s*.02*w,hx=4*w*s,mouth=(.9*ss(.25,.6,K)*(1-ss(.75,1,K)),.8) if O.get('yawn') else (0,0))
            sh=9*w*(f+.25);W_=O.get('words',['POW','BIFF','BAM','THUMP']);wx_=540+s*[190,270,130,250][j%4];post.append(lambda o:pow_(o,(q%Q)-.08,W_[j%len(W_)],wx_,([470,600,560,480] if md=='hit' else [370,405,360,395])[j%4],74,O.get('col',(40,60,235) if j%2==0 else (200,90,30)),O.get('tc','#ffd23e')))
        else:
            d=ss(.0,.3,u)*(1-ss(.6,1.,u))
            if md=='fly':
                up=ss(0,.25,q)*(1-ss(L-.2,L,q)) if O.get('land') else ss(0,.25,q);up*=1+.05*S(t*9);p2.update(dy=-540*up,wing=S(t*46),knee=0,rot=.05*S(t*7),brow=.6,ang=.5);cy-=250*up;z*=1-.08*up
            elif j%2==0:p2.update(sh=p2['sh']+.15*d*s,rot=.12*d*s,br=-.035*d,hip=34*d*s,knee=30*d)
            else:p2.update(br=-.19*d,rot=-.07*d*s,hy=30*d)
            if md!='fly':p2.update(brow=-.2,ang=.4)
            W_=O.get('words',['MISS!','WHIFF!']);post.append(lambda o:pow_(o,(q%Q)-.18,W_[j%len(W_)],540+s*[-230,-130][j%2],O.get('wy',[430,400][j%2]),74,(150,120,90),'#ffffff'))
    elif n=='windup':
        cx,cy,z=mix(fx_-10*s,fx_+25*s,K),mix(fy_+60,fy_+120,K),mix(1.7,1.45,K);w=ss(0,.6,K);gn='A2' if k=='A' else 'B1';p.update(ang=1.1,brow=-.6,sh=-.10*w*s,rot=-.10*w*s,mouth=p['mouth'] if p['mouth'][0]>.03 else (.35+.4*w,-.6),lid=.1);g[gn]=dict(x=-55*w*s+4*S(t*60)*w,y=70*w+4*S(t*47)*w,r=-.4*w*s,s=1+.12*w);dof=2;pre.append(lambda o:lines(o,fi,540,960,.4*K,520));sh=4*w
    elif n=='dizzy':
        cx,cy,z=fx_-15*s,mix(fy_+60,fy_+40,K),mix(1.62,1.78,K);p.update(rot=.13*S(t*3.0),hx=12*S(t*3.0),lid=tuple(cl(.45+.18*S(t*4+1.5*i)) for i in range(3)),brow=.7,ang=-.6,hurt=.75,hip=16*S(t*3+1),lag=1.5*S(t*3-.7));[v.update(y=v['y']+35) for v in g.values()];xs,ys=scr(fx_+10*s,fy_-300);post.append(lambda o:stars(o,t,xs,ys,165*z,34*z,z,6))
    elif n=='fall':
        wide=1;w0=.30;T1=.42;dr=O.get('drop',0)
        if dr:q=q+.36 # she comes back down from the ceiling
        a=1. if dr else cl((q-w0)/T1);r=a*a*a;b1=q-w0-T1;bo=max(0.,S(cl(b1/.24)*np.pi))*(b1>0);m=1. if dr else ss(w0,w0+T1,q);cx=mix(576-156*s,576-660*s,m);cy,z=mix(980,1190,m),mix(1.0,.84,m);dof=0
        p.update(rr=s*(-1.50*r+.10*bo+.05*S(q*15)*(1-a)*ss(0,.2,q)),dx=s*(40*a+180*r),ry=-46*r-70*bo-(1700*max(0.,1-((q-.36)/.36)**2) if dr else 0),mouth=(.55*(1-.6*r),.4),hurt=1.,shut=1.,brow=.9,ang=-.9,rot=s*(-.12+.1*S(q*13)*(1-a)),knee=30*ss(0,.3,q)*(1-a),hip=26*S(q*15)*(1-a));bq=b1;sh=40*np.exp(-max(bq,0)*8)*(bq>0);fl=2.5
        fx0=F[k]['foot'][0];xs,ys=scr(fx0-s*550,1850);pre+=[('smoke',bq,fx0-s*560),lambda o:ringdust(o,bq,xs,ys,z)];post.append(lambda o:pow_(o,bq,'BOOM!',540-110*s,800,120));rp=13*S(q*46)*np.exp(-max(bq,0)*5)*(bq>0)
    elif n=='lie':
        lying=1;cx,cy,z=fx_-(20*s if k=='A' else 90),mix(fy_+50,fy_+62,K)-(0 if k=='A' else 60),mix(1.25,1.38,K)*(1 if k=='A' else 1.35);dof=2;tk=p['mouth'];p.update(rot=.05*S(t*2),shut=0. if O.get('open') else 1.,sleep=1,mouth=tk if tk[0]>.03 else (.12+.06*S(t*3),0),brow=.6,ang=-.5,lid=.38+.05*S(t*3))
        for m,w in(('1','ONE'),('2','TWO'),('3','THREE')):
            if O.get('line') is not None and t>=wt(O['line'],w)-.03:mm,tq=m,t-wt(O['line'],w)+.03
        if O.get('line') is not None and t>=wt(O['line'],'ONE')-.03:post.append(lambda o:text(o,mm,540 if not O.get('bird') else 730,400,330,'#ffffff',max(.3,float(back(cl(tq/.15))))))
        post.append(lambda o:stars(o,t,560 if k=='A' else 430,650 if k=='A' else 575,300,60,2.0,6))
        if O.get('bird'):
            hop=max([0.]+[np.sin(np.pi*cl((t-wt(O['line'],w)+.03)/.26)) for w in('ONE','TWO','THREE')]);pre.append(lambda o:over(o,chick(uu,vv,330,(560 if k=='A' else 560)-120*hop,330,.25*hop-.05,1. if hop>.15 else 0.)))
        if O.get('next'):post.append(lambda o:text(text(o,'NEXT FIGHT',540,330,64,'#ffd23e',max(.3,float(back(cl(q/.18))))),NEXT[0]+' vs '+NEXT[1],540,410,58 if len(NEXT[0]+NEXT[1])<17 else 46,'#ffffff',max(.3,float(back(cl(q/.18))))))
    elif n=='win':
        j=abs(S(q*8));cx,cy,z=fx_+5*s,mix(fy_+150,fy_+135,K),mix(1.30,1.36,K);p.update(dy=-70*j,brow=.8,mouth=p['mouth'] if p['mouth'][0]>.03 else (.75,-.5),lid=0,rot=.08*S(q*8),lag=2*C(q*8),ang=.2,hurt=-F[k].get('smile',0));a_,b_=('A2','A1') if k=='A' else ('B1','B2');ex,ey=(-20,-250) if k not in STR else (-20,-190)
        g[a_]=dict(x=ex*-s,y=ey-40*j,r=s*.25);g[b_]=dict(x=-65*s,y=-290-40*j,r=-.55*s)
        if k in STR:g[a_]=dict(x=0,y=-14*j,r=0) # her arm is stretched out in the picture: only the other one goes up
        pre.append(('up',k,a_,b_,ex*-s,ey,-65*s,-290));post+=[lambda o:confetti(o,q+.25),lambda o:text(o,'WINNER!',540,340,160,'#ffd23e',max(.3,float(back(cl(q/.18)))))];fl=2.5
    elif n=='freeze': # opening: a punch comes in slow motion and stops just before the face
        cx,cy,z=mix(fx_-30*s,fx_+10*s,K),fy_+40,mix(1.62,1.95,K);p.update(ang=-1.2,brow=1.25,hurt=.95,lid=0,hx=(3+4*K)*S(t*41),hy=2*S(t*33),rot=-.10*s*ss(0,.8,K)) if O.get('scared',1) else p.update(brow=.5,lid=.2)
        X0=fx_+178*s+s*(12+190*(1-K)**1.6);pre.append(lambda o:lines(o,fi,540-60*s,900,.35,480));pre.append(lambda o:fist(o,X,Y,OP[k],X0,fy_+20+5*S(t*6),0));dof=2
        if O.get('scared',1):
            for j in range(3):
                u=(t*1.1+j/3)%1;xs,ys=scr(fx_-(30+34*j)*s,fy_-150+120*u*(1+.2*j))
                pre.append(lambda o,xs=xs,ys=ys,u=u:drop(o,xs,ys,(1-abs(2*u-1))*z))
    elif n=='launch': # tapped into the ceiling lights: far away, a twinkle
        wide=1;order=[OP[k],k];dof=0;u=cl(q/(L*.62));v=u**.8;up_=cl((q-.05)/(L*.62));cx=576;cy=mix(980,720,ss(0,.5,K));z=mix(1.02,.92,ss(0,.4,K));p['fly']=(d_:=(-s*(120+60*up_)*up_),-(1500*up_-560*up_*up_),max(.02,(1-up_)**1.15),-s*13*up_);p.update(hurt=1,shut=1.,brow=1.1,mouth=(.8,.5),knee=0)
        o_=P[OP[k]];o_.update(brow=1.3,ang=-1.,hurt=.8,lid=0,hy=-8*ss(.1,.4,q));sh=34*np.exp(-q*6);fl=3;post.append(lambda o:pow_(o,q,'KA-BOOM!',540+150*s,1240,120))
        fx0=F[k]['foot'][0];xs,ys=scr(fx0,1850);pre.append(lambda o:ringdust(o,q,xs,ys,z));tw_=q-L*.62;xt,yt=scr(fx0+d_,1000-(1500-560));tw=.5*(1-cl(q/.08))
        post.append(lambda o:twinkle(o,tw_,xt,yt))
    elif n=='bump': # the warm moment: both stand, gloves meet in the middle
        wide=1;order=['A','B'];dof=1;w=ss(.05,.45,q);b=S(q*9)*.5*np.exp(-max(q-.45,0)*3);cx,cy,z=576,mix(930,880,K),mix(1.12,1.3,K);yb=min(GC['A2'][1],GC['B1'][1])-10+14*b+(75 if CHICK is not None else 0)
        for x,gn in(('A','A2'),('B','B1')):
            sg=SG[x];r_=(GC[gn][0]-LAY_X[gn][0]) if x=='B' else (LAY_X[gn][1]-GC[gn][0]);GL[x][gn].update(x=(584-sg*(r_-6)-GC[gn][0])*w,y=(yb-GC[gn][1])*w,r=0);P[x].update(brow=.8,lid=P[x]['lid'],hurt=-F[x].get('smile',0),rot=.05*sg*S(t*3),knee=8*abs(S(t*4)))
        for x in O.get('arm',''):gn={'A':'A2','B':'B1'}[x];pre.append(('arm',x,SHOU[gn],(GC[gn][0]+GL[x][gn]['x'],GC[gn][1]+GL[x][gn]['y']+88),w)) # sleeve up to a glove that is lifted far
        dz=O.get('dizzy')
        if dz:P[dz].update(lid=(.4+.1*S(t*4),.25+.1*S(t*4+1),.3),rot=P[dz]['rot']+.06*S(t*3));xs,ys=scr(FC[dz][0],FC[dz][1]-250);post.append(lambda o:stars(o,t,xs,ys,150*z,30*z,z,5))
        xb,yb_=scr(584,yb-60)
        if .4<q<1.0:post.append(lambda o:burst(o,(q-.4)/.6,xb,yb_))
        if O.get('next'):
            tq=q-O.get('nt',0)
            if tq>0:post.append(lambda o:text(text(o,'NEXT FIGHT',540,250,58,'#ffd23e',max(.3,float(back(cl(tq/.18))))),NEXT[0]+' vs '+NEXT[1],540,325,58 if len(NEXT[0]+NEXT[1])<17 else 44,'#ffffff',max(.3,float(back(cl(tq/.18))))))
    elif n=='stand': # one or two people standing somewhere, whole figure; z, zz = zoom at start and end, x = who is in the middle
        wide=1;order=O.get('who',['A','B']);dof=O.get('dof',0);cx=mix(O.get('x',576),O.get('xx',O.get('x',576)),K);z=mix(O.get('z',1.),O.get('zz',O.get('z',1.)*1.08),K);cy=O.get('y',1010)
        for x in order:P[x].update(hip=9*SG[x]*S(t*2.2+(x=='B')),knee=7*abs(S(t*2.2)),lid=P[x]['lid'],hurt=O.get('hurt',{}).get(x,-F[x].get('smile',0)),brow=O.get('brow',{}).get(x,.3),ang=O.get('ang',{}).get(x,.1))
        if O.get('show') : # looks at the own gloves: they come up and shake, and stay on
            u=ss(.15,.5,q);[GL[O['show']][m].update(y=-(70+16*S(t*8))*u,r=.22*S(t*17)*u*(1 if m[1]=='1' else -1)) for m in GL[O['show']] if not (m=='A2' and 'A' in STR)]
    elif n=='slip': # they try to hold hands: the gloves meet, squeeze and slide off
        wide=1;order=['A','B'];dof=0;Q=O.get('P',.95);u=(q%Q)/Q;w=ss(.05,.38,u)*(1-ss(.62,.95,u));sl=ss(.45,.62,u);cx,cy,z=576,mix(930,900,K),mix(1.2,1.34,K);yb=min(GC['A2'][1],GC['B1'][1])+20
        for x,gn in(('A','A2'),('B','B1')):
            sg=SG[x];r_=(GC[gn][0]-LAY_X[gn][0]) if x=='B' else (LAY_X[gn][1]-GC[gn][0]);GL[x][gn].update(x=(584-sg*(r_-14)-GC[gn][0])*w+sg*34*sl*w,y=(yb-GC[gn][1])*w+(62 if x=='A' else -58)*sl*w,r=sg*.3*sl*w);P[x].update(brow=1.,ang=-.9,hurt=.6)
        pre.append(('arm','B',SHOU['B1'],(GC['B1'][0]+GL['B']['B1']['x'],GC['B1'][1]+GL['B']['B1']['y']+88),w));bk_=(q%Q)-.45*Q;post.append(lambda o:pow_(o,bk_,O.get('word','BONK!'),540,560,84,(150,120,90),'#ffffff'))
    elif n=='sad': # close, eyes down, one tear
        cx,cy,z=fx_-20*s,mix(fy_+50,fy_+30,K),mix(O.get('z',1.9),O.get('z',1.9)*1.12,K);dof=2;p.update(lid=.34+.05*S(t*1.7) if n else 0,ang=-1.25,brow=1.15,hurt=.8,rot=p['rot']*.4-.05*s)
        if O.get('tear',1):
            ex_=F[k]['eyes'][0 if k=='B' else -1];u=cl((q-.35)/1.5);xt,yt=scr(np.mean(ex_[0])+6*s,max(ex_[2])+4+135*u**1.4);pre.append(lambda o:drop(o,xt,yt,.95*z*min(1,u*5)) if 0<u<1 else o)
    elif n=='peek': # something lives in the glove
        gx,gy=GC['B1'];cx,cy,z=gx+6,gy-mix(52,70,K),mix(O.get('z',2.15),O.get('z',2.15)*1.14,K);dof=2;g=GL['B'];order=['B'];wg=O.get('wig',1);g['B1'].update(x=6*S(t*31)*wg*(S(t*5)>-.2),y=0,r=.07*S(t*27)*wg*(S(t*5)>-.2));P['B'].update(rot=0,hy=0)
    elif n=='scream': # the smallest one is the loudest
        wide=1;order=['A','B'];dof=1;gx,gy=GC['B1'];w=ss(0,.12,q);cx,cy,z=mix(576,600,w),mix(900,850,K),mix(1.25,1.4,K);P['A'].update(rr=0,sh=-.13*w,rot=-.20*w,hx=-26*w+5*S(t*70)*w,lag=-3.2*w+.7*S(t*60)*w,shut=1.,hurt=1.,brow=1.2,mouth=(.5,.5));P['B'].update(shut=1.,brow=1.,rot=.08*w,hurt=.5);sh=16*w;xs,ys=scr(gx-60,gy-150);pre.append(lambda o:rings(o,q,xs,ys));post.append(lambda o:text(o,O.get('word','PEEP!'),540,470+8*S(q*50),190,'#ffd23e',max(.3,float(back(cl(q/.12))))));fl=2
    if n not in('fall','lie','launch','bump','peek','scream','stand','slip') and len(order)==1:cx=min(cx,1150-540/z) if k=='B' else max(cx,2+540/z)
    ox,oy=sh*S(t*97),sh*S(t*121+1);X=(uu-540+ox)/z+cx;Y=(vv-960+oy)/z+cy
    zb=max(1.0+(z-.9375)*.62,.95);bx=576+(cx-576)*.62;by=1010+(cy-1010)*.62
    if lying:
        zb,bx,by=1.25,560,1760;o=cv2.remap(BGs[2],((uu-540)/zb+bx).astype(np.float32),((vv-960)/zb+by).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)*.8;X,Y=rot(X,Y,cx,cy,1.18*s)
    else:o=cv2.remap(BGs[dof],((uu-540+ox*.6)/zb+bx).astype(np.float32),((vv-960+oy*.6)/zb+by+rp*S(uu*.006)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32);o=flashes(o,t,fl) if not bg_ else o
    o*=.93+.07*S(t*2.3)
    if wide and n!='fall':
        for x,ex,ey,ew in(('A',120,1868,130),('A',410,1772,150),('B',745,1745,160),('B',1060,1868,140)):fd=1-.5*min(1,-P[x].get('dy',0)/540);o*=(1-.55*fd*np.exp(-((X-ex)/ew)**2-((Y-ey)/20)**2))[...,None]
    if n=='fall':o*=(1-.5*np.exp(-((X-(F[k]['foot'][0]+p['dx']-s*600*r))/(200+650*r))**2-((Y-1880)/34)**2))[...,None]
    for x in order:
        p_,g_=P[x],GL[x];X_,Y_=X,Y
        if 'fly' in p_:
            dx_,dy_,sc_,ro_=p_['fly'];xc,yc=F[x]['foot'][0],1150.;X_,Y_=rot((X-xc-dx_)/sc_,(Y-yc-dy_)/sc_,0,0,ro_);X_,Y_=X_+xc,Y_+yc
        q_,rx,ry=body(o,x,X_,Y_,p_);tn_=np.array(TINT.get(bg_,(1,1,1)),np.float32);q_[...,:3]*=tn_;ar=next((a for a in pre if isinstance(a,tuple) and a[0]=='arm' and a[1]==x),None);up=next((a for a in pre if isinstance(a,tuple) and a[0]=='up'),None);G=[(m,glove(o,m,rx,ry,g_[m])*np.append(tn_,1)) for m in g_]
        if not ar and not up:
            for m,gq in G:
                if g_[m].get('s',1)<2:sd=cv2.GaussianBlur(cv2.resize(gq[...,3],(W//4,H//4)),(0,0),5*z/1.7);sd=cv2.resize(sd,(W,H));q_[...,:3]*=(1-.42*cv2.warpAffine(sd,np.float32([[1,0,6*z],[0,1,15*z]]),(W,H))/255)[...,None]
        o=over(o,q_)
        if ar and ar[4]>.03:o=sleeve(o,rx,ry,ar[2],ar[3],70,50,x,34*(1 if ar[4]>0 else 0))
        if up:
            for gn_,dx_,dy_,b_ in(((up[2],up[4],up[5],-14),) if x not in STR else ())+((up[3],up[6],up[7],14),):x0,y0=SHOU[gn_];x1,y1=GC[gn_][0]+dx_,GC[gn_][1]+dy_+100;o=sleeve(o,rx,ry,(x0,y0),(x1,y1),68,52,x,b_)
        for m,gq in G:
            if m==BIRD_G and CHICK is not None:
                bh=BIRDY(t,n,q,K)
                if bh is not None:o=over(o,chick(rx,ry,GC['B1'][0]+bh[0]+g_[m].get('x',0),GC['B1'][1]+bh[1]+g_[m].get('y',0),bh[2],bh[3],bh[4]))
            if g_[m].get('s',1)>3:gq=cv2.GaussianBlur(gq,(0,0),min(9,g_[m]['s']*.7))
            o=over(o,gq)
    for pz in pre:
        if callable(pz):o=pz(o)
        elif pz[0]=='smoke' and pz[1]>0:
            b=pz[1]
            for i in range(12):x=(pz[2]+(i-5.5)*120+(i-6)*90*b-cx)*z+540;y=(1850-110*rnd(i)*b*3-cy)*z+960;rr=(70+260*b*(.6+rnd(i*3)))*z;o=mix(o,np.array([205,196,212.]),(np.exp(-((uu-x)**2+(vv-y)**2)/(rr*rr+1))*.55*cl(1-b/.8))[...,None])
    if not lying and not bg_:
        b=np.exp(-((uu-(150+vv*.35)+40*S(t*.8))/(70+vv*.13))**2)*cl(1-vv/1500)**1.3;b2=np.exp(-((uu-(960-vv*.33)+40*S(t*.7+2))/(70+vv*.13))**2)*cl(1-vv/1500)**1.3;o=255-(255-o)*(1-b[...,None]*np.array([.05,.13,.24]))*(1-b2[...,None]*np.array([.24,.15,.07]))
    du=np.zeros((H//2,W//2),np.float32)
    for i in range(46):x=(rnd(i)*W+t*(14+30*rnd(i*3))+30*S(t*.9+i))%W;y=(rnd(i*5)*H-t*(16+36*rnd(i*7)))%H;cv2.circle(du,(int(x/2),int(y/2)),1+int(3*rnd(i*9)**3),float(.25+.6*rnd(i*11)),-1,cv2.LINE_AA)
    o+=cv2.resize(cv2.GaussianBlur(du,(0,0),1.3),(W,H))[...,None]*np.array([120,150,175])
    sm=cv2.resize(o.clip(0,255).astype(np.uint8),(W//4,H//4),interpolation=cv2.INTER_AREA).astype(np.float32);gl=cv2.GaussianBlur(np.maximum(sm-165,0)*1.5,(0,0),11);o=255-(255-o)*(1-cv2.resize(gl,(W,H))/255*.55)
    if z>1.4:o=o+(o-cv2.GaussianBlur(o,(0,0),2.2))*.38
    o*=VIG[...,None]
    for a_,b_,rows in HOOK: # the reason to care, said and shown big
        if a_<=t<b_:
            o*=(1-.6*np.exp(-((vv-1360)/230)**2))[...,None];k_=.8+.2*float(back(cl((t-a_)/.12))) if a_>0 else 1.
            for tx_,y_,sz_,col_ in rows:o=text(o,tx_,540,y_,sz_,col_,k_)
    if t<TITLE and not HOOK: # both names, big, from the very first frame
        o*=(1-.62*np.exp(-((vv-1400)/200)**2))[...,None];s1=1+.10*(1-cl(t/.15));o=text(o,f'FIGHT {NO}',540,1225,56,'#ffd23e',s1);o=text(o,NA,540,1322,min(150,int(1180/len(NA))),CAP['A'],s1);o=text(o,'VS',540,1412,58,'#ffffff',s1);o=text(o,NB,540,1502,min(150,int(1180/len(NB))),CAP['B'],s1)
    for f_ in post:o=f_(o)
    if (O.get('bars') if STORY else t>=TITLE) and n not in('lie','win','bump'):o=bars(o,t)
    w=next((w for w in WORDS if w[0]<=t<w[1]),None)
    if HOOK:o=phrase(o,t) if not (STORY and any(a_<=t<b_ for a_,b_,_ in HOOK)) else o
    elif w and w[3]!='ann':o=text(o,w[2],540,1480,104 if len(w[2])<9 else 84,CAP[w[3]],.82+.18*float(back(cl((t-w[0])/.09))))
    o=mix(o,255.,tw);ix,iy=int(rnd(fi)*63),int(rnd(fi*3)*63);o+=GR[iy:iy+H,ix:ix+W][...,None]*4.2
    return o.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    cv2.setNumThreads(1)
    if sys.argv[1]=='still':
        for t in sys.argv[2].split(','):cv2.imwrite(f'build/s_{t}.jpg',cv2.resize(frame(int(round(float(t)*30))),(432,768),interpolation=cv2.INTER_AREA))
    elif sys.argv[1]=='sheet': # one still per shot (two for long ones), numbered with time: build/sheet_EP.jpg
        ts=[]
        for i,x in enumerate(SH[:-1]):
            L=min(SH[i+1][0],D)-x[0];ts+=[x[0]+f*L for f in ((.42,) if L<.75 else (.25,.75))]
        ts=[0.]+ts;ims=[]
        for t in ts[int(sys.argv[2]) if len(sys.argv)>2 else 0::int(sys.argv[3]) if len(sys.argv)>3 else 1]:
            q=cv2.resize(frame(int(t*30)),(306,544),interpolation=cv2.INTER_AREA);cv2.putText(q,f'{t:.2f} {SH[shot(t)][1]}',(6,16),0,.45,(255,255,255),1);ims.append(q)
        while len(ims)%6:ims.append(ims[0]*0)
        cv2.imwrite(f'build/sheet_{EP}.jpg',np.vstack([np.hstack(ims[i:i+6]) for i in range(0,len(ims),6)]))
    else:
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1',out+'.tmp.mp4'],stdin=subprocess.PIPE)
        for f in range(a,b):p.stdin.write(frame(f).tobytes())
        p.stdin.close();r=p.wait();os.rename(out+'.tmp.mp4',out) if r==0 else 0;sys.exit(r)
