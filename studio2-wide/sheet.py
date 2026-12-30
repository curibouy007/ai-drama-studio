# python3 sheet.py out.jpg a.jpg b.jpg ... : 3 per row
import sys,cv2,numpy as np
fs=sys.argv[2:];ims=[]
for f in fs:
    i=cv2.resize(cv2.imread(f),(800,450),interpolation=cv2.INTER_AREA);cv2.putText(i,f.split('s_')[-1][:-4],(8,30),0,.9,(0,0,0),5);cv2.putText(i,f.split('s_')[-1][:-4],(8,30),0,.9,(255,255,255),2);ims.append(i)
while len(ims)%3: ims.append(ims[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(ims[i:i+3]) for i in range(0,len(ims),3)]),[1,88])
