# after film.sh (or: cat soundlib.py episodes/ep18_sound.py soundend.py > sound.py): python3 voicelevel.py SECONDS -> how many dB the voice stands above music and effects in every sentence. Wanted: 5 or more in nearly all
exec(open('sound.py').read())
_s=lambda x:sosfilt(butter(2,[300,3500],'band',fs=sr,output='sos'),x);_a,_b=_s(vo[:,0]*1.12),_s(b[:,0]);_o=[]
for i,s in enumerate(ST):
    p=slice(int(s*sr),int(ed(i)*sr));r=lambda q:10*np.log10((q[p]**2).mean()+1e-9);_o.append(f'{i}:{r(_a)-r(_b):.1f}')
print(' '.join(_o))
