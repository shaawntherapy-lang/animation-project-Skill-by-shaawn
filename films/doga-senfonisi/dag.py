# buğday sahnesine Erciyes (kuzeybatıdan görünüş, gerçek yükseklik verisi + Google görseli)
import cv2,numpy as np
from scipy.ndimage import gaussian_filter as G, gaussian_filter1d as G1, median_filter
s=cv2.imread('yedek/d2.jpg').astype(np.float32)/255; H,W=s.shape[:2]; r=H/1920
lin=lambda v:np.clip(v,0,1)**2.2; ge=lambda v:np.clip(v,0,1)**(1/2.2)
d=np.load('/home/user/erciyes/e1.npy')[...,[2,1,0,3]].astype(np.float32); k=1.12*r; d=cv2.resize(d,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); h,w=d.shape[:2]
# tepe çizgisi: gökten tarlaya geçiş
L=G(s.mean(2),1.2*r); a,b=int(.362*H),int(.412*H); g=L[a:b-6]-L[a+6:b]; top=a+3+g.argmax(0); top=G1(median_filter(top.astype(float),41),6)
hz=np.median(top); top=np.minimum(top,hz+7*r); top=G1(top,10); x0=int(.655*W-670*k); y0=int(hz+128*r-640*k); print(W,H,'ufuk',hz/H,'zirve',(y0+307*k)/H,'x0',x0,x0+w-W)
c=np.zeros((H,W,4),np.float32); xs=np.arange(W)-x0; xs=np.clip(xs,0,w-1); ys=np.arange(H)-y0; ok=(ys>=0)&(ys<h); c[ok]=d[ys[ok]][:,xs]
yy=np.mgrid[0:H,0:W][0]; al=c[...,3].copy(); al[yy>y0+600*k]=np.maximum(al[yy>y0+600*k],1)*1
al*=1/(1+np.exp(np.clip((yy-top[None]-1)/(1.3*r),-40,40)))
# ışık: sabah/akşam pusu, sağdan güneş
m=lin(c[...,:3]); gr=(m*np.array([.1,.6,.3])).sum(2,keepdims=True); m=gr*.35+m*.65; kar=np.clip((gr-.22)/.30,0,1)*np.clip(((y0+470*k)-yy)[...,None]/(60*k),0,1); m=m*np.array([.80,.90,1.05])*.95; m=m*(1-kar*.75)+np.array([.86,.93,1.0])*1.0*kar*.75
pus=np.dstack([G(lin(s)[...,i],46*r) for i in range(3)]); t=np.clip((yy-(y0+307*k))/(hz-(y0+307*k)),0,1); hz_=(.24+.42*t**1.3)*(1-.65*kar[...,0]); hz_=hz_+.12*np.clip((np.mgrid[0:H,0:W][1]/W-.55)/.45,0,1); hz_=np.clip(hz_,0,.9)[...,None]
m=m*(1-hz_)+pus*.97*hz_; al=G(al,.8*r)[...,None]; m=np.dstack([G(m[...,i],.7*r) for i in range(3)])
o=ge(lin(s)*(1-al)+m*al); o+=(np.random.default_rng(1).normal(0,.006,(H,W,1))*al); cv2.imwrite('film/assets/img/d2.jpg',(o.clip(0,1)*255+.5).astype(np.uint8),[1,96])
q=cv2.imread('yedek/d2_m.png').astype(np.float32); a2=cv2.resize(al[...,0],(q.shape[1],q.shape[0]),interpolation=cv2.INTER_AREA); a2=G(cv2.dilate((a2>.02).astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(135,111))),12); q[...,2]*=1-a2.clip(0,1); cv2.imwrite('film/assets/img/d2_m.png',q.clip(0,255).astype(np.uint8)); cv2.imwrite('log/dag.jpg',cv2.resize(np.hstack([(o*255).clip(0,255).astype(np.uint8),(s*255).astype(np.uint8)]),None,fx=900/H,fy=900/H,interpolation=cv2.INTER_AREA))
