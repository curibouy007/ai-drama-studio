import sys,cv2,numpy as np
fs=sys.argv[2:];ims=[cv2.resize(cv2.imread(f),(432,768),interpolation=cv2.INTER_AREA) for f in fs]
while len(ims)%4: ims.append(ims[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(ims[i:i+4]) for i in range(0,len(ims),4)]))
