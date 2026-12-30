# narration for the long film: python3 narr.py long01a -> build/long01a_nar.wav + episodes/long01a_words.js
# WORDS=[[start,end,WORD]], ST sentence starts, EN sentence ends, WHO speakers, CAPS=[[start,end,"phrase",speaker]], NEND
import sys,json,os,re,urllib.request,numpy as np,soundfile as sf
R='https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
for f in('kokoro-v1.0.int8.onnx','voices-v1.0.bin'):
    if not os.path.exists(f):urllib.request.urlretrieve(R+f,f)
from kokoro_onnx import Kokoro
V={'N':('am_fenrir',.89,1),'K':('am_puck',.95,1.24),'L':('af_bella',.93,1.3),'M':('af_heart',.92,1),'D':('am_onyx',.95,.95),'G':('bf_emma',.86,.97),'B':('am_echo',.95,1.27)}
k=Kokoro('kokoro-v1.0.int8.onnx','voices-v1.0.bin');E=sys.argv[1];c=json.load(open(f'episodes/{E}_nar.json'))
sr=24000;t=c.get('start',.3);out=np.zeros(int(170*sr));W=[];S=[];EN=[];C=[]
def phrases(ws,mx=44):
    # clauses first, then join short ones, then cut long ones in the middle
    cl=[[]]
    for i,x in enumerate(ws):
        cl[-1].append(i)
        if x[-1] in '.,:;!?' and i<len(ws)-1:cl.append([])
    L=lambda a:len(' '.join(ws[i] for i in a));o=[]
    for a in cl:
        if o and L(o[-1]+a)<=34 and ws[o[-1][-1]][-1] in ',':o[-1]=o[-1]+a
        else:o.append(a)
    r=[]
    for a in o:
        n=-(-L(a)//mx)
        for q in range(n):
            s=a[round(q*len(a)/n):round((q+1)*len(a)/n)]
            r.append(s)
    return r
for who,l,ex in c['lines']:
    vo,sp,p=V[who]
    a,sr=k.create(l,voice=vo,speed=sp/p,lang='en-gb' if vo[0]=='b' else 'en-us')
    if p!=1:a=np.interp(np.arange(0,len(a)-1,p),np.arange(len(a)),a).astype(a.dtype)
    i=np.where(abs(a)>.015)[0];a=a[max(0,i[0]-120):i[-1]+500];a=a/np.sqrt(np.mean(a[abs(a)>.02]**2))*.115;d=len(a)/sr;S.append(round(t,3))
    ws=l.split();w=[len(re.sub(r'[ˈˌ ]','',k.tokenizer.phonemize(re.sub(r'[^\w\']','',x),'en-us')))+.9+(2.2 if x[-1] in ',:;' else 5 if x[-1] in '.!?' else 0) for x in ws];w[-1]-=5
    e=np.cumsum([0]+w)/sum(w)*d;env=np.convolve(abs(a),np.ones(480)/480,'same')
    for j in range(1,len(e)-1):
        big=ws[j-1][-1] in '.!?,:';r=.28 if big else .06
        lo,hi=int(max(e[j-1]+.06,e[j]-r)*sr),int(min(e[j]+r,d-.05)*sr)
        if hi>lo:
            z=env[lo:hi]
            if big:q=np.where(z<z.min()+.004)[0];e[j]=(lo+q[-1])/sr   # end of the pause = start of the next word
            else:e[j]=(lo+np.argmin(z))/sr
        e[j]=max(e[j],e[j-1]+.05)
    for j,x in enumerate(ws):W.append([round(t+e[j],3),round(t+e[j+1],3),re.sub(r'[^\w\'!?]','',x).upper()])
    for g in phrases(ws):C.append([round(t+e[g[0]],3),round(t+e[g[-1]+1],3),' '.join(ws[i] for i in g),who])
    n=int(t*sr);out[n:n+len(a)]+=a;t+=d;EN.append(round(t,3));t+=c.get('gap',.12)+ex
for i in range(len(C)-1):C[i][1]=round(min(C[i][1]+.25,C[i+1][0]),3)
C[-1][1]+=.3
sf.write(f'build/{E}_nar.wav',out[:int((t+.2)*sr)],sr)
J=lambda x:json.dumps(x,ensure_ascii=False)
open(f'episodes/{E}_words.js','w').write(f'const WORDS={J(W)};const ST={J(S)};const EN={J(EN)};const CAPS={J(C)};const NEND={round(t,3)};\n')
print(E,'end',round(t,2),len(W),'words');[print(' ',x[0],x[2]) for x in C if len(sys.argv)>2]
