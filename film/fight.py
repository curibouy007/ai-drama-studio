from engine import *
import engine
E_=EN;D=EN[-1]+1.7
c=lambda n,d=.15:ST[n]-d
wt=lambda n,w:next(x[0] for x in WORDS if x[0]>=ST[n]-.01 and x[2].startswith(w))
# ---- shot list: (start, name)
SH=[(0,'nameA'),(wt(0,'BIG')-.05,'nameB'),(c(1),'talkA'),(c(2),'talkB'),(c(3),'round1'),(E_[3]+.1,'jabA'),(E_[3]+.5,'hitB'),(E_[3]+1.2,'hitB2'),(E_[3]+1.85,'flurry'),(c(4,.2),'dizzyB'),
 (c(5),'round2'),(c(6),'talkB2'),(E_[6]+.1,'miss'),(c(7,.12),'talkA2'),(E_[7]+.08,'jabA'),(E_[7]+.48,'hitB3'),(c(8,.12),'dizzyB'),(wt(8,'THREE')-.03,'three'),
 (c(10,.2),'round3'),(c(11),'focus'),(c(12,.12),'merge'),(E_[12]+.05,'windup'),(E_[12]+.8,'jabB'),(E_[12]+1.2,'hitA'),(E_[12]+1.70,'fall'),(E_[12]+3.0,'count'),(wt(13,'BIG')-.08,'win'),(c(14,.12),'talkW'),(E_[14]+.18,'next'),(D+9,'end')]
if __name__=='__main__' and sys.argv[1]=='list':print([(round(a,2),b) for a,b in SH],D);sys.exit()
def shot(t):
    i=max(i for i,s in enumerate(SH) if t>=s[0]);return SH[i][1],t-SH[i][0],SH[i+1][0]-SH[i][0],i
T0=lambda n,i=0:[s[0] for s in SH if s[1]==n][i]
def hp(t):
    b=1.;
    for n,i,v in(('hitB',0,.8),('hitB2',0,.62),('flurry',0,.42),('hitB3',0,.12)):b=mix(b,v,ss(.14,.4,t-T0(n,i)))
    return mix(1.,0.,ss(.14,.4,t-T0('hitA'))),b
def bars(o,t,a=1.):
    q=o.clip(0,255).astype(np.uint8).copy();h=hp(t)
    for i,(n,v,col) in enumerate(((NA,h[0],CA),(NB,h[1],CB))):
        x0=48 if i==0 else 560;w=472;y=128
        cv2.rectangle(q,(x0-7,y-7),(x0+w+7,y+41),(20,12,18),-1,cv2.LINE_AA);cv2.rectangle(q,(x0,y),(x0+w,y+34),(74,58,66),-1)
        if v>.01:
            k=int(w*v);xa=x0+w-k if i else x0;cc=col if v>.3 else (60,205,255);cv2.rectangle(q,(xa,y),(xa+k,y+34),cc,-1);cv2.rectangle(q,(xa+5,y+5),(xa+max(6,k-5),y+11),tuple(int(min(255,z*.6+110)) for z in cc),-1)
    q=q.astype(np.float32);q=text(q,NA,48+236,92,40,'#ffffff');q=text(q,NB,560+236,92,40,'#ffffff');return mix(o,q,a)
def capsule(o,X,Y,p0,p1,r,col):
    dx,dy=p1[0]-p0[0],p1[1]-p0[1];L=np.hypot(dx,dy)+1e-3;ux,uy=dx/L,dy/L;u=(X-p0[0])*ux+(Y-p0[1])*uy;v=-(X-p0[0])*uy+(Y-p0[1])*ux;d=np.hypot(u-cl(u,0,L),v);e=1/max(.3,X[0,1]-X[0,0]);m=cl((r-d)*e+.5);n=cl(1-(v/r)**2)**.5;f=.95+.035*S(u*.16+.9*S(v*.05+u*.02))+.03*S(u*.053+2)-.10*np.exp(-u/26.)*(u>0)
    cc=(col*(.25+.95*(n*.8+.2*cl(.5-v/r*.5))[...,None]))*f[...,None];return o*(1-m[...,None])+cc*m[...,None]
def tex(side):
    x0,x1,y0,y1=CLOTH_[side];p=engine.LAY[side][y0:y1,x0:x1,:3].astype(np.float32);p=np.hstack([p,p[:,::-1]]);p=np.vstack([p,p[::-1]]);m=p.reshape(-1,3).mean(0);return np.clip(m+(p-cv2.GaussianBlur(p,(0,0),18))*1.5+(cv2.GaussianBlur(p,(0,0),18)-m)*.5,0,255)
