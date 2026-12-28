import cv2,numpy as np,onnxruntime as ort
s=ort.InferenceSession('../anim/isnet.onnx');n=s.get_inputs()[0].name
def seg(c):
    x=cv2.resize(c,(1024,1024))[:,:,::-1].astype(np.float32)/255-.5
    m=s.run(None,{n:x.transpose(2,0,1)[None]})[0][0,0];m=(m-m.min())/(m.max()-m.min());return cv2.resize(m,(c.shape[1],c.shape[0]))
def save(i,side,x0,x1,name):
    im=cv2.imread(f'p{i:02d}.png');h,w=im.shape[:2];a,b=int(x0*w),int(x1*w);y0,y1=int(.09*h),int(.95*h);c=im[y0:y1,a:b].astype(np.float32);m=np.clip((seg(im[y0:y1,a:b])-.1)/.8,0,1)
    if name=='ginger':
        R=np.clip((np.load('../anim/R.npy')[y0:y1,a:b]),0,1);q=np.load('../anim/lay_B1.npy')[y0:y1,a:b,3]/255.;m=np.maximum(np.maximum(m,R),q)
    k,l,st,_=cv2.connectedComponentsWithStats((m>.3).astype(np.uint8));m=m*cv2.dilate((l==1+np.argmax(st[1:,4])).astype(np.uint8),np.ones((9,9)))
    o=(m>.92).astype(np.float32);N=cv2.GaussianBlur(c*o[...,None],(0,0),4);D=cv2.GaussianBlur(o,(0,0),4)[...,None]+1e-4;t=np.clip((1-m)*1.6,0,1)[...,None]*(D>.02);c=c*(1-t)+N/D*t
    f=1920/h if h>1910 else 1;out=np.dstack([c,m*255]).clip(0,255).astype(np.uint8);cv2.imwrite(f'cut_{name}.png',cv2.resize(out,None,fx=1080/w,fy=1080/w,interpolation=cv2.INTER_AREA) if w!=1080 else out)
for a in[(0,0,0,.52,'viper'),(0,1,.508,1,'ginger'),(1,0,0,.52,'mischief'),(1,1,.515,1,'blink'),(3,0,0,.52,'triple'),(3,1,.515,1,'mane'),(11,0,0,.515,'uno'),(11,1,.505,1,'sugar'),(14,0,0,.52,'cherry'),(14,1,.515,1,'tangerine')]:save(*a)
