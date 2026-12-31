# places outside the ring for stories: painted, then blurred like a real lens (discs of light). python3 town.py -> lay/town/{street,night,home}.png (1152x2048)
import cv2,numpy as np,os
os.makedirs('lay/town',exist_ok=True);W,H=1152,2048;R=np.random.default_rng(7)
def grad(stops):
    y=np.linspace(0,1,H);c=np.stack([np.interp(y,[s[0] for s in stops],[s[1][i] for s in stops]) for i in range(3)],-1);return np.repeat(c[:,None],W,1).astype(np.float32)
def poly(o,p,c):cv2.fillPoly(o,[np.array(p,np.int32)],c,cv2.LINE_AA)
def lens(o,lights,r):
    h=(np.maximum(o,0)/255)**2.2
    for x,y,s,c,k in lights:cv2.circle(h,(int(x),int(y)),int(s),tuple(float(a)/255*k for a in c),-1,cv2.LINE_AA)
    d=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)).astype(np.float32);d/=d.sum();b=cv2.filter2D(h,-1,d,borderType=cv2.BORDER_REFLECT);b=cv2.GaussianBlur(b,(0,0),2)
    g=cv2.GaussianBlur(cv2.resize(b,(W//4,H//4)),(0,0),30);b=b+.22*cv2.resize(g,(W,H));return (255*(b/(1+.12*b))**(1/2.2)).clip(0,255)
def street(sky,wall,win,road,lamp,night):
    o=grad(sky);hz=1130;vx=600;L=[]
    if night:
        for i in range(70):L.append((R.uniform(0,W),R.uniform(0,620),2.2,(255,240,225),2.5))
        L.append((880,250,62,(235,245,255),2.2))
    for side in(-1,1): # houses that get smaller towards the end of the street
        for i in range(5,-1,-1):
            k0,k1=.80**i,.80**(i+1);x0,x1=vx+side*640*k0*1.05,vx+side*640*k1*1.05;h0=(560+140*R.uniform(-1,1));c=np.array(wall[(i+(side>0)*2)%len(wall)],float)*(.72+.05*i)*(1 if side<0 else .86);t0,t1=hz-h0*k0*1.55,hz-h0*k1*1.55;b0,b1=hz+230*k0,hz+230*k1
            poly(o,[(x0,t0),(x1,t1),(x1,b1),(x0,b0)],tuple(c));poly(o,[(x0,t0),(x1,t1),(x1,t1-60*k1),((x0+x1)/2,t0-170*k0),(x0,t0-60*k0)],tuple(c*.55+np.array([20,14,34])))
            for a in(.28,.68):
                for r in range(3):
                    x=x0+(x1-x0)*a;kk=k0+(k1-k0)*a;y=hz-(h0*1.55-150-r*230)*kk;w,hh=(x1-x0)*.11,62*kk;lit=R.uniform()<(.75 if night else .35)
                    if y+hh<hz+150*kk:cw=np.array(win,float)*(1 if lit else .28);poly(o,[(x-w,y-hh),(x+w,y-hh*.96),(x+w,y+hh*.96),(x-w,y+hh)],tuple(cw*(1.25 if lit and night else 1)))
    poly(o,[(vx-640*1.05*1.2,H),(vx-60,hz+60),(vx+60,hz+60),(vx+640*1.05*1.6,H),(W+300,H),(-300,H)],road);yy=np.arange(H)[:,None];xx=np.arange(W)[None]
    g=np.clip((yy-hz-60)/(H-hz-60),0,1);m=(yy>hz+60)*np.exp(-((xx-vx)/(120+900*g))**2);o+=(m*(34 if night else 26))[...,None]*np.array(lamp)/255*1.6
    for i in range(7):
        k=.78**i
        for s in(-1,1):x,y=vx+s*430*k,hz-330*k;cv2.line(o,(int(x),int(y)),(int(x),int(hz+190*k)),(34,28,36),max(1,int(9*k)),cv2.LINE_AA);L.append((x,y,19*k+2,lamp,9 if night else 3.5))
    for i in range(16):L.append((60+i*70,560+90*np.sin(i/15*np.pi)-(i%2)*8,7,[(120,200,255),(140,255,190),(255,180,150),(150,150,255)][i%4],6 if night else 3)) # a string of party lights
    return lens(o,L,15)
cv2.imwrite('lay/town/street.png',street([(0,(170,120,96)),(.3,(178,150,170)),(.52,(150,196,250)),(1,(120,130,170))],[(110,120,186),(150,140,110),(96,150,190),(140,110,160),(120,160,140)],(130,200,250),(108,96,112),(140,210,255),0))
cv2.imwrite('lay/town/night.png',street([(0,(58,24,20)),(.35,(98,48,38)),(.55,(130,84,86)),(1,(62,40,46))],[(84,58,72),(96,74,58),(72,62,92),(92,60,84),(80,80,66)],(90,190,255),(62,46,50),(110,195,255),1))
def home():
    o=grad([(0,(66,64,96)),(.55,(92,96,140)),(.56,(52,62,96)),(1,(60,72,112))]);cv2.rectangle(o,(640,330),(1010,860),(150,120,100),-1);cv2.rectangle(o,(664,354),(986,836),(120,64,44),-1);cv2.line(o,(825,354),(825,836),(150,120,100),16);cv2.line(o,(664,595),(986,595),(150,120,100),16)
    for x in(600,1050):poly(o,[(x-70,290),(x+70,290),(x+95,960),(x-95,960)],(70,60,150))
    cv2.rectangle(o,(60,1000),(560,1240),(80,110,170),-1);cv2.rectangle(o,(40,1150),(620,1420),(120,90,190),-1);cv2.rectangle(o,(100,470),(400,520),(50,70,110),-1)
    for i in range(6):cv2.rectangle(o,(115+i*44,380+R.integers(0,30)),(150+i*44,470),tuple(float(v) for v in R.uniform(60,200,3)),-1)
    return lens(o,[(230,800,46,(140,215,255),8),(900,470,30,(235,245,255),4)]+[(120+i*66,250+34*np.sin(i*.9),6,(130,210,255),6) for i in range(15)],16)
cv2.imwrite('lay/town/home.png',home())
