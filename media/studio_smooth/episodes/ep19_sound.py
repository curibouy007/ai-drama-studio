import json as _j
_T=_j.load(open('build/times.json'));S_=_T['ST'];_e=_T['NEND'];a,r=sf.read('nar.wav');x=resample_poly(a,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x);add(vo,x/abs(x).max(),0,1.0)
for i,t_ in enumerate(S_[1:]):add(fx,whoosh(.22,500,2600),t_-.12,.2,.3*(-1)**i)
for i in range(3):add(fx,pop(520+90*i),.05+i*.09,.35)
for i in range(12):add(fx,step(190),S_[1]+i*.18,.5)
for i in range(4):add(fx,step(110),S_[2]+i*.5,.5)
add(fx,slam(),S_[3]+1.0,.45);
def beep(f,d=.12):t=T(d);return np.sin(6.283*f*t)*np.exp(-t*14)*np.minimum(1,t*400)
for i in range(5):add(fx,beep(880),S_[4]+i*.55,.28)
add(fx,squeak(.3,500,1100),S_[5]+.05,.3);add(fx,click(),S_[6]+.05,.9)
n=14
for i in range(n):add(fx,pl(60+i,.25),S_[7]+.3+i*(S_[8]-S_[7]-.5)/n,.32,-.4);add(fx,pl(74-i,.25),S_[7]+.35+i*(S_[8]-S_[7]-.5)/n,.2,.4)
t=T(.7);add(fx,np.sin(6.283*np.cumsum(420*np.exp(-t*4)+40)/sr)*np.exp(-t*2.5),S_[8]+.1,.5);add(fx,slam(),S_[8]+.58,.4)
add(fx,click(),S_[10]-1.3,.8)
for i,m_ in enumerate([72,76,79,84]):add(fx,pl(m_,.7),S_[10]+i*.08,.5)
add(fx,pop(760),_e+.1,.6)
seq(0,S_[3],116,[45,0,52,0,45,0,52,0,41,0,48,0,43,0,50,0],[69,0,72,0,76,0,72,0,69,0,72,0,74,0,71,0],.6)
seq(S_[3]+1,S_[7],72,[45,0,0,0,41,0,0,0],[0,64,0,0,0,60,0,0],.55)
seq(S_[7],S_[8],116,[45,0,45,0,47,0,47,0,48,0,48,0],[0],.55)
seq(S_[9],D-.1,100,[48,0,55,0,53,0,55,0],[72,0,76,0,77,0,79,0],.6)
ve=np.convolve(abs(vo[:,0]),np.ones(4800)/4800,'same');duck=1-.6*np.clip(ve*8,0,1)
m=vo+fx*.75+mu*.42*duck[:,None];m=np.tanh(m*1.1)/1.1
f=int(.01*sr);m[-f:]*=np.linspace(1,0,f)[:,None];sf.write('mix.wav',m/abs(m).max()*.89,sr)
