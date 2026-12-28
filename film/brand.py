import cv2,numpy as np
from PIL import Image,ImageDraw,ImageFont
BG=cv2.imread('../anim/bg.png').astype(np.float32)
def load(n):
    q=cv2.imread(f'cut_{n}.png',-1).astype(np.float32)
    if n=='viper':q[560:,:,3]=np.maximum(q[560:,:,3],cv2.morphologyEx(q[...,3],cv2.MORPH_CLOSE,np.ones((31,31)))[560:])
    return q
def arena(W,H,y0,blur):
    k=W/BG.shape[1];b=cv2.resize(BG,(W,int(BG.shape[0]*k)),interpolation=cv2.INTER_CUBIC);y0=int(y0*b.shape[0]);b=cv2.GaussianBlur(b[y0:y0+H],(0,0),blur);yy,xx=np.mgrid[0:H,0:W].astype(np.float32);u=xx/W
    g=lambda cx,cy,r:np.exp(-(((xx-cx*W)/(r*W))**2+((yy-cy*H)/(r*W*1.1))**2))[...,None]
    b=255-(255-b)*(1-g(.1,.1,.35)*np.array([.10,.36,.70]))*(1-g(.9,.1,.35)*np.array([.75,.42,.16]));return b
def place(o,n,cx,top,k,flip=0,lit=None):
    q=load(n);q=cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);q=q[:,::-1] if flip else q
    H,W=o.shape[:2];x=int(cx-q.shape[1]/2);y=int(top);X0,Y0=max(0,x),max(0,y);X1,Y1=min(W,x+q.shape[1]),min(H,y+q.shape[0]);q=q[Y0-y:Y1-y,X0-x:X1-x]
    a=np.zeros((H,W),np.float32);a[Y0:Y1,X0:X1]=q[...,3].clip(0,255)/255;s=cv2.GaussianBlur(a,(0,0),14*max(k,.4));o*=(1-.55*s)[...,None]
    e=(cv2.GaussianBlur(a,(0,0),5)[Y0:Y1,X0:X1]);rim=(cl(1-e)*1.3*a[Y0:Y1,X0:X1])[...,None]
    c=q[...,:3];c=255-(255-c)*(1-rim*np.array(lit or [.3,.3,.3]));A=a[Y0:Y1,X0:X1][...,None];o[Y0:Y1,X0:X1]=o[Y0:Y1,X0:X1]*(1-A)+c*A
cl=lambda x:np.clip(x,0,1)
def logo(o,cx,cy,s,sub=1):
    H,W=o.shape[:2];im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im);L=[('THUMP',s,cy-s*.52,'#ffd23e'),('TOWN',s,cy+s*.5,'#ffffff')]+([('BOXING TOURNAMENT',int(s*.27),cy+s*1.22,'#ff6a4a')] if sub else [])
    F=lambda z:ImageFont.truetype('../anim/bungee.ttf',int(z))
    for t,z,y,c in L:d.text((cx,y),t,font=F(z),anchor='mm',fill='#120b1e',stroke_width=int(max(z*.16,s*.075)),stroke_fill='#120b1e')
    a=np.asarray(im)[...,3].astype(np.float32)/255;o*=(1-.6*cv2.GaussianBlur(np.roll(a,int(s*.08),0),(0,0),s*.12))[...,None]
    for i in range(int(s*.07),0,-1):d.text((cx,cy-s*.52+i),'THUMP',font=F(s),anchor='mm',fill='#c97a12');d.text((cx,cy+s*.5+i),'TOWN',font=F(s),anchor='mm',fill='#8d94b4')
    for t,z,y,c in L:d.text((cx,y),t,font=F(z),anchor='mm',fill=c)
    q=np.asarray(im).astype(np.float32);A=q[...,3:]/255;o[:]=o*(1-A)+q[...,2::-1]*A
def finish(o,v,f):
    H,W=o.shape[:2];yy,xx=np.mgrid[0:H,0:W].astype(np.float32);o=o*(1-v*np.clip(np.hypot((xx/W-.5)*1.5,(yy/H-.5)*1.35),0,1)**2.5)[...,None];b=cv2.GaussianBlur(np.maximum(o-190,0),(0,0),W*.012);o=255-(255-o)*(1-b/255*.6);cv2.imwrite(f,o.clip(0,255).astype(np.uint8),[1,95])
WA,CO=[.12,.30,.55],[.60,.34,.14];T='/tmp/out/'
# profile: the two of fight 1, made to work in a small circle
o=arena(1080,1080,.0,9);place(o,'viper',330,95,1.12,0,WA);place(o,'ginger',772,80,1.12,0,CO);logo(o,540,868,150,0);finish(o,.35,T+'Thump Town profile picture.jpg')
def banner(W,H,cy,k,s,f,l,r,x0,dx,grow):
    o=arena(W,H,.02,8);m=W/2
    for i in range(len(l)):
        kk=k*(1+grow*i);t=cy-330*kk;x=x0+dx*i*(1+grow*i*.5)
        place(o,l[i],m-x,t,kk,0,WA);place(o,r[i],m+x if i<len(l)-1 else max(m+x,W-268*kk),t,kk,0,CO)
    logo(o,m,cy+(5 if W<2000 else -5),s);finish(o,.35,f)
banner(1640,924,455,.74,114,T+'Thump Town Facebook cover.jpg',['triple','mischief','viper'],['mane','blink','ginger'],325,155,.13)
banner(2048,1152,585,.50,86,T+'Thump Town YouTube banner.jpg',['triple','mischief','viper','uno','cherry'],['mane','blink','ginger','sugar','tangerine'],228,150,.06)
