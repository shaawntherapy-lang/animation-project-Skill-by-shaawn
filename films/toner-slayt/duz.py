import cv2,numpy as np
q=cv2.imread('u/papatya_b.png',-1).astype(np.float32); b,g,r=q[...,0],q[...,1],q[...,2]
m=np.clip(((r+b)/2-g)/6,0,1)*np.clip((b-90)/60,0,1); q[...,1]=g+m*((r+b)/2-g); r2=np.minimum(r,q[...,1]+4); q[...,2]=r*(1-m)+r2*m; cv2.imwrite('u/papatya_c.png',q.clip(0,255).astype(np.uint8))
