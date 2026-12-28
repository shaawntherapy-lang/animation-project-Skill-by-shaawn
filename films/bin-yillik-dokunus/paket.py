import numpy as np,cv2
from PIL import Image
im=cv2.imread('kaynak/un-B.jpg'); h,w=im.shape[:2]; f=1024/760
Q=np.array([(93,22),(200,24),(400,22),(560,20),(668,20),(678,60),(690,100),(712,165),(717,300),(718,600),(719,800),(720,880),(723,965),(718,1010),(704,1055),(714,1078),(717,1096),(700,1103),(520,1106),(420,1107),(250,1112),(95,1108),(50,1080),(47,1050),(50,900),(52,600),(50,300),(48,180),(52,150),(75,60),(90,25)])*f
ic=np.zeros((h,w),np.uint8); cv2.fillPoly(ic,[Q.astype(np.int32)],1); k=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
m=np.full((h,w),cv2.GC_BGD,np.uint8); m[cv2.dilate(ic,k(25))>0]=cv2.GC_PR_BGD; m[ic>0]=cv2.GC_PR_FGD; m[cv2.erode(ic,k(23))>0]=cv2.GC_FGD
b=np.zeros((1,65));g=np.zeros((1,65)); cv2.grabCut(im,m,None,b,g,6,cv2.GC_INIT_WITH_MASK); a=((m==1)|(m==3)).astype(np.uint8)
a=cv2.morphologyEx(cv2.morphologyEx(a,cv2.MORPH_OPEN,k(9)),cv2.MORPH_CLOSE,k(9)); a=(cv2.GaussianBlur(a.astype(np.float32),(0,0),5)>.5).astype(np.float32); 
from scipy.ndimage import median_filter,gaussian_filter1d
alt=np.zeros((h,w),np.uint8); cv2.fillPoly(alt,[np.array([(0,0),(1023,0),(1023,1486),(900,1488),(600,1493),(420,1494),(173,1492),(98,1474),(62,1440),(0,1440)])],1); a=a*alt
L=np.array([r.nonzero()[0][0] if r.any() else 0 for r in a],float); R=np.array([r.nonzero()[0][-1] if r.any() else 0 for r in a],float); X=np.arange(w)
sl=lambda v,n:gaussian_filter1d(median_filter(v,n),8)
i0,i1=235,1425; L[i0:i1]=sl(L,71)[i0:i1]; j1=1230; R[i0:j1]=sl(R,71)[i0:j1]
for y in range(i0,i1): a[y]=(((X>=L[y])&(X<=R[y])) if y<j1 else ((X>=L[y])&((a[y]>0)|(X<900)))).astype(a.dtype)
a=(cv2.GaussianBlur(a.astype(np.float32),(0,0),2.5)>.5).astype(np.float32); a=cv2.erode(a,k(3)); a=cv2.GaussianBlur(a,(0,0),1.1)
cv2.imwrite('veri/paket_a.png',(a*255).astype(np.uint8)); o=(im*a[...,None]+np.array([255,0,255])*(1-a[...,None])).astype(np.uint8)
cv2.imwrite('log/p.png',o); cv2.imwrite('log/pz.jpg',np.vstack([np.hstack([o[0:380,30:430],o[0:380,620:1020]]),np.hstack([o[1150:1530,30:430],o[1150:1530,620:1020]])]))
