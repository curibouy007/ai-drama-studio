# python3 bgfix.py n02 n01 n02 : repairs lay/n02/bg.png where fighters of the listed cuts stood: a smooth fill from the edges (no dark outline around heads when other fighters stand there)
import cv2,numpy as np,sys
e=sys.argv[1];p=f'lay/{e}/bg.png';b=cv2.imread(p).astype(np.float32);h,w=b.shape[:2];m=np.zeros((h,w),np.float32)
for k in('A','B','A1','A2','B1','B2'):m=np.maximum(m,np.load(f'lay/{e}/{k}.npy')[...,3])
m=cv2.dilate((m>8).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(75,75)));f=8;H,W=h//f,w//f
S=cv2.resize(b,(W,H),interpolation=cv2.INTER_AREA);M=cv2.resize(m,(W,H),interpolation=cv2.INTER_NEAREST)>0;x=S.copy();ok=(~M).astype(np.float32)
for s in(3,8,20,50):
    n=cv2.GaussianBlur(S*ok[...,None],(0,0),s);d=cv2.GaussianBlur(ok,(0,0),s)[...,None];x=np.where(M[...,None]&(d<.0),n,x) if 0 else np.where(M[...,None],n/(d+1e-4),x) if s==50 else x
for i in range(4000):
    q=np.pad(x,((1,1),(1,1),(0,0)),mode='edge');a=(q[:-2,1:-1]+q[2:,1:-1]+q[1:-1,:-2]+q[1:-1,2:])/4;x=np.where(M[...,None],a,x)
F=cv2.resize(x,(w,h),interpolation=cv2.INTER_CUBIC);yy=np.arange(h)[:,None];z=np.clip((850-yy)/50,0,1) # the floor keeps its old fill, it was better
k=(cv2.GaussianBlur(m.astype(np.float32),(0,0),9)*z)[...,None];F+=np.random.default_rng(2).normal(0,2.2,(h,w,1));cv2.imwrite(p,(b*(1-k)+F*k).clip(0,255).astype(np.uint8))
