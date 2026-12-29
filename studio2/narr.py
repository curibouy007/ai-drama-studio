# narration: python3 narr.py ep02 -> nar.wav and episodes/ep02_words.js (WORDS=[[start,end,word]], ST=[sentence starts], NEND)
# input episodes/ep02_nar.json: {"voice":"am_fenrir","speed":1.25,"start":0.1,"gap":0.06,"lines":["sentence", ["sentence", extra pause after], ["other voice", pause, {"voice":"am_puck","speed":1.1,"pitch":1.35}]]}
import sys,json,os,re,urllib.request,numpy as np,soundfile as sf
R='https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
for f in('kokoro-v1.0.int8.onnx','voices-v1.0.bin'):
    if not os.path.exists(f):urllib.request.urlretrieve(R+f,f)
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.int8.onnx','voices-v1.0.bin');E=sys.argv[1];c=json.load(open(f'episodes/{E}_nar.json'))
sr=24000;t=c.get('start',.1);out=np.zeros(int(170*sr));W=[];S=[]
for l in c['lines']:
    l,ex,o=(l+[{}])[:3] if isinstance(l,list) else (l,0,{});p=o.get('pitch',1);a,sr=k.create(l,voice=o.get('voice',c['voice']),speed=o.get('speed',c['speed'])/p,lang='en-us')
    if p!=1:a=np.interp(np.arange(0,len(a)-1,p),np.arange(len(a)),a).astype(a.dtype)
    i=np.where(abs(a)>.015)[0];a=a[max(0,i[0]-120):i[-1]+400];d=len(a)/sr;S.append(round(t,3))
    # word lengths from phoneme counts, commas get a pause, then snap to the quietest nearby point
    ws=l.split();w=[len(re.sub(r'[ˈˌ ]','',k.tokenizer.phonemize(re.sub(r'[^\w\']','',x),'en-us')))+.9+(2.2 if x[-1] in ',.:;' else 0) for x in ws];w[-1]-=2.2*(ws[-1][-1] in '.,:;')
    e=np.cumsum([0]+w)/sum(w)*d;env=np.convolve(abs(a),np.ones(480)/480,'same')
    for j in range(1,len(e)-1):
        lo,hi=int(max(e[j-1]+.06,e[j]-.06)*sr),int(min(e[j]+.06,d)*sr)
        if hi>lo:e[j]=(lo+np.argmin(env[lo:hi]))/sr
    for j,x in enumerate(ws):W.append([round(t+e[j],3),round(t+e[j+1],3),re.sub(r'[^\w\'!?]','',x).upper()])
    n=int(t*sr);out[n:n+len(a)]+=a;t+=d+c.get('gap',.06)+ex
sf.write('nar.wav',out[:int((t+.2)*sr)],sr);open(f'episodes/{E}_words.js','w').write(f'const WORDS={json.dumps(W)};const ST={json.dumps(S)};const NEND={round(t,3)};\n')
for s,l in zip(S,c['lines']):print(s,l)
print('end',round(t,2),len(W),'words')
