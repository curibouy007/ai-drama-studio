# fighters talk: python3 talk.py f01 -> nar.wav, episodes/f01_words.js (WORDS=[[start,end,word,who]], ST, EN, WHO, NEND, ENV = loudness per frame for the mouths)
# episodes/f01_talk.json: {"start":0.1,"cast":{"granny":["bf_emma",1.0,1.12],...},"lines":[["granny","text",pause after,(speed x)]]}  cast = voice, speed, pitch
import sys,json,re,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.int8.onnx','voices-v1.0.bin');E=sys.argv[1];c=json.load(open(f'episodes/{E}_talk.json'));sr=24000;t=c['start'];out=np.zeros(90*sr);W=[];S=[];EN=[];WHO=[]
for l in c['lines']:
    who,tx,ex=l[:3];vo,sp,pi=c['cast'][who];sp*=l[3] if len(l)>3 else 1
    a,_=k.create(tx,voice=vo,speed=sp/pi,lang='en-us');a=np.interp(np.arange(0,len(a),pi),np.arange(len(a)),a);i=np.where(abs(a)>.015)[0];a=a[max(0,i[0]-120):i[-1]+400];a/=abs(a).max();d=len(a)/sr
    ws=tx.split();w=[len(re.sub(r'[ˈˌ ]','',k.tokenizer.phonemize(re.sub(r'[^\w\']','',x),'en-us')))+.9+(2.2 if x[-1] in ',.:;!?' else 0) for x in ws];w[-1]-=2.2
    e=np.cumsum([0]+w)/sum(w)*d;env=np.convolve(abs(a),np.ones(480)/480,'same')
    for j in range(1,len(e)-1):
        lo,hi=int(max(e[j-1]+.06,e[j]-.08)*sr),int(min(e[j]+.08,d)*sr)
        if hi>lo:e[j]=(lo+np.argmin(env[lo:hi]))/sr
    for j,x in enumerate(ws):W.append([round(t+e[j],3),round(t+e[j+1],3),re.sub(r"[^\w'!?]",'',x).upper(),who])
    n=int(t*sr);out[n:n+len(a)]+=a;S.append(round(t,3));EN.append(round(t+d,3));WHO.append(who);t+=d+ex
v=np.convolve(abs(out),np.ones(800)/800,'same')[::800];v=np.clip(v/np.percentile(v[v>.01],85),0,1)
sf.write('nar.wav',out[:int((t+.2)*sr)],sr);j=json.dumps
open(f'episodes/{E}_words.js','w').write(f"const WORDS={j(W)};const ST={j(S)},EN={j(EN)},WHO={j(WHO)};const NEND={round(t,3)};const ENV={j([round(float(x),2) for x in v[:int(t*30)+5]])};\n")
for s,e,l in zip(S,EN,c['lines']):print(s,e,l[0],l[1])
print('end',round(t,2))