TX={k:tex(k) for k in('A','B')}
def sleeve(o,X,Y,p0,p1,r0,r1,side,bendy=0.):
    # an arm in the fighter's own cloth, with an elbow; r0 at the shoulder, r1 at the wrist
    p0,p1=np.array(p0,float),np.array(p1,float);d=p1-p0;n=np.array([-d[1],d[0]])/(np.hypot(*d)+1e-3);n=n if n[1]>0 else -n;P=[p0+(d*k)+n*bendy*4*k*(1-k) for k in np.linspace(0,1,9)]
    best=np.full(X.shape,1e9,np.float32);U=np.zeros_like(best);V_=np.zeros_like(best);RR=np.ones_like(best);acc=0.
    for i in range(8):
        a,b=P[i],P[i+1];e=b-a;L=np.hypot(*e)+1e-3;e=e/L;u=(X-a[0])*e[0]+(Y-a[1])*e[1];uc=cl(u,0,L);v=-(X-a[0])*e[1]+(Y-a[1])*e[0];ds=np.hypot(u-uc,v);k=(i+uc/L)/8;rr=mix(r0,r1,k)*(1+.05*S((acc+uc)*.11)+.035*S((acc+uc)*.27+1));q=ds-rr;m=q<best;best=np.where(m,q,best);U=np.where(m,acc+uc,U);V_=np.where(m,np.where(u!=uc,np.sign(v)*ds,v),V_);RR=np.where(m,rr,RR);acc+=L
    e=1/max(.3,X[0,1]-X[0,0]);m=cl(-best*e+.5)*ss(2,46,U);n_=cl(1-(V_/RR)**2)**.5;t=TX[side];c=cv2.remap(t,((U*.9)%(t.shape[1]-1)).astype(np.float32),((V_*.9+400)%(t.shape[0]-1)).astype(np.float32),cv2.INTER_LINEAR)
    fold=1+.10*S(U*.10+1.6*S(V_*.045+U*.012))*n_+.05*S(U*.23+V_*.06);sh=(.34+.78*(n_*.75+.25*cl(.5-V_/RR*.5)))*fold;return o*(1-m[...,None])+cl(c*sh[...,None],0,255)*m[...,None]
def sweat(o,a,x,y,sg,z,n=26):
    if a<0 or a>.75:return o
    u=o.clip(0,255).astype(np.uint8).copy()
    for i in range(n):
        an=-.9+1.9*rnd(i*3);v=(420+900*rnd(i*7))*z/1.8;vx,vy=sg*v*C(an),v*S(an)-260;px=x+vx*a;py=y+vy*a+900*a*a;R0=(3+9*rnd(i*5))*z/1.8*(1-a*.6);sp=np.hypot(vx,vy+1800*a);L=max(1.2,min(3.6,sp/420));ang=np.degrees(np.arctan2(vy+1800*a,vx))
        cv2.ellipse(u,(int(px),int(py)),(max(1,int(R0*L)),max(1,int(R0))),ang,0,360,(255,240,222),-1,cv2.LINE_AA);cv2.circle(u,(int(px-R0*.4),int(py-R0*.4)),max(1,int(R0*.4)),(255,255,255),-1,cv2.LINE_AA)
    return mix(o,u.astype(np.float32),.9*(1-ss(.45,.75,a)))
def ringdust(o,a,x,y,z):
    if a<0 or a>.7:return o
    R0=(60+700*ss(0,1,a/.5)**.6)*z;d=np.hypot((uu-x)/R0,(vv-y)/(R0*.22));return mix(o,np.array([215,205,220.]),(np.exp(-((d-1)/.32)**2)*.5*(1-a/.7))[...,None])
def fistside(o,X,Y,side,gx,gy,blur=0):
    # a glove on a sleeve coming in from the left (A) or right (B)
    if side=='A':o=sleeve(o,X,Y,(gx-760,gy+150),(gx-96,gy+8),92,58,'A',46);px,py=rot((X-gx)*.92,(Y-gy)*.92,0,0,.72);q=samp(LAY['A1'],px+262,py+812)
    else:o=sleeve(o,X,Y,(gx+760,gy+150),(gx+98,gy+10),100,64,'B',46);px,py=rot((X-gx)*.96,(Y-gy)*.96,0,0,-.62);q=samp(LAY['B2'],px+935,py+848)
    if blur:q=cv2.blur(q,(blur,1))
    return over(o,q)
