import json as _j,re as _r
_t=open('episodes/ep07_words.js').read();ST=_j.loads(_r.search(r'ST=(\[.*?\]);',_t).group(1));NE=float(_r.search(r'NEND=([\d.]+)',_t).group(1));WD=_j.loads(_r.search(r'WORDS=(\[\[.*?\]\]);',_t).group(1))
at=lambda n,w:[x[0] for x in WD if x[0]>=ST[n]-.01 and x[2]==w][0]
def nar(g):
    a,r=sf.read('nar.wav');x=resample_poly(a,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x);add(vo,x/abs(x).max(),0,g)
nar(1.0)
def boom(d=.9):t=T(d);return np.sin(6.283*(58*t+30*(1-np.exp(-t*18))/18*3))*np.exp(-t*5)+lp(nz(d),900)*np.exp(-t*9)*1.1
def shim(d=.9,b=880):t=T(d);return sum(np.sin(6.283*b*m*t+i)*np.exp(-t*(3+i)) for i,m in enumerate((1,1.5,2,2.52,3)))*np.minimum(1,t*30)*.16
def rise(d=1.2):t=T(d);return bp(nz(d),300,3000)*(t/d)**2.2*.8
def ding(m=81,d=1.0):t=T(d);f=440*2**((m-69)/12);return (np.sin(6.283*f*t)+.4*np.sin(6.283*2.76*f*t)*np.exp(-t*7))*np.exp(-t*4)*.5
def hum(d,a=70,b=130):t=T(d);f=a+(b-a)*t/d;return lp(np.sign(np.sin(6.283*np.cumsum(f)/sr)),500)*np.minimum(1,np.minimum(t*8,(d-t)*8))*.2
def tick():t=T(.03);return np.sin(6.283*1500*t)*np.exp(-t*160)*.6
def ticks(t0,t1,n):
    for i in range(n):add(fx,tick(),t0+(t1-t0)*i/n,.5)
