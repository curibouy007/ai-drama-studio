# brings a picture of two fighters to life: heads, mouths, eyelids, gloves, snakes, camera, light. python3 anim.py still 1,2 | film a b out
import cv2,numpy as np,json,re,sys,subprocess
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920;import os
EP=os.environ.get('EP','n01');t_=open(f'episodes/{EP}_words.js').read();J=lambda p:json.loads(re.search(p,t_)[1])
WORDS=J(r'WORDS=(\[\[.*?\]\]);');ST=J(r'const ST=(\[.*?\])');EN=J(r',EN=(\[.*?\])');WHO=J(r'WHO=(\[.*?\])');ENV=J(r'ENV=(\[.*?\])')
LAY={k:np.load(f'lay/{EP}/{k}.npy') for k in('A','B','A1','A2','B1','B2')};BG=cv2.imread(f'lay/{EP}/bg.png');BGs=[cv2.GaussianBlur(BG,(0,0),s) for s in(2.2,5,9)]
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
exec(open(f'rigs/{EP}.py').read())
for _k in F: # lid colours from the skin above the eye when the rig gives only a point; glove centres from the layers
    if 'lidp' in F[_k]:_x,_y=F[_k]['lidp'];_c=LAY[_k][_y-3:_y+4,_x-5:_x+6,:3].reshape(-1,3).astype(float).mean(0);F[_k]['lid']=tuple(_c*.93);F[_k]['lid2']=tuple(np.minimum(255,_c*1.12))
GC={'A1':(262,812),'A2':(497,820),'B1':(712,815),'B2':(935,848)}
if EP!='n01':
    for _k in GC:_w=LAY[_k][...,3]>128;_ys,_xs=np.where(_w);GC[_k]=(float(_xs.min()+_xs.max())/2,float(_ys.min()+_ys.max())/2-15)
SHUT={}
for _k,_L in(('A',LAY['A']),('B',LAY['B'])):
    # the same face with the eyes painted over with skin, for eyes that are shut tight
    _m=np.zeros(_L.shape[:2],np.uint8)
    for _ex,_et,_eb in F[_k]['eyes']:cv2.fillPoly(_m,[np.array(list(zip(_ex,_et))+list(zip(_ex,_eb))[::-1],np.int32)],255)
    _d=cv2.dilate(_m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25)));_i=cv2.inpaint(_L[...,:3],_d,9,cv2.INPAINT_TELEA);_i=cv2.GaussianBlur(np.maximum(_i,(np.array(F[_k]['lid'])*.97).astype(np.uint8)),(0,0),6);_w=cv2.GaussianBlur(cv2.dilate(_m,np.ones((15,15))).astype(np.float32),(0,0),3.2)[...,None]/255
    SHUT[_k]=np.dstack([(_i*np.ones(3)).astype(np.uint8),(_w[...,0]*255).astype(np.uint8)])
def seg_(x,y,a,b):
    ax,ay=a;bx,by=b[0]-ax,b[1]-ay;t=cl(((x-ax)*bx+(y-ay)*by)/(bx*bx+by*by+1e-6));return np.hypot(x-ax-t*bx,y-ay-t*by)-(2.1+1.9*S(np.pi*(.15+.7*t)))
