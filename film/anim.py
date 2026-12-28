# brings a picture of two fighters to life: heads, mouths, eyelids, gloves, snakes, camera, light. python3 anim.py still 1,2 | film a b out
import cv2,numpy as np,json,re,sys,subprocess
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920;t_=open('episodes/g01_words.js').read();J=lambda p:json.loads(re.search(p,t_)[1])
WORDS=J(r'WORDS=(\[\[.*?\]\]);');ST=J(r'const ST=(\[.*?\])');EN=J(r',EN=(\[.*?\])');WHO=J(r'WHO=(\[.*?\])');ENV=J(r'ENV=(\[.*?\])');D=8.9
LAY={k:np.load(f'lay_{k}.npy') for k in('A','B','A1','A2','B1','B2')};BG=cv2.imread('bg.png');BGs=[cv2.GaussianBlur(BG,(0,0),s) for s in(2.2,5,9)]
cl=lambda x,a=0.,b=1.:np.clip(x,a,b)
def ss(a,b,x):x=cl((x-a)/(b-a));return x*x*(3-2*x)
mix=lambda a,b,k:a+(b-a)*k;S=np.sin;C=np.cos
rnd=lambda n:(np.sin(n*127.1+311.7)*43758.5453)%1
env=lambda t:ENV[min(len(ENV)-1,max(0,int(round(t*30))))]
def viseme(t):
    w=next((w for w in WORDS if w[0]<=t<w[1]),None)
    if not w:return .5,.0
    c=w[2][min(len(w[2])-1,int((t-w[0])/(w[1]-w[0])*len(w[2])))]
    return (0.05,0) if c in'MBP' else (.75,1) if c in'OUWQ' else (.5,-.6) if c in'EIYSZCX' else (.2,0) if c in'FV' else (1.1,-.1) if c=='A' else (.6,0)
def talk(who,t):
    i=next((i for i in range(len(ST)) if ST[i]-.04<=t<EN[i]+.07),None)
    if i is None or WHO[i]!=who:return 0,0
    v=(env(t-.033)+2*env(t)+env(t+.033))/4;q=[viseme(t+d) for d in(-.045,-.015,.015,.045)];o=sum(x[0] for x in q)/4;r=sum(x[1] for x in q)/4
    return float(cl(o*(.25+.95*v),0,1)),r
lid=lambda t,ts:max([0]+[1-min(1,abs(t-b)/.085)**2 for b in ts])
F={'A':dict(foot=(300,1860),piv=(395,735),h0=690,h1=800,mx=[340,350,362,380,400,420,440,452,460],my=[644,647,651,655,655.5,651,641,624,616],c=(400,652),mw=52,jaw=800,open=34,face=(372,590,150),
 eyes=[([288,300,312,325,350,358,364],[586,572,565,561,562,569,588],[586,594,599,602,597,592,588]),([410,415,425,437,450,457,460],[556,541,532,526,523,525,530],[558,571,571,569,562,553,540])],lid=(150,96,116),lid2=(176,122,140),brow=[(325,528,52),(425,496,42)]),
 'B':dict(foot=(870,1860),piv=(880,735),h0=700,h1=810,mx=[786,797,810,830,850,875,893,904],my=[638,644,649,652,651,642,629,617],c=(850,646),mw=60,jaw=815,open=40,face=(845,580,160),
 eyes=[([749,755,765,782,800,808,812],[556,541,532,527,535,545,556],[560,574,581,585,580,570,558]),([851,857,870,885,902,912,917],[532,514,506,503,507,516,530],[540,554,561,562,556,547,534])],lid=(138,122,112),lid2=(160,146,134),brow=[(765,505,48),(872,480,50)])}
