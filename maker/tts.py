import json,sys,os,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
d=sys.argv[1];ns={};exec(open(d+"/script.py").read(),ns);S=ns['S'];sp=ns.get('SPEED',1.0);short=sp!=1.0
FIX=[("Huizenga","High-zenga"),("Uihlein","Ee-line"),("Colussy","Kuh-lussy"),("Chillgarde","Chill-guard"),("Bertiger","Bur-tigger"),("Michelob","Mick-uh-lobe")]+ns.get("FIX",[])
k=Kokoro("k.onnx","v.bin");SR=24000;out=[];tl=[];t=0.0
def sil(s):return np.zeros(int(SR*s),np.float32)
first,gap,end=(.12,.2,.25) if short else (.55,.42,.75)
for id,ls in S:
  st=t;b=[];e=[]
  if not ls: q_=ns.get("SILENT",3.4); out.append(sil(q_));t+=q_
  for i,l in enumerate(ls):
    if i==0: out.append(sil(first));t=t+first
    q=l
    for a_,b_ in FIX:q=q.replace(a_,b_)
    a,_=k.create(q,voice="bm_george",speed=sp,lang="en-gb");nz=np.where(np.abs(a)>.008)[0];a=a[max(0,nz[0]-600):nz[-1]+1800]
    b.append(round(t-st,3));out.append(a);t+=len(a)/SR;e.append(round(t-st,3))
    g=gap if i<len(ls)-1 else end;out.append(sil(g));t+=g
  tl.append(dict(id=id,start=round(st,3),dur=round(t-st,3),b=b,e=e,l=ls))
w=np.concatenate(out);sf.write(d+"/voice.wav",w,SR);json.dump(tl,open(d+"/tl.json","w"))
print(d,round(t,1),"s");[print(x["id"],x["start"],x["dur"],x["b"]) for x in tl]
