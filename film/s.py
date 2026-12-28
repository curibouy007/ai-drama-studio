import json,re
_t=open('episodes/g01_words.js').read();ST=json.loads(re.search(r'const ST=(\[.*?\])',_t)[1]);EN=json.loads(re.search(r',EN=(\[.*?\])',_t)[1])
a,r=sf.read('nar.wav');x=resample_poly(a,2,1);x=sosfilt(butter(2,80,'high',fs=sr,output='sos'),x);add(vo,x/abs(x).max(),0,1.0)
C3=ST[3]-.2;PU=ST[3]+.72;IM=PU+.42;HIT=IM+.16;C5=IM+.98
add(fx,crowd(D,.16),0,1);add(fx,crowd(1.9,.8),C3+.1,1);add(fx,crowd(2.2,1.0),HIT,1)
for k in(0,.2):add(fx,bell(),C3+.12+k,.8)
add(fx,ding(88,.6),EN[2]+.05,.35);add(fx,whoosh(.25),C3-.12,.7)
add(fx,rise(.55),PU-.1,1.0);add(fx,whoosh(.45,200,3200),IM-.3,1.9);add(fx,thump(.4,70),IM,.9)
add(fx,whoosh(.25,300,2400),IM,1.2,-.5);add(fx,thump(1.0,46),HIT,2.1);add(fx,slam(),HIT,1.1)
add(fx,boing(),HIT+.42,1.2);add(fx,boing()*.6,HIT+.66,.9)
tweets(C5+.05)
drum(0,C3-.05,104,(45,None,None,45,48,None,43,None),.6);drum(C3,PU,156,(45,45,None,45,48,None,50,48),1.0);seq(C5+.1,D-.05,96,[60,None,64,None],[72,None,76,79],.6)