def samp(L,x,y):return cv2.remap(L,x.astype(np.float32),y.astype(np.float32),cv2.INTER_LINEAR if x[0,1]-x[0,0]>.8 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT).astype(np.float32)
def over(o,q):a=q[...,3:]/255;return o*(1-a)+q[...,:3]
def rot(x,y,cx,cy,a):c,s=np.cos(a),np.sin(a);return cx+(x-cx)*c+(y-cy)*s,cy-(x-cx)*s+(y-cy)*c
def body(o,k,X,Y,p):
    f=F[k];fx,fy=f['foot'];x=X-p.get('dx',0);y=Y;b=p.get('br',0);y=fy+(y-fy-p.get('dy',0))/(1+b);x=fx+(x-fx-p.get('sh',0)*(fy-y))/(1-b*.6);rx,ry=x,y
    w=1-ss(f['h0'],f['h1'],y);px,py=f['piv'];a=p.get('rot',0)*w;hx,hy=rot(x-p.get('hx',0)*w,y-p.get('hy',0)*w,px,py,a);x,y=hx,hy
    # hair and snakes follow a little later
    up=ss(470,250,y);x=x-p.get('lag',0)*up**1.5*9
    if k=='A':
        T=p['t']
        for cx,cy,r,q in((405,235,48,0.),(452,318,30,1.7),(150,395,48,3.1)):g=np.exp(-((x-cx)**2+(y-cy)**2)/(2*(r*.8)**2));x=x-g*7*S(T*3.1+q);y=y-g*5*S(T*2.3+q*2)
    for cx,cy,r in f['brow']:g=np.exp(-((x-cx)/r)**2-((y-cy)/22)**2);y=y+g*p.get('brow',0)*13+g*(x-cx)/r*p.get('ang',0)*(1 if cx<f['c'][0] else -1)*12
    if p.get('sq'):
        q,cx,cy=p['sq'];g=np.exp(-((x-cx)**2/(2*70**2)+(y-cy)**2/(2*80**2)));x=x-q*g*62;g2=np.exp(-((x-cx-150)**2/(2*60**2)+(y-cy-30)**2/(2*70**2)));x=x-q*g2*30
    # mouth: the jaw drops along the lip line
    op,rd=p.get('mouth',(0,0));cx,cy=f['c'];xs=cx+(x-cx)*(1+.35*max(rd,0)*op*np.exp(-((y-cy)/50)**2)) if rd>0 else cx+(x-cx)*(1+.12*rd*op*np.exp(-((y-cy)/40)**2-((x-cx)/90)**2))
    U=np.interp(xs,f['mx'],f['my']);ww=cl(1-np.abs((xs-(f['mx'][0]+f['mx'][-1])/2)/((f['mx'][-1]-f['mx'][0])/2))**2.4);chin=np.exp(-((x-cx)/(f['mw']*2.1))**4);s=op*f['open']*(ww*.999);sj=op*f['open']*np.maximum(ww,chin*.55)
    face=chin*(y<f['jaw']);yc=f['jaw'];below=(y>U)&(face>.01);v=np.where(below,U+(y-U-sj)*(yc-U)/np.maximum(yc-U-sj,1),y);v=np.where(below,np.maximum(v,U+.6),v);inside=(y>U-.3)&(y<U+s)&(ww>0)&(s>.8);v=mix(y,v,np.where(below,cl(chin*1.6),0))
    q=samp(LAY[k],xs,v)
    if op>.02:
        e=1/max(.3,(X[0,1]-X[0,0]));aa=cl(np.minimum(y-U+.4,U+s-y)*1.6*max(1,e/2));m=(aa*(s>.8)*cl(ww*14))[...,None];n=cl((y-U)/np.maximum(s,1));col=np.stack([mix(38,20,n),mix(18,10,n),mix(78,46,n)],-1)
        tg=cl((n-.58)/.12)*cl(1-((xs-cx-2)/(f['mw']*.66))**2)**.5;col=mix(col,np.stack([mix(120,100,n),mix(88,70,n),mix(196,170,n)],-1),tg[...,None]*.95)
        th=np.minimum(.40*s,12);te=cl((th-(y-U))*1.4)*cl(ww*7);gap=1-.35*np.exp(-(((xs-cx)%15.5-7.75)/.7)**2);tc=np.stack([226+0*n,240+0*n,250+0*n],-1)*(gap*(.8+.2*cl((y-U)/5)))[...,None];col=mix(col,tc,te[...,None])
        q[...,:3]=q[...,:3]*(1-m)+col*m;q[...,3:]=np.maximum(q[...,3:],m*255)
        lip=np.exp(-((y-U-s-2.2)/2.3)**2)*cl(ww*3)*cl(s/8)*.5;q[...,:3]*=(1-lip*.45)[...,None]
    bl=p.get('lid',0);bl=bl if isinstance(bl,tuple) else (bl,bl)
    for(ex,et,eb),b in zip(f['eyes'],bl):
        if b<.02:continue
        T0=np.interp(x,ex,et);B0=np.interp(x,ex,eb);ln=T0+(B0-T0+2)*b;in_=(x>ex[0]-1)&(x<ex[-1]+1);m=cl((y-T0+3)*.8)*cl((ln-y)*1.2)*in_;n=cl((y-T0)/np.maximum(B0-T0,4))[...,None];c=mix(np.array(f['lid']),np.array(f['lid2']),S(n*2.6));q[...,:3]=mix(q[...,:3],c,m[...,None]);la=np.exp(-((y-ln)/2.6)**2)*in_*cl(b*3);q[...,:3]=mix(q[...,:3],np.array([26,16,20.]),(la*.92)[...,None])
    return q,rx,ry