def lines(o,fi,cx,cy,k=.55,r0=430):
    a=np.arctan2(vv-cy,uu-cx);r=np.hypot(uu-540,(vv-900)*.62);w=S(a*37+fi*1.9)*S(a*23-fi*2.7);return mix(o,255.,(cl((w-.62)*4)*cl((r-r0)/260)*k)[...,None])
def pow_(o,q,s_,x,y,sz=92,col=(40,60,235),tc='#ffd23e'):
    if not 0<=q<.62:return o
    s=float(back(cl(q/.12)));al=1-cl((q-.5)/.12);n=len(s_);pts=np.array([[x+(1 if j%2 else 1.45+.25*rnd(j))*(24*n+22)*s*sz/92*C(j*np.pi/14)*1.3,y+(1 if j%2 else 1.45+.25*rnd(j))*105*s*sz/92*S(j*np.pi/14)] for j in range(28)]);u=o.clip(0,255).astype(np.uint8).copy();pi=(pts*16).astype(np.int32);cv2.fillPoly(u,[pi],col,cv2.LINE_AA,4);cv2.polylines(u,[pi],True,(20,14,18),14,cv2.LINE_AA,4);return mix(o,text(u.astype(np.float32),s_,x,y,sz,tc,max(.2,s)),al)
def stars(o,t,sx0,sy0,rx,ry,z,n=5):
    u=o.clip(0,255).astype(np.uint8).copy()
    for i in range(n):
        a=t*4.4+i*6.2832/n;x,y=sx0+rx*C(a),sy0+ry*S(a);sz=(26+9*S(a))*z/1.6;pts=np.array([[x+sz*(1 if j%2==0 else .46)*S(j*np.pi/5+t*2+i),y-sz*(1 if j%2==0 else .46)*C(j*np.pi/5+t*2+i)] for j in range(10)]);pi=(pts*16).astype(np.int32);cv2.fillPoly(u,[pi],(60,205,255),cv2.LINE_AA,4);cv2.polylines(u,[pi],True,(20,90,190),3,cv2.LINE_AA,4)
    return u.astype(np.float32)
def confetti(o,q):
    u=o.clip(0,255).astype(np.uint8).copy();cc=[(62,210,255),(190,110,255),(255,190,80),(120,235,140),(70,90,250)]
    for i in range(90):
        x=(rnd(i)*1080+60*S(q*3+i));y=-80+(q*(420+330*rnd(i*3))-500*rnd(i*7)+200)
        if 0<y<1920:r=cv2.boxPoints(((float(x),float(y)),(12+14*rnd(i*5),float(8+16*abs(S(q*6+i)))),float(q*200+i*40)));cv2.fillPoly(u,[r.astype(np.int32)],cc[i%5],cv2.LINE_AA)
    return u.astype(np.float32)
