# the referee: Tusk (he lost fight 4) in a black and white striped shirt with white gloves -> lay/ref/{R,R1,R2}.npy
import numpy as np,cv2,os
os.makedirs('lay/ref',exist_ok=True);b=np.load('lay/n04/B.npy').copy();H,W=b.shape[:2]
P=lambda q:np.array([[600+x/.6,150+y/.6] for x,y in q],np.int32)
poly=P([(120,392),(160,372),(196,322),(222,274),(280,276),(318,330),(330,380),(345,470),(345,560),(312,590),(304,606),(230,628),(150,640),(70,622),(60,560),(0,552),(0,430),(62,430),(80,400)])
m=np.zeros((H,W),np.uint8);cv2.fillPoly(m,[poly],255);f=b[...,:3].astype(np.float32);B_,G_,R_=f[...,0],f[...,1],f[...,2]
red=np.clip((R_-1.75*np.maximum(G_,B_)+6)/14,0,1);red=np.maximum(red,((R_<70)&(np.maximum(G_,B_)<60)).astype(np.float32)*.9);m=cv2.GaussianBlur(m.astype(np.float32)/255*red,(0,0),1.3)
L=cv2.GaussianBlur(R_,(0,0),1.2);yy,xx=np.mgrid[0:H,0:W].astype(np.float32);sh=np.clip(L/165,.28,1.25)**.8
ph=(xx+.10*(yy-900)+16*np.sin((yy-700)/140))/33.;st=np.clip(np.sin(ph*np.pi)*3+.5,0,1);col=np.stack([mix_*sh for mix_ in(30+st*212,28+st*208,30+st*208)],-1)
b[...,:3]=(f*(1-m[...,None])+col*m[...,None]*(b[...,3:]/255.)).clip(0,255)
# bow tie under the chin
c=(600+128/.6,150+408/.6);u=b[...,:3].copy()
for s in(-1,1):cv2.fillPoly(u,[np.array([[c[0],c[1]-7],[c[0]+s*46,c[1]-30],[c[0]+s*50,c[1]+30],[c[0],c[1]+7]],np.int32)],(36,30,200),cv2.LINE_AA)
cv2.circle(u,(int(c[0]),int(c[1])),13,(30,22,150),-1,cv2.LINE_AA);b[...,:3]=np.where(b[...,3:]>40,u,b[...,:3]);b[...,:3]=np.minimum(b[...,:3],b[...,3:]);np.save('lay/ref/R.npy',b)
for i in'12':
    g=np.load(f'lay/n04/B{i}.npy').copy();x=g[...,:3].astype(np.float32);v=x.max(-1);sat=(v-x.min(-1))/(v+1);k=np.ones(v.shape+(1,));w=np.clip(v*1.25+95,0,250)[...,None]*np.array([1,.985,.97]);g[...,:3]=(w*(g[...,3:]/255.)).clip(0,255);np.save(f'lay/ref/R{i}.npy',g)
def pv(a):return a[...,:3]*(a[...,3:]/255.)+90*(1-a[...,3:]/255.)
if __name__=='__main__':
    o=pv(b)
    for i in'12':g=np.load(f'lay/ref/R{i}.npy');o=o*(1-g[...,3:]/255.)+g[...,:3]*(g[...,3:]/255.)
    cv2.imwrite('build/ref.jpg',np.hstack([cv2.resize(z.astype(np.uint8)[150:1950,560:1152],None,fx=.5,fy=.5) for z in(pv(b),o)]))
