# EP=n02 python3 prep2.py : cuts one picture into moving layers with hand-measured glove outlines (gloves/EP.py). Works for gloves in the same colour as the clothes.
import cv2,numpy as np,os,onnxruntime as ort
EP=os.environ['EP'];os.makedirs(f'lay/{EP}',exist_ok=True);os.makedirs('build',exist_ok=True);exec(open(f'gloves/{EP}.py').read())
im=cv2.imread(ART).astype(np.float32);h,w=im.shape[:2]
def poly(p,s=0):m=np.zeros((h*2,w*2),np.uint8);cv2.fillPoly(m,[(np.array(p)*2).astype(np.int32)],255);m=cv2.GaussianBlur(m,(0,0),9);m=np.clip((m.astype(np.float32)-127-s)/40+.5,0,1);return cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)
for (x0,y0,x1,y1) in PAINT: # small logos and marks
    m=np.zeros((h,w),np.uint8);m[y0:y1,x0:x1]=255;im=cv2.inpaint(im.astype(np.uint8),m,5,cv2.INPAINT_TELEA).astype(np.float32)
s_=ort.InferenceSession('isnet.onnx');n_=s_.get_inputs()[0].name
def seg(c):
    x=cv2.resize(c,(1024,1024))[:,:,::-1].astype(np.float32)/255-.5;m=s_.run(None,{n_:x.transpose(2,0,1)[None]})[0][0,0];m=(m-m.min())/(m.max()-m.min());return cv2.resize(m,(c.shape[1],c.shape[0]))
L=np.zeros((h,w),np.float32);R=L.copy();u8=im.astype(np.uint8);a,b=SPLIT;L[180:1900,0:a]=seg(u8[180:1900,0:a]);R[180:1900,b:]=seg(u8[180:1900,b:])
# mitt outlines in v-grid units (x=60+X/1.8, y=600+Y/1.8), smoothed
def curve(p):
    p=np.array(p,float);n=len(p);o=[]
    for i in range(n):
        p0,p1,p2,p3=p[i-1],p[i],p[(i+1)%n],p[(i+2)%n]
        for t in np.linspace(0,1,8,endpoint=False):o.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t**3))
    o=np.array(o);return np.stack([60+o[:,0]/1.8,600+o[:,1]/1.8],1)
M={k:poly(curve(p),14) for k,p in G.items()}
L=np.clip((L-.2)/.7,0,1);R=np.clip((R-.2)/.7,0,1)
if int(EP[1:3])>5:L=L*(1-M['B1'])*(1-M['B2']);R=R*(1-M['A1'])*(1-M['A2']) # from fight 6: nobody keeps a piece of the other's gloves
if OVER: # the punching glove of A lies over B
    L[:,597:]=0;R=R*(1-M['A2']);ck=np.zeros((h,w),np.uint8);cv2.fillPoly(ck,[np.array(CHEEK)],255);R=np.maximum(R,cv2.GaussianBlur(ck.astype(np.float32)/255,(0,0),1.2)*(M['A2']>.02));R=np.maximum(R,M['B1'])
def big(m):n,l,s,_=cv2.connectedComponentsWithStats((m>.25).astype(np.uint8));k=1+np.argmax(s[1:,4]);return m*cv2.dilate((l==k).astype(np.uint8),np.ones((9,9)))
L=big(np.maximum(L,np.maximum(M['A1'],M['A2']))*(1 if not OVER else 1));R=big(np.maximum(R,np.maximum(M['B1'],M['B2'])))
for k,al,p in EXTRA: # parts the cut-out model missed (shoes, tail, wing)
    m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.array(p)],255);m=cv2.GaussianBlur(m,(0,0),1.6).astype(np.float32)/255*al
    if k=='A':L=np.maximum(L,m)
    else:R=np.maximum(R,m)
