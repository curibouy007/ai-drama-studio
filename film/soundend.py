ve=np.convolve(abs(vo[:,0]),np.ones(4800)/4800,'same');duck=1-.6*np.clip(ve*8,0,1)
fx=fx*.62*(1-.62*np.clip(ve*8,0,1))[:,None] if globals().get('STORY') else fx # stories: the voice stays above the punches
m=vo+fx*.75+mu*.42*duck[:,None];m=np.tanh(m*1.1)/1.1
f=int(.01*sr);m[-f:]*=np.linspace(1,0,f)[:,None];sf.write('mix.wav',m/abs(m).max()*.89,sr)
