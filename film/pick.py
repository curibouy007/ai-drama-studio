# EP=n11 python3 pick.py t1,t2,... out.jpg [columns] : chosen moments, two processes
import sys,subprocess as sp,cv2,numpy as np
T=sys.argv[1].split(',');h=(len(T)+1)//2;P=[sp.Popen(['python3','brawl.py','still',','.join(x)]) for x in(T[:h],T[h:]) if x];[p.wait() for p in P]
I=[cv2.resize(cv2.imread(f'build/s_{t}.jpg'),(270,480),interpolation=cv2.INTER_AREA) for t in T];n=int(sys.argv[3]) if len(sys.argv)>3 else 8
while len(I)%n:I.append(I[0]*0)
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
