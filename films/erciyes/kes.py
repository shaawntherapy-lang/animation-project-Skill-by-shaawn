# dağı gökten ayırır (dikey kenarda en iyi yol) -> dag1.npy (yaz), dag2.npy (kış) : doğrusal değil, sRGB float RGBA
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
def kes(ad,y0,y1,tb):
    a=np.asarray(Image.open(f'kare/{ad}.png').convert('RGB'),np.float32)/255; H,W,_=a.shape
    b=np.dstack([gaussian_filter(a[...,i],.8) for i in range(3)]); d=np.zeros((H,W)); d[2:-2]=np.abs(b[4:]-b[:-4]).sum(2)
    # gökte ilk belirgin kenar: üstten gelen maliyet
    c=-np.minimum(d,.22)*6+np.cumsum(np.maximum(d-.05,0),0)*1.2; c[:y0]=9e3; c[y1:]=9e3
    C=c.copy(); K=np.zeros((H,W),int); R=5
    for x in range(1,W):
        s=np.stack([np.roll(C[:,x-1],k)+abs(k)*.02 for k in range(-R,R+1)]); j=s.argmin(0); K[:,x]=j-R; C[:,x]+=s[j,np.arange(H)]
    y=np.zeros(W,int); y[-1]=C[:,-1].argmin()
    for x in range(W-1,0,-1): y[x-1]=y[x]-K[y[x],x]
    yy=np.mgrid[0:H,0:W][0]; al=np.clip((yy-y-.2)/1.8,0,1); al=gaussian_filter(al,.5)
    # kenarda gök rengi kalmasın: rengi 4 px içeriden al
    xs=np.arange(W); q=a.copy()
    for k in range(-2,4): yk=np.clip(y+k,0,H-1); q[yk,xs]=a[np.clip(y+4,0,H-1),xs]
    al*=np.clip((tb+18-yy)/60,0,1)**1.3
    np.save(ad[:2]+'.npy',np.dstack([q,al]).astype(np.float32)); t=np.array([.8,.1,.6]); Image.fromarray(((q*al[...,None]+t*(1-al[...,None]))*255).astype(np.uint8)).save(ad+'_k.jpg'); print(ad,'zirve',y.min(),y.argmin())
kes('e1b',290,500,640); kes('e2',290,540,690)
