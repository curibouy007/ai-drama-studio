# quarter finals and later: two fighters from two pictures. EP=n09 python3 mix2.py n01:B:flip n02:B n02
# = fighter for the left side (from which cut, which side there, :flip when he stood on the other side), fighter for the right side, cut that gives the empty arena
# writes lay/EP and build/mix_EP.jpg. The rig uses side() from rigs/side.py with the same three words. HUE (optional, env) = "A:gloves:+80": other glove colour
import cv2,numpy as np,os,sys
EP=os.environ['EP'];os.makedirs(f'lay/{EP}',exist_ok=True);SW={'1':'2','2':'1'};TRIM={};_t=f'gloves/{EP}_trim.py';exec(open(_t).read()) if os.path.exists(_t) else 0
def hue(q,d,lo,hi,smin,y0=0):
    a=q[...,3:].astype(np.float32)/255;c=(q[...,:3]/np.maximum(a,.004)).clip(0,255).astype(np.uint8);h=cv2.cvtColor(c,cv2.COLOR_BGR2HSV).astype(np.int32);m=((h[...,0]>=lo)&(h[...,0]<=hi)&(h[...,1]>smin)).astype(np.float32);m[:y0]=0;m=cv2.GaussianBlur(m,(0,0),1.)[...,None]
    h[...,0]=(h[...,0]+d)%180;n=cv2.cvtColor(h.astype(np.uint8),cv2.COLOR_HSV2BGR);return np.dstack([(c*(1-m)+n*m)*a,q[...,3:]]).clip(0,255).astype(np.uint8)
for side,w in zip('AB',sys.argv[1:3]):
    e,s,*f=w.split(':')
    for g in('','1','2'):
        q=np.load(f'lay/{e}/{s}{g}.npy');q=q[:,::-1].copy() if f else q;n=g if side==s or not g else SW[g]
        for r in os.environ.get('HUE','').split(','):
            if r and r[0]==side:
                _,what,d,lo,hi,sm,y0=r.split(':')
                if (what=='gloves')==bool(g):q=hue(q,int(d),int(lo),int(hi),int(sm),int(y0))
        for p in (TRIM.get(side,[]) if not g else []): # pieces of the body to cut away (left over where a glove was)
            m=np.zeros(q.shape[:2],np.uint8);cv2.fillPoly(m,[np.array(p,np.int32)],255);m=1-cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),2.2);q=(q*m[...,None]).astype(np.uint8)
        np.save(f'lay/{EP}/{side}{n}.npy',q)
bg=cv2.imread(f'lay/{sys.argv[3]}/bg.png');cv2.imwrite(f'lay/{EP}/bg.png',bg);o=bg.astype(np.float32);v=[]
for k in('A','B','A1','A2','B1','B2'):q=np.load(f'lay/{EP}/{k}.npy').astype(np.float32);o=o*(1-q[...,3:]/255)+q[...,:3]
g=np.full_like(o,(60,200,60))
for k in('A','B'):q=np.load(f'lay/{EP}/{k}.npy').astype(np.float32);g=g*(1-q[...,3:]/255)+q[...,:3]
cv2.imwrite(f'build/mix_{EP}.png',o.clip(0,255).astype(np.uint8));cv2.imwrite(f'build/mix_{EP}.jpg',cv2.resize(np.hstack([o,g]).clip(0,255).astype(np.uint8),(0,0),fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