def glove(o,k,x,y,g):
    cx,cy={'A1':(262,812),'A2':(497,820),'B1':(712,815),'B2':(935,848)}[k];s=g.get('s',1);gx,gy=rot(x-g.get('x',0),y-g.get('y',0),cx,cy,g.get('r',0));return samp(LAY[k],cx+(gx-cx)/s,cy+(gy-cy)/s)
FT={}
def text(o,s,cx,cy,sz,col,sc=1):
    f=FT.setdefault(int(sz*sc),ImageFont.truetype('bungee.ttf',int(sz*sc)));im=Image.fromarray(o.clip(0,255).astype(np.uint8)[...,::-1]);d=ImageDraw.Draw(im);d.text((cx,cy),s,font=f,fill=col,anchor='mm',stroke_width=int(sz*sc*.12),stroke_fill='#110c18');return np.asarray(im)[...,::-1].astype(np.float32)
back=lambda x:1+2.7*(x-1)**3+1.7*(x-1)**2
GR=np.random.default_rng(5).normal(0,1,(H+64,W+64)).astype(np.float32);GR=cv2.GaussianBlur(GR,(0,0),.7)*1.6
uu,vv=np.meshgrid(np.arange(W,dtype=np.float32)+.5,np.arange(H,dtype=np.float32)+.5);VIG=1-.42*cl((np.hypot((uu-540)/760,(vv-900)/1150))**2.6)
C1=ST[1]-.17;C2=ST[2]-.17;C3=ST[3]-.2;PU=ST[3]+.72;IM=PU+.42;C5=IM+.98
def frame(fi):
    t=fi/30;sh=0;dof=1;fx=[]
    pa=dict(t=t,br=.006*S(t*3.2),sh=.012*S(t*1.9),rot=.035*S(t*2.1+.6),hy=3*S(t*3.2),lag=S(t*2.1),mouth=talk('her',t),lid=lid(t,[1.1,2.6,3.45,4.7]),ang=.1,brow=.2*S(t*2))
    pb=dict(t=t,br=.007*S(t*3.7+1),sh=.012*S(t*2.3+2),rot=.04*S(t*2.4+1),hy=3*S(t*3.7),lag=S(t*2.4),mouth=talk('him',t),lid=lid(t,[.7,2.2,3.3,4.6]),brow=.25*S(t*2.6))
    ga={'A1':dict(x=5*S(t*4),y=9*S(t*4+1),r=.05*S(t*4)),'A2':dict(x=5*S(t*4+2),y=9*S(t*4+3),r=.05*S(t*4+2))};gb={'B1':dict(x=5*S(t*4.6),y=8*S(t*4.6+1),r=.05*S(t*4.6)),'B2':dict(x=5*S(t*4.6+2),y=8*S(t*4.6+3),r=.04*S(t*4.6+2))}
    e=env(t)
    if t<C1:k=t/C1;cx,cy,z=mix(318,330,k),mix(700,650,k),mix(1.6,1.78,k);pa['rot']+=.05*ss(.9,1.5,t);pa['brow']+=.6*ss(.8,1.1,t);pa['hy']-=5*e
    elif t<C2:k=(t-C1)/(C2-C1);cx,cy,z=825,mix(660,640,k),mix(1.72,1.8,k);q=ss(0,.2,k)*(1-ss(.3,.45,k));pb['rot']+=.07*S((t-C1)*17)*q;pb['brow']+=.9*e;pb['hy']-=6*e;pb['lid']=max(pb['lid'],0)
    elif t<C3:k=(t-C2)/(C3-C2);cx,cy,z=mix(345,362,k),mix(610,600,k),mix(2.02,2.3,k);pa['ang']=.55*ss(.1,.5,k);pa['lid']=max(pa['lid'],.2*ss(.1,.5,k));pa['brow']-=.4;pa['rot']-=.05*ss(.2,.8,k);ga['A2']['y']+=mix(0,-16,ss(.6,.9,k));dof=2
    elif t<PU:
        q=t-C3;cx,cy,z=576,mix(1010,960,cl(q/.9)),mix(.985,1.06,cl(q/.9));b=abs(S(q*9.5));pa['dy']=-16*b;pb['dy']=-16*abs(S(q*9.5+1));pa['ang']=.6;pb['brow']=.9;pa['dx']=10*cl(q/.9);dof=0
    elif t<IM:
        q=(t-PU)/(IM-PU);cx,cy,z=mix(350,400,q),mix(700,760,q),mix(1.5,1.62,q);pa['ang']=.8;pa['mouth']=(.7*ss(0,.4,q),-.5);pa['sh']+=.05*q;pa['rot']+=.08*q;w=ss(0,.3,q)*(1-ss(.3,.42,q));s=1+12*cl((q-.36)/.64)**2.6;ga['A2']=dict(x=mix(0,30,q)-60*w,y=-40*w-10+30*cl((q-.4)/.6),s=s*(1-.12*w),r=-.25*w);sh=5*q;dof=2
    elif t<C5:
        q=t-IM;hit=.16;a=q-hit;cx,cy,z=mix(812,826,cl(q/.9)),610,mix(1.85,1.98,cl(q/.9));con=ss(-.02,.05,a)*(1-ss(.34,.55,a));wob=np.exp(-max(a-.4,0)*5)*S(max(a-.4,0)*38)*.35*(a>.4)
        pb.update(mouth=(.85*ss(-.05,.1,a)*(1-.4*ss(.4,.8,a)),1.),rot=.16*ss(0,.12,a)*(1-.5*ss(.4,.8,a))+wob*.12,hx=36*ss(0,.14,a)*(1-ss(.5,.85,a)),brow=1.1,sq=(con+wob,738,600),lid=(max(.9*con,.0),.0 if a<.3 else 0.),lag=-3*con)
        X0=mix(120,662,ss(0,1,cl(q/hit)))+18*ss(0,.12,a)-560*ss(.42,.7,a)**1.3;fx.append(('punch',X0,612+8*S(q*20)));sh=16*np.exp(-max(a,0)*7)*(a>0);dof=2
    else:
        q=t-C5;cx,cy,z=mix(826,830,q/1.8),mix(630,610,q/1.8),mix(1.62,1.8,cl(q/1.8));pb.update(rot=.13*S(t*3.0),hx=12*S(t*3.0),lid=(cl(.5+.18*S(t*4)),cl(.42+.18*S(t*4+1.5))),brow=.7,ang=-.4,sh=.02*S(t*3),lag=1.5*S(t*3-.7));fx.append(('stars',));gb['B1']['y']+=35;gb['B2']['y']+=35
    ox,oy=sh*S(t*97),sh*S(t*121+1);X=(uu-540+ox)/z+cx;Y=(vv-960+oy)/z+cy
    zb=1.0+(z-.9375)*.62;bx=576+(cx-576)*.62;by=1010+(cy-1010)*.62;o=cv2.remap(BGs[dof],((uu-540+ox*.6)/zb+bx).astype(np.float32),((vv-960+oy*.6)/zb+by).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(np.float32)
    lum=.93+.07*S(t*2.3);o*=lum
    if t>=C3 and t<PU:
        for ex,ey,ew in((120,1868,130),(410,1772,150),(745,1745,160),(1060,1868,140)):o*=(1-.55*np.exp(-((X-ex)/ew)**2-((Y-ey)/20)**2))[...,None]
    order=['A','B'] if not(C1<=t<C2) else ['B','A']
    if t>=IM:order=['B']
    if PU<=t<IM:order=['A']
    for k in order:
        p,g=(pa,ga) if k=='A' else (pb,gb)
        if k=='A' and C1<=t<C2:continue
        if k=='B' and (t<C1 or C2<=t<C3):continue
        q,rx,ry=body(o,k,X,Y,p);G=[(n,glove(o,n,rx,ry,g[n])) for n in g]
        for n,gq in G:
            if g[n].get('s',1)<2:a=cv2.GaussianBlur(cv2.resize(gq[...,3],(W//4,H//4)),(0,0),5*z/1.7);a=cv2.resize(a,(W,H));M_=np.float32([[1,0,6*z],[0,1,15*z]]);q[...,:3]*=(1-.42*cv2.warpAffine(a,M_,(W,H))/255)[...,None]
        o=over(o,q)
        for n,gq in G:
            if g[n].get('s',1)>3:gq=cv2.GaussianBlur(gq,(0,0),min(9,g[n]['s']*.7))
            o=over(o,gq)
    for f in fx:
        if f[0]=='punch':
            _,gx,gy=f;x,y=X-gx,Y-gy;arm=cl((62-np.abs(y-6+x*.03))*1.2)*cl((-x-62)*.4);n=cl(1-((y-6)/62)**2)**.5;fo=.9+.1*S(x*.09+S(y*.06)*1.5);c=np.stack([112*n+26,58*n+16,118*n+26],-1)*fo[...,None];o=o*(1-arm[...,None])+c*arm[...,None]
            a=.72;px,py=rot(x*.92,y*.92,0,0,a);gq=samp(LAY['A1'],px+262,py+812);v=abs(gx-662)*0
            if t-IM<.17 or t-IM>.6:gq=cv2.blur(gq,(61,1))
            o=over(o,gq)
        if f[0]=='stars':
            for i in range(5):
                a=t*4.4+i*1.2566;sx=(858+165*C(a)-cx)*z+540;sy=(292+34*S(a)-cy)*z+960;sz=(26+9*S(a))*z/1.6;pts=np.array([[sx+sz*(1 if j%2==0 else .46)*S(j*np.pi/5+t*2+i),sy-sz*(1 if j%2==0 else .46)*C(j*np.pi/5+t*2+i)] for j in range(10)]);pi=(pts*16).astype(np.int32);u=o.clip(0,255).astype(np.uint8).copy();cv2.fillPoly(u,[pi],(60,205,255),cv2.LINE_AA,4);cv2.polylines(u,[pi],True,(20,90,190),3,cv2.LINE_AA,4);o=u.astype(np.float32)
    # light beams, dust, glow, grain
    b=np.exp(-((uu-(150+vv*.35)+40*S(t*.8))/(70+vv*.13))**2)*cl(1-vv/1500)**1.3;b2=np.exp(-((uu-(960-vv*.33)+40*S(t*.7+2))/(70+vv*.13))**2)*cl(1-vv/1500)**1.3
    o=255-(255-o)*(1-b[...,None]*np.array([.05,.13,.24]))*(1-b2[...,None]*np.array([.24,.15,.07]))
    du=np.zeros((H//2,W//2),np.float32)
    for i in range(46):x=(rnd(i)*W+t*(14+30*rnd(i*3))+30*S(t*.9+i))%W;y=(rnd(i*5)*H-t*(16+36*rnd(i*7)))%H;cv2.circle(du,(int(x/2),int(y/2)),1+int(3*rnd(i*9)**3),float(.25+.6*rnd(i*11)),-1,cv2.LINE_AA)
    o+=cv2.resize(cv2.GaussianBlur(du,(0,0),1.3),(W,H))[...,None]*np.array([120,150,175])
    sm=cv2.resize(o.clip(0,255).astype(np.uint8),(W//4,H//4),interpolation=cv2.INTER_AREA).astype(np.float32);gl=cv2.GaussianBlur(np.maximum(sm-165,0)*1.5,(0,0),11);o=255-(255-o)*(1-cv2.resize(gl,(W,H))/255*.55)
    if z>1.4:o=o+(o-cv2.GaussianBlur(o,(0,0),2.2))*.38
    if PU+.12<t<IM or (t>=IM and t-IM<.5 and t-IM>.12):
        a=np.arctan2(vv-900,uu-(620 if t<IM else 380));r=np.hypot(uu-540,(vv-900)*.62);k=S(a*37+fi*1.9)*S(a*23-fi*2.7);o=mix(o,255.,(cl((k-.62)*4)*cl((r-430)/260)*.55)[...,None])
    o*=VIG[...,None]
    dt=t-IM-.16
    if 0<=dt<.62 and t<C5:
        s=float(back(cl(dt/.12)));al=1-cl((dt-.5)/.12);pts=np.array([[330+(1 if j%2 else 1.45+.25*rnd(j))*165*s*C(j*np.pi/14)*1.35,430+(1 if j%2 else 1.45+.25*rnd(j))*105*s*S(j*np.pi/14)] for j in range(28)]);u=o.clip(0,255).astype(np.uint8).copy();pi=(pts*16).astype(np.int32);cv2.fillPoly(u,[pi],(40,60,235),cv2.LINE_AA,4);cv2.polylines(u,[pi],True,(20,14,18),14,cv2.LINE_AA,4);u=text(u.astype(np.float32),'THUMP!',330,430,92,'#ffd23e',max(.2,s));o=mix(o,u,al)
    if t>=C3+.18 and t<PU:o=text(o,'FIGHT!',540,215,190,'#ffd23e',max(.3,float(back(cl((t-ST[3]+.03)/.16))))) if t>=ST[3]-.03 else o
    w=next((w for w in WORDS if (0 if w is WORDS[0] else w[0])<=t<w[1] and w[0]<=t),None)
    if w and w[3]!='ann':o=text(o,w[2],540,1560,104 if len(w[2])<9 else 84,'#d9a4ff' if w[3]=='her' else '#7fe0ff',.82+.18*float(back(cl((t-w[0])/.09))))
    fl=.95*(1-cl((t-IM)/.12)) if t>=IM else cl((t-IM+.05)/.05)*.8 if t>IM-.05 else 0
    o=mix(o,255.,fl*(1 if t<IM+.12 else 0))
    if .16<=t-IM<.2:o=mix(o,255.,.6)
    ix,iy=int(rnd(fi)*63),int(rnd(fi*3)*63);o+=GR[iy:iy+H,ix:ix+W][...,None]*4.2
    return o.clip(0,255).astype(np.uint8)
if __name__=='__main__':
    cv2.setNumThreads(1)
    if sys.argv[1]=='still':
        for t in sys.argv[2].split(','):cv2.imwrite(f'build/s_{t}.jpg',frame(int(round(float(t)*30))))
    else:
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-crf','18','-preset','veryfast','-threads','1',out],stdin=subprocess.PIPE)
        for f in range(a,b):p.stdin.write(frame(f).tobytes())
        p.stdin.close();sys.exit(p.wait())