for k,x0,y0,x1,y1 in globals().get('CLEAR',[]):(L if k=='A' else R)[y0:y1,x0:x1]=0 # background the model took for the fighter
g1=im.copy()
if OVER:
    hid=(M['A2']>.02);v=((M['B1']>.9)&~cv2.dilate(hid.astype(np.uint8),np.ones((9,9))).astype(bool)).astype(np.float32);n=cv2.GaussianBlur(im*v[...,None],(0,0),16);d=cv2.GaussianBlur(v,(0,0),16)[...,None]+1e-5;k=cv2.GaussianBlur(cv2.dilate(hid.astype(np.float32),np.ones((7,7))),(0,0),2)[...,None];g1=im*(1-k)+n/d*k
def fill(ks,al):
    m=np.zeros((h,w),np.uint8)
    for k in ks:m|=cv2.dilate((M[k]>.05).astype(np.uint8),np.ones((9,9)))
    # fill the hole from the fighter's own clothes only
    src=((m==0)&(al>.95)).astype(np.float32);o=im.copy();acc=np.zeros_like(im);wt=np.zeros((h,w,1),np.float32)
    for sg,q in((6,1.),(16,.03),(45,.0006),(120,.00001)):n=cv2.GaussianBlur(im*src[...,None],(0,0),sg);d=cv2.GaussianBlur(src,(0,0),sg)[...,None];acc+=n*q;wt+=d*q
    s=acc/(wt+1e-9);nz=cv2.GaussianBlur(np.random.default_rng(1).normal(0,1,(h,w)).astype(np.float32),(0,0),1.3)*9;s=s+nz[...,None]*.5
    k=cv2.GaussianBlur(m.astype(np.float32),(0,0),2)[...,None];return im*(1-k)+s*k
bodyA=fill(['A1','A2'],L);bodyB=fill(['B1','B2']+(['A2'] if OVER else []),R);xx,yy=np.meshgrid(np.arange(w),np.arange(h))
def off(al,k,cond):return al*(1-cv2.GaussianBlur(((cv2.dilate(M[k],np.ones((9,9)))>.05)&cond).astype(np.float32),(0,0),2))
Lb=off(L,'A2',eval(CUTA));Rb=off(R,'B1',eval(CUTB))
def rnd_(al,k): # round the corners the glove leaves behind
    z=cv2.GaussianBlur(cv2.dilate((M[k]>.05).astype(np.uint8),np.ones((61,61))).astype(np.float32),(0,0),8);o=cv2.morphologyEx((al*255).astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(71,71)));o=cv2.GaussianBlur(o.astype(np.float32)/255,(0,0),2.5);return al*(1-z)+np.minimum(al,o)*z
if 'CUTA1' in globals():Lb=off(Lb,'A1',eval(CUTA1))
if 'CUTB2' in globals():Rb=off(Rb,'B2',eval(CUTB2))
if not OVER:Lb=rnd_(Lb,'A2')
Rb=rnd_(Rb,'B1')
def clean(rgb,al):
    s=(al>.92).astype(np.float32);n=cv2.GaussianBlur(rgb*s[...,None],(0,0),4);d=cv2.GaussianBlur(s,(0,0),4)[...,None]+1e-4;k=np.clip((1-al)*1.6,0,1)[...,None]*(d>.02);return rgb*(1-k)+n/d*k
lay={'A':(clean(bodyA,L),Lb),'B':(clean(bodyB,R),Rb)}
for k in M:lay[k]=(clean(g1 if k=='B1' else im,M[k]),M[k])
for k,(c,a) in lay.items():np.save(f'lay/{EP}/{k}.npy',np.dstack([c*a[...,None],a*255]).clip(0,255).astype(np.uint8))
src=open('prep.py').read();a=src.index('# empty arena');b=src.index("v=[]\n");L=np.maximum(L,M['A2']);exec(src[a:b])
v=[]
for k in('A','B'):q=np.load(f'lay/{EP}/{k}.npy').astype(np.float32);a=q[...,3:]/255;v.append(q[...,:3]+np.array([60,200,60])*(1-a))
q=np.full((h,w,3),(60,200,60),np.float32)
for k in M:z=np.load(f'lay/{EP}/{k}.npy').astype(np.float32);q=z[...,:3]+q*(1-z[...,3:]/255)
cv2.imwrite('build/prep_'+EP+'.jpg',cv2.resize(np.hstack([bg]+v+[q]),(0,0),fx=.42,fy=.42))
