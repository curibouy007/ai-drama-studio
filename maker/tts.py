import json,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
from script import S
k=Kokoro("k.onnx","v.bin");SR=24000;out=[];tl=[];t=0.0
def sil(s):return np.zeros(int(SR*s),np.float32)
for id,ls in S:
  st=t;b=[];e=[]
  if not ls: out.append(sil(3.4));t+=3.4
  for i,l in enumerate(ls):
    if i==0: out.append(sil(.55));t+=.55
    a,_=k.create(l,voice="bm_george",speed=1.0,lang="en-gb");nz=np.where(np.abs(a)>.008)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
    b.append(round(t-st,3));out.append(a);t+=len(a)/SR;e.append(round(t-st,3))
    g=.42 if i<len(ls)-1 else .75;out.append(sil(g));t+=g
  tl.append(dict(id=id,start=round(st,3),dur=round(t-st,3),b=b,e=e))
w=np.concatenate(out);sf.write("voice.wav",w,SR);json.dump(tl,open("tl.json","w"))
print(round(t,1),"s peak",abs(w).max());[print(x["id"],x["start"],x["dur"],x["b"]) for x in tl]