NEXT=cv2.imread(NEXTART)
def frame(fi):
    t=fi/30;n,q,L,si=shot(t);k=cl(q/L)
    if n=='end':n,q,L='next',t-T0('next'),1.5
    sh=0;dof=1;pre=[];post=[];tw=0;order=[];cap_y=1560
    pa=dict(t=t,br=.006*S(t*3.2),sh=.012*S(t*1.9),rot=.035*S(t*2.1+.6),hy=3*S(t*3.2),lag=S(t*2.1),mouth=talk('her',t),lid=lid(t,[1.6,3.9,7.2,14.2,18.3,22.0]),ang=.1,brow=.2*S(t*2))
    pb=dict(t=t,br=.007*S(t*3.7+1),sh=.012*S(t*2.3+2),rot=.04*S(t*2.4+1),hy=3*S(t*3.7),lag=S(t*2.4),mouth=talk('him',t),lid=lid(t,[1.7,4.2,6.6,11.9,20.7,28.0]),brow=.25*S(t*2.6))
    ga={'A1':dict(x=5*S(t*4),y=9*S(t*4+1),r=.05*S(t*4)),'A2':dict(x=5*S(t*4+2),y=9*S(t*4+3),r=.05*S(t*4+2))};gb={'B1':dict(x=5*S(t*4.6),y=8*S(t*4.6+1),r=.05*S(t*4.6)),'B2':dict(x=5*S(t*4.6+2),y=8*S(t*4.6+3),r=.04*S(t*4.6+2))}
    e=env(t);cx,cy,z=576,1000,1.;wide=0
    if n=='nameA':cx,cy,z=mix(352,330,k),mix(735,700,k),mix(1.75,1.62,k);order=['A'];pa['ang']=.4;pa['lid']=max(pa['lid'],.12)
    elif n=='nameB':cx,cy,z=mix(818,830,k),mix(690,670,k),mix(1.78,1.68,k);order=['B'];pb['rot']+=.03
    elif n=='talkA':cx,cy,z=mix(318,330,k),mix(690,650,k),mix(1.62,1.8,k);order=['A'];pa['rot']+=.05*ss(.4,.9,k);pa['brow']+=.6*ss(.4,.7,k);pa['hy']-=5*e
    elif n=='talkB':cx,cy,z=825,mix(660,640,k),mix(1.72,1.82,k);order=['B'];w=ss(0,.2,k)*(1-ss(.3,.45,k));pb['rot']+=.07*S(q*17)*w;pb['brow']+=.9*e;pb['hy']-=6*e
    elif n in('round1','round2','round3'):
        wide=1;order=['A','B'];cy=mix(1010,960,cl(q/L));z=mix(.985,1.06,cl(q/L));dof=0;pa.update(knee=26*abs(S(q*8.5)),hip=20*S(q*8.5),turn=.5*S(q*8.5));pb.update(knee=26*abs(S(q*8.5+1)),hip=-20*S(q*8.5+1),turn=.5*S(q*8.5+1));pa['ang']=.6;pb['brow']=.9
        i={'round1':3,'round2':5,'round3':10}[n];s_='ROUND '+n[-1];tq=t-ST[i]
        if n=='round1' and t>=wt(3,'FIGHT')-.03:s_='FIGHT!';tq=t-wt(3,'FIGHT')+.03
        if n!='round1':
            pb['lid']=max(pb['lid'],.3 if n=='round2' else .42+.1*S(t*4));pb['sh']+=.02*S(t*3)
        if tq>=0:post.append(lambda o,s_=s_,tq=tq:text(o,s_,540,330,150 if len(s_)>6 else 190,'#ffd23e',max(.3,float(back(cl(tq/.16))))))
    elif n in('jabA','jabB'):
        A=n=='jabA';p,g,gn=(pa,ga,'A2') if A else (pb,gb,'B1');q1=cl(q/L);order=['A' if A else 'B'];cx=mix(350,400,q1) if A else mix(815,770,q1);cy,z=mix(700,760,q1),mix(1.5,1.62,q1);p['ang']=.8;p['mouth']=(.75*ss(0,.4,q1),-.5);p['rot']+=.08*q1*(1 if A else -1);w=ss(0,.3,q1)*(1-ss(.3,.42,q1));s=1+12*cl((q1-.36)/.64)**2.6;sg=1 if A else -1
        g[gn]=dict(x=sg*(mix(0,30,q1)-60*w),y=-40*w-10+30*cl((q1-.4)/.6),s=s*(1-.12*w),r=-sg*.25*w);sh=5*q1;dof=2;pre.append(lambda o:lines(o,fi,620 if A else 460,900) if q1>.25 else o);tw=cl((q-L+.05)/.05)*.8
    elif n in('hitB','hitB2','hitB3','hitA'):
        A=n=='hitA';p,g=(pa,ga) if A else (pb,gb);order=['A' if A else 'B'];hit=.14;q=q if q<hit+.02 else max(hit+.02,q-.10);a=q-hit;big=n in('hitB3','hitA');hold=.5 if big else .3;f=F['A' if A else 'B'];sg=-1 if A else 1
        con=ss(-.02,.05,a)*(1-ss(hold,hold+.2,a));wob=np.exp(-max(a-hold-.05,0)*5)*S(max(a-hold-.05,0)*38)*.35*(a>hold+.05)
        cx,cy,z=(mix(415,402,k) if A else mix(812,826,k)),(625 if A else 610),mix(1.85,2.0 if big else 1.95,k)*(1+(.10 if big else .07)*np.exp(-max(a,0)*7)*(a>-.01));px=482 if A else 738;py=(598 if A else 600)
        p.update(hurt=1.0*ss(-.03,.06,a),ang=-.9,mouth=(.62*ss(-.05,.1,a)*(1-.35*ss(hold,.9,a)),.5),rot=sg*(.18 if big else .13)*ss(0,.12,a)*(1-.5*ss(hold,.9,a))+wob*.12,hx=sg*(62 if big else 46)*ss(0,.12,a)*(1-ss(hold+.1,.95,a)),brow=1.1,sq=(con+wob,px,py,sg),shut=1. if -.02<a<hold+.25 else 0.,lid=.5 if a>=hold+.25 else 0.,lag=-3*sg*con)
        X0=px-sg*(76+540*(1-ss(0,1,cl(q/hit))))+sg*18*ss(0,.12,a)-sg*560*ss(hold+.05,hold+.32,a)**1.3;bl=61 if (q<hit+.01 or a>hold+.2) else 0
        pre.append(lambda o:fistside(o,X,Y,'B' if A else 'A',X0,py+12+8*S(q*20),bl))
        pre.append(lambda o:sweat(o,a,(px+sg*30-cx)*z+540,(py-10-cy)*z+960,sg,z,34 if big else 22))
        if a>-.04 and a<.4:pre.append(lambda o:lines(o,fi,700 if A else 380,900))
        sh=(34 if big else 22)*np.exp(-max(a,0)*8)*(a>0);dof=2;w_={'hitB':'THUMP!','hitB2':'WHACK!','hitB3':'KA-THUMP!','hitA':'KA-BOOM!'}[n];post.append(lambda o:pow_(o,a,w_,740 if A else 340,470,92 if len(w_)<8 else 78,(40,60,235) if not A else (190,60,30)))
        tw=.95*(1-cl(q/.12)) if n!='hitB2' else 0
        if 0<=a<.04:tw=max(tw,.6)
    elif n=='flurry':
        # wide exchange: stretchy cartoon punches
        wide=1;order=['B','A'];cx,cy,z=mix(576,590,k),mix(900,860,k),mix(1.1,1.2,k);dof=0;P=.3;j=int(q/P);u=(q%P)/P;w=ss(.05,.35,u)*(1-ss(.5,.95,u));gn='A2' if j%2==0 else 'A1';tx,ty=(262,-205) if gn=='A2' else (430,-190)
        ga[gn]=dict(x=tx*w,y=ty*w,r=(.75 if gn=='A2' else .35)*w);pa['sh']+=.10*w;pa.update(knee=30*w,hip=44*w,turn=1.*w,dx=26*w);pb.update(hip=30*w,knee=22*w,hurt=.9*w,ang=-.7);pa['ang']=.8;pa['mouth']=(.5,-.5);pb['rot']=.05+.12*w*(1 if j%2==0 else .8);pb['hx']=22*w;pb['sh']=-.05*w;pb['brow']=1.;pb['mouth']=(.5*w,.4);pb['shut']=1. if w>.35 else 0.;post.append(lambda o:sweat(o,(q%P)-.09,(770-cx)*z+540,(610-cy)*z+960,1,z*1.3,14));sh=9*w
        a0=(500,905) if gn=='A2' else (190,900);gc=(497,820) if gn=='A2' else (262,812);pre.append(('armA',a0,(gc[0]+tx*w-30*w,gc[1]+ty*w+95-60*w),w,gn))
        W_=['POW','BIFF','BAM','THUMP'];post.append(lambda o:pow_(o,(q%P)-.08,W_[j%4],[760,840,700,820][j%4],[430,560,520,440][j%4],74,(40,60,235) if j%2==0 else (200,90,30)))
    elif n=='dizzyB':
        cx,cy,z=mix(826,830,k),mix(640,620,k),mix(1.62,1.76,k);order=['B'];hv=si>12;pb.update(rot=.13*S(t*3.0),hx=12*S(t*3.0),lid=(cl(.5+.18*S(t*4)),cl(.42+.18*S(t*4+1.5))),brow=.7,ang=-.6,hurt=.75,hip=16*S(t*3+1),sh=.02*S(t*3),lag=1.5*S(t*3-.7));gb['B1']['y']+=35;gb['B2']['y']+=35;post.append(lambda o:stars(o,t,(858-cx)*z+540,(292-cy)*z+960,165*z,34*z,z,7 if hv else 5))
    elif n=='talkB2':cx,cy,z=825,mix(655,630,k),mix(1.72,1.92,k);order=['B'];pb['ang']=.7;pb['brow']=-.3;pb['hy']-=6*e;gb['B1']['y']-=20*ss(.4,.9,k);gb['B2']['y']-=20*ss(.4,.9,k);pb['lid']=0
    elif n=='miss':
        wide=1;order=['A','B'];cx,cy,z=mix(576,560,k),mix(900,880,k),1.12;dof=0;P=.62;j=int(q/P);u=(q%P)/P;w=ss(.08,.38,u)*(1-ss(.55,.95,u));d=ss(.0,.3,u)*(1-ss(.6,1.,u));gn='B1' if j%2==0 else 'B2';tx,ty=(-275,-185) if gn=='B1' else (-400,-215)
        gb[gn]=dict(x=tx*w,y=ty*w,r=(-.75 if gn=='B1' else -.35)*w);pb['sh']-=.09*w;pb.update(knee=26*w,hip=-46*w,turn=1.*w,dx=-30*w);pb['ang']=.7;pb['mouth']=(.6*w,-.4)
        if j%2==0:pa.update(sh=pa['sh']-.13*d,rot=-.10*d,br=-.035*d,hip=-34*d,knee=30*d)
        else:pa.update(br=-.16*d,rot=.07*d,hy=26*d)
        pa['brow']=-.2;pa['ang']=.4;pa['mouth']=(.25*d,-.6);gc=(712,815) if gn=='B1' else (935,848);a0=(690,900) if gn=='B1' else (1010,930);pre.append(('armB',a0,(gc[0]+tx*w+30*w,gc[1]+ty*w+95-60*w),w,gn));post.append(lambda o:pow_(o,(q%P)-.2,['MISS!','WHIFF!'][j%2],[300,420][j%2],[330,300][j%2],74,(150,120,90),'#ffffff'))
    elif n=='talkA2':cx,cy,z=mix(345,358,k),mix(620,605,k),mix(1.95,2.1,k);order=['A'];pa['ang']=.5;pa['lid']=max(pa['lid'],.2);pa['rot']-=.06*k;dof=2
    elif n in('three','merge'):
        order=['A'];cx,cy,z=360,mix(720,690,k),mix(1.18,1.3,k);dof=2
        if n=='three':sp=300+26*S(t*2.4);pa['rot']+=.03;pa['ang']=.3
        else:sp=300*(1-ss(.05,.62,k));pa.update(ang=-1.2,brow=1.3,lid=0,hurt=.95*ss(.02,.2,k),rot=.05*S(t*14)*ss(.2,.5,k),hx=8*S(t*31)*ss(.3,.6,k));cx,cy,z=mix(360,372,k),mix(690,630,k),mix(1.3,1.8,ss(.4,1,k))
        tw=0
    elif n=='focus':cx,cy,z=mix(828,835,k),mix(620,585,k),mix(1.9,2.4,k);order=['B'];pb.update(ang=1.,brow=-.7,lid=.18,rot=.03);dof=2
    elif n=='windup':cx,cy,z=mix(835,800,k),mix(640,700,k),mix(1.7,1.45,k);order=['B'];w=ss(0,.6,k);pb.update(ang=1.1,brow=-.6,sh=.10*w,rot=.10*w,mouth=(.35+.4*w,-.6),lid=.1);gb['B1']=dict(x=55*w+4*S(t*60)*w,y=70*w+4*S(t*47)*w,r=.4*w,s=1+.12*w);dof=2;pre.append(lambda o:lines(o,fi,540,960,.4*k,520));sh=4*w
    elif n=='fall':
        order=['A'];wide=1;w0=.34;T1=.42;a=cl((q-w0)/T1);r=a*a*a;b1=q-w0-T1;bo=max(0.,S(cl(b1/.24)*np.pi))*(b1>0);cx,cy,z=mix(420,40,ss(w0,w0+T1,q)),mix(980,1190,ss(w0,w0+T1,q)),mix(1.0,.84,ss(w0,w0+T1,q));dof=0
        pa.update(rr=-1.50*r+.10*bo+.05*S(q*15)*(1-a)*ss(0,.2,q),dx=40*a+180*r,ry=-46*r-70*bo,mouth=(.55*(1-.6*r),.4),hurt=1.,shut=1.,brow=.9,ang=-.9,rot=-.12+.1*S(q*13)*(1-a),knee=30*ss(0,.3,q)*(1-a),hip=26*S(q*15)*(1-a));bq=b1;sh=40*np.exp(-max(bq,0)*8)*(bq>0);pre.append(('smoke',bq));pre.append(lambda o:ringdust(o,bq,(-250-cx)*z+540,(1850-cy)*z+960,z));post.append(lambda o:pow_(o,bq,'BOOM!',430,800,120))
    elif n=='count':
        # she lies on her back, seen from above her head
        order=['A'];cx,cy,z=mix(350,345,k),mix(640,650,k),mix(1.25,1.38,k);dof=2;pa.update(rot=.05*S(t*2),shut=1.,sleep=1,mouth=(.12+.06*S(t*3),0),brow=.6,ang=-.5);pre.append(('lie',));wn=[(m,w) for m,w in(('1','ONE'),('2','TWO'),('3','THREE')) if t>=wt(13,w)-.03]
        if wn:m,w=wn[-1];tq=t-wt(13,w)+.03;post.append(lambda o:text(o,m,540,400,330,'#ffffff',max(.3,float(back(cl(tq/.15))))))
        post.append(lambda o:stars(o,t,560,650,300,70,2.0,6))
    elif n=='win':order=['B'];j=abs(S(q*8));cx,cy,z=850,mix(735,720,k),mix(1.36,1.42,k);pb.update(dy=-70*j,brow=.8,mouth=(.75,-.5),lid=0,rot=.08*S(q*8),lag=2*C(q*8));gb['B1']=dict(x=-20,y=-250-40*j,r=-.25);gb['B2']=dict(x=65,y=-290-40*j,r=.55);pre.append(('up',));post+= [lambda o:confetti(o,q+.25),lambda o:text(o,'WINNER!',540,300,170,'#ffd23e',max(.3,float(back(cl(q/.18)))))]
    elif n=='talkW':order=['B'];cx,cy,z=828,mix(650,630,k),mix(1.68,1.82,k);pb['brow']=.6+.7*e;pb['hy']-=8*e;pb['lid']=0;post.append(lambda o:confetti(o,q+1.3))
    if n=='next':
        kk=.945+.03*cl(q/1.6);h,w=NEXT.shape[:2];o=cv2.warpAffine(NEXT,np.float32([[kk,0,540-w/2*kk],[0,kk,960-h/2*kk]]),(W,H),flags=cv2.INTER_AREA,borderMode=cv2.BORDER_REFLECT).astype(np.float32);o*=(1-.55*np.exp(-((vv-270)/230)**2))[...,None];s=max(.2,float(back(cl(q/.2))));o=text(o,'NEXT FIGHT',540,120,78,'#ffffff',s);o=text(o,NEXTA,540,225,112,'#8affb0',s);o=text(o,'VS',540,318,64,'#ffd23e',s);o=text(o,NEXTB,540,410,112,'#ff9a6a',s);o=mix(o,255.,.8*(1-cl(q/.1)))
        return (o*VIG[...,None]).clip(0,255).astype(np.uint8)
    if order==['B']:cx=min(cx,1150-540/z)
    ox,oy=sh*S(t*97),sh*S(t*121+1);X=(uu-540+ox)/z+cx;Y=(vv-960+oy)/z+cy
    zb=1.0+(z-.9375)*.62;zb=max(zb,.95);bx=576+(cx-576)*.62;by=1010+(cy-1010)*.62
    lying=any(isinstance(p_,tuple) and p_[0]=='lie' for p_ in pre)
    if lying:
        zb,bx,by=1.25,560,1760;o=cv2.remap(BGs[2],((uu-540)/zb+bx).astype(np.float32),((vv-960)/zb+by).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)*.8;X,Y=rot(X,Y,cx,cy,1.18)
    else:rp=0. if n!='fall' else 13*S(q*46)*np.exp(-max(bq,0)*5)*(bq>0);o=cv2.remap(BGs[dof],((uu-540+ox*.6)/zb+bx).astype(np.float32),((vv-960+oy*.6)/zb+by+rp*S(uu*.006)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    o*=.93+.07*S(t*2.3)
    if wide and n!='fall':
        for ex,ey,ew in((120,1868,130),(410,1772,150),(745,1745,160),(1060,1868,140)):o*=(1-.55*np.exp(-((X-ex)/ew)**2-((Y-ey)/20)**2))[...,None]
    if n=='fall':o*=(1-.5*np.exp(-((X-(300+pa['dx']-600*r))/(200+650*r))**2-((Y-1880)/34)**2))[...,None]
    def draw(o,kk,X,Y,al=1.):
        p,g=(pa,ga) if kk=='A' else (pb,gb);q_,rx,ry=body(o,kk,X,Y,p)
        ar=next((p_ for p_ in pre if isinstance(p_,tuple) and p_[0]=='arm'+kk),None);up=any(isinstance(p_,tuple) and p_[0]=='up' for p_ in pre) and kk=='B'
        G=[(m,glove(o,m,rx,ry,g[m])) for m in g];o1=o
        if not ar and not up:
            for m,gq in G:
                if g[m].get('s',1)<2:a=cv2.GaussianBlur(cv2.resize(gq[...,3],(W//4,H//4)),(0,0),5*z/1.7);a=cv2.resize(a,(W,H));q_[...,:3]*=(1-.42*cv2.warpAffine(a,np.float32([[1,0,6*z],[0,1,15*z]]),(W,H))/255)[...,None]
        o1=over(o1,q_)
        if ar and ar[3]>.03:o1=sleeve(o1,rx,ry,ar[1],ar[2],66 if kk=='A' else 74,46 if kk=='A' else 54,kk,34)
        if up:o1=sleeve(o1,rx,ry,(700,900),(706,664),66,50,'B',-14);o1=sleeve(o1,rx,ry,(1030,900),(1058,690),70,54,'B',14)
        for m,gq in G:
            if g[m].get('s',1)>3:gq=cv2.GaussianBlur(gq,(0,0),min(9,g[m]['s']*.7))
            o1=over(o1,gq)
        return o1 if al>=1 else mix(o,o1,al)
    if n in('three','merge') and sp>4:
        o=draw(o,'A',X+sp,Y+14*S(t*3),.62);o=draw(o,'A',X-sp,Y+14*S(t*3+2),.62);o=draw(o,'A',X,Y)
    else:
        for kk in order:o=draw(o,kk,X,Y)
    for p_ in pre:
        if callable(p_):o=p_(o)
        elif p_[0]=='smoke' and p_[1]>0:
            b=p_[1]
            for i in range(12):x=(-900+i*120+(i-6)*90*b-cx)*z+540;y=(1850-110*rnd(i)*b*3-cy)*z+960;rr=(70+260*b*(.6+rnd(i*3)))*z;o=mix(o,np.array([205,196,212.]),(np.exp(-((uu-x)**2+(vv-y)**2)/(rr*rr+1))*.55*cl(1-b/.8))[...,None])
    b=np.exp(-((uu-(150+vv*.35)+40*S(t*.8))/(70+vv*.13))**2)*cl(1-vv/1500)**1.3;b2=np.exp(-((uu-(960-vv*.33)+40*S(t*.7+2))/(70+vv*.13))**2)*cl(1-vv/1500)**1.3
    if not lying:o=255-(255-o)*(1-b[...,None]*np.array([.05,.13,.24]))*(1-b2[...,None]*np.array([.24,.15,.07]))
    du=np.zeros((H//2,W//2),np.float32)
    for i in range(46):x=(rnd(i)*W+t*(14+30*rnd(i*3))+30*S(t*.9+i))%W;y=(rnd(i*5)*H-t*(16+36*rnd(i*7)))%H;cv2.circle(du,(int(x/2),int(y/2)),1+int(3*rnd(i*9)**3),float(.25+.6*rnd(i*11)),-1,cv2.LINE_AA)
    o+=cv2.resize(cv2.GaussianBlur(du,(0,0),1.3),(W,H))[...,None]*np.array([120,150,175])
    sm=cv2.resize(o.clip(0,255).astype(np.uint8),(W//4,H//4),interpolation=cv2.INTER_AREA).astype(np.float32);gl=cv2.GaussianBlur(np.maximum(sm-165,0)*1.5,(0,0),11);o=255-(255-o)*(1-cv2.resize(gl,(W,H))/255*.55)
    if z>1.4:o=o+(o-cv2.GaussianBlur(o,(0,0),2.2))*.38
    o*=VIG[...,None]
    if n in('nameA','nameB'):
        s_,col=(NA,'#d9a4ff') if n=='nameA' else (NB,'#ff9a5a');s=max(.3,float(back(cl(q/.16)))) if n=='nameB' else 1+.12*(1-cl(q/.15));o*=(1-.6*np.exp(-((vv-1500)/170)**2))[...,None];o=text(o,s_,540,1500,185 if len(s_)<7 else 128,col,s);o=mix(o,255.,.7*(1-cl(q/.1)) if n=='nameB' else 0)
    for f_ in post:o=f_(o)
    if t>=T0('round1') and t<T0('win') and n not in('count',):o=bars(o,t)
    w=next((w for w in WORDS if w[0]<=t<w[1]),None)
    if w and w[3]!='ann':o=text(o,w[2],540,cap_y,104 if len(w[2])<9 else 84,'#d9a4ff' if w[3]=='her' else '#ffb27a',.82+.18*float(back(cl((t-w[0])/.09))))
    o=mix(o,255.,tw)
    ix,iy=int(rnd(fi)*63),int(rnd(fi*3)*63);o+=GR[iy:iy+H,ix:ix+W][...,None]*4.2
    return o.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    cv2.setNumThreads(1)
    if sys.argv[1]=='still':
        for t in sys.argv[2].split(','):cv2.imwrite(f'build/s_{t}.jpg',frame(int(round(float(t)*30))))
    else:
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','19','-preset','veryfast','-threads','1',out+'.tmp.mp4'],stdin=subprocess.PIPE)
        for f in range(a,b):p.stdin.write(frame(f).tobytes())
        p.stdin.close();r=p.wait();os.rename(out+'.tmp.mp4',out) if r==0 else 0;sys.exit(r)