def samp(L,x,y):return cv2.remap(L,x.astype(np.float32),y.astype(np.float32),cv2.INTER_LINEAR if x[0,1]-x[0,0]>.8 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT).astype(np.float32)
def over(o,q):a=q[...,3:]/255;return o*(1-a)+q[...,:3]
def rot(x,y,cx,cy,a):c,s=np.cos(a),np.sin(a);return cx+(x-cx)*c+(y-cy)*s,cy-(x-cx)*s+(y-cy)*c
def body(o,k,X,Y,p):
    f=F[k];fx,fy=f['foot'];x=X-p.get('dx',0);y=Y
    if p.get('rr'):x,y=rot(x,y-p.get('ry',0),fx,fy,p['rr'])
    b=p.get('br',0);y=fy+(y-fy-p.get('dy',0))/(1+b);x=fx+(x-fx-p.get('sh',0)*(fy-y))/(1-b*.6);rx,ry=x,y
    kn=p.get('knee',0)
    if kn:y=np.where(y<1180+kn,y-kn,1180+(y-1180-kn)*(fy-1180)/(fy-1180-kn));y=np.where(Y>fy,Y,y) if not p.get('rr') else y
    if p.get('hip'):x=x-p['hip']*np.exp(-((y-1230)/330)**2)
    if p.get('turn'):x=fx+(x-fx)/(1-abs(p['turn'])*.09*np.exp(-((y-930)/330)**2))
    rx,ry=x,y
    w=1-ss(f['h0'],f['h1'],y);px,py=f['piv'];a=p.get('rot',0)*w;hx,hy=rot(x-p.get('hx',0)*w,y-p.get('hy',0)*w,px,py,a);x,y=hx,hy
    # hair and snakes follow a little later
    up=ss(470,250,y);x=x-p.get('lag',0)*up**1.5*9
    if p.get('wing'): # wings flutter: everything beside the body stretches and folds
        g=ss(150,215,np.abs(x-p.get('wingc',868)))*ss(560,640,y)*(1-ss(900,960,y));x=x+np.sign(x-p.get('wingc',868))*g*p['wing']*70;y=y-g*p['wing']*40
    if k=='A' and EP=='n01':
        T=p['t']
        for cx,cy,r,q in((405,235,48,0.),(452,318,30,1.7),(150,395,48,3.1)):g=np.exp(-((x-cx)**2+(y-cy)**2)/(2*(r*.8)**2));x=x-g*7*S(T*3.1+q);y=y-g*5*S(T*2.3+q*2)
    for cx,cy,r in f['brow']:g=np.exp(-((x-cx)/r)**2-((y-cy)/22)**2);y=y+g*p.get('brow',0)*13+g*(x-cx)/r*p.get('ang',0)*(1 if cx<f['c'][0] else -1)*12
    if p.get('sq'):
        q,cx,cy,sg=p['sq'];g=np.exp(-((x-cx)**2/(2*70**2)+(y-cy)**2/(2*80**2)));x=x-sg*q*g*62;g2=np.exp(-((x-cx-sg*150)**2/(2*60**2)+(y-cy-30)**2/(2*70**2)));x=x-sg*q*g2*30
    fr=p.get('hurt',0)
    if fr:
        cx,cy=f['c'];tl=(f['my'][-1]-f['my'][0])/(f['mx'][-1]-f['mx'][0]);v=(x-cx)/f['mw'];yl=cy+tl*(x-cx)*.8;g=np.exp(-((y-yl)/44)**2)*np.exp(-(np.abs(v)/1.55)**4);y=y-fr*f.get('hurtk',1)*g*(30*np.minimum(v*v,1.5)-13);x=x-fr*g*v*(-7)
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
    sq_=p.get('shut',0)
    if sq_>.02:
        c=samp(SHUT[k],x,y);m=(c[...,3:]/255)*sq_*(q[...,3:]/255);q[...,:3]=mix(q[...,:3],c[...,:3],m);nose=f['c'][0]
        for ex,et,eb in f['eyes']:
            x0,x1=ex[0],ex[-1];mt=(max(et)+min(eb))/2;ym=(min(et)+max(eb))/2+4;hh=(max(eb)-min(et))*.30;mid=(x0+x1)/2;one=len(f['eyes'])==1
            if p.get('sleep') or one:
                ha=(x1-x0)*.5;u_=(x-mid)/ha;yc=ym-4+hh*.95*(1-cl(np.abs(u_))**2);d=np.abs(y-yc)/np.sqrt(1+(1.9*hh*u_/ha)**2)-(3.0-1.9*np.minimum(np.abs(u_),1)**3)*(1 if not one else .8)+np.maximum(np.abs(u_)-1,0)*ha-(-1.5 if one else 0)
            else:
                xi,xo=(x1-5,x0+4) if mid<nose else (x0+5,x1-4);tilt=(f['eyes'][-1][1][3]-f['eyes'][0][1][3])*.25*(1 if mid>nose else -1)*0;d=np.minimum(seg_(x,y,(xo,ym-hh),(xi,ym+tilt)),seg_(x,y,(xi,ym+tilt),(xo,ym+hh)))
            q[...,:3]=mix(q[...,:3],np.array([30,18,22.]),(cl(.6-(d-(3 if one else 0))*.9)*sq_*(q[...,3]/255))[...,None])
    bl=0 if sq_>.5 else p.get('lid',0);bl=bl if isinstance(bl,tuple) else (bl,)*3
    for(ex,et,eb),b in zip(f['eyes'],bl):
        if b<.02:continue
        T0=np.interp(x,ex,et);B0=np.interp(x,ex,eb);ln=T0+(B0-T0+2)*b;in_=(x>ex[0]-1)&(x<ex[-1]+1);m=cl((y-T0+3)*.8)*cl((ln-y)*1.2)*in_;n=cl((y-T0)/np.maximum(B0-T0,4))[...,None];c=mix(np.array(f['lid']),np.array(f['lid2']),S(n*2.6));q[...,:3]=mix(q[...,:3],c,m[...,None]);la=np.exp(-((y-ln)/2.6)**2)*in_*cl(b*3);q[...,:3]=mix(q[...,:3],np.array([26,16,20.]),(la*.92)[...,None])
    return q,rx,ry
def glove(o,k,x,y,g):
    cx,cy=GC[k];s=g.get('s',1);gx,gy=rot(x-g.get('x',0),y-g.get('y',0),cx,cy,g.get('r',0));return samp(LAY[k],cx+(gx-cx)/s,cy+(gy-cy)/s)
FT={}
def text(o,s,cx,cy,sz,col,sc=1):
    f=FT.setdefault(int(sz*sc),ImageFont.truetype('bungee.ttf',int(sz*sc)));im=Image.fromarray(o.clip(0,255).astype(np.uint8)[...,::-1]);d=ImageDraw.Draw(im);d.text((cx,cy),s,font=f,fill=col,anchor='mm',stroke_width=int(sz*sc*.12),stroke_fill='#110c18');return np.asarray(im)[...,::-1].astype(np.float32)
back=lambda x:1+2.7*(x-1)**3+1.7*(x-1)**2
GR=np.random.default_rng(5).normal(0,1,(H+64,W+64)).astype(np.float32);GR=cv2.GaussianBlur(GR,(0,0),.7)*1.6
uu,vv=np.meshgrid(np.arange(W,dtype=np.float32)+.5,np.arange(H,dtype=np.float32)+.5);VIG=1-.42*cl((np.hypot((uu-540)/760,(vv-900)/1150))**2.6)
