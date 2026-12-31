# voice first: music drops to 30% and effects to 45% while somebody speaks (31 Dec 2026), then voice over the rest is 5 dB or more; check with voicelevel.py
ve=np.convolve(abs(vo[:,0]),np.ones(7200)/7200,'same');vk=np.clip(ve*14,0,1)[:,None]
b=fx*.75*(1-.58*vk)+mu*.42*(1-.7*vk)
if 'ST' in globals():# a sentence that still drowns: turn the rest down by what is missing to 5 dB
    _s=lambda x:sosfilt(butter(2,[300,3500],'band',fs=sr,output='sos'),x);_a,_b=_s(vo[:,0]*1.12),_s(b[:,0]);gn=np.ones(N)
    for i,s in enumerate(ST):
        p=slice(int(s*sr),int(ed(i)*sr));r=lambda q:10*np.log10((q[p]**2).mean()+1e-9);gn[p]=10**(-min(9,max(0,5-(r(_a)-r(_b))))/20)
    b=b*np.convolve(gn,np.ones(4801)/4801,'same')[:,None]
m=vo*1.12+b;m=np.tanh(m*1.05)/1.05
f=int(.01*sr);m[-f:]*=np.linspace(1,0,f)[:,None];sf.write('mix.wav',m/abs(m).max()*.89,sr)
