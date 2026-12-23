import sys,json,os,urllib.request,numpy as np,soundfile as sf
R='https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
for f in('kokoro-v1.0.int8.onnx','voices-v1.0.bin'):
    if not os.path.exists(f):urllib.request.urlretrieve(R+f,f)
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.int8.onnx','voices-v1.0.bin')
for n,t,s in json.load(open(sys.argv[1])):
    a,sr=k.create(t,voice='am_puck',speed=s,lang='en-us');i=np.where(abs(a)>.02)[0];a=a[max(0,i[0]-300):i[-1]+1500];sf.write(n+'.wav',a,sr);print(n,round(len(a)/sr,2),'s before pitch-up')
