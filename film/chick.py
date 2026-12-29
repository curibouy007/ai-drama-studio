# draws our own little chick (soft yellow feathers, drawn hair by hair): chick.png (beak shut) and chick_o.png (screaming)
import cv2,numpy as np
S=560;K=2;W=S*K;rg=np.random.default_rng(3)
def make(op,out):
    im=np.zeros((W,W,4),np.uint8);C=lambda x,y:(int(x*K),int(y*K));Lt=np.array([-.45,-.75,.48]);Lt/=np.linalg.norm(Lt)
    def fur(cx,cy,rx,ry,n,ln,base=(70,205,255)):
        base=np.array(base,float)
        cv2.ellipse(im,C(cx,cy),(int(rx*K*.97),int(ry*K*.97)),0,0,360,(40,150,225,255),-1,cv2.LINE_AA)
        a=rg.uniform(0,6.283,n);r=np.sqrt(rg.uniform(0,1.02,n));o=np.argsort(-r)
        for i in o:
            u,v=r[i]*np.cos(a[i]),r[i]*np.sin(a[i]);z=np.sqrt(max(0,1-u*u-v*v));li=.50+.62*max(0,u*Lt[0]+v*Lt[1]+z*Lt[2])+.10*(1-z)*(v<0);li*=rg.uniform(.9,1.09)
            li=.30+.70*li;c=base*np.array([li**1.5,li**1.25,min(1.06,li**.45)]);c+=np.array([60,40,10])*max(0,li-1.0)*1.6;c=np.clip(c,0,255)
            d=np.array([u*1.0,v*1.0+.35]);d/=np.linalg.norm(d)+1e-6;d=d+rg.normal(0,.28,2);L=ln*(.6+.7*r[i])*rg.uniform(.7,1.2);x,y=cx+u*rx,cy+v*ry
            cv2.line(im,C(x,y),C(x+d[0]*L,y+d[1]*L),(int(c[0]),int(c[1]),int(c[2]),255),int(rg.integers(2,4)),cv2.LINE_AA)
    # feet
    for x in(225,335):
        for dx in(-26,0,26):cv2.line(im,C(x,500),C(x+dx,532),(30,120,240,255),13*K,cv2.LINE_AA)
    fur(280,385,165,135,24000,18);
    fur(128,385,42,72,6000,17,(60,190,245));fur(432,385,42,72,6000,17,(60,190,245))
    fur(280,215,150,138,24000,17,(84,215,255))
    for i in range(46):
        x=280+rg.normal(0,14);an=rg.normal(0,.55);L=rg.uniform(34,66);c=(90+int(rg.integers(0,30)),215,255,255);cv2.line(im,C(x,88),C(x+L*np.sin(an),88-L*np.cos(an)),c,5,cv2.LINE_AA)
    # cheeks
    ck=np.zeros((W,W),np.float32)
    for x in(178,382):cv2.circle(ck,C(x,262),30*K,1.,-1)
    ck=cv2.GaussianBlur(ck,(0,0),16*K/2)[...,None]*.5;im[...,:3]=(im[...,:3]*(1-ck)+np.array([110,130,255])*ck).astype(np.uint8)
    for x in(212,348):
        if op<.5:
            cv2.ellipse(im,C(x,208),(29*K,34*K),0,0,360,(24,18,26,255),-1,cv2.LINE_AA);cv2.ellipse(im,C(x,220),(20*K,18*K),0,0,360,(48,40,72,255),-1,cv2.LINE_AA);cv2.circle(im,C(x-9,195),11*K,(255,255,255,255),-1,cv2.LINE_AA);cv2.circle(im,C(x+10,222),5*K,(255,255,255,255),-1,cv2.LINE_AA)
        else:
            s=1 if x<280 else -1;cv2.polylines(im,[np.array([C(x-24*s,186),C(x+20*s,206),C(x-24*s,226)])],False,(24,18,26,255),11*K,cv2.LINE_AA)
    if op<.5:
        cv2.fillPoly(im,[np.array([C(250,240),C(280,228),C(310,240),C(280,274)])],(30,130,245,255),cv2.LINE_AA);cv2.fillPoly(im,[np.array([C(250,240),C(280,228),C(310,240),C(280,248)])],(80,180,255,255),cv2.LINE_AA)
    else:
        cv2.ellipse(im,C(280,282),(48*K,56*K),0,0,360,(20,110,225,255),-1,cv2.LINE_AA);cv2.ellipse(im,C(280,284),(37*K,45*K),0,0,360,(40,20,90,255),-1,cv2.LINE_AA);cv2.ellipse(im,C(280,314),(24*K,14*K),0,0,360,(130,110,240,255),-1,cv2.LINE_AA);cv2.fillPoly(im,[np.array([C(238,246),C(280,218),C(322,246),C(280,256)])],(80,180,255,255),cv2.LINE_AA)
    a=im[...,3:].astype(np.float32)/255;q=np.dstack([im[...,:3]*a,im[...,3:]]);q=cv2.resize(q,(S,S),interpolation=cv2.INTER_AREA);al=q[...,3:]/255;q[...,:3]/=np.maximum(al,1e-3);cv2.imwrite(out,q.clip(0,255).astype(np.uint8))
make(0,'chick.png');make(1,'chick_o.png')
if __name__=='__main__':
    v=[]
    for f in('chick.png','chick_o.png'):q=cv2.imread(f,-1).astype(np.float32);v.append(q[...,:3]*q[...,3:]/255+np.array([90,50,60])*(1-q[...,3:]/255))
    cv2.imwrite('/tmp/chick.jpg',np.hstack(v))
