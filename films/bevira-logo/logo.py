# logo görselinden temiz katmanlar: yeşil iki yarı (kontur), bordo yazılar, çizgiler
import cv2,numpy as np
a=cv2.imread('/root/.claude/uploads/031c2f8b-bf2e-5fc1-b753-b25e8a9c15b9/3ad45eb4-image.jpg').astype(np.float32)
bg=np.median(a[:60].reshape(-1,3),0); G=np.median(a[300:360,480:515].reshape(-1,3),0); R=np.median(a[650:740,392:400].reshape(-1,3),0)
print('bg',bg[::-1],'yesil',G[::-1],'bordo',R[::-1])
def al(c):
    d=c-bg; return np.clip(((a-bg)@d)/(d@d),0,1)
def mesafe(c): return np.linalg.norm(a-c,axis=2)
g=al(G);r=al(R); yes=mesafe(G)<mesafe(R)
# alanlar: 640 üstü kalp, 640-770 BEVIRA, 780-855 ORGANICS+çizgi
k=g.copy();k[620:]=0
b=r.copy();b[:625]=0;b[775:]=0
o=r.copy();o[:780]=0;o[860:]=0;o[:,:450]=0;o[:,1040:]=0
l=g.copy();l[:800]=0;l[835:]=0;l[:,450:1040]=0
S=4
for n,m in dict(kalp=k,bevira=b,organics=o,cizgi=l).items():
    m=np.where(m<.06,0,m); m=cv2.resize(m,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC); m=cv2.GaussianBlur(m,(0,0),2.2); m=np.clip((m-.5)*3+.5,0,1)
    n_,lab,st,_=cv2.connectedComponentsWithStats((m>.5).astype(np.uint8)); print(n,n_-1,[tuple(s) for s in st[1:14]//S])
    cv2.imwrite(f'm_{n}.png',(m*255).astype(np.uint8))