def pulse(t0,t1,bpm,ch,g=1):
    s=60/bpm/2;t=t0;i=0
    while t<t1-.05:
        c=ch[(i//8)%len(ch)];add(mu,pl(c[0]-12,.5,1),t,.55*g);add(mu,pl(c[[0,1,2,1][i%4]]+12,.3),t,.2*g,.3*(-1)**i)
        if i%4==0:q=T(.16);add(mu,np.sin(6.283*(55*q+3*(1-np.exp(-q*40))))*np.exp(-q*18),t,.9*g)
        if i%2:add(mu,bp(nz(.04),5000,11000)*np.exp(-T(.04)*120),t,.14*g)
        t+=s;i+=1

ed=lambda n:[x[1] for x in WD if x[0]<(ST[n+1] if n+1<len(ST) else 999)-.01][-1]
C4,am,F4,g4,dm,bf,a_=(60,64,67),(57,60,64),(53,57,60),(55,59,62),(62,65,69),(58,62,65),(57,61,64)
G4=(55,59,62)
def rn(t0,t1,g=1):
    d=t1-t0;x=nz(d);x=bp(x,900,7000)*.5+lp(x,500)*.5;n=len(x);e=np.minimum(1,np.minimum(np.arange(n)/sr*4,(d-np.arange(n)/sr)*4));add(fx,x*e*.17,t0,g)
    for i in range(int(d*7)):add(fx,ding(80+(i*5)%13,.12),t0+d*((i*.618)%1),.10*g,.7*(-1)**i)
def thunder(t,g=1):
    q=T(1.6);add(fx,(lp(nz(1.6),260)*3*np.exp(-q*2.6)+bp(nz(1.6),800,6000)*np.exp(-q*22)*1.3),t,g)
def fluff(t,g=1,f=300):
    for i in range(4):add(fx,pop(f+70*i),t+i*.055,.45*g,.3*(-1)**i)
    add(fx,whoosh(.4,300,1600),t-.05,.6*g)
fluff(.12);fluff(at(0,'CLOUDS')-.1,1.1,420);add(fx,shim(.8,880),at(0,'CLOUDS'),.7)
add(fx,rise(.55),ST[1]+.05,.5)
for i,n in enumerate((72,76,79,84)):add(fx,ding(n,1.1),ST[1]+.6+i*.07,.5,.4*(-1)**i)
add(fx,hum(1.7,60,120),ST[2],1.0);add(fx,rise(1.2),ST[2]+.45,.6)
thunder(ST[3]-.2,1.5);add(fx,slam(),ST[3]-.2,1.0);add(fx,squeak(.3,500,900),ST[3]+.75,.35)
rn(ST[4]+.4,ST[5]-.05,1.2)
add(fx,squeak(.25,700,500),ST[5]+.8,.35)
for i in range(6):add(fx,rub(),ST[5]+1.05+i*.2,.6)
for i in range(3):add(fx,whoosh(.5,200,900),ST[6]+.1+i*.7,.9,.5*(-1)**i)
for i in range(3):add(fx,squeak(.12,900,1200),ST[6]+.4+i*.7,.35,-.4)
for i in range(7):add(fx,tick(),ST[7]+i*.16,.4)
add(fx,shim(1.6,1046),at(7,'SNOWED')-.1,.9)
for i in range(5):add(fx,pop(260+40*i),ST[8]+.05+i*.24,.7,.5*(-1)**i)
rn(ST[9],ST[10]-.1,.7);add(fx,pop(200),at(9,'SOFA')-.1,.8);add(fx,pop(230),at(9,'BREAD')-.1,.8);add(fx,squeak(.2,900,1200),at(9,'BREAD')+.15,.4);add(fx,pop(260),at(9,"DAD'S")-.1,.8)
for i in range(4):add(fx,ding(90,.2),at(9,"DAD'S")+.25+i*.17,.25)
add(fx,shim(1.3,196),at(10,'I'),.7)
add(fx,boom(.6),ST[11]+.45,.8);add(fx,slam(),ST[12]+.06,.7);add(fx,squeak(.3,500,350),ST[12]+.35,.4)
add(fx,whoosh(1.2,300,1500),ST[13]+.1,.6);add(fx,squeak(.16,1100,1500),ST[13]+.1,.35)
fluff(at(14,'BIGGER')-.1,1.2,220);fluff(at(14,'DARKER')-.1,1.3,160);thunder(at(14,'DARKER'),.6)
for i in range(9):add(fx,pop(150+18*i),ST[15]+.1+i*.09,.7,.4*(-1)**i)
thunder(ST[15]+.35,1.0);add(fx,hum(1.6,50,90),ST[15],.9)
add(fx,whoosh(2.0,120,500),ST[16],.6);add(fx,whoosh(2.0,120,500),ST[18],.4)
for n,k in((19,.35),(20,.45),(21,.75)):add(fx,whoosh(.25,500,2600),ST[n]+k-.08,.8);add(fx,pop(300 if n<21 else 620),ST[n]+k+.06,1.0)
add(fx,boing(),ST[20],.5);add(fx,boing(),ST[21],.5);add(fx,squeak(.2,900,1400),ST[21]+.85,.5)
rn(ed(22)+.45,ST[24]-.1,1.4);thunder(ed(22)+.5,.5)
for i in range(6):add(fx,rub(),ST[23]+.1+i*.33,.4,.5*(-1)**i)
h=at(24,'HAIR')-.1
for i,n in enumerate((60,64,67,72,76,79,84,88)):add(fx,ding(n,1.5),h+i*.075,.5,.5*(-1)**i)
add(fx,shim(1.8,784),h+.3,.8)
fluff(ST[26]-.15,1.3,200);thunder(ST[26]+.7,1.2);rn(ST[26]+.5,D-.05,.6)
pulse(0,ST[2],132,[C4,F4],1.0);pulse(ST[2],ST[3]-.25,150,[am],.9);pulse(ST[3]+.5,ST[5],132,[am,F4],.8);pulse(ST[5],ST[9],138,[C4,F4,g4,C4],1.0);pulse(ST[9],ST[10]-.1,126,[am,F4],.75)
for i,n in enumerate((69,64,60,64,65,60,57,60)):add(mu,pl(n,1.7),ST[10]+.1+i*.45,.42,.3*(-1)**i)
pulse(ST[11],ST[14],104,[am,dm],.65);pulse(ST[14],ST[16]-.2,132,[dm,a_],1.0)
i=0;t=ST[16]
while t<ed(22)-.1:
    c=[am,F4,C4,g4][(i//4)%4];add(mu,pl(c[i%3]+12,1.7),t,.42,.3*(-1)**i)
    if i%4==0:add(mu,pl(c[0]-12,1.6,1),t,.5)
    t+=.42;i+=1
pulse(ST[23],h-.1,120,[F4,g4],.95);pulse(h,ST[25]-.1,132,[C4,F4,g4,C4],1.15);pulse(ST[25],ST[26]-.25,132,[C4,F4],.95);pulse(ST[26],D-.1,132,[am,F4],1.0)
