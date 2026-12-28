#!/bin/bash
# EP=n02 ./sheet2.sh 0.2,1.3,... : stills side by side in build/st.jpg
rm -f build/s_*.jpg; python3 fight2.py still $1 && python3 -c "
import cv2,numpy as np,sys
a=[cv2.imread(f'build/s_{t}.jpg') for t in sys.argv[1].split(',')]
while len(a)%5:a.append(a[0]*0)
cv2.imwrite('build/st.jpg',np.vstack([np.hstack(a[i:i+5]) for i in range(0,len(a),5)]))" $1
