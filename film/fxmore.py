# more effects for brawl.py (from fight 11): vine, grove, sugar, sneeze, sprout, smoke, boom, chick, fuse, a bomb with a clock (TIMER), soot and heat on a fighter
# story file: fx('vine',t0,t1,k='A',land=.25) from B's glove to A's foot | fx('grove',t0,t1,at=[(x,z,height),..]) | fx('sugar',t0,t1,k='B') falls from A's gloves on B | fx('sneeze',t0,t1,k='B') | fx('sprout',t0,t1,k='B',s0=.3,s1=1.,x=,y=)
#   fx('smoke',t0,t1,k='A') | fx('boom',t0,t1,k='A') | fx('chick',t0,t1,path=[(t,x,y,size,turn),..],open=1,rocket=1,match=1) | fx('fuse',t0,t1,k='A',a=start,z=zero,x=,y=) | TIMER=(t0,zero,number,t1) | mv('A','soot',..0-1) mv('A','hot',..0-1) | WING={'A':middle x} in the rig
WING=globals().get('WING',{})
def paint(q,k,t,glv=0,X=None,Y=None):
    h=kf(MV[k].get('hot'),t);so=kf(MV[k].get('soot'),t)
    if h>.01 and not glv:
        c=q[...,:3];al=q[...,3:];sk=cl((c[...,1]*1.02-c[...,2])/26)[...,None]*cl((c.max(-1,keepdims=True)/np.maximum(al,1)*255-45)/40);k_=min(1.,h*1.35);L=c@np.array([.2,.6,.2],np.float32);T_=np.stack([L*.42,L*.52,L*1.48+al[...,0]*.06],-1);q[...,:3]=np.minimum(c*(1-sk*k_)+T_*sk*k_,al) # green skin goes red
    if so>.01 and X is not None: # smudges of soot; the skin keeps its own colour
        n=S(X*.031+1.3*S(Y*.019))+S(Y*.037+1.7*S(X*.023+2))+.6*S(X*.071+Y*.053)+.4*S(X*.13-Y*.11);m=(ss(.35,1.25,n)*.72*so+.10*so)[...,None];c=q[...,:3];al=np.maximum(q[...,3:],1);wh=cl((c.min(-1,keepdims=True)/al*255-165)/40);m=m*(1-wh);q[...,:3]=c*(1-m)+(al*np.array([.17,.16,.18],np.float32)+c*.12)*m
    return q
def tube(o,P,w0,w1,col=(52,150,66),leaves=0,sz=30,ph=0.):
    u=o.clip(0,255).astype(np.uint8).copy();n=len(P);P=np.asarray(P,np.float32)
    if n<2:return o
    f=lambda p:(int(p[0]*16),int(p[1]*16));wd=lambda i:w0+(w1-w0)*i/n
    for d,c_,sc in((0,tuple(v*.34 for v in col),1.36),(0,col,1.),(-.24,tuple(min(255,v*1.45+20) for v in col),.36)):
        for i in range(n-1):w=wd(i);cv2.line(u,f(P[i]+[d*w,d*w]),f(P[i+1]+[d*w,d*w]),c_,max(1,int(w*sc)),cv2.LINE_AA,4)
    o=u.astype(np.float32)
    if leaves:
        for j in range(1,leaves+1):
            i=min(n-2,int(j*n/(leaves+1)));d=P[i+1]-P[i];a=np.arctan2(d[1],d[0])+(1.1 if j%2 else -1.1)+.15*S(ph+j);p=P[i]+np.array([C(a),S(a)])*sz*.9;o=leaf(o,float(p[0]),float(p[1]),sz,float(a+np.pi))
    return o
def under(o,t,scr,yaw,z): # vines that grow out of the floor behind the fighters
    for kd,a,b,O in FXS:
        if kd!='grove' or not a<=t<b:continue
        for i,(x_,z_,h_) in enumerate(O['at']):
            px,s=proj(x_,z_,yaw);g=float(back(cl((t-a-i*.05)/.45)))*(1-float(ss(b-.2,b,t)));
            if g<=.02:continue
            H_=h_*800*g;P=[]
            for q in np.linspace(0,1,34):
                cu=max(0,q-.72)/.28;xx=px+s*(46*S(q*5+i*2+t*2.2)*q+(-1)**i*70*cu*C(cu*5));yy=1024+(1862-1024)*s-s*H_*(q-.10*cu*S(cu*5));P.append(scr(xx,yy))
            o=tube(o,P,44*s*z,14*s*z,leaves=6,sz=42*s*z,ph=t*4+i)
    return o
