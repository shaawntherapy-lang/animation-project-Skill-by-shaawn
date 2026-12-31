# kol maskesini boyalı siyah kontura oturtur: pürüzsüz, konturu yarım kesmeyen kenar
import cv2,numpy as np
def otur(c,al,s=20/7,ic=2.2,dis=4.6,esik=.40,yum=1.1,kosul=None):
    k=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*round(r*s)+1,)*2); m=(al>.5).astype(np.uint8); M0=cv2.erode(m,k(ic),borderValue=1); b=cv2.dilate(M0,k(dis))
    D=((c.mean(2)<esik)&(b>0)).astype(np.uint8); M=M0|D; M=cv2.morphologyEx(M,cv2.MORPH_CLOSE,k(1.6)); M=cv2.morphologyEx(M,cv2.MORPH_OPEN,k(.9))
    n,l,st,_=cv2.connectedComponentsWithStats(M); M=(l==1+st[1:,4].argmax()).astype(np.float32) if n>1 else M.astype(np.float32)
    g=cv2.GaussianBlur(M,(0,0),yum*s); return np.clip((g-.5)*s*1.6+.42,0,1).astype(np.float32)
