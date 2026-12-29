import cv2,numpy as np
A='/home/user/animation-project-skill-by-shaawn/outputs/bevira/assets/all/'
def beyaz(ad,out,tol=2):
    im=cv2.imread(A+ad); h,w=im.shape[:2]; m=np.zeros((h+2,w+2),np.uint8)
    for p in((2,2),(w-3,2),(2,h-3),(w-3,h-3)): cv2.floodFill(im.copy(),m,p,0,(tol,)*3,(tol,)*3,4|cv2.FLOODFILL_MASK_ONLY|cv2.FLOODFILL_FIXED_RANGE|(255<<8))
    a=(m[1:-1,1:-1]==0).astype(np.uint8); n,l,s,_=cv2.connectedComponentsWithStats(a); a=(l==1+np.argmax(s[1:,4])).astype(np.uint8)
    c,_=cv2.findContours(a,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); a[:]=0; cv2.drawContours(a,c,-1,1,-1); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3),np.uint8)).astype(np.float32),(0,0),.9); y,x=np.where(a>.02); b=(slice(y.min(),y.max()+1),slice(x.min(),x.max()+1))
    cv2.imwrite(f'u/{out}.png',np.dstack([im,(a*255).astype(np.uint8)])[b]); print(out,im[b].shape)
for a,o in(('ecobe-jeju-green-tea-foam-cleanser_1','kopuk'),('ecobe-green-calming-clear-toner_1','toner'),('ecobe-hyaluronic-acid-boosting-ampoule_1','ampul'),('ecobe-vitamin-c-serum_1','serum'),('ecobe-ceramide-cream_1','krem'),('ecobe-peptide-eye-cream_1','goz')): beyaz(a+'.jpg',o)
for ad,ang,o in(('yagli-gul-suyu_1.png',-13,'gs_ham'),('saf-gul-yagi_1.png',-37,'gy_ham')):
    im=cv2.imread(A+ad); M=cv2.getRotationMatrix2D((500,500),-ang,1); cv2.imwrite(f'u/{o}.png',cv2.warpAffine(im,M,(1000,1000),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT))
