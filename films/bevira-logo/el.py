import cv2,numpy as np
a=cv2.imread('kare/tarla2.png').astype(np.float32); b=cv2.imread('kare/el1.png').astype(np.float32)
la,lb=[cv2.cvtColor((x/255),cv2.COLOR_BGR2Lab) for x in (a,b)]
d=np.sqrt((((cv2.GaussianBlur(la,(0,0),1.2)-cv2.GaussianBlur(lb,(0,0),1.2))*[.8,1.5,1.5])**2).sum(2))
roi=np.zeros(d.shape,bool); roi[600:830,240:]=1
m=np.full(d.shape,cv2.GC_BGD,np.uint8); m[roi]=cv2.GC_PR_BGD; m[roi&(d>9)]=cv2.GC_PR_FGD
core=cv2.erode(((d>14)&roi).astype(np.uint8),np.ones((7,7))); m[core>0]=cv2.GC_FGD
bg=cv2.erode(((d<4)).astype(np.uint8),np.ones((9,9))); m[(bg>0)&(m!=1)]=cv2.GC_BGD
cv2.grabCut(b.astype(np.uint8),m,None,np.zeros((1,65)),np.zeros((1,65)),6,cv2.GC_INIT_WITH_MASK)
g=((m==1)|(m==3)).astype(np.uint8)
n,l,s,_=cv2.connectedComponentsWithStats(g); g=(l==1+s[1:,4].argmax()).astype(np.uint8)
g=cv2.morphologyEx(g,cv2.MORPH_CLOSE,np.ones((5,5)))
cv2.imwrite('veri/el_m.png',g*255); cv2.imwrite('veri/d.png',np.clip(d*6,0,255))
v=b*g[...,None]+np.array([255,0,255])*(1-g[...,None]); cv2.imwrite('t.png',np.vstack([v[590:850],b[590:850],cv2.merge([np.clip(d*6,0,255)]*3)[590:850]]))
