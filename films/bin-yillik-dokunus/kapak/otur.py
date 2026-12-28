import cv2,numpy as np
S=1080/941; a=cv2.imread('kapak.png'); a=cv2.resize(a,(1080,1920),interpolation=cv2.INTER_LANCZOS4)
u=cv2.imread('/home/user/bugday/b/un.png'); al=cv2.resize(cv2.imread('/home/user/bugday/veri/paket_a.png',0),(u.shape[1],u.shape[0]),interpolation=cv2.INTER_CUBIC)
k=.5; us=cv2.resize(u,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
def hiz(src,dst,m1=None,m2=None,mod='H'):
    s=cv2.SIFT_create(8000); k1,d1=s.detectAndCompute(src,m1); k2,d2=s.detectAndCompute(dst,m2)
    g=[p for p,q in cv2.BFMatcher().knnMatch(d1,d2,k=2) if p.distance<.75*q.distance]; A=np.float32([k1[p.queryIdx].pt for p in g]); B=np.float32([k2[p.trainIdx].pt for p in g])
    if mod=='H': M,i=cv2.findHomography(A,B,cv2.RANSAC,3)
    else: M,i=cv2.estimateAffinePartial2D(A,B,ransacReprojThreshold=2)
    print(mod,len(g),int(i.sum())); return M
m2=np.zeros(a.shape[:2],np.uint8); m2[930:1630,310:780]=255
M=hiz(us,a,None,m2)@np.diag([k,k,1])
W,H=1080,1920; ss=3; Ms=np.diag([ss,ss,1.])@M
w=cv2.resize(cv2.warpPerspective(u,Ms,(W*ss,H*ss),flags=cv2.INTER_CUBIC),(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)
m=cv2.resize(cv2.warpPerspective(al,Ms,(W*ss,H*ss),flags=cv2.INTER_LINEAR),(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
# ışık: kapaktaki paketin geniş alan ışığını koru (yalnız çok yumuşak bileşen)
f=a.astype(np.float32); c=(m>.95).astype(np.float32); B=lambda x:cv2.GaussianBlur(x,(0,0),45)
o1=B(f*c[...,None])/np.maximum(B(c),1e-3)[...,None]; o2=B(w*c[...,None])/np.maximum(B(c),1e-3)[...,None]; r=np.clip(o1/np.maximum(o2,1),.8,1.25); r=1+(r-1)*.7
w=np.clip(w*r,0,255); o=f*(1-m[...,None])+w*m[...,None]
cv2.imwrite('eski.png',a); cv2.imwrite('ara.png',o)
# logo: gerçek dosyanın maskeleri
L='/home/user/logo/'; g=np.zeros((H,W,3),np.float32)
lo=cv2.imread('logo.png'); m3=np.zeros((H,W),np.uint8); m3[455:635,425:655]=255
Q=hiz(cv2.resize(lo,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),cv2.resize(a[440:640,400:680],None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC),None,None,'A'); print(Q,lo.shape)
np.save('q.npy',Q)
cv2.imwrite('kars.png',np.hstack([a[930:1640,310:780],np.clip(o,0,255)[930:1640,310:780].astype(np.uint8)]))
o=np.clip(o,0,255); y0,y1,x0,x1=440,642,405,675; rng=np.random.default_rng(3)
sol=cv2.GaussianBlur(o[y0:y1,x0-40:x0].mean(1)[:,None],(1,41),0)[:,0]; sag=cv2.GaussianBlur(o[y0:y1,x1:x1+40].mean(1)[:,None],(1,41),0)[:,0]
t=np.linspace(0,1,x1-x0)[None,:,None]; d=sol[:,None]*(1-t)+sag[:,None]*t; gr=o[y0:y1,120:120+x1-x0]-cv2.GaussianBlur(o[y0:y1,120:120+x1-x0],(0,0),6); d=d+gr
e=np.zeros((y1-y0,x1-x0),np.float32); e[8:-6,10:-10]=1; e=cv2.GaussianBlur(e,(0,0),3)[...,None]; o[y0:y1,x0:x1]=o[y0:y1,x0:x1]*(1-e)+d*e
s=.345; alt=628
for n,c in (('kalp',(105,108,62)),('bevira',(109,13,31)),('organics',(109,13,31)),('cizgi',(105,108,62))):
    k=cv2.imread(L+f'm_{n}.png',0); q=k.shape[1]/lo.shape[1]; Mk=np.float32([[s*3/q,0,(540-745.5*s)*3],[0,s*3/q,(alt-842*s)*3]])
    k=cv2.GaussianBlur(k,(0,0),q/s/6); k=cv2.resize(cv2.warpAffine(k,Mk,(W*3,H*3),flags=cv2.INTER_LINEAR),(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255; o=o*(1-k)+np.float32(c[::-1])*k
o=np.clip(o,0,255).astype(np.uint8); cv2.imwrite('bevira-un-kapak-9x16.png',o); cv2.imwrite('bevira-un-kapak-3x4.png',o[240:1680])
