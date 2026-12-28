import cv2,numpy as np
# EP=n01 python3 prep.py art/01_Viper-Big_Ginger.jpg : cuts one picture into moving layers (lay/EP/*.npy, bg.png). Look at build/prep.jpg afterwards.
import sys,os,onnxruntime as ort
EP=os.environ.get('EP','n01');os.makedirs(f'lay/{EP}',exist_ok=True)
im=cv2.imread(sys.argv[1]).astype(np.float32);h,w=im.shape[:2];s_=ort.InferenceSession('isnet.onnx');n_=s_.get_inputs()[0].name
def seg(c):
    x=cv2.resize(c,(1024,1024))[:,:,::-1].astype(np.float32)/255-.5;m=s_.run(None,{n_:x.transpose(2,0,1)[None]})[0][0,0];m=(m-m.min())/(m.max()-m.min());return cv2.resize(m,(c.shape[1],c.shape[0]))
L=np.zeros((h,w),np.float32);R=L.copy();u8=im.astype(np.uint8);L[180:1900,0:600]=seg(u8[180:1900,0:600]);R[180:1900,585:]=seg(u8[180:1900,585:])
hsv=cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_BGR2HSV)
def poly(p):m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.array(p)],255);return m
# his left glove was half see-through: cut it again
box=(615,680,200,345);gc=np.full((h,w),0,np.uint8);x,y,a,b=box;gc[y:y+b,x:x+a]=3
red=((hsv[...,0]<8)|(hsv[...,0]>172))&(hsv[...,1]>150)&(hsv[...,2]>70);p=poly([(640,720),(700,695),(770,712),(805,745),(795,790),(752,870),(740,935),(690,945),(632,925),(630,800)]);gc[(red&(p>0))]=1;gc[p==0]=np.where(R[p==0]>.6,1,0);gc[680:1025,560:618]=0
cv2.grabCut(im.astype(np.uint8),gc,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
g=cv2.GaussianBlur(((gc==1)|(gc==3)).astype(np.float32),(0,0),1.1);z=np.zeros((h,w),bool);z[690:1030,615:830]=1;R=np.where(z,np.maximum(R,g),R)
L=np.clip((L-.08)/.84,0,1);R=np.clip((R-.08)/.84,0,1)
# keep only the big connected part
def big(m):
    n,l,s,_=cv2.connectedComponentsWithStats((m>.25).astype(np.uint8));k=1+np.argmax(s[1:,4]);return m*cv2.dilate((l==k).astype(np.uint8),np.ones((9,9)))
L=big(L);R=big(R)
# gloves as own layers
P={'A1':[(166,790),(185,745),(235,700),(300,683),(350,715),(364,770),(355,825),(330,850),(285,858),(245,880),(240,900),(190,934),(118,858),(160,800)],
'A2':[(402,790),(405,760),(440,745),(445,728),(490,708),(540,725),(576,790),(575,850),(556,900),(552,950),(500,962),(452,940),(452,890),(470,868),(436,825),(405,815)],
'B1':[(628,790),(650,725),(705,692),(768,706),(782,735),(806,745),(806,792),(778,800),(760,850),(738,872),(742,935),(690,947),(630,925),(634,880),(624,840)],
'B2':[(814,820),(835,755),(890,725),(950,732),(1000,775),(1015,830),(1068,868),(1060,915),(1000,972),(950,925),(890,905),(850,905),(822,880),(816,850)]}
def cut(k,p):
    q=poly(p);al=L if k[0]=='A' else R;hue=hsv[...,0].astype(int);sat=hsv[...,1];val=hsv[...,2]
    col=((hue>138)&(hue<158)&(sat>125)&(val>60)) if k[0]=='A' else (((hue<7)|(hue>173))&(sat>165)&(val>60))
    ys,xs=np.where(q>0);x0,x1,y0,y1=xs.min()-8,xs.max()+8,ys.min()-8,ys.max()+8;x0=max(x0,0);x1=min(x1,w)
    g=np.where(q>0,3,0).astype(np.uint8);g[(q>0)&col]=1;g[(cv2.erode(q,np.ones((13,13)))>0)&(sat<60)&(val>150)]=1;g[al<.4]=0
    c=g[y0:y1,x0:x1].copy();cv2.grabCut(im[y0:y1,x0:x1].astype(np.uint8),c,None,np.zeros((1,65)),np.zeros((1,65)),4,cv2.GC_INIT_WITH_MASK)
    m=np.zeros((h,w),np.uint8);m[y0:y1,x0:x1]=((c==1)|(c==3));m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15)));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5)))
    n,l,st,_=cv2.connectedComponentsWithStats(m);m=(l==1+np.argmax(st[1:,4])).astype(np.float32);return cv2.GaussianBlur(m,(0,0),1.2)