def _vine(o,t,a,b,O,at,scr,z,info,fi):
    if 'A' not in info or 'B' not in info:return o
    s=info['B'][1]*z;gx,gy=GC['B1'];x0,y0=at('B',gx-20,gy+10);f=F['A']['foot'];x1,y1=at('A',f[0]+O.get('dx',30),O.get('fy',1735));g=float(ss(0,O.get('land',.25),t-a));n=40;P=[];L=np.hypot(x1-x0,y1-y0)+1;nx,ny=-(y1-y0)/L,(x1-x0)/L;sl=O.get('slack',.16)
    for i in range(int(n*g)+1):q=i/n;w=(sl*L*np.sin(np.pi*q)*.6+26*s*S(q*9+t*7)*np.sin(np.pi*q));P.append((x0+(x1-x0)*q+nx*w,y0+(y1-y0)*q+ny*w))
    o=tube(o,P,34*s,22*s,leaves=6,sz=40*s,ph=t*5)
    if g>.95:th=np.linspace(0,6.6,30);sA=info['A'][1]*z;o=tube(o,[(x1+C(q)*62*sA,y1+S(q)*24*sA+q*2) for q in th],20*s,20*s)
    x,y=x0,y0;return o
def _sugar(o,t,a,b,O,at,scr,z,info,fi):
    if 'B' not in info:return o
    q=np.zeros((H//2,W//2,3),np.float32);k='B';x1,y1=at('B',FC['B'][0]+20,FC['B'][1]-190);x0,y0=at('A',GC['A2'][0]+90,GC['A2'][1]+60) if 'A' in info else (x1-60,y1-700);s=z*info['B'][1]
    for i in range(O.get('n',170)):
        d=.5;st=a+rnd(i)*(b-a-d*.8);u_=(t-st)/d
        if not 0<=u_<1.7:continue
        e=min(u_,1);x=x0+(x1-x0)*e+(rnd(i*3)-.5)*330*s*(.3+.7*e);y=y0+(y1-y0)*e**1.5+(rnd(i*5)-.5)*80*s-60*s*np.sin(np.pi*e)
        if u_>1:x+=(rnd(i*3)-.5)*260*s*(u_-1);y+=650*s*(u_-1)**2+40*s
        r=(5+10*rnd(i*7))*s;c_=[(255,255,255),(205,120,255),(120,215,255),(255,205,120)][i%4];an=t*6+i;bx=cv2.boxPoints(((x/2,y/2),(r,r),float(an*57)));cv2.fillPoly(q,[bx.astype(np.int32)],c_,cv2.LINE_AA)
    return o*(1-cv2.resize(q.max(-1),(W,H))[...,None]/255*.9)+cv2.resize(q,(W,H))+cv2.resize(cv2.GaussianBlur(q,(0,0),5),(W,H))*.9
def _sneeze(o,t,a,b,O,at,scr,z,info,fi):
    k=O['k'];s=z*info[k][1];q_=t-a;x0,y0=at(k,F[k]['c'][0]+30*SG[k],F[k]['c'][1]);sg=SG[k];u=o.clip(0,255).astype(np.uint8).copy();m=np.zeros((H//4,W//4),np.float32)
    for i in range(70):
        an=(rnd(i*3)-.5)*.75;v=(900+2600*rnd(i*7))*s;tt=q_-.02*rnd(i*11);
        if tt<0:continue
        dd=v*(1-np.exp(-tt*4))/4;x=x0+sg*dd*C(an);y=y0+dd*S(an)+240*s*tt*tt
        cv2.circle(m,(int(x/4),int(y/4)),max(1,int((12+44*rnd(i*5))*s*(.4+2.6*tt)/4)),float(.75*max(0,1-q_/(b-a))),-1)
        if i%2:cv2.circle(u,(int(x),int(y)),max(1,int(9*rnd(i*9)*s)),(255,250,255) if i%4 else (225,190,255),-1,cv2.LINE_AA)
    m=cv2.resize(cv2.GaussianBlur(m,(0,0),5),(W,H))[...,None];return mix(mix(o,u.astype(np.float32),max(0,1-q_/(b-a))),np.array([255,248,250.]),cl(m)*.8)
def _sprout(o,t,a,b,O,at,scr,z,info,fi):
    k=O['k'];s=z*info[k][1];w=float(cl((t-a)/O.get('d',.35)));g=mix(O.get('s0',0.),O.get('s1',1.),float(back(w)));x,y=at(k,O['x'],O['y']);x2,y2=at(k,O['x']+10*S(t*5),O['y']-120*g)
    if g<.05:return o
    P=[(mix(x,x2,q)+10*s*S(q*3),mix(y,y2,q)) for q in np.linspace(0,1,10)];o=tube(o,P,17*s*g**.5,11*s*g**.5);z_=92*s*g;fl=.12*S(t*9);o=leaf(o,x2-z_*.85,y2-z_*.35,z_,.45+fl);return leaf(o,x2+z_*.85,y2-z_*.35,z_,np.pi-.45-fl)
def _smoke(o,t,a,b,O,at,scr,z,info,fi):
    k=O['k'];s=z*info[k][1];x0,y0=at(k,O.get('x',FC[k][0]),O.get('y',FC[k][1]-230));m=np.zeros((H//4,W//4),np.float32)
    for i in range(16):u_=((t-a)*.8+rnd(i))%1;x=x0+(rnd(i*3)-.5)*130*s+60*s*S(u_*5+i)*u_;y=y0-u_*420*s;cv2.circle(m,(int(x/4),int(y/4)),max(1,int((20+70*u_)*s/4)),float(.6*(1-u_)*min(1,(t-a)*6)),-1)
    return mix(o,np.array([78,72,76.]),cv2.resize(cv2.GaussianBlur(m,(0,0),max(1,7*s)),(W,H))[...,None])
def _boom(o,t,a,b,O,at,scr,z,info,fi):
    k=O['k'];q=t-a;d=b-a
    if q<.07:return o*0+np.array([225,250,255.])
    s=z*info[k][1];x,y=at(k,FC[k][0],FC[k][1]+200);dx,dy=(uu-x),(vv-y)*1.02;r=np.hypot(dx,dy);th=np.arctan2(dy,dx);R0=(1350*(1-np.exp(-q*7)))*s+1;n=1+.10*S(th*7+q*5)+.07*S(th*13-q*9)+.05*S(th*23+1)+.05*S(r*.02-q*20);v=r/(R0*n);f=q/d
    al=cl((1.05-v)*7)*(1-ss(.35,1.,f+.25*(1-v)*0));hd=1-f*1.25;h=cl(1.15*hd+.35-v*.75) # heat from the middle
    c=np.stack([cl((h-.62)*2.6)*255,40+cl((h-.12)*1.5)*215,70+cl(h*2.4)*185],-1);o=o*(1-al[...,None]*.93)+c*al[...,None]*.93;ring_=np.exp(-((r-R0*1.5)/(26+90*q))**2)*cl(1-f*1.6);o=o+(ring_*230)[...,None]
    u=np.zeros((H//2,W//2,3),np.float32)
    for i in range(60):an=rnd(i*3)*6.283;vv_=(700+2600*rnd(i*7))*s;p0=vv_*(1-np.exp(-q*3.4))/3.4;p1=vv_*(1-np.exp(-max(0,q-.04)*3.4))/3.4;g=500*q*q*s;cv2.line(u,(int((x+C(an)*p1)/2),int((y+S(an)*p1+g)/2)),(int((x+C(an)*p0)/2),int((y+S(an)*p0+g)/2)),(60*(1-f),170*(1-f),255*(1-f)),4,cv2.LINE_AA)
    return o+cv2.resize(u,(W,H))*1.3
_CK={}
def _chick(o,t,a,b,O,at,scr,z,info,fi):
    n='chick_o.png' if O.get('open') else 'chick.png'
    if n not in _CK:q=cv2.imread(n,-1).astype(np.float32);q[...,:3]*=q[...,3:]/255;_CK[n]=q
    P=O['path'];g=lambda i,t_:kf([(p[0],p[i]) for p in P],t_);x,y=scr(g(1,t),g(2,t));sz=g(3,t)*z;an=g(4,t)
    if O.get('rocket'):
        q=np.zeros((H//4,W//4,3),np.float32)
        for i in range(44):
            tt=t-i*.0065
            if tt<a:break
            px,py=scr(g(1,tt),g(2,tt));e=i/44;r=sz*.40*(1-e*.75)*(.7+.5*rnd(i+fi*7));cv2.circle(q,(int((px+(rnd(i*3+fi)-.5)*sz*.25)/4),int((py+(rnd(i*5+fi)-.5)*sz*.25)/4)),max(1,int(r/4)),(20+190*max(0,.35-e)*2,70+185*(1-e)**1.5,255*(1-e*.5)),-1,cv2.LINE_AA)
        q=cv2.GaussianBlur(q,(0,0),max(1.5,sz/55));o=255-(255-o.clip(0,255))*(1-(cv2.resize(q,(W,H))/255*1.2).clip(0,1))
    M=cv2.getRotationMatrix2D((280,280),-np.degrees(an),sz/560);M[0,2]+=x-280;M[1,2]+=y-280+6*S(t*11)*z;o=over(o,cv2.warpAffine(_CK[n],M,(W,H),flags=cv2.INTER_AREA))
    if O.get('match'):
        mx,my=x-sz*.44,y-sz*.02;tx,ty=mx-sz*.20,my-sz*.42;u=o.clip(0,255).astype(np.uint8).copy();cv2.line(u,(int(mx),int(my)),(int(tx),int(ty)),(40,70,110),max(2,int(sz*.075)),cv2.LINE_AA);cv2.line(u,(int(mx),int(my)),(int(tx),int(ty)),(150,205,240),max(2,int(sz*.045)),cv2.LINE_AA);o=flame(u.astype(np.float32),tx,ty-sz*.04,sz*.13,t,-1);r=np.hypot(uu-tx,vv-ty);o=o+(np.exp(-(r/(sz*.9))**2)*75)[...,None]*np.array([.35,.7,1.])
    return o
def _fuse(o,t,a,b,O,at,scr,z,info,fi):
    k=O['k'];s=z*info[k][1];f=1-float(cl((t-O['a'])/(O['z']-O['a'])));x,y=at(k,O['x'],O['y']);n=26;L=O.get('len',330);P=[]
    for i in range(n+1):q=i/n*(.10+.90*f);P.append((x+O.get('sg',1)*(q*L*.55+26*S(q*7))*s,y-(L*(q*.75-.38*q*q)+14*S(q*9))*s))
    o=tube(o,P,17*s,15*s,(120,175,215));x1,y1=P[-1]
    if O.get('wet'):return o
    u=np.zeros((H//2,W//2,3),np.float32);r=np.hypot(uu-x1,vv-y1)
    for i in range(22):an=rnd(i+fi*3)*6.283;l=(30+95*rnd(i*5+fi))*s;c_=.3+.6*rnd(i*7+fi);cv2.line(u,(int((x1+C(an)*l*c_*.4)/2),int((y1+S(an)*l*c_*.4)/2)),(int((x1+C(an)*l)/2),int((y1+S(an)*l)/2)),(90,210,255),2,cv2.LINE_AA)
    return o+cv2.resize(u,(W,H))*1.2+(np.exp(-(r/(24*s))**2)*300+np.exp(-(r/(100*s))**2)*110)[...,None]*np.array([.45,.8,1.])
def timer(o,t): # a round bomb with the seconds between the two bars
    T_=globals().get('TIMER')
    if not T_ or not T_[0]<=t<T_[3]:return o
    if any(x<=t<y for x,y in T_[4:]):return o # hidden while somebody counts aloud
    a,ze,n,_=T_[:4];l=max(0.,n*(1-(t-a)/(ze-a)));k=int(np.ceil(l-1e-6));fr=l%1 if l>0 else 0;p=1+.13*max(0,(fr-.75)*4)+(.10*abs(S(t*16)) if 0<k<=3 else 0);big=t<globals().get('TITLE',0);x,y,R0=540,(330 if big else 262),(118 if big else 84)*p
    u=o.clip(0,255).astype(np.uint8).copy();cv2.circle(u,(x,int(y)),int(R0+8),(16,10,14),-1,cv2.LINE_AA);cc=(46,34,40) if k>3 else (40,30,190);cv2.circle(u,(x,int(y)),int(R0),cc,-1,cv2.LINE_AA);cv2.ellipse(u,(x,int(y)),(int(R0-9),int(R0-9)),0,-90,-90+360*l/n,(50,200,255),9,cv2.LINE_AA);cv2.ellipse(u,(int(x-R0*.36),int(y-R0*.42)),(int(R0*.24),int(R0*.13)),-40,0,360,(150,140,150),-1,cv2.LINE_AA)
    return text(u.astype(np.float32),str(k),x,y+4,int(R0*.98),'#ffffff' if k>3 else '#ffe14a',1.)
MORE={'vine':_vine,'sugar':_sugar,'sneeze':_sneeze,'sprout':_sprout,'smoke':_smoke,'boom':_boom,'chick':_chick,'fuse':_fuse}
