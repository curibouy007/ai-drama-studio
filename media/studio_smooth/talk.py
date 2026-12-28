# dialogue: python3 talk.py episodes/epNN.json -> nar.wav + build/lines.js. Same script format as the old studio (lines: who, say, shot, mood, screen)
import sys,json,os,re,urllib.request,numpy as np,soundfile as sf
R='https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
for f in('kokoro-v1.0.int8.onnx','voices-v1.0.bin'):
    if not os.path.exists(f):urllib.request.urlretrieve(R+f,f)
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.int8.onnx','voices-v1.0.bin');c=json.load(open(sys.argv[1]));V={'nar':('am_michael',1.1,'en-us'),'tino':('am_michael',1.18,'en-us'),'byte':('bf_emma',1.16,'en-gb')}
sr=24000;t=.05;out=np.zeros(120*sr);W=[];ST=[]
for l in c['lines']:
    v,s,g=V[l['who']];a,sr=k.create(l['say'],voice=v,speed=l.get('speed',s),lang=g);i=np.where(abs(a)>.015)[0];a=a[max(0,i[0]-120):i[-1]+400];d=len(a)/sr;ST.append(round(t,3))
    ws=l['say'].split();w=[len(re.sub(r'[ˈˌ ]','',k.tokenizer.phonemize(re.sub(r"[^\w']",'',x) or 'a','en-us')))+.9+(2.2 if x[-1] in ',.:;?!' else 0) for x in ws];w[-1]=max(1,w[-1]-2.2);e=np.cumsum([0]+w)/sum(w)*d;env=np.convolve(abs(a),np.ones(480)/480,'same')
    for j in range(1,len(e)-1):
        lo,hi=int(max(e[j-1]+.06,e[j]-.06)*sr),int(min(e[j]+.06,d)*sr)
        if hi>lo:e[j]=(lo+np.argmin(env[lo:hi]))/sr
    for j,x in enumerate(ws):W.append([round(t+e[j],3),round(t+e[j+1],3),re.sub(r"[^\w'$%!?.]",'',x).strip('.').upper(),l['who']])
    n=int(t*sr);out[n:n+len(a)]+=a/max(1e-6,abs(a).max())*.8;t+=d+l.get('pause',.09)
end=t;D=round(end+c.get('cta_seconds',1.8),2);sf.write('nar.wav',out[:int((D+.2)*sr)],sr);os.makedirs('build',exist_ok=True)
open('build/lines.js','w').write(f'const EP={json.dumps(c)};const WORDS={json.dumps(W)};const ST={json.dumps(ST)};const NEND={round(end,3)};const D={D};\n');open('build/dur.txt','w').write(str(D));json.dump({'ST':ST,'NEND':end,'D':D},open('build/times.json','w'));print('length',D,'s, line starts',ST)