M={k:cut(k,p) for k,p in P.items()}
def fill(ks,al):
    m=np.zeros((h,w),np.uint8)
    for k in ks:m|=cv2.dilate((M[k]>.05).astype(np.uint8),np.ones((7,7)))
    m=m*(cv2.erode((al>.0).astype(np.uint8),np.ones((3,3))));s=cv2.inpaint(cv2.resize(im.astype(np.uint8),(w//2,h//2)),cv2.resize(m,(w//2,h//2),interpolation=cv2.INTER_NEAREST),7,cv2.INPAINT_TELEA);s=cv2.resize(s,(w,h)).astype(np.float32);k=cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None];return im*(1-k)+s*k
bodyA=fill(['A1','A2'],L);bodyB=fill(['B1','B2'],R)
xx,yy=np.meshgrid(np.arange(w),np.arange(h))
Lb=L*(1-cv2.GaussianBlur(((cv2.dilate(M['A2'],np.ones((9,9)))>.05)&(xx>492)&(yy<868)).astype(np.float32),(0,0),2));Rb=R*(1-cv2.GaussianBlur(((cv2.dilate(M['B1'],np.ones((9,9)))>.05)&(xx<706)&(yy<884)).astype(np.float32),(0,0),2))
def clean(rgb,al):# push solid colour into the soft edge, so no background colour shows
    s=(al>.92).astype(np.float32);n=cv2.GaussianBlur(rgb*s[...,None],(0,0),4);d=cv2.GaussianBlur(s,(0,0),4)[...,None]+1e-4;k=np.clip((1-al)*1.6,0,1)[...,None]*(d>.02);return rgb*(1-k)+n/d*k
lay={'A':(clean(bodyA,L),Lb),'B':(clean(bodyB,R),Rb)}
for k in M:lay[k]=(clean(im,M[k]),M[k])
for k,(c,a) in lay.items():np.save(f'lay/{EP}/{k}.npy',np.dstack([c*a[...,None],a*255]).clip(0,255).astype(np.uint8))
# empty arena
m=cv2.dilate((np.maximum(L,R)>.03).astype(np.uint8),np.ones((27,27)));m[1800:1900]|=cv2.dilate(m[1800:1900],np.ones((3,61)));bg=im.copy()
for y in range(h):
    r=m[y];ok=np.where(r==0)[0]
    if len(ok)<2 or r.sum()==0:continue
    for c in range(3):
        sm=cv2.blur(bg[y,:,c].reshape(1,-1),(1,1)).ravel();bg[y,:,c]=np.where(r>0,np.interp(np.arange(w),ok,sm[ok]),bg[y,:,c])
ok=(m==0).astype(np.float32)
def nc(sig):
    f=.125;A=cv2.resize(im*ok[...,None],(0,0),fx=f,fy=f,interpolation=cv2.INTER_AREA);B=cv2.resize(ok,(0,0),fx=f,fy=f,interpolation=cv2.INTER_AREA);return cv2.resize(cv2.GaussianBlur(A,(0,0),sig*f)/(cv2.GaussianBlur(B,(0,0),sig*f)[...,None]+1e-7),(w,h),interpolation=cv2.INTER_CUBIC)
soft=.3*nc(60)+.7*nc(150);rope=cv2.GaussianBlur(bg,(0,0),sigmaX=26,sigmaY=1.6)
rg=np.random.default_rng(3);bk=np.zeros_like(im)
for i in range(1500):
    x,y=int(rg.integers(0,w)),int(rg.integers(880,1470));c=[(70,60,110),(110,70,90),(60,80,130),(120,90,70),(150,130,170)][rg.integers(5)];t=np.zeros((60,60,3),np.float32);cv2.circle(t,(30,30),int(rg.integers(7,17)),c,-1,cv2.LINE_AA);X0,Y0=max(0,x-30),max(0,y-30);t=t[Y0-y+30:,X0-x+30:];t=t[:h-Y0,:w-X0];bk[Y0:Y0+t.shape[0],X0:X0+t.shape[1]]=np.maximum(bk[Y0:Y0+t.shape[0],X0:X0+t.shape[1]],t*rg.uniform(.3,1))
bk=cv2.GaussianBlur(bk,(0,0),2.5);cz=np.clip((yy-900)/60,0,1)*np.clip((1480-yy)/40,0,1)
isr=np.zeros((h,1),np.float32)
sat_=(rope.max(2)-rope.min(2))
rz=np.clip((yy-840)/30,0,1)*np.clip((1530-yy)/20,0,1)
# ropes by row: rows whose colour stands out from the rows around them
rowm=rope.mean(1);sm=cv2.GaussianBlur(rowm,(1,0),sigmaX=.1,sigmaY=40) if 0 else np.stack([np.convolve(np.pad(rowm[:,c],60,mode='edge'),np.ones(121)/121,'valid') for c in range(3)],1)
d=np.abs(rowm-sm).max(1);rw=np.clip((d-16)/18,0,1);rw=np.convolve(rw,np.ones(5)/5,'same')[:,None]*np.ones((1,w))*rz
fillc=soft*.8+bk*.45*cz[...,None];fillc=fillc*(1-rw[...,None])+rope*rw[...,None]
k=cv2.GaussianBlur(m.astype(np.float32),(0,0),7)[...,None];bg=im*(1-k)+fillc*k
cv2.imwrite(f'lay/{EP}/bg.png',bg.clip(0,255).astype(np.uint8))
v=[]
for k in('A','B'):
    q=np.load(f'lay/{EP}/{k}.npy').astype(np.float32);a=q[...,3:]/255;v.append(q[...,:3]+np.array([60,200,60])*(1-a))
q=np.full((h,w,3),(60,200,60),np.float32)
for k in M:
    z=np.load(f'lay/{EP}/{k}.npy').astype(np.float32);q=z[...,:3]+q*(1-z[...,3:]/255)
cv2.imwrite('build/prep.jpg',cv2.resize(np.hstack([bg]+v+[q]),(0,0),fx=.4,fy=.4))
