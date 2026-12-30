import cv2,numpy as np,sys
J=sys.argv[1]; S=sys.argv[2]; W,H=1080,1920; L='/home/user/logo/'
def hiz(src,dst,m2=None,mod='H'):
    s=cv2.SIFT_create(8000,contrastThreshold=.01); k1,d1=s.detectAndCompute(src,None); k2,d2=s.detectAndCompute(dst,m2)
    g=[p for p,q in cv2.BFMatcher().knnMatch(d1,d2,k=2) if p.distance<.78*q.distance]; A=np.float32([k1[p.queryIdx].pt for p in g]); B=np.float32([k2[p.trainIdx].pt for p in g])
    M,i=cv2.findHomography(A,B,cv2.RANSAC,4) if mod=='H' else cv2.estimateAffinePartial2D(A,B,ransacReprojThreshold=3); print(mod,len(g),int(i.sum()),M.round(3).tolist()); return M
def logo(o,kut):   # kut: çizilmiş logonun kutusu; gerçek logo aynı yere
    y0,y1,x0,x1=kut; lo=cv2.imread('kapak-kus/logo.png'); 
    b=o[y0:y1,x0:x1]; dolu=np.linalg.norm(b-cv2.GaussianBlur(np.median(b,1,keepdims=True).repeat(x1-x0,1).astype(np.float32),(0,0),3),axis=2)>45; ys,xs=np.where(cv2.morphologyEx(dolu.astype(np.uint8),2,np.ones((2,2)))>0); ust,alt,sol,sag=y0+ys.min(),y0+ys.max(),x0+xs.min(),x0+xs.max(); print('cizilen logo',ust,alt,sol,sag)
    M=[(n,cv2.imread(L+f'm_{n}.png',0),c) for n,c in (('kalp',(105,108,62)),('bevira',(109,13,31)),('organics',(109,13,31)),('cizgi',(105,108,62)))]
    q=M[0][1].shape[1]/lo.shape[1]; T=np.max([m for _,m,_ in M],0); yy,xx=np.where(T>128); r=(xx.min()/q,xx.max()/q,yy.min()/q,yy.max()/q); s=(alt-ust)/(r[3]-r[2]); cx=540
    # zemin: iki yandan ara değer + doku
    l=cv2.GaussianBlur(o[y0:y1,x0-30:x0].mean(1)[:,None],(1,31),0)[:,0]; g=cv2.GaussianBlur(o[y0:y1,x1:x1+30].mean(1)[:,None],(1,31),0)[:,0]; t=np.linspace(0,1,x1-x0)[None,:,None]; d=l[:,None]*(1-t)+g[:,None]*t
    u_=o[y0:y1,50:x0-15]; ref=np.concatenate([u_,u_[:,::-1]]*4,1)[:,:x1-x0]; d=d+ref-cv2.GaussianBlur(ref,(0,0),5); e=np.zeros((y1-y0,x1-x0),np.float32); e[8:-6,10:-10]=1; e=cv2.GaussianBlur(e,(0,0),3)[...,None]; o[y0:y1,x0:x1]=o[y0:y1,x0:x1]*(1-e)+d*e
    for n,k,c in M:
        Mk=np.float32([[s*3/q,0,(cx-(r[0]+r[1])/2*s)*3],[0,s*3/q,(ust-r[2]*s)*3]]); k=cv2.GaussianBlur(k,(0,0),q/s/6); k=cv2.resize(cv2.warpAffine(k,Mk,(W*3,H*3)),(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)[...,None]/255; o=o*(1-k)+np.float32(c[::-1])*k
    return o
def oku(p):
    a=cv2.imread(p); h=round(a.shape[0]*W/a.shape[1]); a=cv2.resize(a,(W,h),interpolation=cv2.INTER_LANCZOS4); y=max(0,(h-H)//2); a=a[y:y+H]; return cv2.resize(a,(W,H)).astype(np.float32),y
m,_=oku('kapak-marka/kapak.png'); m=logo(m,(300,496,410,670)); m=np.clip(m,0,255)

k,y=oku('kapak-kus/kapak.png'); k0=k.copy()
b=cv2.imread('/home/user/tas2/kare/kapak_bos2.png'); mm=np.full((H,W),255,np.uint8); mm[1040:1540,60:530]=0
b=cv2.resize(b,None,fx=1.4,fy=1.4,interpolation=cv2.INTER_CUBIC); M=hiz(b,k0.astype(np.uint8),mm); b=cv2.warpPerspective(b,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
h=np.zeros((H,W),np.float32); cv2.rectangle(h,(105,1150),(515,1545),1,-1); cv2.ellipse(h,(300,1215),(190,110),0,0,360,1,-1); h[:,527:]=0; h=cv2.GaussianBlur(h,(0,0),9)[...,None]; k=k*(1-h)+b*h; cv2.imwrite(S+'/bos.png',k)
k=logo(k,(236,492,330,750))
j=cv2.imread(J,-1).astype(np.float32); a=j[...,3:]/255; c=j[...,:3]; gen=430; s=gen/j.shape[1]; x0=88; ust=1090; ss=3
Mj=np.float32([[s*ss,0,x0*ss],[0,s*ss,ust*ss]]); w=lambda z:cv2.resize(cv2.warpAffine(z,Mj,(W*ss,H*ss),flags=cv2.INTER_AREA),(W,H),interpolation=cv2.INTER_AREA)
al=w(a[...,0]); cc=w(c*a)/np.maximum(al,1e-3)[...,None]; al=np.clip((al-.12)/.82,0,1)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); u=(xx-(x0+gen/2))/(gen/2)
# yalnız kavanoz: fotoğraftaki beyaz tabak dışarıda kalır
rng=np.random.default_rng(5); n=cv2.GaussianBlur(rng.standard_normal((H,W)).astype(np.float32),(0,0),4); n/=n.std(); n2=cv2.GaussianBlur(rng.standard_normal((H,W)).astype(np.float32),(0,0),1.3); n2/=n2.std()
px=(xx-x0)/s; py=(yy-ust)/s; v=np.clip((px-762)/722,-1,1); alt=1215+325*np.sqrt(1-v*v); tab=ust+1540*s
al=al*np.clip((alt-py)*s/1.5+.5,0,1)*np.where(py>1080,np.clip((1-np.abs((px-762)/722))*722*s/1.5+.5,0,1),1)
# gölge ve temas
alY=ust+alt*s; r=np.hypot((xx-(x0+gen*.5))/(gen*.54),(yy-(tab-86))/98); sh=np.clip((1.12-r)/.22,0,1)**1.4*.55; k=k*(1-sh[...,None])+np.float32([112,82,60])*sh[...,None]
# ışık: kanadın altın ışığı üstten/arkadan, kardan soğuk yansıma alttan
t=np.clip((yy-ust)/(tab-ust),0,1)[...,None]; ren=np.float32([.86,.95,1.0])*(1-t)+np.float32([.95,.95,.94])*t; cc=cc*ren; kon=np.clip(np.abs(u),0,1)[...,None]**4; cc=cc*(1-.16*kon)
ed=np.clip(al-cv2.erode(al,np.ones((5,5))),0,1)[...,None]*(1-t); cc=cc+np.float32([70,150,230])*ed*.35
k=k*(1-al[...,None])+cc*al[...,None]
# temas çizgisinde ince kar
B=cv2.imread(S+'/bos.png').astype(np.float32); kr=k0[1610:1740,60:60+gen+60]; y1=int(tab-190); Kt=k.copy(); q=np.vstack([kr,kr[::-1]]); Kt[y1:y1+260,x0-30:x0-30+q.shape[1]]=q
kal=5+4*np.clip(n,-1,2)+2.2*n2; hh=np.clip((yy-(alY-kal))/1.6+.5,0,1)*np.clip((alY+7+3*n-yy)/6,0,1)*(np.abs(v)<.999)*(py>1200); hh=np.clip(hh,0,1)*0; k=k*(1-hh[...,None])+np.clip(Kt*1.02,0,255)*hh[...,None]
k=np.clip(k,0,255)
for ad,o in (('marka',m),('kus',k)):
    o=o.astype(np.uint8); cv2.imwrite(f'kapak-{ad}/bevira-{ad}-kapak-9x16.png',o); cv2.imwrite(f'kapak-{ad}/bevira-{ad}-kapak-3x4.png',o[240:1680])
cv2.imwrite(S+'/z.png',np.hstack([k[1030:1590,40:600],cv2.resize(k[230:510,320:760],(880,560))]))
