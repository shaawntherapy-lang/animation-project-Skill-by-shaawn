import sys,film,cv2,numpy as np
a,b,n,x,y,w,h=map(float,sys.argv[2:9]); L=[cv2.resize(film.kare(a+(b-a)*i/(n-1))[int(y):int(y+h),int(x):int(x+w)],(int(w*.62),int(h*.62)),interpolation=cv2.INTER_AREA) for i in range(int(n))]; cv2.imwrite(f'log/{sys.argv[1]}.jpg',np.concatenate(L,1))
