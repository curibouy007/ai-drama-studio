import json as _j
_T=_j.load(open('build/times.json'));a,r=sf.read('nar.wav');x=resample_poly(a,2,1);x=sosfilt(butter(2,90,'high',fs=sr,output='sos'),x);add(vo,x/abs(x).max(),0,1.0)
for i,t_ in enumerate(_T['ST'][1:]):add(fx,whoosh(.22,500,2600),t_-.12,.22,.3*(-1)**i)
add(fx,pop(620),_T['NEND'],.6)
seq(0,D-.2,104,[45,0,52,0,45,0,52,0,41,0,48,0,43,0,50,0],[0,0,69,0,72,0,0,71,0,0,69,0,67,0,0,0],.6)
